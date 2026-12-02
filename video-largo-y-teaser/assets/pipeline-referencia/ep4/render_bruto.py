"""Corte en bruto a baja resolución (640x360) con el formato del EP1 (skill video-largo-y-teaser + marca-pablo-video).
Capas:
  A = cámara a cuadro completo + píldora del módulo arriba a la izquierda.
  P = pantalla (ventana de Muse) a cuadro completo + burbuja de cámara con borde #8a6bff a un lado.
Alternancia (flujo-corte.md §5): P si hay pantalla y la voz describe la app; A en piezas marcadas "capa": "A"
(intro, opiniones, cierre) y en frases sin deícticos (aquí, miren, clic…). Sin parpadeo: A < 3 s -> P; P < 2.5 s entre A -> A.
Separador de 1.5 s entre módulos. Luego concat, 1.2x (setpts + atempo) y loudnorm −15 LUFS / −1.5 dBTP.
Uso: python render_bruto.py V2"""
import json, os, re, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(D)
V = sys.argv[1] if len(sys.argv) > 1 else "V2"
OUT = os.path.join(D, "bruto", V); os.makedirs(OUT, exist_ok=True)
CAP = os.path.join(D, "capas")
FONT = "C\\:/Windows/Fonts/arialbd.ttf"
W, H = 640, 360
CARD = (0, 0, 640, 360)            # pantalla a cuadro completo (dirección de Pablo, 2026-11-23)
BUB = (516, 236, 108)               # burbuja de cámara a un lado, abajo a la derecha
BUBCROP = "crop=1500:1500:1150:350"
APP = "crop=1667:939:126:80"        # ventana de Muse en las grabaciones (ventanas.json) a la proporción de la tarjeta  # cara de Pablo en el 4K ≈ (1900, 1100)
FPS = "30000/1001"
DEICTICO = re.compile(r"\b(aqu[ií]|ac[aá]|miren|mira|vean|ven|veo|clic|click|puntitos|pantalla|apareci[oó]|aparece|"
                      r"le doy|lado (?:izquierdo|derecho)|arriba|abajo|dice|me est[aá])\b", re.I)

sync = {p["cam"].split(".")[0]: p for p in json.load(open(f"{D}/sync.json", encoding="utf-8"))["pairs"]}
cortes = json.load(open(f"{D}/{'cortes_guion' if V >= 'V3' else 'cortes'}.json", encoding="utf-8"))
_W = {}


def palabras(clip):
    if clip not in _W:
        d = json.load(open(f"{D}/transcripcion/{clip}.json", encoding="utf-8"))
        _W[clip] = [(w["word"].strip(), w["start"], w["end"]) for s in d["segments"] for w in s["words"]]
    return _W[clip]


def recorta(tramos, a, b):
    return [[max(s, a), min(e, b)] for s, e in tramos if min(e, b) - max(s, a) > 0.02]


def largo(tramos):
    return sum(e - s for s, e in tramos)


_M = {}
UMBRAL_ABAJO = 0.33   # eyeLookDown (MediaPipe) calibrado con C0898: ≥0.45 = viendo su pantalla, ≤0.1 = a cámara


def abajo(clip):
    """Serie booleana a 4 fps: True = Pablo ve hacia abajo (su pantalla). Mediana de 1 s, parpadeos fuera."""
    if clip not in _M:
        f = f"{D}/mirada/{clip}.json"
        if not os.path.exists(f):
            _M[clip] = None
            return None
        d = json.load(open(f))
        # Por cuadro: abajo si eyeLookDown alto, cabeza muy inclinada (pitch > 12°; a cámara suele estar en 0–8°),
        # o párpados caídos con mirada baja (C0907 36 s: pitch 16°, lookdown 0.3, blink 0.4). Sin cara = no está a cámara.
        def f1(x):
            t, pitch, dn, bl = x
            if pitch is None:
                return 1.0
            if bl > 0.55 and pitch <= 12:
                return None  # parpadeo
            return 1.0 if (dn > UMBRAL_ABAJO or pitch > 12 or (bl > 0.3 and dn > 0.2)) else 0.0
        v = [f1(x) for x in d["f"]]
        s = []
        for i in range(len(v)):
            win = [x for x in v[max(0, i - 2):i + 3] if x is not None]
            s.append(bool(win) and sorted(win)[len(win) // 2] > 0.5)
        _M[clip] = (d["fps"], s)
    return _M[clip]


def mirada(clip, tramos):
    """(fracción del tiempo viendo abajo, episodio continuo más largo en s) dentro de los tramos."""
    m = abajo(clip)
    if not m:
        return 0.0, 0.0
    fps, s = m
    tot = n = run = mx = 0
    for a, b in tramos:
        run = 0
        for i in range(int(a * fps), min(len(s), int(b * fps) + 1)):
            tot += 1
            if s[i]:
                n += 1; run += 1; mx = max(mx, run)
            else:
                run = 0
    return (n / tot if tot else 0.0), mx / fps


def ve_abajo(clip, tramos):
    fr, ep = mirada(clip, tramos)
    return fr > 0.2 or ep >= 0.75


ORAC = json.load(open(f"{D}/oraciones.json", encoding="utf-8"))
CAPAS = json.load(open(f"{D}/capas.json", encoding="utf-8")) if os.path.exists(f"{D}/capas.json") else {}
_ACT = {}


def oracion_id(clip, t):
    best = min(((abs(v["start"] - t), k) for k, v in ORAC.items() if v["clip"] == clip), default=(9, None))
    return best[1] if best[0] < 1.5 else None


def actividad(clip, tr):
    """Fracción de medios segundos en que cambia algo (>1 % de la ventana) en la grabación de pantalla."""
    sp = sync.get(clip)
    if not sp or not sp.get("screen"):
        return 0.0
    n = os.path.basename(sp["screen"].replace(chr(92), "/"))
    if n not in _ACT:
        f = f"{D}/actividad/{n}.json"
        _ACT[n] = json.load(open(f))["f"] if os.path.exists(f) else []
    f, v = _ACT[n], []
    for a, b in tr:
        for i in range(int((a - sp["screen_start_in_cam"]) * 2), int((b - sp["screen_start_in_cam"]) * 2) + 1):
            if 0 <= i < len(f):
                v.append(f[i] > 0.01)
    return sum(v) / len(v) if v else 0.0


def bloques(c):
    """Divide una pieza en bloques [capa, tramos, oraciones] por frase.
    Capas: A = cámara (solo mirando a la lente) · P = pantalla + burbuja (solo si en la pantalla pasa algo o Pablo la
    señala/lee) · G = tarjeta gráfica + burbuja (ve hacia abajo y la pantalla no aporta) — dirección de Pablo 2026-11-24.
    M1 (introducción) nunca lleva pantalla. Revisión a mano de cada oración en capas.json (P forzada / R = reflexión)."""
    if c.get("pantalla_sola"):
        return [["S", [], []]]
    if c.get("pantalla"):
        return [["X", c["tramos"], []]]
    sp = sync.get(c["clip"])
    tiene = bool(sp and sp["screen"] and sp["corr"] >= 0.6) and c["modulo"] not in ("M0", "M1")
    S, E = c["tramos"][0][0], c["tramos"][-1][1]
    ws = [w for w in palabras(c["clip"]) if S - 0.01 <= w[1] <= E]
    frases, cur = [], []
    for w in ws:
        cur.append(w)
        if w[0][-1:] in ".?!":
            frases.append(cur); cur = []
    if cur:
        frases.append(cur)
    cortes_t = [S] + [(f[-1][2] + g[0][1]) / 2 for f, g in zip(frases, frases[1:])] + [E]
    bl = []
    for k, f in enumerate(frases):
        tr = recorta(c["tramos"], cortes_t[k], cortes_t[k + 1])
        if not tr:
            continue
        txt = " ".join(w[0] for w in f)
        sid = oracion_id(c["clip"], f[0][1])
        abajo_ = ve_abajo(c["clip"], tr)
        ov = CAPAS.get(sid)
        if ov == "G":  # tarjeta forzada (revisión de Pablo)
            capa = "G"
        elif ov == "P" and tiene:
            capa = "P"
        elif ov == "R" or not tiene:
            capa = "G" if abajo_ else "A"
        elif DEICTICO.search(txt) or actividad(c["clip"], tr) >= 0.2:
            capa = "P"
        else:
            capa = "G" if abajo_ else "A"
        bl.append([capa, tr, [sid]])
    # sin parpadeo: cámara de menos de 3 s entre otras capas se une al vecino (nunca si mira abajo)
    for i, b in enumerate(bl):
        if b[0] == "A" and largo(b[1]) < 3:
            vec = [x[0] for x in (bl[i - 1] if i else None, bl[i + 1] if i + 1 < len(bl) else None) if x and x[0] != "A"]
            if vec:
                b[0] = vec[0]
    out = []
    for b in bl:  # fusiona consecutivos de la misma capa
        if out and out[-1][0] == b[0]:
            out[-1][1] += b[1]; out[-1][2] += b[2]
        else:
            out.append([b[0], list(b[1]), list(b[2])])
    return out


def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")


def render(i, c, capa, tramos):
    out = os.path.join(OUT, f"{i:04d}{capa}.mp4")
    if os.path.exists(out):
        return out
    if capa == "S":
        return render_sola(out, c)
    S, E = tramos[0][0], tramos[-1][1]
    dur = largo(tramos)
    sel = "+".join(f"between(t,{s - S:.3f},{e - S:.3f})" for s, e in tramos)
    pill = esc(f"{c['modulo'][1:]} · {c['titulo']}")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{S:.3f}", "-to", f"{E:.3f}", "-i", f"{P}/{c['clip']}.MP4"]
    if capa == "A":
        fc = f"[0:v]scale={W}:{H},setsar=1[o];"
        px = 20
    else:
        sp = sync.get(c["clip"]) if capa == "P" else {"screen": "Archivo/" + c["pantalla"][0],
                                                         "screen_start_in_cam": S - c["pantalla"][1]}
        st = S - sp["screen_start_in_cam"]
        pad = ""
        if st < 0:
            pad, st = f",tpad=start_duration={-st:.3f}:start_mode=clone", 0
        span = f"{E - S + 0.5:.3f}"
        cmd += ["-ss", f"{st:.3f}", "-t", span, "-i", os.path.join(P, sp["screen"])]
        for f in ("bg.png", "cardmask.png", "bubmask.png", "ring.png"):
            cmd += ["-loop", "1", "-framerate", FPS, "-t", span, "-i", os.path.join(CAP, f)]
        x, y, w, h = CARD
        bx, by, bs = BUB
        fc = (f"[1:v]fps={FPS},{APP},scale={w}:{h},format=rgba{pad},tpad=stop_mode=clone:stop_duration=600[card];"
              f"[0:v]{BUBCROP},scale={bs}:{bs},format=rgba[b0];[4:v]format=gray[bm];[b0][bm]alphamerge[bub];"
              f"[2:v]format=rgba[bg];[bg][card]overlay={x}:{y}:shortest=1[t1];[t1][5:v]overlay={bx - 2}:{by - 2}:shortest=1[t2];"
              f"[t2][bub]overlay={bx}:{by}:shortest=1,format=yuv420p,setsar=1[o];")
        px = 16
    rot = ""
    if c.get("puente") and abs(S - c["tramos"][0][0]) < 0.01:
        rot = (f"drawtext=fontfile='{FONT}':text='{esc(c['puente'])}':fontcolor=0xf4f2ff:fontsize=15:x=24:y=300:"
               f"box=1:boxcolor=0x15131f@0.92:boxborderw=8:enable='lt(t,5)',")
    fc += (f"[o]{rot}drawtext=fontfile='{FONT}':text='{pill}':fontcolor=0xf4f2ff:fontsize=12:x={px}:y=14:"
           f"box=1:boxcolor=0x1b1730@0.9:boxborderw=5,"
           f"select='{sel}',setpts=N/FRAME_RATE/TB,fps={FPS}[v];"
           f"[0:a]aselect='{sel}',asetpts=N/SR/TB,aresample=48000,apad[a]")
    cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-ar", "48000", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print("ERROR", i, c["clip"], capa, r.stderr[-800:]); sys.exit(1)
    return out


def render_sola(out, c):
    f, st, dur = c["pantalla_sola"]
    pill = esc(f"{c['modulo'][1:]} · {c['titulo']}")
    vf = (f"fps={FPS},{APP},scale={W}:{H},setsar=1,"
          f"drawtext=fontfile='{FONT}':text='{esc(c['rotulo'])}':fontcolor=0xf4f2ff:fontsize=15:x=24:y=300:"
          f"box=1:boxcolor=0x15131f@0.92:boxborderw=8,"
          f"drawtext=fontfile='{FONT}':text='{pill}':fontcolor=0xf4f2ff:fontsize=12:x=16:y=14:"
          f"box=1:boxcolor=0x1b1730@0.9:boxborderw=5,format=yuv420p")
    # dura dur/1.2·1.2: se acelera junto con todo, así que se renderiza a dur·1.2 para que quede en dur
    d = dur * 1.2
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{st}", "-t", f"{d}", "-i", os.path.join(P, "Archivo", f),
                    "-f", "lavfi", "-t", f"{d}", "-i", "anullsrc=r=48000:cl=stereo", "-vf", vf, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-ac", "2", "-ar", "48000", "-t", f"{d}", out], check=True)
    return out


def separador(m, titulo):
    out = os.path.join(OUT, f"sep_{m}.mp4")
    if os.path.exists(out):
        return out
    n = int(m[1:])
    t1, t2 = esc(f"MÓDULO {n}"), esc(titulo)
    vf = (f"drawtext=fontfile='{FONT}':text='{t1}':fontcolor=0x8a6bff:fontsize=14:x=(w-tw)/2:y=150,"
          f"drawtext=fontfile='{FONT}':text='{t2}':fontcolor=0xf4f2ff:fontsize=34:x=(w-tw)/2:y=172,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", FPS, "-i", os.path.join(CAP, "bg.png"),
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "1.5", "-vf", vf,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", out], check=True)
    return out


def main():
    piezas, mod_prev, n = [], None, 0
    plan = [(c, b) for c in cortes for b in bloques(c)]
    stats = {"A": 0, "P": 0, "X": 0, "S": 0}
    for c, (capa, tr) in plan:
        stats[capa] += largo(tr)
    print(f"bloques: {len(plan)}  A {stats['A']/60:.1f} min  P {stats['P']/60:.1f} min", flush=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        futs = [ex.submit(render, k, c, capa, tr) for k, (c, (capa, tr)) in enumerate(plan)]
        for k, (c, (capa, tr)) in enumerate(plan):
            if c["modulo"] != mod_prev and c["modulo"] not in ("M0",):
                piezas.append(separador(c["modulo"], c["titulo"]))
            mod_prev = c["modulo"]
            piezas.append(futs[k].result())
            print(f"{k + 1}/{len(plan)} {c['modulo']} {c['clip']} {capa} {largo(tr):.1f}s", flush=True)
    lista = os.path.join(OUT, "lista.txt")
    open(lista, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in piezas))
    junto = os.path.join(OUT, "junto_1x.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", junto], check=True)
    final = os.path.join(D, f"EP3_bruto_{V}_640.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", junto, "-filter_complex",
                    "[0:v]setpts=PTS/1.2[v];[0:a]atempo=1.2,loudnorm=I=-15:TP=-1.5:LRA=11[a]",
                    "-map", "[v]", "-map", "[a]", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "28",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "48000", final], check=True)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final]))
    print(f"LISTO {final}  {int(d // 60)}:{int(d % 60):02d}")


if __name__ == "__main__":
    main()
