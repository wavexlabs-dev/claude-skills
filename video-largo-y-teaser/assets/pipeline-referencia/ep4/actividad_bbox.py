"""Dónde cambia la pantalla: por cada medio segundo, fracción de la ventana que cambió y el recuadro de ese cambio.
Ventana de la app (crop 1698x955+111+44, igual que APP en final.py) a 424x239 gris; cambio = |dif| > 14.
Guarda actividad_bbox/<grabación>.json {fps: 2, f: [[frac, x0, y0, x1, y1] …]} con el recuadro normalizado 0-1
(None si no cambió nada). Uso: python actividad_bbox.py"""
import json, os, subprocess
import numpy as np
from concurrent.futures import ThreadPoolExecutor

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(D)
O = os.path.join(D, "actividad_bbox"); os.makedirs(O, exist_ok=True)
W, H, FPS = 424, 239, 2


def una(path):
    out = os.path.join(O, os.path.basename(path) + ".json")
    if os.path.exists(out):
        return
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-vf",
                          f"fps={FPS},crop=1698:955:111:44,scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    prev, f = None, []
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H:
            break
        a = np.frombuffer(b, np.uint8).astype(np.int16).reshape(H, W)
        if prev is None:
            f.append([0.0, None, None, None, None])
        else:
            m = np.abs(a - prev) > 14
            frac = float(m.mean())
            if m.sum() >= 12:
                ys, xs = np.where(m)
                # recuadro robusto: percentiles para ignorar el cursor suelto
                x0, x1 = np.percentile(xs, [2, 98]); y0, y1 = np.percentile(ys, [2, 98])
                f.append([round(frac, 4), round(x0 / W, 3), round(y0 / H, 3), round(x1 / W, 3), round(y1 / H, 3)])
            else:
                f.append([round(frac, 4), None, None, None, None])
        prev = a
    p.wait()
    json.dump({"fps": FPS, "f": f}, open(out, "w"))
    print(os.path.basename(path), len(f), flush=True)


sync = json.load(open(os.path.join(D, "sync.json"), encoding="utf-8"))["pairs"]
paths = sorted({os.path.join(P, s["screen"].replace("\\", "/")) for s in sync if s.get("screen")})
with ThreadPoolExecutor(4) as ex:
    list(ex.map(una, paths))
