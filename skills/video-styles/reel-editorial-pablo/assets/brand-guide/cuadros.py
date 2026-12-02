# Saca los cuadros reales que ilustran la guía de marca del reel editorial.
import subprocess, os
H = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(H, "img"); T = os.path.join(H, "tmp"); os.makedirs(O, exist_ok=True); os.makedirs(T, exist_ok=True)
W = os.path.dirname(H)
J = "/Users/pabloparedeslombardo/Documents/Personal Brand/Jeep 94/out/jeep-final-subtitulos.mp4"
IMG = "/private/tmp/claude-501/-Users-pabloparedeslombardo-Library-Application-Support-Claude-scratch-workspaces-7e9fed3f-0d04-43fd-bccd-dcf330a6a090-ecec0fac-db33-4bb7-830a-6e3e8462576d-scratch-2026-11-11-211b10/7b13ff5f-54da-4898-a2fc-393c2ed5ac46/images"
def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
def cuadro(src, t, name, w=540): ff("-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale={w}:-2", "-q:v", "5", os.path.join(O, name + ".jpg"))
for t, n in [(0.3, "hook"), (8, "referencia"), (13.5, "f1-paper"), (19, "f8-naranja"), (21.5, "f2-azul"),
             (25, "completa"), (31, "paper-codex"), (36, "patron-tarjeta"), (41, "ink-lista"), (44, "azul-tarjeta"),
             (48, "completa-2"), (52, "paper-foto"), (56, "naranja-figura"), (62, "cierre")]:
    cuadro(J, t, n)
for t, n in [(1.5, "c-paper"), (6, "c-azul"), (12.5, "c-muro")]:
    cuadro(os.path.join(W, "prueba-c/out/prueba-c-v2.mp4"), t, n)
for t, n in [(12, "ex-1"), (24, "ex-2"), (36, "ex-3")]:
    cuadro(os.path.join(W, "explainer/out/explainer-v1.mp4"), t, n)
def tira(src, name):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    ins = []
    for i in range(6):
        p = os.path.join(T, f"{name}_{i}.jpg"); ff("-ss", str(round(d * (i + .5) / 6, 2)), "-i", src, "-frames:v", "1", "-vf", "scale=200:356", p); ins += ["-i", p]
    ff(*ins, "-filter_complex", "hstack=6", "-q:v", "5", os.path.join(O, name + ".jpg"))
for f, n in [("prueba-15s/out/prueba-15s.mp4", "no-v1"), ("prueba-15s/out/prueba-15s-v4.mp4", "no-v4"),
             ("prueba-15s/out/prueba-15s-v7.mp4", "no-v7"), ("prueba-b/out/prueba-b-v3.mp4", "no-b3"),
             ("prueba-15s/out/prueba-15s-v5.mp4", "si-v5")]:
    tira(os.path.join(W, f), n)
ff("-i", os.path.join(IMG, "3.webp"), "-vf", "scale=1536:-2", "-q:v", "4", os.path.join(O, "moodboard.jpg"))
ff("-i", os.path.join(IMG, "4.webp"), "-vf", "scale=1400:-2", "-q:v", "5", os.path.join(O, "lidar.jpg"))
print(sorted(os.listdir(O)))
