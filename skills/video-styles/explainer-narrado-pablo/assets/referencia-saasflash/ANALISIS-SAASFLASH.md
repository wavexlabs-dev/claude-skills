# Análisis cuadro por cuadro — SaaSFlash, reel «GTA / datos sintéticos»

Fuente: instagram.com/reels/Df7PerasU1w · 1080×1920 · 24 fps · 55.96 s · revisado cada 0.5 s y a 12 fps en las transiciones.
Hojas de contacto: `hoja0–4.jpg` (cada cuadro = 0.5 s) y `t_*.jpg` (transiciones a 12 fps).

## Línea de tiempo

| Tiempo | Qué se ve | Tipo de visual |
|---|---|---|
| 0.0–2.5 | Gameplay de GTA VI; una «ola» naranja barre el cuadro y deja cajas de detección (Human, Car, Bike) en contorno naranja; entra el logo y se queda flotando | **Footage real + overlay naranja** |
| 2.5–4.2 | Papel crema con retícula: «Let me explain», con "explain" en naranja | Tipografía (única tarjeta de "título" del reel) |
| 4.2–6.0 | Video real del tablero de un Tesla con FSD, cámara empuja | **Footage real** |
| 6.0–8.5 | El video se encoge a una tarjeta sobre el papel y explota una nube de cientos de fotos de calle que vuelan con profundidad de campo | **Transición por objeto** (no por cortina) |
| 8.5–10.5 | Una foto de la nube crece hasta llenar el cuadro; aparecen contornos naranjas de peatones, uno por uno | Footage + overlay naranja |
| 10.5–12.5 | «90 min» gigante encima de la foto; la tarjeta se encoge de regreso a la nube | Número clave |
| 12.5–14.5 | Recorte de CJ (GTA SA) con las manos en la cabeza y globo «AHH SHIT!!» | **Meme / reacción** |
| 14.5–17.5 | Escritorio de Windows XP; ventana de una herramienta de etiquetado real con cajas de colores; el cursor la cierra | **Captura de herramienta real** en un "escritorio" |
| 17.5–20.0 | Ícono de GTA V en el escritorio, el cursor hace doble clic, zoom hacia el ícono | Transición por objeto (clic = corte) |
| 20.0–28.0 | Gameplay de GTA V manejando; la ola naranja vuelve a etiquetar todo; contador de tiempo 00:00:330 → 00:07:00 | Footage + overlay + **contador** |
| 28.0–31.5 | El cuadro se encoge y se rompe en miles de mosaicos; «25,000 images» / «2 Days» en naranja con desenfoque de movimiento | Número clave con motion blur |
| 31.5–34.0 | «fake data / even work» con flecha dibujada a mano hacia una foto de carretera; «?» gigante fantasma de fondo | Pregunta en pantalla |
| 34.0–36.0 | La foto se queda; detrás aparece la Universidad de Michigan en B/N con los investigadores y la "M" amarilla | **Foto real de los protagonistas** |
| 36.0–41.0 | Dos tarjetas «Trained on Real photos / GTA photos» con barras que suben a 42.74 % vs 51.66 %; la perdedora se desvanece | **Dato real animado** |
| 41.0–45.0 | El paper como hoja 3D con sombra y curvatura; zoom al título y subrayado naranja «Driving in the Matrix» | **Documento fuente** |
| 45.0–48.0 | Fondo carbón; carpeta "Synthetic data" que entra con glitch y brillo; logos de Gemini, Claude, DeepSeek, OpenAI, Meta y Microsoft orbitando | Ícono + logos |
| 48.0–51.0 | Cortes rápidos (≈0.6 s) de tráiler de GTA VI | Montaje de footage |
| 51.0–55.9 | Vista cenital de gente → mapa satelital oscuro; «someone / somewhere / looking at a dataset» palabra por palabra; el mapa se tiñe de naranja y funde a negro | Cierre tipográfico sobre footage |

## Lo que lo hace funcionar (y en qué difiere de mi piloto)

1. **Footage real la mayor parte del tiempo (~65 %).** Muestra *la cosa misma*: el juego, el tablero del Tesla, la herramienta de etiquetado, el paper, la foto de los autores. Mi piloto era 100 % tipografía y formas abstractas.
2. **Poquísimo texto en pantalla.** Solo 6 momentos tipográficos en 56 s («Let me explain», «90 min», «2 Days», «fake data even work?», las barras y el cierre). El texto **no repite la voz**: aísla un número o una idea. Mi piloto ponía un titular por escena que repetía lo que se decía.
3. **Transiciones por objeto, cámara continua.** Casi no hay cortes secos: la tarjeta se encoge y se vuelve una foto más de la nube, una foto crece y se vuelve la escena, el cursor hace clic y entramos al juego, el cuadro se rompe en mosaicos. Yo usé cortinas de 0.36 s entre escenas.
4. **Un overlay de firma en naranja.** Cajas y contornos de detección dibujados en naranja sobre el footage, con una "ola" que barre el cuadro. Es el hilo visual que se repite tres veces.
5. **Profundidad.** Las tarjetas flotan con sombra, desenfoque de profundidad y parallax; el paper es una hoja 3D con curvatura. Todo se ve físico.
6. **Contadores y barras con datos reales.** El reloj 00:07:00 y los porcentajes suben en pantalla mientras la voz los dice.
7. **Un momento de humor** (el meme de CJ) justo después del dato pesado («multiply that by millions»).
8. **Subtítulos mínimos.** Una sola palabra, chica (~30 px), en una cajita negra, centrada abajo. No compiten con la imagen.
9. **Paleta casi igual a B2**: papel crema con retícula tenue, carbón (#2E2E2E), naranja (#E8692C). Lo que cambia es el contenido, no la identidad.
10. **Ritmo**: algo cambia cada 1–2 s, pero cada "mundo" dura 5–8 s y se mueve por dentro (empuje de cámara, cosas volando).

## Plan para la v3 de Riemann

Mismo guion y misma voz (o la corregida); se rehace la imagen con esas reglas.

| Beat | Voz | Visual v3 | Fuente del visual |
|---|---|---|---|
| Gancho | «Un matemático usó Claude… 167 años…» | Manuscrito original de Riemann (1859) a cuadro completo; ola naranja que lo "etiqueta" con cajas («ζ(s)», «primos», «1859»); entra el logo de Claude flotando | Escaneo de dominio público + overlay en código |
| «Te explico» | «Se llama hipótesis de Riemann» | Única tarjeta tipográfica: papel B2 + retrato de Riemann (dominio público) | Wikimedia, dominio público |
| Contexto | «El 20 de noviembre, Levent Alpöge…» | Artículo real de Scientific American como hoja 3D; zoom y subrayado naranja en el titular; luego Unite.AI igual | Capturas de las páginas fuente |
| Analogía | «Los primos son las piezas…» | Nube de números 1–100 volando con profundidad; los primos se encienden en naranja; 12 se rompe en 2·2·3 como bloques físicos | Código |
| Huecos | «unos salen juntos… huecos enormes» | Espiral de Ulam real (primos hasta 40 000) con zoom; el hueco 89–97 marcado | Código (cálculo real) |
| Error | «Riemann le pone un límite…» | Gráfica real π(x) vs li(x) con contador subiendo, como las barras de SaaSFlash | Código (cálculo real) |
| Evidencia | «175 mil archivos…» | Escritorio con editor de Lean; código desplazándose; contador 0 → 175,187 archivos; checks de verificación en naranja | Código (código Lean de Mathlib rotulado como ejemplo, no como la prueba) |
| Reacción | (después de «175 mil archivos») | Momento de humor equivalente al meme | Por decidir: un clip de stock, IA, o se omite |
| Giro | «muchos matemáticos escribieron "si Riemann…"» | Nube de papers condicionales (portadas tipo arXiv) que vuelan; al decir «dejan de esperar» se "desbloquean" en naranja | Código + portadas reales si las encontramos |
| Cierre | «Una pieza que faltaba desde 1859… ¿del matemático o de Claude?» | Montaje rápido de 3–4 tomas (pizarrón, Göttingen, servidores) → tipografía palabra por palabra sobre footage oscuro teñido de naranja, fundido a negro | Stock o video IA |

Subtítulos: una palabra, chica, cajita Ink — como en la referencia.
Transiciones: por objeto (encoger, crecer, romper en mosaicos, clic), sin cortinas.

### Qué necesito que decidas
- **Footage de ambiente** (pizarrón, Göttingen, servidores, reacción): stock con tu licencia, video generado con Sume (se cotiza antes) o solo material de dominio público y código.
- **Capturas de artículos** (Scientific American, Unite.AI) en pantalla: ¿las usamos como evidencia, como hace SaaSFlash con el paper?
- **Logo de Claude** en el gancho: ¿sí o no?
