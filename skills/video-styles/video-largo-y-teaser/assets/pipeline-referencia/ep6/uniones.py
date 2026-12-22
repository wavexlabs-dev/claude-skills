"""Busca palabras a medias en cada unión del corte.  python uniones.py cortes.json carpeta_wav [--texto]
Whisper se calla los pedazos de palabra, así que no basta con leer la transcripción. Aquí se mide la energía:
  SALIDA: tras el último silencio quedó un resto corto de voz (< 0.9 s) y la voz SIGUE en la fuente después del corte.
  ENTRADA: la voz ya venía sonando en la fuente justo antes de entrar, sin silencio en el borde.
Una marca es sospecha, no error: en habla continua un corte bueno también puede salir aquí. En el EP6 marcó 10 de 31 y 1 era real.
Las marcadas se escuchan o se transcriben por ambos lados (--texto, con mlx_whisper): lo usado vs. lo usado + 1.5 s."""
import sys
import numpy as np
from comun import tramos, audio, db, base
tr = tramos(sys.argv[1]); A = {}; SR = 48000; VOZ, SIL = -38, -42
def wav(c):
    if c not in A: A[c] = audio(f"{sys.argv[2]}/{base(c)}.wav")
    return A[c]
def niv(c, a, b): x = wav(c); return np.array([db(x[int(t * SR):int((t + .02) * SR)]) for t in np.arange(max(0, a), b, .02)])
def texto(c, a, b):
    import mlx_whisper
    return mlx_whisper.transcribe(wav(c)[int(max(0, a) * SR):int(b * SR)][::3].copy(), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="es")["text"].strip()
acc = 0.0; malas = 0
for k, (c, a, d, _) in enumerate(tr):
    b = a + d; av = []
    sig = tr[k + 1] if k + 1 < len(tr) else None; ant = tr[k - 1] if k else None
    if not (sig and sig[0] == c and abs(sig[1] - b) < .4):          # salto real a la salida
        L = niv(c, b - 1.2, b); desp = niv(c, b, b + .12)
        i = len(L)
        while i and L[i - 1] > SIL: i -= 1                            # voz continua hasta el corte
        resto = (len(L) - i) * .02
        if resto >= .06 and (desp > VOZ).mean() > .5: av.append(("SALIDA", f"resto {resto:.2f} s y la voz sigue" if resto < .9 else "corte en voz continua"))
    if not (ant and ant[0] == c and abs(ant[1] + ant[2] - a) < .4):   # salto real a la entrada
        if a > .1 and (niv(c, a - .08, a) > VOZ).mean() > .5 and niv(c, a - .06, a + .06).min() > SIL: av.append(("ENTRADA", "la voz ya venía sonando"))
    for lado, q in av:
        malas += 1; t = acc + (d if lado == "SALIDA" else 0)
        print(f"{int(t // 60)}:{t % 60:05.2f}  {base(c)} {b if lado == 'SALIDA' else a:.2f}  {lado}: {q}")
        if "--texto" in sys.argv:
            u, v = (texto(c, b - 2.6, b), texto(c, b - 2.6, b + 1.5)) if lado == "SALIDA" else (texto(c, a, a + 2.6), texto(c, a - 1.5, a + 2.6))
            print(f"      usado:  {u}\n      fuente: {v}")
    acc += d
print(malas, "uniones por revisar")
