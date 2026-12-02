# Cámara, encuadres y sonido

## Set y cámara
- Pablo sentado al escritorio, plano medio, cámara 4K 29.97 fps (Sony, clips `C08xx.MP4`), luz morada al fondo.
- Grabaciones de pantalla de la Mac en paralelo; sincronizar por audio.

## Encuadres (sobre el 4K 3840×2160)
| Nombre | Filtro ffmpeg | Uso |
|---|---|---|
| MEDIO | `scale=1920:1080` (cuadro completo) | por defecto; obligatorio bajo gráficos y con Cody |
| CERRADO | `crop=3200:1800:272:40,scale=1920:1080` (1.2×) | alternar en cortes de salto; nunca más de 1.2× |
| DESPLAZADO | `crop=3428:1928:0:120,scale=1920:1080` | cuando un gráfico necesita más columna libre |
| VERTICAL | `crop=1215:2160:1265:0,scale=1080:1920` | teaser/reels; internos a 1.05× para disimular saltos |

## Subtítulos del teaser / reels
Inter Tight 800, 76 px, 2–3 palabras, placa `rgba(11,10,18,0.8)`, arriba a ~290 px cuando Cody o las manos ocupan
abajo; debajo de la barbilla si el cuadro está limpio. Nada de titulares mientras habla.

## Mezcla
- **Episodio YouTube:** −15 LUFS integrados, pico −1.5 dBTP. Música base −21 dB, baja −4 dB bajo la voz, sube +5 dB en
  separadores con rampas.
- **Teaser/Reels:** ≈ −12 LUFS, −1.5 dBTP. Voz: `highpass=f=85`, `acompressor=threshold=-26dB:ratio=3.5:makeup=9`.
  Voz ≥ 10 dB sobre música. Sfx con golpe alineados por su pico al corte (hit, whoosh+boom, riser+hit).
- **Música** (`assets/plantillas/music.json`): progresiva sintetizada, 90 bpm, Dmaj9 / Bm9 / Gmaj9 / Asus — cálida y
  nocturna. Generarla con `npm run music` del motor de `estudio-video-codigo`.
- Claude no oye: medir y que Pablo escuche.
- **Voz de Adobe Podcast:** Pablo pasa la voz por Adobe Podcast. Exportarla sola (`adobe_podcast/EPn_voz_Vk.wav`),
  del largo exacto del corte. Al volver, verificar duración y desfase. Si el corte cambia, reusarla por pedazos con
  fundidos de 3 ms; sin ellos se oyen «crujiditos».
- Limitador final a −1.5 dBTP; medir el pico real del master.

## Pantalla compartida (dirección de Pablo, EP3–EP4)
- La app va a **cuadro completo** y Pablo en una **burbuja** a un lado (abajo a la derecha, aro `#8a6bff`). Al revés no.
- Todo el episodio va a **1.2x** (voz e imagen), sin preguntar.

## Ritmo cámara ↔ pantalla (EP4, 2026-12-01)
- **Pantalla** cuando algo cambia en ella, cuando Pablo la ve mientras explica lo que pasa, o cuando la señala
  («aquí», «del lado izquierdo») mientras la ve. Ejemplo: configurar Wapissimo (lectura vs. lectura y escritura).
- **Cámara** cuando habla a la lente o enseña el teléfono. En la intro, si la pantalla no enseña nada relevante, no
  hay pantalla: van gráficos de lo que dice.
- Pantalla quieta: zoom suave a la zona que cambia o que nombra (0.6 s, ≤ 1.25×, sin cortar texto, pocos zooms). No
  meter zoom automático al entrar a cada pantalla: hace que «pulse».
- Tramos de pantalla > ~30 s: un respiro de cámara, solo donde ve a la lente.
- Ojo: Pablo se quejó de los dos extremos, de demasiada pantalla fija (EP3, V3 del EP4) y de demasiada cámara (V4
  del EP4). Revisar el corte completo antes de mandarlo.
