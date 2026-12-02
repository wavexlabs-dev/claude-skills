# Reglas aprendidas

Salieron de notas reales en el EP1 de "Mi Muse y Yo" (nov 2026). Hay dos tipos y no se tratan igual:
- **Reglas generales:** aplican a cualquier video. El crítico revisa contra ellas.
- **Preferencias del ejemplo:** eran gusto de esa persona. NO se aplican por defecto: se preguntan en
  `identidad.md` y, si la persona las adopta, van a SU skill de marca.

## Reglas generales

### Imagen
- Ningún gráfico sobre la cara: medir sobre el cuadro real dónde está la cabeza y dejar libre esa zona.
- Bajo un mismo gráfico, un solo encuadre (no cambiar de plano debajo de un rótulo).
- Sin zoom por toma en cortes cortos (va y viene sin foco). Zoom solo motivado (señalar algo) y continuo.
- Pantallas de una app: completas con sus menús, para que se entienda dónde está uno.
- No mezclar familias tipográficas dentro de un mismo título; el color de acento solo donde está el punto del rótulo.
- Íconos y animales dibujados por sus rasgos distintivos (un pulpo con manto, pupila horizontal y ventosas; una
  cúpula con hilos se lee como medusa).
- Rótulos con datos solo con fuente verificable.

### Privacidad
- La persona decide qué es sensible. Preguntar al inicio qué nunca debe salir.
- Preferir congelar la pantalla en un cuadro limpio y seguir hablando encima: los difuminados por OCR se desfasan con
  el scroll y tapan lo que se enseña.
- Señalar frases que pueden generar desconfianza ("no sé qué tenga de mí") y preguntar si se quitan.

### Corte
- No repetir un tema en dos capítulos: mover el bloque (con su gráfico) al capítulo donde va.
- Revisar los finales de palabra en cada corte: whisper los recorta (en el ejemplo se cortaban "México" y "visto").
- Cada ronda de notas = versión nueva; la persona compara contra la anterior.

### Audio
- Claude no oye: medir (LUFS, voz sobre música por tramo, silencios) y mandar a escuchar.
- Música más baja bajo la voz y más alta en los separadores, con rampas.
- Teaser y reels: sfx con su pico alineado al corte; si "no enganchan" falta golpe, no volumen.

### Personaje IA
- Clip completo de Seedance + voz original; nunca máscara fija sobre la cara. Ver `personaje-ia.md`.

### Técnico
- Concat: todas las piezas con el mismo SAR, pix_fmt y metadatos de color, o el video se corta en silencio.
- `rm` con globs relativos tras `cd` lo bloquea la sesión: usar carpetas nuevas en vez de borrar.
- Renders largos en segundo plano; no matar un render a medias (deja clips truncados): rehacer esos tramos.

## Preferencias del ejemplo (preguntar, no aplicar)
Lo que eligió el dueño del EP1. Sirven como preguntas concretas para la persona, no como default:
- Una sola familia sans para todo (sentía que serif itálica + sans se veía "hecho con IA").
- Títulos de capítulo en blanco, acento solo en una palabra.
- Columna lateral fija para gráficos (x ≤ 600 px en 1920) y plano medio mientras hay gráfico.
- Encuadre cerrado máximo 1.2× (1.35× lo sentía encima); teaser lo más abierto posible (1.05×).
- Difuminado mínimo: solo la línea exacta con folio o tarjeta, y solo cuando lo pedía.
- Alternar cámara ↔ pantalla seguido para dar dinamismo.
- Subtítulos de 2–3 palabras, 76 px, placa oscura; sin titulares mientras habla en el teaser.


## Reglas de los EP3 y EP4 (nov–dic 2026)
Salieron de las notas reales de los EP3 y EP4. Son reglas generales: el crítico revisa contra ellas.

### Guion antes que módulos (EP3)
- La estructura no es una lista de módulos. Es un **guion**: la transcripción completa leída oración por oración,
  con cada corte marcado y su razón, para que todo se sienta como una secuencia. Se presenta y se aprueba antes de
  cortar (ver `flujo-corte.md` §3).
- Nunca acortar a costa de que se entienda. Una idea, un paso o una explicación de cómo funciona algo no se corta a
  la mitad. Si el video sale largo, sale largo: a la persona le importa más que tenga sentido que la duración.
- Un tema va en su lugar. Si menciona algo «mientras espera» (otro tema dentro de una espera), se mueve al final del
  bloque, o se queda con su frase de transición. Nunca debe aparecer de golpe a la mitad de otro tema.
- El gancho dura **~20 s** (no 1 min) y tiene que tener coherencia: frases completas, sin cortes feos en los primeros
  5–10 s. El cierre grabado aparte puede servir de gancho.
- En cada salida de capítulo, revisar que la última palabra no se corte antes del separador.

### Cámara ↔ pantalla: el balance (EP3 → EP4, cuatro rondas de notas)
Se falló hacia los dos lados, así que la regla es de criterio y no un número fijo:
- **Pantalla** cuando algo cambia en ella, cuando la persona la mira mientras explica lo que pasa (≥ ~45 % de la
  oración viendo abajo) o cuando la señala («aquí», «del lado izquierdo», «les voy a mostrar en pantalla») mientras la ve.
- **Cámara** cuando habla a la lente, enseña el teléfono a la lente u opina. En una intro donde la pantalla no
  enseña nada relevante, no hay pantalla: van gráficos que representen lo que dice.
- Mirar abajo **no basta** para poner pantalla si en ella no pasa nada. Ese fue el peor criterio del EP3: dejaba
  minutos de un tablero estático.
- «Cara por defecto, pantalla solo con cambio medido» (V4 del EP4) se pasó al otro extremo: no se veía lo que hacía
  mientras configuraba la herramienta. Tampoco sirve.
- **Pantalla quieta = darle movimiento**, no cortar a cámara. Medir dónde cambia la pantalla (recuadro por medio
  segundo, `ep4/actividad_bbox.py`) y hacer zoom a esa zona o a la que nombra, con movimientos suaves de 0.6 s.
- Si un tramo de pantalla pasa de ~30 s, se mete un respiro de cámara, pero solo donde ve a la lente.
- Revisar el corte completo cuadro por cuadro antes de mandarlo (un cuadro cada 3–5 s, y cada 2 s en las demos).
  La persona no va a revisar 10 minutos más para encontrar el mismo problema.

### Zoom sobre pantalla
- Las pantallas **pulsaban** (se veía como enfocar y desenfocar) por exceso de zoom: un acercamiento automático al
  inicio de cada pantalla, más zooms cada pocos segundos. Arreglo: sin zoom automático al entrar, pocos zooms (11 en
  20 min), solo en cambios chicos y localizados, y que se abran solos cuando cambia toda la pantalla.
- Zoom máximo ~1.25×, y el encuadre del zoom nunca corta una línea de texto (titulares, tarjetas). Revisar cada zoom.
- Los bloques de pantalla con zoom se codifican con libx264 (`-preset veryfast -crf 17`), no con el codificador de la GPU.

### Gráficos sobre pantalla
- Un rótulo no repite lo que ya dice un chip o texto en la pantalla (en el EP4 se encimaban y además diferían en la
  ortografía: «mensaje» vs «mensajes»). Copiar el nombre exacto del menú real.
- La píldora de capítulo no tapa la barra superior de la app: bajarla (~44 px) o esconderla en tomas de pantalla.
- La burbuja de cámara entra con el video ya dentro o con fundido: en el EP4 se veía un cuadro de disco morado liso
  en el salto de cámara a pantalla.
- Las tarjetas con lista no se quedan ~30 s iguales: cada punto entra con su frase.

### Privacidad
- Preguntar al inicio qué se tapa y listar lo que se ve: números de teléfono, QR y códigos de vinculación, links
  privados con token.
- El difuminado cubre **todo** el tiempo en que aparece el dato, en cada pantalla donde sale. Eso incluye el mismo
  panel visto en otro momento y el link pegado en un chat (una URL con token se leía completa porque solo se había
  tapado el prompt de abajo).
- Después de difuminar, buscar el dato en todo el episodio, cuadro por cuadro.
- Un QR legible no se queda en pantalla: se tapa o se deja ≤ 3 s.
- Recordar a la persona que revoque los links o accesos que se generaron en la grabación.

### Voz mejorada (Adobe Podcast u otro)
- Exportar la voz sola, del largo exacto del corte. Al regresar, comprobar que dura lo mismo y medir el desfase en
  varios puntos (debe ser 0).
- Si los cortes cambian después, la voz mejorada se reusa por pedazos con un mapa por segundo de cámara
  (`ep4/mapa_voz.py`), no por tramo entero. En el EP4 el primer mapa solo cubrió 6 de 19 min.
- Cada unión de pedazos lleva un fundido de ~3 ms. Sin él, cada unión deja un chasquido: la persona oía «crujiditos»
  en todo el audio. Medir los chasquidos contra la versión anterior.
- Limitador real a −1.5 dBTP al final: el master del EP4 salió en −1.4.

### Personaje IA
- Cotizar y probar **una** escena antes de lanzar las demás. En el EP4: cuadro clave 0.75 créditos y video de 4 s
  81 créditos en Higgsfield, ~572 créditos las 7 escenas.
- Seedance puede devolver 3.7 s en lugar de 4 s: estirar a la duración de la toma y poner la voz original.
- Revisar la boca cuadro por cuadro contra la toma original. El script puede marcar «dudosa» y estar bien.
- Fundido de 0.3 s al entrar y al salir. En esas tomas, plano medio forzado aunque el plan diga pantalla.
- Mover a otro lado los rótulos que caen donde está el personaje.
- Un clip que empieza antes que su bloque (desfase negativo) rompe el render: recortarlo al bloque.

### Transcripción
- Parakeet/whisper pueden detectar mal el idioma de una toma entera (en el EP4, C0923 salió medio en inglés). Si un
  tramo sale raro, retranscribirlo por partes con el idioma fijo.
- Lista FIX de nombres desde el día 1 (en el EP4: Muse salía «News», Wapissimo salía «guapísimo», 24/7 salía «247»).
- La transcripción y el SRT que se entregan se hacen del **corte final**, no de una versión anterior.

### Crítico y entrega
- Antes del master final, un crítico nuevo (subagente) revisa contra estas reglas. En el EP4 encontró privacidad sin
  tapar, zooms que cortaban texto, rótulos duplicados y el destello de la burbuja.
- Si una sugerencia del crítico contradice una nota de la persona, gana la nota de la persona. Decirlo al entregar.
- Remote Control solo muestra archivos ≤ 30 MB. Para revisar desde el teléfono, mandar un extracto o una copia más
  ligera con SendUserFile. Los archivos grandes solo se ven en la app de escritorio.
