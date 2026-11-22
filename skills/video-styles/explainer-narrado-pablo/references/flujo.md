# Flujo paso a paso

## 0 · Referencia (si Pablo trae una)
```bash
mkdir referencia && cd referencia
yt-dlp -o "ref.%(ext)s" "<url de instagram/tiktok/youtube>"
ffmpeg -i ref.mp4 -vf "fps=2,scale=270:-1" f/%03d.jpg            # cada 0.5 s
ffmpeg -start_number 1 -i f/%03d.jpg -frames:v 1 -vf "tile=6x4:padding=4" hoja0.jpg   # 24 cuadros = 12 s por hoja
ffmpeg -ss 5.6 -t 2 -i ref.mp4 -vf "fps=12,scale=216:-1,tile=8x3:padding=3" -frames:v 1 t_c.jpg  # transiciones a 12 fps
```
Escribir una tabla: tiempo · qué se ve · tipo de visual (footage / documento / tipografía / dato / meme). Contar el % de footage y los momentos de texto. Modelo: `assets/referencia-saasflash/ANALISIS-SAASFLASH.md`.
En Windows, `drawtext` sin fontfile truena (Fontconfig); usar hojas sin texto.

## 1 · Hoja de hechos
Cada frase del guion con su fuente. Fuente primaria > nota de prensa > blog. Marcar lo no verificado. Modelo: `assets/ejemplo-riemann/HOJA-DE-HECHOS.md`.

## 2 · Guion (≈180 palabras → ~58 s a 1.2x)
Beats: gancho (0–5 s, la afirmación fuerte + el número) · contexto (quién, cuándo, dónde) · analogía (una imagen que vuelve al final) · evidencia (el dato duro) · giro (por qué importa) + cierre con pregunta. Números escritos con letra para la voz IA.

## 3 · Voz
Ver `voz.md`. Después: `python scripts/prep_voz.py audio/voz.mp3 audio/voz.wav` y `python scripts/transcribir.py audio/voz.wav --output-dir out`.

## 4 · Plan de visuales
Tabla por momento: voz · visual · fuente del visual · transición de entrada. Meta ≥ 50 % footage. Texto solo en 6–8 momentos.

## 5 · Material
Ver `fuentes-footage.md`.

## 6 · Construir
Copiar `assets/ejemplo-riemann/index.html`, `assets/fuentes/` a `fuentes/`, `scripts/render.mjs`; `npm i playwright-core`. Generar `subs3.js` (palabras con tiempo) y datos con `scripts/gen_datos.py` (ajustar el diccionario FIX a las palabras que el transcriptor escribe mal: "Clod"→"Claude").
Las constantes `T` de la página son los tiempos de palabra de `out/voz.json`.

## 7 · Revisar
`node render.mjs --html index.html 1.8 3.5 5.15 …` → cuadros en `out/t_*.jpg`; juntarlos en una hoja. Luego crítico ciego (`revision.md`).

## 8–9 · Mezcla, render, entrega
```bash
python scripts/mezcla.py mezcla.json                     # out/mix.wav
node render.mjs --html index.html                       # frames/f_0000.jpg…
ffmpeg -framerate 30 -i frames/f_%04d.jpg -i out/mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart out/final.mp4
ffmpeg -i out/final.mp4 -c:v libx264 -b:v 3M -maxrate 3.5M -bufsize 6M -c:a aac -b:a 160k out/final-chat.mp4
```
El render de 58 s (1,758 cuadros) tarda unos minutos: correrlo en segundo plano.
