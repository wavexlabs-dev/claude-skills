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
Ink #0A0A0F · Paper #F2EFE6 con retícula 36 px · carbón #1C1C21 · naranja #FF7A1A · **azul #1D2DFF**.
**Naranja y azul son los dos colores de la identidad; los dos deben aparecer.** En la v3.1 faltó el azul y Pablo lo pidió de vuelta ("sutilmente pero sí usarlo"). Regla de significado:
- **Azul = lo que espera, lo que se estima, la fuente**: fichas de números compuestos, la curva de estimación, tarjetas «si Riemann ⇒» bloqueadas, filo izquierdo de las etiquetas de fuente, el chip del meme, palabras de apoyo («hipótesis de»), el año histórico (1859).
- **Naranja = lo comprobado, lo que resuelve, el dato clave**: primos, la ola y las cajas de detección, subrayados, cheques, tarjetas desbloqueadas, la palabra final.
Sobre fondo carbón el azul va como relleno translúcido + borde, no como texto chico (pierde contraste); el "×" usa #5B67FF. Space Grotesk 700 para números/palabras, IBM Plex Mono 500/600 para etiquetas. Grano feTurbulence 7 % + viñeta.

## Trampas
- Componer opacidades multiplicando; no reasignar después de `kin()`.
- `ffmpeg -pattern_type glob` no existe en el build de Windows: copiar a una secuencia numerada.
- Las cajas/etiquetas deben quedar dentro de 0–1080 después del zoom de cámara.
