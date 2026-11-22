"""Prepara la voz IA: deja cada pausa en 0.24 s (≈0.2 s a 1.2x) y acelera a 1.2x.
Uso: python prep_voz.py audio/voz-pablo-60s.mp3 audio/voz.wav"""
import re, subprocess, sys

src, dst = sys.argv[1], sys.argv[2]
KEEP = 0.24          # pausa que queda, antes de acelerar
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
# tramos de voz a conservar
keep, t = [], 0.0
for s, e in zip(starts, ends):
    if s <= 0.01:                      # silencio inicial: dejar 0.05 s
        t = max(0.0, e - 0.05); continue
    keep.append((t, s + KEEP / 2))     # la mitad de la pausa queda al final de la frase
    t = e - KEEP / 2                   # y la otra mitad antes de la siguiente
keep.append((t, min(dur, (starts[-1] + 0.15) if len(starts) > len(ends) else dur)))
parts = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
cat = "".join(f"[a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,atempo=1.2,aresample=48000[o]"
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-filter_complex", parts + cat,
                "-map", "[o]", "-ac", "1", dst], check=True)
out = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst],
                           capture_output=True, text=True).stdout)
print(f"{len(keep)} tramos · {dur:.2f} s → {out:.2f} s")
