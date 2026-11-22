# Material: de dónde sale y cómo se prepara

Preguntar a Pablo el nivel de riesgo: (1) solo dominio público y código; (2) + capturas de artículos y del anuncio; (3) + clips de YouTube y memes. En el piloto eligió 3 porque era una prueba. Los clips de terceros pueden recibir reclamos en Instagram/TikTok: fragmentos cortos (1–3 s), transformados, sin su audio.

## Tipos y cómo conseguirlos
| Tipo | Ejemplo en el piloto | Cómo |
|---|---|---|
| Documento del autor | nota «Remark» de Alpöge (PDF) | `curl -L -o pdf/x.pdf <url>` + PyMuPDF a PNG 200 dpi |
| Comunicado / artículo | blog de Lean, Scientific American | `node scripts/capturar.mjs` (Playwright, 1000×1400 @2x, quita banners de cookies; los muros de pago no se quitan) |
| Documento histórico | paper de Riemann 1859 | Wikimedia Commons API (`action=query&prop=imageinfo&iiprop=url`) |
| Retrato | Riemann | Wikimedia (dominio público) |
| Footage explicativo | 3Blue1Brown (zeta, línea crítica) | `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]" --merge-output-format mp4` y hojas de contacto para elegir |
| Reacción | un youtuber reaccionando | igual; usar cuadro congelado si su boca no coincide con la voz |
| Código real | Mathlib `RiemannZeta.lean` | `curl` del raw de GitHub; nunca inventar código ni logs |
| Datos | π(x) vs li(x), primos | calcular en la página (criba, integral) |

Buscar en YouTube: `yt-dlp --flat-playlist --print "%(id)s | %(title)s | %(duration)s" "ytsearch8:<tema>"` (puede tardar; ponerle `timeout`).

## Elegir tomas
```bash
ffmpeg -i v.mp4 -vf "fps=1/15,scale=240:-1,tile=8x12" -frames:v 1 hoja.jpg     # todo el video
ffmpeg -ss 1060 -t 168 -i v.mp4 -vf "fps=1/3,scale=300:-1,tile=8x7" -frames:v 1 z.jpg   # tramo fino: tile k = inicio + 3k s
```

## Preparar un clip para la página (16:9 → 9:16)
```bash
ffmpeg -ss 3.8 -t 5.6 -i v.mp4 -vf "fps=30,crop=608:1080:<x>:0,scale=1080:1920:flags=lanczos" -q:v 3 clips/c1/%04d.jpg
```
`<x>` centra lo importante (la línea, la cara). Revisar el primer cuadro (logos) y los bordes (títulos cortados); si hace falta, punch-in en la página. La página carga el cuadro `floor((t−t0)·30)+1` y espera `img.decode()` (el render espera la promesa de `render(t)`).

En el piloto, el material bajado quedó en `web/` y `clips/` del proyecto; no se sube al repo (derechos y tamaño).
