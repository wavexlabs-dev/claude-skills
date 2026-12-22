"""PNG de highlight (coordenadas de la grabación): oscurece al 55 % y enmarca la zona en morado con brillo."""
import os
from PIL import Image, ImageDraw, ImageFilter
def hl_png(n, x, y, w, h, d="assets/hl"):
    os.makedirs(d, exist_ok=True); f = f"{d}/{n}.png"
    if os.path.exists(f): return f
    W, H, p, r = 1920, 1080, 8, 12
    box = (x - p, y - p, x + w + p, y + h + p)
    hole = Image.new("L", (W, H), 0); ImageDraw.Draw(hole).rounded_rectangle(box, r, fill=255)
    a = Image.new("L", (W, H), 140); a.paste(0, mask=hole)
    im = Image.new("RGBA", (W, H), (11, 10, 18, 0)); im.putalpha(a)
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rounded_rectangle(box, r, outline=255, width=10)
    g = g.filter(ImageFilter.GaussianBlur(10))
    glow = Image.new("RGBA", (W, H), (138, 107, 255, 0)); glow.putalpha(g.point(lambda v: int(v * 0.8)))
    im = Image.alpha_composite(im, glow)
    ImageDraw.Draw(im).rounded_rectangle(box, r, outline=(138, 107, 255, 255), width=4)
    im.save(f); return f
