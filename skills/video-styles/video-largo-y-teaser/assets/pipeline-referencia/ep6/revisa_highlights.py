"""Revisión de highlights: qué se DICE mientras cada recuadro está en pantalla, y cómo se ve en el render.
python revisa_highlights.py highlights.json palabras.json                          -> solo texto
python revisa_highlights.py highlights.json palabras.json master.mp4 hojas/ [linea.json]  -> además hojas de cuadros
palabras.json tiene que ser la transcripción de ESTE corte; si es de otro, las palabras salen corridas."""
import io, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from comun import lee, palabras, al_master
H, W = lee(sys.argv[1]), palabras(sys.argv[2])
dice = lambda a, b: " ".join(w["word"].strip() for w in W if w["end"] > a and w["start"] < b)
for h in H: print(f"{h['n']:18}{h['a']:8.2f} {h['b'] - h['a']:5.2f}s  {dice(h['a'] + .1, h['b'] - .1)}")
if len(sys.argv) > 4:
    from PIL import Image, ImageDraw, ImageFont
    seps = lee(sys.argv[5])["seps"] if len(sys.argv) > 5 else []; os.makedirs(sys.argv[4], exist_ok=True); F = ImageFont.load_default(20)
    def cuadro(j):
        h, k = j; c = h["a"] + (h["b"] - h["a"]) * k
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{al_master(c, seps):.3f}", "-i", sys.argv[3], "-frames:v", "1", "-vf", "scale=760:-2",
                            "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True)
        im = Image.open(io.BytesIO(r.stdout)).convert("RGB"); S = Image.new("RGB", (im.width, im.height + 28)); S.paste(im, (0, 28))
        ImageDraw.Draw(S).text((4, 3), f"{h['n']}  {dice(c - .6, c + .6)}", font=F, fill="yellow"); return S
    with ThreadPoolExecutor(6) as ex: I = list(ex.map(cuadro, [(h, k) for h in H for k in (.35, .85)]))
    w, hh = I[0].size
    for p in range(0, len(I), 18):
        S = Image.new("RGB", (w * 3, hh * 6))
        for i, m in enumerate(I[p:p + 18]): S.paste(m, (i % 3 * w, i // 3 * hh))
        S.save(f"{sys.argv[4]}/hoja_{p // 18:02d}.jpg", quality=85)
