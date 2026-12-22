"""Lo que comparten los scripts del EP6. Todo trabaja con archivos del proyecto, sin rutas fijas.
cortes.json      [{"clip","in","out","layer"}]  tramos en orden, en segundos de cámara (mismo formato de corte/resolve.py)
sync.json        {"pairs":[{"cam","screen","screen_start_in_cam"}]}  (scripts/sincronizar_pantalla.py)
palabras.json    transcripción del CORTE con word_timestamps (salida de whisper)
highlights.json  [{"n","caja":[x,y,w,h],"a","b"}]  caja en pixeles de la grabación, a/b en segundos del corte
linea.json       opcional {"seps":[[inicio,fin]]}  separadores insertados, en segundos del master
"""
import json, os, subprocess
from math import ceil
import numpy as np
FPS = 30000 / 1001
lee = lambda f: json.load(open(f, encoding="utf-8"))
base = lambda s: os.path.splitext(os.path.basename(s))[0]

def tramos(f):
    """[(clip, inicio, duración a cuadro exacto, capa)]"""
    return [(c["clip"], c["in"], ceil(round((c["out"] - c["in"]) * FPS, 4)) / FPS, c.get("layer", "")) for c in lee(f)]

def a_fuente(tr, t):
    """segundo del corte -> (clip, segundo de cámara)"""
    acc = 0.0
    for c, a, d, _ in tr:
        if acc <= t < acc + d: return c, a + t - acc
        acc += d
    raise ValueError(f"{t} fuera del corte ({acc:.2f} s)")

def a_corte(tr, clip, s):
    """segundo de cámara -> segundo del corte; None si ese momento ya no está"""
    acc = 0.0
    for c, a, d, _ in tr:
        if c == clip and a <= s < a + d: return acc + s - a
        acc += d
    return None

def mapea(t, viejo, nuevo):
    """segundo de un corte anterior -> corte nuevo, vía la fuente"""
    return a_corte(nuevo, *a_fuente(viejo, t))

def al_master(t, seps):
    """segundo del corte -> segundo del master con separadores"""
    for a, b in seps:
        if t < a: break
        t += b - a
    return t

def palabras(f): return [w for s in lee(f)["segments"] for w in s.get("words", [])]

def audio(f, sr=48000, extra=()):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, *extra, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)

def db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9) if len(x) else -180.0
