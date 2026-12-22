"""¿Cuánto tiempo está QUIETO en pantalla lo que se quiere marcar?
python estable.py cortes.json sync.json highlights.json carpeta_pantallas
Por highlight imprime intervalos "desde-hasta:desplazamiento" (pixeles respecto al centro del highlight):
0 = la caja cae bien; otro número = ya hubo scroll; ? = otra página, un menú o un cambio de tono al pasar el cursor.
Con "?" siempre se mira el cuadro: puede estar bien."""
import subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from comun import tramos, a_fuente, lee, base
tr = tramos(sys.argv[1]); SY = {base(p["cam"]): (base(p["screen"]), p["screen_start_in_cam"]) for p in lee(sys.argv[2])["pairs"]}
def uno(h):
    x, y, w, hh = h["caja"]; a, b = h["a"], h["b"]; a0 = a - .8
    clip, s = a_fuente(tr, a); f, off = SY[base(clip)]; s0 = s - .8 - off; dur = b - a + 1.6
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s0:.3f}", "-i", f"{sys.argv[4]}/{f}.mov", "-t", f"{dur:.3f}",
                        "-vf", "fps=10,scale=1920:1080,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True)
    F = np.frombuffer(r.stdout, np.uint8).reshape(-1, 1080, 1920).astype(np.float32)
    x0, x1 = x + min(50, w // 5), x + int(w * .55); R = F[min(len(F) - 1, int(((a + b) / 2 - a0) * 10))][y:y + hh, x0:x1]
    runs = []
    for i, q in enumerate(F):
        c = [(float(np.abs(q[y + d:y + hh + d, x0:x1] - R).mean()), abs(d), d) for d in range(-70, 71) if y + d >= 0 and y + hh + d <= 1080]
        m = min(c); d = m[2] if m[0] < 6 else "?"; t = a0 + i / 10
        if runs and runs[-1][2] == d: runs[-1][1] = t
        else: runs.append([t, t, d])
    return f"{h['n']:18}{a:.2f}-{b:.2f}  " + "  ".join(f"{p:.1f}-{q:.1f}:{d}" for p, q, d in runs)
with ThreadPoolExecutor(6) as ex:
    for l in ex.map(uno, lee(sys.argv[3])): print(l, flush=True)
