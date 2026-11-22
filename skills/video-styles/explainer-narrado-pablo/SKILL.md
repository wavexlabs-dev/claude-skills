---
name: explainer-narrado-pablo
description: Estilo «explainer narrado» de Pablo Paredes — reel 9:16 de 55–65 s sin cara, narrado (voz de Pablo o, mientras no la graba, la voz IA «Pablo - Energetic Mexican Spanish» de ElevenLabs), al estilo de SaaSFlash: footage real y documentos fuente la mayor parte del tiempo, una ola naranja que "etiqueta" el footage, transiciones por objeto (encoger, crecer, romper en fichas, clic), muy poco texto en pantalla, datos reales animados y subtítulo de una sola palabra; hecho en código (HTML renderizado cuadro por cuadro con Playwright) con la paleta B2 (Ink, Paper, naranja; Space Grotesk / IBM Plex Mono). This skill should be used whenever Pablo asks for an explainer narrado, a faceless explainer reel, "un video como SaaSFlash", "como el de Riemann", a voice-over explainer of an AI/science news story with B-roll, or wants a news story or paper turned into a narrated vertical video with real footage and sources on screen. For reels where Pablo talks to camera use reel-editorial-pablo; for the Nocturno morado Shorts use short-explicativo.
---

# Explainer narrado de Pablo (v0.1 · 22 nov 2026)

Reel vertical 1080×1920, 30 fps, 55–65 s, **sin cara**: una voz cuenta una noticia o idea y la imagen la **muestra** con footage real, los documentos fuente y datos animados. Se escribe como una página HTML que se dibuja en función del tiempo (`window.render(t)`) y se renderiza cuadro por cuadro.

Referencia de estilo: un reel de SaaSFlash analizado cuadro por cuadro en `assets/referencia-saasflash/ANALISIS-SAASFLASH.md` (con hojas de contacto). Ejemplo hecho con esta skill: `assets/ejemplo-riemann/` (ver `resultado.mp4` y `hoja.jpg`).

Estado: un piloto (Riemann v3). Pablo: "mejoró bastante". El crítico ciego le dio 6/10 contra la referencia antes de las últimas correcciones. Lo pendiente está al final.

## Antes de empezar
1. Leer `references/aprendizajes.md` completo: son las reglas que salieron de la v1→v3 y lo que Pablo rechazó.
2. Ver la referencia (`assets/referencia-saasflash/hoja0–4.jpg` y el análisis) **antes de diseñar**. Si Pablo trae otra referencia, bajarla y verla cuadro por cuadro primero (`references/flujo.md`, paso 0).
3. Esta skill es autocontenida. Pide ffmpeg, node, python (con PyMuPDF para PDFs), yt-dlp, Google Chrome y `npm i playwright-core` en la carpeta del proyecto.
4. **Cualquier generación con IA (voz, imagen, video, música) se cotiza y se pide permiso antes.** La petición de Pablo es el sí para lo que pidió; nada más.
5. **Nunca inventar números.** Cada cifra en voz o pantalla sale de una hoja de hechos con su fuente; de preferencia la fuente primaria (`references/verdad.md`).

## Flujo (detalle en `references/flujo.md`)
1. **Hoja de hechos** con fuente por frase. Verificar contra la fuente primaria antes de grabar la voz.
2. **Guion de ~55–60 s** (≈180 palabras) en 5 beats: gancho · contexto · analogía · evidencia · giro + cierre con pregunta.
3. **Voz**: la de Pablo, o la IA (`references/voz.md`). `scripts/prep_voz.py` deja pausas de 0.24 s y acelera a 1.2x. Transcribir con `scripts/transcribir.py` para tener cada palabra con su tiempo.
4. **Plan de visuales por beat**: para cada momento, de dónde sale la imagen — footage (YouTube, stock, IA cotizada), documento fuente, captura de página, o dato real calculado en código. Meta: **footage real ≥ 50 % del tiempo**.
5. **Bajar y preparar material** (`references/fuentes-footage.md`): yt-dlp, PDFs → PNG, capturas con `scripts/capturar.mjs`, clips → secuencias de JPG recortadas a 9:16.
6. **Construir la página** partiendo de `assets/ejemplo-riemann/index.html` (motor y piezas en `references/motor.md`).
7. **Revisar**: cuadros sueltos (`node render.mjs --html index.html 1.8 3.5 …`), hoja de contacto, y un **crítico ciego** que compare contra la referencia (`references/revision.md`).
8. **Mezcla**: `python scripts/mezcla.py mezcla.json` (voz 10 dB sobre la música, solo suena lo que tiene cuerpo, ≈ −14 LUFS).
9. **Render y entrega**: `node render.mjs --html index.html` → ffmpeg con la mezcla → copia ligera de 3 Mbps para el chat. Entregar en la carpeta local del proyecto.

## Las reglas que más pesan
- **Mostrar la cosa misma**, no una abstracción: el paper, la nota del autor, el comunicado, el código real, el footage del tema.
- **Texto en pantalla solo para un número o una idea** (6–8 momentos en 60 s). Nunca repetir la voz como titular.
- **Transiciones por objeto**, sin cortinas: lo que sale se convierte en lo que entra.
- **Algo se mueve siempre**; cada "mundo" dura 3–8 s con cámara viva por dentro.
- **Subtítulo de una palabra**, chico, en caja Ink; se baja a y=1700 sobre documentos.
- **El sello**: ola naranja que barre el footage y deja cajas de detección con etiqueta.
- **Naranja y azul, los dos**: azul = lo que espera/se estima/la fuente; naranja = lo comprobado/lo que resuelve (`references/motor.md`).
- **Memes sí, personas desconocidas no**: el momento de humor es un meme reconocible que ilustra la frase que se dice y lleva etiqueta (como el de Math Lady en el piloto). Nunca una cara cualquiera hablando con otra voz.

## Pendiente / no probado
- Footage real fue ~15 % en la v3 (meta ≥ 50 %): faltan fuentes de ambiente (stock, IA cotizada).
- Varios cortes siguen secos (24, 29, 40, 55 s en el piloto).
- La voz IA pronuncia "Clod" y "Matleb": falta diccionario de pronunciación.
- No probado: formato carrusel, voz grabada por Pablo, música propia de este estilo.
