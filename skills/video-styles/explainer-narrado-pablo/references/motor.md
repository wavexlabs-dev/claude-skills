# Motor y piezas (ver `assets/ejemplo-riemann/index.html`)

- Página 1080×1920; `const FPS=30, DUR=…`; `async function render(t)` pinta todo en función de `t` y espera las imágenes pendientes. `scripts/render.mjs` hace screenshot por cuadro.
- Cada escena es un `.sc` con una ventana de tiempo en `WIN`; dos escenas se traslapan durante una transición.
- `T` = tiempos de palabra de la voz. Toda animación arranca en una palabra.

## Piezas reutilizables
| Función / clase | Qué hace |
|---|---|
| `frame(img, dir, n, t0, t, rate)` | reproduce una secuencia de JPG de `clips/<dir>` |
| `wave(tint, edge, t, t0, d, max)` | la **ola naranja**: tinte multiply que baja con un borde brillante |
| `.box` + `boxIn()` | caja de detección naranja con etiqueta mono (≥34 px) |
| `kin(id, t, t0, d, blur, s0)` | número/palabra que entra desenfocado y grande (como "90 min"/"2 Days") |
| `.sheet` + `sheetPose(el,L,T,w,px,py,s,sx,sy,rx)` | hoja 3D con sombra; pone el punto (px,py) de la hoja en (sx,sy) de pantalla a escala s: zooms a un renglón |
| `.hl` + `hlSweep()` | subrayado naranja que barre de izquierda a derecha |
| `.tile` (nube → foco → recta) | fichas con profundidad (escala, blur, opacidad por z) que cambian de formación con la misma instancia: transición por objeto |
| `.chip` | etiqueta de fuente (dominio · fecha), 36 px |
| `.win` + `.code` | ventana de editor con código real que se desplaza y se desenfoca con la velocidad |
| `.chk` | cheque naranja con nombre (verificadores reales) |
| `.lk` | tarjeta "bloqueada" que se voltea a naranja |
| `#sub` | subtítulo de una palabra (de `window.W`); y=1490, o 1700 sobre documentos |

## Paleta y tipos
Ink #0A0A0F · Paper #F2EFE6 con retícula 36 px · carbón #1C1C21 · naranja #FF7A1A. Space Grotesk 700 para números/palabras, IBM Plex Mono 500/600 para etiquetas. Grano feTurbulence 7 % + viñeta.

## Trampas
- Componer opacidades multiplicando; no reasignar después de `kin()`.
- `ffmpeg -pattern_type glob` no existe en el build de Windows: copiar a una secuencia numerada.
- Las cajas/etiquetas deben quedar dentro de 0–1080 después del zoom de cámara.
