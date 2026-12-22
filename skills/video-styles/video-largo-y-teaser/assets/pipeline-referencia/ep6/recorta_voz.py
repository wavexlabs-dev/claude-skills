"""Quita de la voz ya mejorada (Adobe) los mismos tramos que se quitaron del corte, sin volver a pasarla.
python recorta_voz.py voz_mejorada.mp3 salida.wav velocidad ini-fin [ini-fin ...]
ini-fin en segundos del master ANTERIOR a velocidad normal (1.0); la voz está a `velocidad` (p. ej. 1.2).
Solo sirve para recortar: si un corte se ALARGA, ese audio no existe en la voz mejorada (usar ep4/mapa_voz.py).
Después: medir el desfase contra la voz cruda del corte nuevo en varios puntos (debe ser 0 ms)."""
import subprocess, sys
import numpy as np
from comun import audio
SR = 48000; F = 240  # fundido de 5 ms en cada unión, para que no truene
x = audio(sys.argv[1], SR); v = float(sys.argv[3]); n0 = len(x)
for a, b in sorted((tuple(map(float, r.split("-"))) for r in sys.argv[4:]), reverse=True):
    i, j = round(a / v * SR), round(b / v * SR); r = np.linspace(0, 1, F, dtype=np.float32)
    x = np.concatenate([x[:i - F], x[i - F:i] * (1 - r) + x[j - F:j] * r, x[j:]])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s24le", sys.argv[2]], input=x.astype(np.float32).tobytes(), check=True)
print(f"{n0 / SR:.3f} s -> {len(x) / SR:.3f} s")
