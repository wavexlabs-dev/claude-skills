# Reglas aprendidas

Salieron de notas reales en los EP1 a EP6 de "Mi Muse y Yo" (nov–dic 2026). Primero EP1 y EP2; las de EP3, EP4 y EP6 van al final. Hay dos tipos y no se tratan igual:
- **Reglas generales:** aplican a cualquier video. El crítico revisa contra ellas.
- **Preferencias del ejemplo:** eran gusto de esa persona. NO se aplican por defecto: se preguntan en
  `identidad.md` y, si la persona las adopta, van a SU skill de marca.

## Reglas generales

### Imagen
- Ningún gráfico sobre la cara: medir sobre el cuadro real dónde está la cabeza y dejar libre esa zona.
- Bajo un mismo gráfico, un solo encuadre (no cambiar de plano debajo de un rótulo).
- Sin zoom por toma en cortes cortos (va y viene sin foco). Zoom solo motivado (señalar algo) y continuo.
- Alternar planos por frase, no por pieza: si una frase quedó partida en tomas de 1–2 s, todas llevan el mismo
  plano. En el EP2 alternar en cada pausa dio 7 cambios en 12 s y la nota fue "se abusa de los zoom in y zoom out".
  Arreglo local: un archivo de rangos de encuadre fijo por clip, sin mover el contador del resto del video.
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
- Cada ronda de notas = versión nueva; la persona compara contra la anterior. Respaldar `edl.json`, `cortes.json`
  y scripts tocados con sufijo de la versión anterior antes de cambiarlos.
- Cuando la persona dice "se traba la voz" en un minuto, buscar la causa en la transcripción: casi siempre es una
  toma anterior que se quedó a media palabra ("comencé a utili…") antes de la buena. Cortar en el silencio con un
  punto fijo exacto (`{"fijo": t, "exacto": true}`) y comprobar transcribiendo el render, no solo el corte.
- La nota describe el síntoma; la causa puede ser otra. Reportar qué era en realidad y cómo se comprobó.
- Si una palabra de enlace ("pero") queda pegada a la siguiente sin silencio, no cortarla a ciegas: decirlo y
  dejar que la persona decida al escuchar.

### Audio
- Claude no oye: medir (LUFS, voz sobre música por tramo, silencios) y mandar a escuchar.
- Voz limpiada por fuera (p. ej. Adobe): se limpia una vez y en cada versión se re-mapea por rango de la fuente
  sobre el nuevo corte. El log debe reportar los segundos que quedaron con audio sin limpiar; deben ser 0.
- Música más baja bajo la voz y más alta en los separadores, con rampas.
- Teaser y reels: sfx con su pico alineado al corte; si "no enganchan" falta golpe, no volumen.

### Personaje IA
- Clip completo de Seedance + voz original; nunca máscara fija sobre la cara. Ver `personaje-ia.md`.
- La salida del clip de IA va donde su postura coincide con la toma real (manos, cabeza), no donde termina la
  generación. Comparar los últimos cuadros de IA con los primeros reales y recortar la duración del clip. En el EP2
  "el lip sync no cuadra" era el salto de postura al salir (manos juntas vs. dedo arriba), no la boca.
- Para medir sincronía de boca, una hoja de cuadros de la boca (real vs. IA) sirve; la correlación por diferencia
  de cuadros sale plana y no dice nada.

### Técnico
- Concat: todas las piezas con el mismo SAR, pix_fmt y metadatos de color, o el video se corta en silencio.
- `rm` con globs relativos tras `cd` lo bloquea la sesión: usar carpetas nuevas en vez de borrar.
- Renders largos en segundo plano; no matar un render a medias (deja clips truncados): rehacer esos tramos.
- Revisar espacio libre antes de cada render (`df -h`): un largo de 20 min en 1080p pesa ~2 GB más su 720p y los
  intermedios. Para liberar, proponer borrar versiones viejas y pedir permiso; nunca borrar entregas sin un sí.
- Resolución de entrega: la del episodio anterior de la serie. Escalar a 4K no suma nitidez; 4K real exige rehacer
  todo el pipeline y los gráficos al doble.

## Preferencias del ejemplo (preguntar, no aplicar)
Lo que eligió el dueño del EP1. Sirven como preguntas concretas para la persona, no como default:
- Una sola familia sans para todo (sentía que serif itálica + sans se veía "hecho con IA").
- Títulos de capítulo en blanco, acento solo en una palabra.
- Columna lateral fija para gráficos (x ≤ 600 px en 1920) y plano medio mientras hay gráfico.
- Encuadre cerrado máximo 1.2× (1.35× lo sentía encima); teaser lo más abierto posible (1.05×).
- Difuminado mínimo: solo la línea exacta con folio o tarjeta, y solo cuando lo pedía.
- Alternar cámara ↔ pantalla seguido para dar dinamismo.
- Subtítulos de 2–3 palabras, 76 px, placa oscura; sin titulares mientras habla en el teaser.
- Episodio completo acelerado a 1.2× (con el tono de voz intacto).
- Entrega en 1080p aunque grabe en 4K, para que la serie se vea igual.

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

## Reglas del EP6 (dic 2026)
Salieron de las notas reales del EP6, un tutorial con mucha pantalla. Son reglas generales: el crítico revisa contra ellas.

### Highlights sobre pantalla
- El recuadro va sobre lo que la persona **nombra en ese instante**, no sobre "algún elemento" de la pantalla. La nota
  que lo enseñó: al decir "permisos de escritura", el recuadro seguía sobre "lectura", y pasaba en todo el video.
- Entra con la palabra y sale antes de un scroll o un cambio de página. Si enumera ("permitir, preguntar y denegar"),
  salta de fila en fila sin fundido entre ellas; el fundido solo va al entrar y al salir del grupo.
- Si el elemento no está quieto en pantalla el tiempo suficiente (~0.5 s) mientras lo nombra, no lleva highlight.
- Método: palabras con tiempo → cuadro de la grabación en esa palabra, con regla de pixeles → caja → `ep6/estable.py`
  (en qué intervalo está quieta) → render → `ep6/revisa_highlights.py` (cuadros con lo que se dice al lado).
- Comprobar que "la caja cae sobre un elemento" no es revisar: hay que leer qué se está diciendo en ese cuadro.
- El PNG de cada highlight se guarda por nombre: si cambian las coordenadas, vaciar la caché o sale la caja vieja.

### Palabras a medias en las uniones
- Whisper **se calla los pedazos de palabra**: la transcripción del corte salía limpia y se oía "para que directa—".
  Medir la energía a los dos lados de cada unión (`ep6/uniones.py`) y transcribir lo usado contra lo usado + 1.5 s.
- Lo que marca es sospecha, no error. No recortar una unión que suena completa.
- Ajustar un borde "hasta el siguiente silencio" puede tragarse el inicio de la frase siguiente. El corte va en el
  primer silencio después de la última palabra, aunque dure 0.1 s.

### Cambiar el corte cuando ya hay gráficos y voz mejorada
- Guardar una copia del corte por versión y pasar los tiempos de una a otra por la fuente (`mapea` en `ep6/comun.py`,
  `ep6/recorre_highlights.py`). Nunca sumar un desfase a mano.
- Si el cambio solo **recorta**, quitar el mismo tramo de la voz ya mejorada (`ep6/recorta_voz.py`) y medir el desfase
  en varios puntos; debe ser 0 ms. Si **alarga**, ese audio no existe: usar `ep4/mapa_voz.py` o volver a pasarla.
- Si cambia la duración, la música de fondo se regenera, y se vuelven a revisar capítulos y tarjetas de la ficha.
- Al re-transcribir el corte nuevo cambian los tiempos por palabra: no comparar contra la transcripción anterior.

### Separadores y zoom de pantalla
- Un zoom que termina justo antes de un separador se sostiene hasta después: el alejamiento cortado parece un salto.
- Si la grabación cambia de vista justo antes del separador, congelar el último cuadro bueno.
- Zoom de pantalla: el tope de ~1.25× sigue siendo el default. Para leer listas o menús chicos se puede más (en el EP6,
  hasta ~1.75×) si es **un solo encuadre sostenido** por bloque, sin cortar texto y con el highlight completo adentro.

### Render y entrega
- Si Playwright dice que falta su Chromium (el sistema puede vaciar la caché), usar el Chrome instalado:
  `chromium.launch({ channel: "chrome" })`. No hace falta descargar nada.
- No copiar ni comprimir una grabación que OBS todavía está escribiendo: comprobar con `lsof` y que el tamaño no crezca.
