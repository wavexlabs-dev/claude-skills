# Estilo nuevo: explainer narrado (propuesta v0.1 · 21 nov 2026)

Base: análisis de @saasflash (19 nov 2026). De ahí tomamos **la lógica narrativa**, no su look ni sus chistes.
Decisiones de Pablo (21 nov 2026): sin cara · su voz grabada · reel de 55–65 s primero (carrusel después) · identidad Editorial B2 · skill nueva aparte.

## 1. Qué es

Un reel 9:16 de 55 a 65 s **sin Pablo a cámara**: narra con su voz grabada y la pantalla es animación en B2.
Una sola historia real con "carnita" (personaje + conflicto + cambio), explicada con **una analogía cotidiana** que sostiene toda la pieza.

Diferencia con lo que ya existe:
| | Reel editorial (A) | Explainer B viejo | **Explainer narrado (nuevo)** |
|---|---|---|---|
| Cara | Sí, ≥50 % | No | No |
| Voz | Pablo a cámara | Ninguna | Pablo, grabada aparte |
| Motor narrativo | Lo que cuenta Pablo | Tipografía | **Analogía + dato + giro** |
| Ritmo visual | Cambio con la idea | Escenas de 3–6 s | **Cambio cada 2–4 s** |

## 2. Por qué esta vez no se va a sentir plano

Pablo rechazó el "video de puro motion sin él" ("se siente muy plano"). Ese explainer no tenía voz y solo tenía tipografía. Para el nuevo hay tres contrapesos, que son reglas:
1. **Su voz manda.** Grabada, a 1.2x, limpiada en Adobe Podcast, con ~0.2 s entre frases. Las palabras del titular entran cuando las dice.
2. **La analogía es un personaje visual que evoluciona.** El mismo objeto (el plato, la carpeta, la onda) aparece en el beat 3 y vuelve transformado en el giro. Da continuidad a la pieza en lugar de escenas sueltas.
3. **Nada quieto más de 2–4 s**: otra pieza, un detalle, una cifra que llega, una línea que se escribe. Al menos 5 familias de fondo en 60 s, con un golpe naranja, y 2 recursos especiales (pixel art, figura Hairline, motion graphic de datos, terminal simulada).

## 3. Estructura (5 beats, tiempos ya a 1.2x)

| Beat | Tiempo | Qué pasa | En pantalla |
|---|---|---|---|
| 1 · Gancho | 0–3 s | Afirmación contraintuitiva, número imposible o personaje en conflicto. Cabe en una frase. | Titular gigante completo desde el cuadro 1 (es la portada) |
| 2 · Contexto | 3–10 s | Quién, cuándo, por qué ahora. Una frase. | Fuente real: titular de prensa, tuit, captura (B/N, con crédito) |
| 3 · Analogía | 10–28 s | "Es como…". El payoff visual llega antes del segundo 10. | El objeto-analogía nace aquí (recurso especial 1) |
| 4 · Evidencia | 28–48 s | 1–2 cifras con fecha y fuente; timeline o antes/después. | Motion graphic de datos; cifras completas en su golpe |
| 5 · Giro + cierre | 48–60 s | "Entonces…": la implicación. Cierra con una pregunta que divide o con "parte 2". | El objeto-analogía regresa transformado; pregunta final en Paper u Orange |

## 4. Reglas que trae de SaaSFlash (adaptadas)

- **Un número le gana a cinco adjetivos.** Cada pieza tiene una cifra protagonista.
- **Una analogía por pieza** y **un chiste visual por beat como mucho**. Nada de memes ni de caricaturas de personas reales: en B2 el chiste es un recorte B/N con una palabra gigante, o un objeto que hace algo absurdo.
- **Serie, no pieza suelta:** si el tema tiene carnita, se planean 2–3 ángulos (noticia → explainer → giro).
- **Registro en español mexicano, no traducción:** frases de 6–10 palabras, ironía ligera, nada de "bro" forzado.
- **Caption:** 1–2 frases que agregan un ángulo que el video no dice, más keywords entre corchetes. Sin hashtags. El link va en bio o en el primer comentario.

## 5. Reglas de verdad (lo que SaaSFlash hace mal y nosotros no)

- **Hoja de hechos obligatoria:** cada frase y cifra en pantalla junto a su frase de origen. Lo que no está ahí no entra.
- Nunca decir "superó" sin decir **con cuántos datos de cada lado**.
- **Dos estudios no se funden en uno**: si son trabajos distintos, el guion lo dice.
- Si una cifra no se pudo verificar, se marca "[sin verificar]" y se cambia o se quita antes de grabar.
- El caption no puede prometer más que lo que el video prueba.

## 6. Flujo propuesto

1. Pablo trae la idea: un post viral de X con historia real.
2. Hoja de hechos + guion de 5 beats → Pablo lo aprueba.
3. Pablo graba el guion leído (voz limpia aparte si puede). Corte con pausas a ~0.2 s, 1.2x, Adobe Podcast.
4. Tabla de escenas sobre la voz: tiempo · frase · fondo · elemento · titular · movimiento · recurso especial. Cuadro fijo por escena antes de animar.
5. Render en código (mismo motor del reel editorial: HTML puro en función de `t`, Playwright, FFmpeg).
6. Sonido: música + solo suena lo que tiene cuerpo. −13 LUFS.
7. Verificador adaptado (sin reglas de cámara; con ritmo de 2–4 s y la analogía en pantalla) + crítico a ciegas antes de que Pablo vea nada.

## 7. Lo que hereda del reel editorial (se copia a la skill nueva)

Identidad B2 completa (paleta, Space Grotesk, Plex Mono, marco, zonas, rechazos), sistema de fondos F1–F20, recursos R1–R11, motor de render, mezcla, revisión.
**No hereda:** layouts de cámara, "Pablo grande ≥50 %", abrir a pantalla completa con Pablo.

## 8. Pendiente de decidir

- Nombre de la skill.
- Tema del piloto.
- Subtítulos: propuesta = el titular cinético hace de subtítulo; píldora Ink solo en escenas sin titular (recursos especiales a pantalla completa).
