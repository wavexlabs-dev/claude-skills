"""Mapa (clip, segundo de cámara) -> segundo del master, para reusar la voz de Adobe Podcast entre versiones.
   python mapa_voz.py guardar v5_mapa.json      (con los bloques/plan de la versión actual)
   python mapa_voz.py aplicar v5_mapa.json voz_vieja_enh.wav voz_total_nueva.wav salida.wav"""
import json, os, subprocess, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, "final"); SPEED = 1.2; SR = 48000

def dur(p, s="v"):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", p]))

def segmentos():
    pl = json.load(open(os.path.join(D, "plan_final.json"), encoding="utf-8"))["mods"]
    orden = [l.strip()[6:-1] for l in open(os.path.join(F, "orden_wav.txt"))]
    t, seg = 0.0, []
    for x in orden:
        w = os.path.join(F, x); d = dur(w, "a")
        if x.startswith("mod_"):
            m = x[4:-4]; acc = 0.0
            for k, b in enumerate(pl[m]):
                vd = dur(os.path.join(F, "bloques", f"{m}_{k:03d}.mp4"))
                cum = 0.0
                for a, e in b.get("tramos", []):
                    seg.append([b["clip"], a, e, t + (acc + cum) / SPEED])
                    cum += e - a
                acc += vd
        t += d
    return seg

if sys.argv[1] == "guardar":
    json.dump(segmentos(), open(sys.argv[2], "w"), indent=0); print("ok")
else:
    viejo = json.load(open(sys.argv[2]))
    def lee(p):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True)
        return np.frombuffer(r.stdout, np.int16).astype(np.float32)
    enh, nueva = lee(sys.argv[3]), lee(sys.argv[4])
    out = np.zeros_like(nueva); cubierto = 0.0; falta = []; uniones = []
    for clip, a, e, t in segmentos():
        # cada tramo nuevo se arma con los pedazos de los tramos viejos que lo cubren (los cortes pueden caer distinto)
        hechos = 0.0
        for s in viejo:
            if s[0] != clip:
                continue
            x0, x1 = max(a, s[1]), min(e, s[2])
            if x1 - x0 <= 0.001:
                continue
            L = int(round((x1 - x0) / SPEED * SR))
            dst = int(round((t + (x0 - a) / SPEED) * SR))
            s0 = int(round((s[3] + (x0 - s[1]) / SPEED) * SR))
            seg = enh[s0:s0 + L]
            out[dst:dst + len(seg)] = seg[:len(out[dst:dst + L])]
            uniones += [dst, dst + L]
            hechos += x1 - x0
        cubierto += hechos / SPEED
        if (e - a) - hechos > 0.02:
            L = int(round((e - a) / SPEED * SR)); dst = int(round(t * SR))
            falta.append((clip, round(a, 2), round(e, 2), round(t, 2), round((e - a) - hechos, 2)))
    # nivel de los pedazos originales ~ al de Adobe
    for clip, a, e, t, _f in []:
        i0, i1 = int(t * SR), int((t + (e - a) / SPEED) * SR)
        rn = np.sqrt(np.mean(nueva[i0:i1] ** 2) + 1e-9); re = np.sqrt(np.mean(enh ** 2) + 1e-9) / (np.sqrt(np.mean(nueva ** 2)) + 1e-9)
        out[i0:i1] *= re
    # sin chasquidos: en cada unión un fundido corto (salida y entrada de 3 ms)
    W = 144
    win = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, W)).astype(np.float32)
    for j in sorted(set(uniones)):
        if W <= j < len(out) - W:
            out[j - W:j] *= win[::-1]; out[j:j + W] *= win
    print("uniones", len(set(uniones)))
    print("cubierto", round(cubierto, 1), "s · sin Adobe:", falta)
    o = np.clip(out, -32768, 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", sys.argv[5]], input=o.tobytes(), check=True)
