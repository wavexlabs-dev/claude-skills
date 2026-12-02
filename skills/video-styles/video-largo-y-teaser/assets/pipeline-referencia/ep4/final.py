"""Master del EP4 en 1920x1080 con los gráficos finales de la marca (marca-pablo-video + video-largo-y-teaser).

Fases (en orden; cada una salta lo que ya existe):
  python final.py plan      -> plan_final.json + graficos/shots.json (eventos anclados a frases, encuadres)
  (cd graficos && npx tsx render/shots.ts)   -> gráficos con alfa
  python final.py bloques   -> final/bloques/*.mp4 (1x, 1080p: A cámara, P pantalla completa + burbuja, X destello)
  python final.py modulos   -> final/mod_Mx.mp4 (1.2x + píldora + rótulos/marcador encima) y separadores
  python final.py audio     -> música (graficos) + sfx + voz -> final/mezcla.wav (−15 LUFS, −1.5 dBTP)
  python final.py master    -> EP4_master_<V>_1080.mp4

Capas: A = cámara (MEDIO o CERRADO 1.2×, alternando; MEDIO bajo gráficos); P = ventana de Muse a cuadro completo con
burbuja de cámara (borde #8a6bff) abajo a la derecha (dirección de Pablo 2026-11-23); X = destello de pantalla en el hook.
"""
import json, os, re, subprocess, sys, unicodedata

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(D)
sys.path.insert(0, D)
import render_bruto as rb  # bloques(), sync, palabras(), mirada
rb.cortes = json.load(open(os.path.join(D, "cortes_guion.json"), encoding="utf-8"))  # guion por oraciones (guion.py)

V = os.environ.get("V", "V3")
F = os.path.join(D, "final"); os.makedirs(os.path.join(F, "bloques"), exist_ok=True)
G = os.path.join(D, "graficos")
CAP = os.path.join(D, "capas")
FPS = "30000/1001"
SPEED = 1.2
SEP = 2.5
MEDIO = "scale=1920:1080"
CERRADO = "crop=3200:1800:272:40,scale=1920:1080"       # 1.2× máximo (marca)
APP = "crop=1698:955:111:44,scale=1920:1080"              # ventana de Muse en las grabaciones
BUBCROP = "crop=1600:1600:1060:180,scale=324:324"         # cara en el 4K del EP4 ≈ (1860, 1000)
BUB = (1548, 708)                                          # burbuja 324 px, aro 334 px
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", FPS,
       "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]

TARJETAS = {k: v for k, v in json.load(open(os.path.join(D, "tarjetas.json"), encoding="utf-8")).items() if not k.startswith("_")}
MODS = {"M1": ("01", "Los 3 niveles y el aviso"), "M2": ("02", "Nivel básico: el conector oficial"),
        "M3": ("03", "Nivel medio: Wapissimo"), "M4": ("04", "Nivel avanzado: MCP en la máquina virtual"),
        "M5": ("05", "Qué sí y qué no con cada uno"), "M6": ("06", "Pruebas reales")}
EXTRA = {}
SCR = "Archivo 2"   # carpeta de las grabaciones de pantalla del EP4

# Privacidad (EP4): zonas de la grabación que se difuminan. archivo -> [(x, y, w, h, [(t0, t1), …])] en píxeles 1920x1080
# de la grabación y segundos de la grabación. Números de teléfono de Wapissimo y el link privado con token.
TAPAR = {"2026-11-30 17-16-19.mov": [
    (226, 296, 210, 132, [(60, 259.5), (470, 560)]),   # lista de chats de Wapissimo: números
    (686, 118, 190, 54, [(60, 259.5), (470, 560)]),    # encabezado del chat de Wapissimo: número
    (1190, 600, 620, 420, [(184, 259.5), (470, 560)]), # panel «Conecta tu IA»: contactos con número y el link creado
    (700, 860, 820, 200, [(259, 330)]),                # link privado pegado en el chat de Muse
    (1060, 420, 320, 330, [(60, 110)]),                # QR de vinculación (no escaneable)
]}


def tapar(src, st):
    """Cadena de filtros que difumina las zonas privadas de la grabación src (empieza en st s)."""
    zonas = TAPAR.get(os.path.basename(src), [])
    if not zonas:
        return ""
    fc = ""
    for i, (x, y, w, h, rangos) in enumerate(zonas):
        en = "+".join(f"between(t,{a - st:.2f},{b - st:.2f})" for a, b in rangos)
        fc += (f",split=2[tb{i}][tz{i}];[tz{i}]crop={w}:{h}:{x}:{y},boxblur=10:3:5:3[tq{i}];"
               f"[tb{i}][tq{i}]overlay={x}:{y}:enable='{en}'")
    return fc


# Eventos gráficos: (módulo, clip, frase ancla, escena, dur en s finales, props). Textos solo con lo que Pablo dice.
EVENTOS = [
    ("M0", "C0919", "Bienvenidos al cuarto episodio", "serie", 4.2,
     {"title": "Mi Muse y Yo", "sub": "Episodio 4 · WhatsApp dentro de Muse"}),
    ("M0", "C0919", "no se puede conectar con una cuenta business", "rotulo", 4.2,
     {"cam": True, "kicker": "El conector oficial", "text": "No funciona con *WhatsApp Business*"}),
    ("M0", "C0919", "dentro de México y Latinoamérica", "rotulo", 4.4,
     {"cam": True, "kicker": "Por qué WhatsApp", "text": "El canal de los negocios en *México y Latinoamérica*"}),
    ("M1", "C0920", "el nivel básico es el conector oficial", "rotulo", 3.6,
     {"cam": True, "kicker": "Nivel 1 · Básico", "text": "El conector *oficial* de Muse"}),
    ("M1", "C0920", "Después el nivel medio", "rotulo", 3.6,
     {"cam": True, "kicker": "Nivel 2 · Medio", "text": "*Wapissimo*"}),
    ("M1", "C0920", "y después el nivel avanzado", "rotulo", 4.0,
     {"cam": True, "kicker": "Nivel 3 · Avanzado", "text": "Un *MCP* en el servidor de Muse"}),
    ("M1", "C0920", "esto es bajo su propio riesgo", "rotulo", 4.2,
     {"top": True, "cam": True, "kicker": "Aviso", "text": "Métodos no oficiales: *bajo tu propio riesgo*"}),
    ("M1", "C0920", "abran una cuenta de WhatsApp nueva", "rotulo", 4.2,
     {"cam": True, "kicker": "Recomendación", "text": "Experimenta con un *número nuevo*"}),
    ("M2", "C0921", "Del lado izquierdo nos vamos a configuración", "rotulo", 4.4,
     {"kicker": "Paso a paso", "text": "Configuración → *Canales de mensaje* → QR", "size": 52}),
    ("M2", "C0921", "No funciona con cuentas de WhatsApp Business", "rotulo", 4.0,
     {"kicker": "Limitante", "text": "Solo cuenta *personal*, no Business", "size": 52}),
    ("M2", "C0921", "pero no tiene poderes", "rotulo", 4.2,
     {"kicker": "Nivel básico", "text": "Un canal nuevo para *hablarle a Muse*", "size": 52}),
    ("M3", "C0922", "guapísimo.com con doble S", "rotulo", 4.0,
     {"kicker": "Nivel medio", "text": "*wapissimo.com*", "size": 56}),
    ("M3", "C0922", "Entonces le vamos a poner leer enviar", "rotulo", 4.2,
     {"kicker": "Conecta tu IA", "text": "Leer y enviar · *solo los chats que elijas*", "size": 50}),
    ("M3", "C0922", "Facebook te pueda llegar a banear la cuenta", "rotulo", 4.2,
     {"cam": True, "top": True, "kicker": "Ojo", "text": "Automatizar con esto = *riesgo de baneo*", "size": 52}),
    ("M3", "C0922", "Tienes que tener siempre la cuenta de guapísimo abierto", "rotulo", 4.2,
     {"kicker": "Limitante", "text": "La pestaña tiene que estar *abierta*", "size": 52}),
    ("M3", "C0922", "revocar el acceso a tu conector", "rotulo", 3.8,
     {"kicker": "Para desconectarlo", "text": "*Revocar* el acceso", "size": 56}),
    ("M4", "C0923", "clona el repositorio", "rotulo", 4.4,
     {"kicker": "lharries/whatsapp-mcp", "text": "Muse lo instala en *su máquina virtual*", "size": 52}),
    ("M4", "C0923", "Muse lo resolvió de manera autónoma", "rotulo", 4.2,
     {"top": True, "cam": True, "kicker": "Lo que más me gustó", "text": "Muse resolvió los errores *solo*"}),
    ("M4", "C0923", "le das la opción en vincular con el número de teléfono", "rotulo", 4.2,
     {"kicker": "Si el QR falla", "text": "Vincula con *número de teléfono*", "size": 52}),
    ("M4", "C0923", "mensajes de voz con mi voz oficial", "rotulo", 4.2,
     {"kicker": "ElevenLabs", "text": "Notas de voz con *mi voz clonada*", "size": 52}),
]
# Marcador de la comparativa: una fila por nivel, anclada a su frase de C0924.
MARCADOR = ("M5", "C0924", [  # sin filas: la tabla de Muse en pantalla ya compara los niveles (revisión V1)
], "eso lo haces con el nivel avanzado")
CIERRE = ("M6", "C0924", "Y si conoces alguna otra alternativa", 9.0,
          {"kicker": "Cuéntame", "items": ["¿Conoces otra alternativa?", "Déjala en los comentarios"], "cta": "Suscríbete"})


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9% ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).split()


def tiempo_frase(clip, frase):
    ws = rb.palabras(clip)
    toks = []
    for w, s, e in ws:
        for t in norm(w):
            toks.append((t, s))
    p = norm(frase)
    for i in range(len(toks) - len(p) + 1):
        if [t for t, _ in toks[i:i + len(p)]] == p:
            return toks[i][1]
    return None


def largo(tr):
    return sum(e - s for s, e in tr)



# ── Alternancia V4 (nota de Pablo, 2026-11-30): su cara por defecto; la pantalla solo cuando algo cambia en ella y
# unos segundos después (HOLD), nunca una pantalla fija mucho tiempo. Teléfono a cámara = cámara.
HOLD, PRE_CAMBIO, MIN_TRAMO, UMBRAL_CAMBIO, MAX_P, MAX_A = 7.0, 0.8, 3.0, 0.015, 30.0, 18.0   # segundos de cámara (×1/1.2 en el final)
TELEFONO = {"921-12", "921-13", "921-21", "921-23", "922-14", "923-25", "923-26"}   # enseña el teléfono a la lente
_EV = {}


def cambios(clip):
    """Segundos de cámara en que la pantalla cambia (> 1.5 % de la ventana entre medios segundos)."""
    if clip not in _EV:
        sp = rb.sync.get(clip)
        n = os.path.basename(sp["screen"].replace(chr(92), "/")) if sp and sp.get("screen") else None
        f = os.path.join(D, "actividad", f"{n}.json") if n else None
        a = json.load(open(f))["f"] if f and os.path.exists(f) else []
        _EV[clip] = [i / 2 + sp["screen_start_in_cam"] for i in range(len(a))
                     if a[i] > UMBRAL_CAMBIO and (i == 0 or a[i - 1] <= UMBRAL_CAMBIO)]
    return _EV[clip]


def oracion_de(clip, t):
    for k, o in rb.ORAC.items():
        if o["clip"] == clip and o["start"] - 0.05 <= t <= o["end"] + 0.05:
            return k
    return None



# V5 (nota de Pablo 2026-11-30, segunda): balance. Pantalla también cuando ve su pantalla o la señala
# («aquí», «del lado izquierdo», «en pantalla»), aunque la imagen no cambie; la pantalla quieta se mueve con zoom.
_MO = {}


def mira_abajo(clip, sid):
    """Fracción de la oración en que ve hacia abajo (a su pantalla) ≥ 0.45."""
    k = (clip, sid)
    if k not in _MO:
        o = rb.ORAC.get(sid)
        _MO[k] = bool(o) and rb.mirada(clip, [[o["start"], o["end"]]])[0] >= 0.45
    return _MO[k]


def pantalla_por_oracion(c, sid):
    o = rb.ORAC.get(sid)
    if not o:
        return False
    if mira_abajo(c["clip"], sid):
        return True
    fr, _ = rb.mirada(c["clip"], [[o["start"], o["end"]]])
    return bool(rb.DEICTICO.search(o["texto"])) and fr >= 0.2


# Zoom a la zona de la pantalla que cambia (o que menciona): zoompan por cuadro, transiciones suaves de 0.6 s.
_BB = {}
IZQ = re.compile(r"lado izquierdo|del lado izq|a la izquierda", re.I)
DER = re.compile(r"lado derecho|a la derecha", re.I)


def bbox_de(n):
    if n not in _BB:
        f = os.path.join(D, "actividad_bbox", f"{n}.json")
        _BB[n] = json.load(open(f))["f"] if os.path.exists(f) else []
    return _BB[n]


def zoom_keys(b, off, S, E):
    """Keyframes (t desde S en segundos de cámara, zoom, cx, cy) para un bloque de pantalla."""
    sp = rb.sync[b["clip"]]
    n = os.path.basename(sp["screen"].replace(chr(92), "/"))
    f = bbox_de(n)
    keys = [(0.0, 1.0, 0.5, 0.5)]
    ult = -9.0
    palabras_ = [w for w in rb.palabras(b["clip"]) if S <= w[1] <= E]
    for i in range(int((S - off) * 2), int((E - off) * 2) + 1):
        if not (0 <= i < len(f)):
            continue
        t = i / 2 + off - S
        frac, x0, y0, x1, y1 = f[i]
        if frac < 0.004 or x0 is None:
            continue
        if frac > 0.25 and keys[-1][1] > 1.0:   # cambia toda la pantalla: el zoom se abre ya, sin esperar
            keys.append((max(0.0, t - 0.2), 1.0, 0.5, 0.5)); ult = t
            continue
        if (x1 - x0) * (y1 - y0) < 0.015 or frac < 0.01:   # el cursor o un parpadeo no mueven la cámara
            continue
        bw, bh = (x1 - x0) * 1.35 + 0.04, (y1 - y0) * 1.35 + 0.04
        z = min(1.25, 1 / max(bw, bh))
        if z < 1.12 or (x1 - x0) * (y1 - y0) > 0.2:
            z, cx, cy = 1.0, 0.5, 0.5
        else:
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        _, pz, pcx, pcy = keys[-1]
        if t - ult >= 6.0 and (abs(z - pz) > 0.15 or abs(cx - pcx) > 0.15 or abs(cy - pcy) > 0.15):
            keys.append((max(0.0, t - 0.3), z, cx, cy)); ult = t
    for w in []:  # zoom por «lado izquierdo / derecho» desactivado (crítico V6: cortaba texto)
        t = w[1] - S
        ctx = " ".join(x[0] for x in palabras_ if abs(x[1] - w[1]) < 1.5)
        if (IZQ.search(ctx) or DER.search(ctx)) and all(abs(t - k[0]) > 6.0 for k in keys):
            keys.append((t, 1.2, 0.4 if IZQ.search(ctx) else 0.6, 0.5))
    keys.sort()
    return keys


def zoom_filtro(keys, fps_num=30000 / 1001):
    def suave(campo):
        e = f"{keys[0][campo]}"
        for (t0, *a), (t1, *b_) in zip(keys, keys[1:]):
            d = b_[campo - 1] - a[campo - 1]
            if abs(d) < 1e-4:
                continue
            u = f"clip((in/{fps_num:.5f}-{t1:.3f})/0.9,0,1)"
            e += f"+({d:.4f})*({u})*({u})*(3-2*({u}))"
        return e
    z, cx, cy = suave(1), suave(2), suave(3)
    return (f",scale=2880:1620:flags=lanczos,zoompan=z='{z}':x='clip(({cx})*iw-iw/zoom/2,0,iw-iw/zoom)':"
            f"y='clip(({cy})*ih-ih/zoom/2,0,ih-ih/zoom)':d=1:s=1920x1080:fps=30000/1001")

def bloques_v4(c):
    sp = rb.sync.get(c.get("clip"))
    if c["modulo"] in ("M0", "M1") or c.get("pantalla_sola") or c.get("pantalla") or not (sp and sp.get("screen")):
        out = []
        for capa, tr, sids in rb.bloques(c):
            if capa != "A" or rb.largo(tr) < MAX_A * 1.6:
                out.append([capa, tr, sids]); continue
            # cámara larga: partir en fin de oración cada ~MAX_A s (alterna encuadre)
            fines = sorted(rb.ORAC[x]["end"] for x in sids if x in rb.ORAC)
            a0, cortes_ = tr[0][0], []
            for f in fines:
                if f - a0 > MAX_A and tr[-1][1] - f > 6:
                    cortes_.append(f + 0.05); a0 = f
            lim = [tr[0][0]] + cortes_ + [tr[-1][1]]
            for x, y in zip(lim, lim[1:]):
                t2 = rb.recorta(tr, x, y)
                if t2:
                    out.append(["A", t2, sids])
        return out
    ev = cambios(c["clip"])
    ws = [w for w in rb.palabras(c["clip"]) if any(a - 0.01 <= w[1] <= b for a, b in c["tramos"])]
    marcas = []
    for w in ws:
        sid = oracion_de(c["clip"], w[1])
        ov = rb.CAPAS.get(sid)
        if sid in TELEFONO or ov == "R":
            capa = "A"
        elif ov == "P" or any(e - PRE_CAMBIO <= w[1] <= e + HOLD for e in ev) or pantalla_por_oracion(c, sid):
            capa = "P"
        else:
            capa = "A"
        marcas.append([capa, w, sid])
    def suaviza(marcas):
        """Tramos de capa más cortos que MIN_TRAMO toman la capa del vecino anterior (o del siguiente)."""
        cambio = True
        while cambio:
            cambio = False
            runs, cur = [], []
            for m_ in marcas:
                if cur and cur[-1][0] != m_[0]:
                    runs.append(cur); cur = []
                cur.append(m_)
            if cur:
                runs.append(cur)
            if len(runs) < 2:
                break
            for i, r in enumerate(runs):
                if r[-1][1][2] - r[0][1][1] < MIN_TRAMO:
                    vec = runs[i - 1] if i else runs[i + 1]
                    for m_ in r:
                        m_[0] = vec[0][0]
                    cambio = True
                    break
        return marcas

    marcas = suaviza(marcas)
    # ritmo: pantalla ≤ MAX_P s seguidos (desde ahí ≥ 4.5 s de cámara, hasta fin de oración) y cámara partida en
    # grupos de ~MAX_A s en oración (para alternar encuadre)
    ini, ult, prev_sid, hasta, forz_sid = None, None, None, -1, None
    for m_ in marcas:
        capa, w, sid = m_
        nueva = sid != prev_sid
        if w[1] < hasta or (hasta > 0 and sid == forz_sid):
            m_[0] = capa = "A"
        elif capa == "P" and ult == "P" and nueva and w[1] - ini > MAX_P and rb.mirada(c["clip"], [[rb.ORAC[sid]["start"], rb.ORAC[sid]["end"]]])[0] < 0.6 if sid in rb.ORAC else False:
            m_[0] = capa = "A"; hasta = w[1] + 4.5; forz_sid = sid
        if capa != ult:
            ini = w[1]
        ult, prev_sid = capa, sid
    marcas = suaviza(marcas)
    grupo, ini, ult, prev_sid = 0, None, None, None
    for m_ in marcas:
        capa, w, sid = m_
        if capa != ult or (capa == "A" and sid != prev_sid and w[1] - ini > MAX_A):
            grupo += 1; ini = w[1]
        ult, prev_sid = capa, sid
        m_.append(grupo)
    runs = []
    for capa, w, sid, g in marcas:
        if runs and runs[-1][3] == g:
            runs[-1][1].append(w); runs[-1][2].add(sid)
        else:
            runs.append([capa, [w], {sid}, g])
    S, E = c["tramos"][0][0], c["tramos"][-1][1]
    cortes_t = [S] + [(a[1][-1][2] + b[1][0][1]) / 2 for a, b in zip(runs, runs[1:])] + [E]
    out = []
    for k, (capa, rw, rs, _g) in enumerate(runs):
        tr = rb.recorta(c["tramos"], cortes_t[k], cortes_t[k + 1])
        if tr:
            out.append([capa, tr, sorted(x for x in rs if x)])
    return out

# Cody (IA, Seedance sobre la toma real): (clip, segundo de la toma donde empieza, archivo alineado con la voz original)
CODY_DIR = os.path.join(D, "cody")
CODY = [("C0919", 7.4, "escena1"), ("C0920", 94.9, "escena2"), ("C0921", 145.0, "escena3"), ("C0922", 408.4, "escena4"),
        ("C0923", 166.7, "escena5"), ("C0924", 261.2, "escena6"), ("C0924", 303.0, "escena7")]
CODY = [(c, t, os.path.join(CODY_DIR, f"{n}_cody_alineada.mp4")) for c, t, n in CODY
        if os.path.exists(os.path.join(CODY_DIR, f"{n}_cody_alineada.mp4"))]


def cody_en(b):
    """Escenas de Cody que caen dentro de los tramos del bloque."""
    return [(t, f) for c, t, f in CODY if c == b.get("clip") and any(a - 0.05 <= t + 2 <= e for a, e in b["tramos"])]


QUITAR_EV = {"ev08_M2"}   # crítico V6: repetía el chip de la pantalla («Canales de mensaje»)


def plan():
    mods, errores = {}, []
    for c in rb.cortes:
        bl = bloques_v4(c)
        for j, (capa, tr, sids) in enumerate(bl):
            if capa == "S":
                f, st, d = c["pantalla_sola"]
                mods.setdefault(c["modulo"], []).append({"clip": None, "capa": "S", "tramos": [], "dur": d * SPEED,
                                                         "pieza": c["pieza"], "x": [f, st], "rotulo": c.get("rotulo")})
                continue
            if capa == "G":
                key = "hook" if c["modulo"] == "M0" else next((x for x in sids if x in TARJETAS), None)
                if key is None:  # bloque mínimo sin tarjeta: pantalla si hay, si no cámara
                    capa = "P" if rb.sync.get(c["clip"]) and c["modulo"] not in ("M0", "M1") else "A"
            else:
                key = None
            prev = (mods.get(c["modulo"]) or [None])[-1]
            if largo(tr) < 0.25 and prev and prev["clip"] == c["clip"] and prev["pieza"] == c["pieza"]:
                # residuo de cola (p. ej. 0.03 s): se une al bloque anterior, el encoder no abre con 1 cuadro
                prev["tramos"] += tr; prev["dur"] = largo(prev["tramos"]); prev["sids"] += sids
                continue
            mods.setdefault(c["modulo"], []).append({"clip": c["clip"], "capa": capa, "tramos": tr, "dur": largo(tr),
                                                     "pieza": c["pieza"], "x": c.get("pantalla"), "sids": sids,
                                                     "tarjeta": key, "puente": c.get("puente") if j == 0 else None})

    def ubica(mod, clip, frase):
        if mod is None and False:
            pass
        if mod is None:  # el módulo sale del guion: el primero que contenga la frase
            errs = []
            for mm in mods:
                if mm != "M0" and any(b["clip"] == clip for b in mods[mm]):
                    r, e = ubica(mm, clip, frase)
                    if r:
                        return (r, mm), None
                    errs.append(e)
            return None, (errs or [f"{clip}: «{frase}» sin módulo"])[0]
        t = tiempo_frase(clip, frase)
        if t is None:
            return None, f"{mod} {clip}: no encuentro «{frase}»"
        acc = 0.0
        for k, b in enumerate(mods[mod]):
            if b["clip"] == clip:
                for s, e in b["tramos"]:
                    if s - 0.05 <= t <= e:
                        return ((acc + max(0, t - s)) / SPEED, k), None
                    acc += e - s
            else:
                acc += b["dur"]
        return None, f"{mod} {clip}: «{frase}» quedó fuera del corte"

    def tiempo_bloque(mod, k):
        return sum(b["dur"] for b in mods[mod][:k]) / SPEED

    shots, eventos = {}, {m: [] for m in mods}
    for m, (num, tit) in MODS.items():
        shots[f"pill_{m}"] = {"scene": "pillIn", "dur": 1.0, "alpha": True, "props": {"num": num, "label": tit}}
        shots[f"sep_{m}"] = {"scene": "separador", "dur": SEP, "props": {"num": num, "title": tit}}
    for i, (m, clip, frase, scene, dur, props) in enumerate(EVENTOS):
        r, err = ubica(m, clip, frase)
        if err:
            errores.append(err); continue
        ((t, k), m) = r if m is None else (r, m)
        sid = f"ev{i:02d}_{m}"
        shots[sid] = {"scene": scene, "dur": dur, "alpha": True, "props": props}
        if sid in QUITAR_EV:
            shots.pop(sid, None); continue
        eventos[m].append({"id": sid, "t": round(max(0, t - 0.15), 3), "bloque": k})
    # tarjetas a cuadro completo (capa G): un shot por bloque, a la duración final; items al empezar su oración
    for mm, bl in mods.items():
        for k, b in enumerate(bl):
            if b["capa"] != "G":
                continue
            t = dict(TARJETAS[b["tarjeta"]])
            items, rep_ = [], {}
            for sid, txt, *ic in t.pop("items", []):
                n = rep_.get(sid, 0); rep_[sid] = n + 1
                at = 0.4
                if sid in rb.ORAC:
                    st, acc = rb.ORAC[sid]["start"], 0.0
                    for a_, e_ in b["tramos"]:
                        if a_ <= st <= e_:
                            at = (acc + st - a_) / SPEED; break
                        acc += e_ - a_
                items.append({"t": txt, "at": round(max(0.4, at) + n * t.get("escalonado", 0.8), 2), **({"icon": ic[0]} if ic else {})})
            t.pop("escalonado", None)
            if items:
                t["items"] = items
            sid_ = f"tar_{mm}_{k:03d}"
            shots[sid_] = {"scene": "tarjeta", "dur": round(b["dur"] / SPEED + 0.1, 3), "props": t}
            b["shot"] = sid_
    # rótulos puente y de pantalla sola (texto del guion)
    for mm, bl in mods.items():
        for k, b in enumerate(bl):
            txt = b.get("puente") or b.get("rotulo")
            if txt:
                sid = f"rot_{mm}_{k:03d}"
                shots[sid] = {"scene": "rotulo", "dur": 5.0 if b.get("puente") else b["dur"] / SPEED, "alpha": True,
                              "props": {"kicker": "Investigación" if b.get("puente") else "Por qué no programó",
                                        "text": txt, "size": 50}}
                eventos[mm].append({"id": sid, "t": round(tiempo_bloque(mm, k) + 0.2, 3), "bloque": k})
    # marcador
    m, clip, filas, fin = MARCADOR
    ts = []
    for frase, label, mark, nota in filas:
        r, err = ubica(m, clip, frase)
        if err:
            errores.append(err); continue
        ts.append((r, label, mark, nota))
    rf, err = ubica(m, clip, fin)
    if err:
        errores.append(err)
    if ts and rf:
        t0 = ts[0][0][0] - 0.3
        rows = [{"label": l, "mark": mk, "nota": n, "at": round(r[0] - t0, 2)} for r, l, mk, n in ts]
        shots["marcador_M5"] = {"scene": "marcador", "dur": round(rf[0] - t0 + 1.5, 2), "alpha": True, "props": {"title": "Los 3 niveles", "rows": rows}}
        eventos[m].append({"id": "marcador_M5", "t": round(t0, 3), "bloque": ts[0][0][1]})
    m, clip, frase, dur, props = CIERRE
    r, err = ubica(m, clip, frase)
    if err:
        errores.append(err)
    else:
        shots["cierre_M6"] = {"scene": "cierre", "dur": dur, "alpha": True, "props": props}
        eventos[m].append({"id": "cierre_M6", "t": round(r[0], 3), "bloque": r[1]})

    # Nada encima de una tarjeta a cuadro completo: la tarjeta ya dice la idea.
    for mm in eventos:
        quita = [e for e in eventos[mm] if mods[mm][e["bloque"]]["capa"] == "G"]
        for e in quita:
            eventos[mm].remove(e); shots.pop(e["id"], None)
            print("sin rótulo (cae en tarjeta):", e["id"])
    # Encuadres de cámara: alterna MEDIO/CERRADO en bloques A seguidos; MEDIO si un gráfico cae en el bloque.
    for m, bl in mods.items():
        con_grafico = {e["bloque"] for e in eventos[m]}
        alt = 0
        for k, b in enumerate(bl):
            if b["capa"] != "A":
                alt = 0; continue
            b["encuadre"] = "MEDIO" if (k in con_grafico or alt % 2 == 0 or cody_en(b)) else "CERRADO"
            alt += 1
    json.dump({"mods": mods, "eventos": eventos}, open(os.path.join(D, "plan_final.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump(shots, open(os.path.join(G, "shots.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tot = sum(b["dur"] for bl in mods.values() for b in bl) / SPEED + SEP * len(MODS)
    print(f"bloques {sum(len(b) for b in mods.values())} · gráficos {len(shots)} · duración final ≈ {tot // 60:.0f}:{tot % 60:02.0f}")
    for e in errores:
        print("ERROR", e)
    return not errores


# Módulos con el encoder de Intel (Quick Sync): mismo resultado visual, varias veces más rápido que x264 en CPU.
ENC_RAPIDO = ["-c:v", "h264_qsv", "-global_quality", "18", "-look_ahead", "0", "-pix_fmt", "nv12", "-r", FPS,
              "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]


# Pantalla (texto fino): x264 con calidad constante y GOP corto. QSV pulsaba (nítido en el cuadro clave, borroso después).
ENC_PANTALLA = ["-c:v", "libx264", "-preset", "faster", "-crf", "16", "-tune", "stillimage", "-g", "60", "-pix_fmt", "yuv420p",
                "-r", FPS, "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]


def run(cmd, tag):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print("ERROR", tag, r.stderr[-900:]); sys.exit(1)


def bloque(m, k, b):
    out = os.path.join(F, "bloques", f"{m}_{k:03d}.mp4")
    if os.path.exists(out):
        return out
    if b["capa"] == "S":  # pantalla sola, sin voz (el rótulo explica)
        f, st = b["x"]
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{st}", "-t", f"{b['dur']:.3f}", "-i", os.path.join(P, SCR, f),
             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", f"[0:v]fps={FPS},{APP},setsar=1[v]",
             "-map", "[v]", "-map", "1:a", "-t", f"{b['dur']:.3f}", *ENC_RAPIDO, out], f"{m}_{k}")
        return out
    tr = b["tramos"]
    S, E = tr[0][0], tr[-1][1]
    sel = "+".join(f"between(t,{s - S:.3f},{e - S:.3f})" for s, e in tr)
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{S:.3f}", "-to", f"{E:.3f}", "-i", f"{P}/{b['clip']}.MP4"]
    if b["capa"] == "G":  # tarjeta a cuadro completo + burbuja (la tarjeta viene a velocidad final: se estira ×1.2)
        card = os.path.join(G, "out", "shots", f"{b['shot']}.mp4")
        span = f"{b['dur'] + 0.5:.3f}"
        cmd += ["-i", card, "-loop", "1", "-framerate", FPS, "-t", span, "-i", os.path.join(CAP, "ring_hd.png"),
                "-loop", "1", "-framerate", FPS, "-t", span, "-i", os.path.join(CAP, "bubmask_hd.png")]
        bx, by = BUB
        fc = (f"[0:v]select='{sel}',setpts=N/FRAME_RATE/TB,fps={FPS},{BUBCROP},format=rgba[b0];[3:v]format=gray[bm];"
              f"[b0][bm]alphamerge[bub];[1:v]setpts=PTS*{SPEED},fps={FPS},setsar=1,tpad=stop_mode=clone:stop_duration=5[s];"
              f"[s][2:v]overlay={bx - 5}:{by - 5}:shortest=1[t];[t][bub]overlay={bx}:{by}:eof_action=repeat,format=yuv420p,setsar=1[v];"
              f"[0:a]aselect='{sel}',asetpts=N/SR/TB,aresample=48000,apad[a]")
        run(cmd + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{b['dur']:.3f}", *ENC_RAPIDO, out], f"{m}_{k}")
        return out
    if b["capa"] == "A":
        fc = f"[0:v]{MEDIO if b.get('encuadre') != 'CERRADO' else CERRADO},setsar=1[o0];"
        cur = "o0"
        for n_, (t_, f_) in enumerate(cody_en(b)):
            dc = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f_]))
            off = t_ - S
            if off >= 0:
                cmd += ["-itsoffset", f"{off:.3f}", "-i", f_]
                fin = f"fade=t=in:st={off:.3f}:d=0.3:alpha=1,"
            else:  # Cody empieza antes del bloque: se entra a la mitad del clip
                cmd += ["-ss", f"{-off:.3f}", "-i", f_]
                fin, dc, off = "", dc + off, 0.0
            fc += (f"[{n_ + 1}:v]fps={FPS},scale=1920:1080,setsar=1,format=yuva420p,{fin}"
                   f"fade=t=out:st={max(0.0, off + dc - 0.3):.3f}:d=0.3:alpha=1[cd{n_}];"
                   f"[{cur}][cd{n_}]overlay=0:0:eof_action=pass[oc{n_}];")
            cur = f"oc{n_}"
        fc = fc.replace(f"[{cur}];", "[o];") if cur != "o0" else fc.replace("[o0];", "[o];")
    else:
        span = f"{E - S + 0.5:.3f}"
        if b["capa"] == "X":
            src, st = b["x"]
            src = os.path.join(P, SCR, src)
        else:
            sp = rb.sync[b["clip"]]
            src, st = os.path.join(P, sp["screen"]), S - sp["screen_start_in_cam"]
        pad = ""
        if st < 0:
            pad, st = f",tpad=start_duration={-st:.3f}:start_mode=clone", 0
        cmd += ["-ss", f"{st:.3f}", "-t", span, "-i", src,
                "-loop", "1", "-framerate", FPS, "-t", span, "-i", os.path.join(CAP, "ring_hd.png"),
                "-loop", "1", "-framerate", FPS, "-t", span, "-i", os.path.join(CAP, "bubmask_hd.png")]
        bx, by = BUB
        kz = zoom_keys(b, rb.sync[b["clip"]]["screen_start_in_cam"], S, E) if b["capa"] == "P" else []
        zf = zoom_filtro(kz) if len(kz) > 1 else ""
        fc = (f"[1:v]fps={FPS}{tapar(src, st)},{APP},setsar=1{pad}{zf},setsar=1,tpad=stop_mode=clone:stop_duration=600[s];"
              f"[0:v]setpts=PTS-STARTPTS,{BUBCROP},format=rgba[b0];[3:v]format=gray[bm];[b0][bm]alphamerge[bub];"
              f"[s][2:v]overlay={bx - 5}:{by - 5}:shortest=1[t];[t][bub]overlay={bx}:{by}:shortest=1,format=yuv420p,setsar=1[o];")
    fc += (f"[o]select='{sel}',setpts=N/FRAME_RATE/TB,fps={FPS}[v];"
           f"[0:a]aselect='{sel}',asetpts=N/SR/TB,aresample=48000,apad[a]")
    enc = ENC_PANTALLA if b["capa"] in ("P", "X") else ENC_RAPIDO
    run(cmd + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{b['dur']:.3f}", *enc, out], f"{m}_{k}")
    return out


def bloques():
    pl = json.load(open(os.path.join(D, "plan_final.json"), encoding="utf-8"))
    from concurrent.futures import ThreadPoolExecutor
    jobs = [(m, k, b) for m, bl in pl["mods"].items() for k, b in enumerate(bl)]
    n = 0
    with ThreadPoolExecutor(4) as ex:
        for _ in ex.map(lambda j: bloque(*j), jobs):
            n += 1
            if n % 10 == 0:
                print(f"{n}/{len(jobs)}", flush=True)
    print("bloques listos", len(jobs))


def modulos():
    pl = json.load(open(os.path.join(D, "plan_final.json"), encoding="utf-8"))
    sh = os.path.join(G, "out", "shots")
    def un_modulo(item):
        m, bl = item
        out = os.path.join(F, f"mod_{m}.mp4")
        if os.path.exists(out):
            return
        lista = os.path.join(F, f"lista_{m}.txt")
        open(lista, "w").write("".join(f"file 'bloques/{m}_{k:03d}.mp4'\n" for k in range(len(bl))))
        base = os.path.join(F, f"base_{m}.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", base], f"concat {m}")
        # Audio aparte, exacto al cuadro: cada bloque a WAV recortado/rellenado a la duración de SU video y unidos en PCM.
        # (El concat con -c copy de AAC deja huecos y solapes en los tiempos: la voz se desfasaba hasta 12 s.)
        wl = os.path.join(F, f"lista_{m}_wav.txt")
        with open(wl, "w") as fh:
            for k in range(len(bl)):
                src = os.path.join(F, "bloques", f"{m}_{k:03d}.mp4")
                vd = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                                    "stream=duration", "-of", "csv=p=0", src]))
                w = os.path.join(F, "bloques", f"{m}_{k:03d}.wav")
                run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-af", "apad", "-t", f"{vd:.6f}", "-ar", "48000",
                     "-ac", "2", "-c:a", "pcm_s16le", w], f"wav {m}_{k}")
                fh.write(f"file 'bloques/{m}_{k:03d}.wav'\n")
        voz = os.path.join(F, f"voz_{m}.wav")
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", wl, "-c", "copy", voz], f"voz {m}")
        dur = sum(b["dur"] for b in bl) / SPEED
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", base]
        fc = f"[0:v]setpts=PTS/{SPEED}[v0]"
        cur, idx = "v0", 1
        capas = []
        if m in MODS:
            capas.append((os.path.join(sh, f"pill_{m}.mov"), 0.0, None))
            capas.append((os.path.join(sh, f"pill_{m}.png"), 1.0, dur - 1.0))
        for e in pl["eventos"].get(m, []):
            capas.append((os.path.join(sh, f"{e['id']}.mov"), e["t"], None))
        for src, t, still in capas:
            if still is not None:
                cmd += ["-loop", "1", "-framerate", FPS, "-t", f"{still:.3f}", "-i", src]
            else:
                cmd += ["-i", src]
            oy = 44 if "pill_" in os.path.basename(src) else 0
            fc += f";[{idx}:v]format=rgba,setpts=PTS+{t:.3f}/TB[g{idx}];[{cur}][g{idx}]overlay=0:{oy}:eof_action=pass[v{idx}]"
            cur, idx = f"v{idx}", idx + 1
        # Video y voz por separado y luego se juntan: en un solo comando ffmpeg perdía ~2 s de voz al final del módulo.
        tmpv = out.replace(".mp4", ".v.mp4")
        run(cmd + ["-filter_complex", fc, "-map", f"[{cur}]", "-an", *ENC_RAPIDO[:10], tmpv], f"mod {m}")
        vozm = out.replace(".mp4", ".wav")
        vd = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                            "stream=duration", "-of", "csv=p=0", tmpv]))
        run(["ffmpeg", "-v", "error", "-y", "-i", voz, "-af", f"atempo={SPEED},apad,atrim=end={vd:.5f}", "-ar", "48000",
             "-ac", "2", "-c:a", "pcm_s16le", vozm], f"voz mod {m}")
        tmp = out.replace(".mp4", ".tmp.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-i", vozm, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-c:a", "aac", "-b:a", "256k", tmp], f"mux {m}")
        os.remove(tmpv)
        os.replace(tmp, out)
        print("✓", m, f"{dur:.1f}s", flush=True)

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(un_modulo, pl["mods"].items()))
    for m, src in EXTRA.items():
        out = os.path.join(F, f"mod_{m}.mp4")
        if not os.path.exists(out):
            run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf",
                 f"fps={FPS},scale=-2:1080:flags=lanczos,pad=1920:1080:(ow-iw)/2:0:color=0x0b0a12,setsar=1",
                 "-af", "aresample=48000", *ENC_RAPIDO, out], f"extra {m}")
            print("✓", m, "(tal cual)", flush=True)
    for m in MODS:
        out = os.path.join(F, f"sep_{m}.mp4")
        if not os.path.exists(out):
            run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(sh, f"sep_{m}.mp4"), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                 "-t", f"{SEP}", "-map", "0:v", "-map", "1:a", *ENC_RAPIDO, out], f"sep {m}")
    orden = ["mod_M0.mp4"] + [x for m in MODS for x in (f"sep_{m}.mp4", f"mod_{m}.mp4")]
    open(os.path.join(F, "orden.txt"), "w").write("".join(f"file '{x}'\n" for x in orden))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(F, "orden.txt"), "-c", "copy",
         os.path.join(F, "video_voz.mp4")], "concat final")
    # voz total en PCM, cada pieza ajustada a la duración de su video (misma razón que en los módulos)
    with open(os.path.join(F, "orden_wav.txt"), "w") as fh:
        for x in orden:
            src = os.path.join(F, x)
            vd = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                                "stream=duration", "-of", "csv=p=0", src]))
            w = src.replace(".mp4", ".wav")
            run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-af", "apad", "-t", f"{vd:.6f}", "-ar", "48000", "-ac", "2",
                 "-c:a", "pcm_s16le", w], f"wav {x}")
            fh.write(f"file '{os.path.basename(w)}'\n")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(F, "orden_wav.txt"), "-c", "copy",
         os.path.join(F, "voz_total.wav")], "voz total")
    # línea de tiempo final: inicio de cada separador y de cada evento (para música y sfx)
    t, linea = 0.0, {"separadores": [], "taps": []}
    for x in orden:
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(F, x)]))
        m = x.split("_")[1].split(".")[0]
        if x.startswith("sep_"):
            linea["separadores"].append([round(t, 3), round(t + d, 3)])
        else:
            for e in pl["eventos"].get(m, []):
                cues = json.load(open(os.path.join(sh, f"{e['id']}.json")))["cues"]
                linea["taps"] += [[round(t + e["t"] + c["t"], 3), c["sfx"], c.get("gain", 0.4)] for c in cues]
        t += d
    linea["total"] = round(t, 3)
    json.dump(linea, open(os.path.join(F, "linea.json"), "w"), indent=1)
    print(f"video_voz listo · {int(t // 60)}:{int(t % 60):02d}")


def audio():
    li = json.load(open(os.path.join(F, "linea.json")))
    tot = li["total"]
    cfg = json.load(open(os.path.join(G, "brief", "music.json"), encoding="utf-8"))
    beat = 60 / 90
    q = lambda x: round(round(x / beat) * beat, 3)
    cfg.update({"duracion": round(tot + 2, 1), "bpm": 90, "acordes": ["Dmaj9", "Bm9", "Gmaj9", "Asus"], "compases_por_acorde": 2,
                "capas": {"pad": {"desde": 0, "hasta": q(tot + 1)},
                          "arpegio": {"desde": 0, "hasta": q(tot + 1), "nivel": [0.08, 0.12]},
                          "bajo": {"desde": q(tot - 75), "hasta": q(tot)}, "bombo": {"desde": q(tot - 75), "hasta": q(tot)}},
                "floracion": q(tot - 8), "acorde_final": "Dmaj9", "reverb": 0.3, "salida": 3.0, "semilla": 7})
    cfg.pop("subida", None)
    json.dump(cfg, open(os.path.join(G, "brief", "music_ep4.json"), "w"), indent=1)
    bed = os.path.join(G, "assets", "music", "bed_ep4.wav")
    if not os.path.exists(bed):
        npx = __import__("shutil").which("npx") or "npx.cmd"
        subprocess.run([npx, "tsx", "render/music.ts", "brief/music_ep4.json", "assets/music/bed_ep4.wav"], cwd=G, check=True)
    # música: −25 dB bajo la voz, −16 dB en separadores con rampas de 0.4 s (marca: −21 base, −4 bajo voz, +5 en separadores)
    lo, hi = 10 ** (-25 / 20), 10 ** (-16 / 20)
    seps = "+".join(f"clip((t-{a - 0.4:.2f})/0.4,0,1)*clip(({b + 0.4:.2f}-t)/0.4,0,1)" for a, b in li["separadores"])
    vol = f"{lo:.5f}+({hi - lo:.5f})*min(1,{seps})"
    voz = os.environ.get("VOZ", os.path.join(F, "voz_total.wav"))
    # voz ya pasada por Adobe Podcast: solo filtro de graves y compresión suave
    cad = ("highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=10:release=150:makeup=2" if "enhanced" in voz
           else "highpass=f=85,acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=4")
    ins = ["-i", voz, "-i", bed]
    fc = f"[0:a]{cad},aformat=channel_layouts=stereo[voz];[1:a]volume='{vol}':eval=frame[mus]"
    mixes, idx = ["[voz]", "[mus]"], 2
    sfxd = os.path.join(G, "assets", "sfx")
    for a, b in li["separadores"]:
        ins += ["-i", os.path.join(sfxd, "whoosh.wav")]
        fc += f";[{idx}:a]adelay={int(a * 1000)}:all=1,volume=0.5[s{idx}]"; mixes.append(f"[s{idx}]"); idx += 1
    for t, name, gain in li["taps"]:
        ins += ["-i", os.path.join(sfxd, f"{name}.wav")]
        fc += f";[{idx}:a]adelay={int(t * 1000)}:all=1,volume={gain * 0.5:.3f}[s{idx}]"; mixes.append(f"[s{idx}]"); idx += 1
    fc += f";{''.join(mixes)}amix=inputs={len(mixes)}:normalize=0:duration=first,loudnorm=I=-15:TP=-1.7:LRA=11,alimiter=limit=0.82:level=false,aresample=48000[out]"
    open(os.path.join(F, "mezcla_fc.txt"), "w").write(fc)
    run(["ffmpeg", "-v", "error", "-y", *ins, "-/filter_complex", os.path.join(F, "mezcla_fc.txt"), "-map", "[out]",
         "-t", f"{tot:.3f}", "-c:a", "pcm_s16le", os.path.join(F, "mezcla.wav")], "mezcla")
    print("mezcla lista")


def master():
    out = os.path.join(D, f"EP4_master_{V}_1080.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(F, "video_voz.mp4"), "-i", os.path.join(F, "mezcla.wav"),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out], "master")
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    print(f"LISTO {out}  {int(d // 60)}:{int(d % 60):02d}")


if __name__ == "__main__":
    fase = sys.argv[1]
    if fase == "plan":
        sys.exit(0 if plan() else 1)
    {"bloques": bloques, "modulos": modulos, "audio": audio, "master": master}[fase]()
