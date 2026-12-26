# reel-editorial-pablo

Skill de Claude Code para hacer reels verticales (9:16) en el estilo editorial de Pablo Paredes: él habla a cámara y
su toma alterna con escenas de imagen y tipografía. El video se hace en código: una página HTML se renderiza cuadro
por cuadro a 1080×1920 y 30 fps, y ffmpeg la une con la voz, la música y los efectos.

![Dieciséis cuadros del reel "Jeep 94"](assets/ejemplo-jeep94/hoja_final.jpg)

*Cuadros del reel "Jeep 94" (64.8 s). Video de referencia: Muhammad Zulali. Foto de los dispositivos: Anthropic.*

**Versión actual:** v0.4 (17 nov 2026)

## Cuándo usarla

| Quieres | Skill |
|---|---|
| Un reel de Pablo a cámara con escenas editoriales, o un explainer animado con esta identidad | **Esta** |
| Un Short general con fuentes, en la identidad "Nocturno morado" | [`short-explicativo`](../short-explicativo/) |
| Un episodio de la serie «¿Es real o es hype?» | [`es-real-o-es-hype`](../es-real-o-es-hype/) |
| Un episodio largo de YouTube con su teaser | [`video-largo-y-teaser`](../video-largo-y-teaser/) |

Tiene dos formatos:

- **Cámara + escenas**, el principal. Ejemplo: [`assets/ejemplo-camara/resultado.mp4`](assets/ejemplo-camara/resultado.mp4).
- **Explainer sin cámara**, para pruebas y piezas sin toma. Ejemplo: [`assets/ejemplo-explainer/resultado.mp4`](assets/ejemplo-explainer/resultado.mp4).

## Instalación

```bash
git clone https://github.com/wavexlabs-dev/claude-skills.git ~/claude-skills
mkdir -p ~/.claude/skills
cp -R ~/claude-skills/skills/video-styles/reel-editorial-pablo ~/.claude/skills/
bash ~/.claude/skills/reel-editorial-pablo/scripts/setup.sh
```

El último comando revisa qué falta en la computadora. No instala nada.

| Necesitas | Para |
|---|---|
| ffmpeg y ffprobe | Extraer la toma, mezclar, unir y medir |
| Node.js y Google Chrome | Renderizar la página con `playwright-core`, que se instala en cada proyecto |
| Python 3 con numpy y Pillow | Mezcla, recortes y verificador |
| zsh | `toma.sh` y `armar.sh` (ya viene en Mac) |
| `mlx-whisper` | Transcribir con tiempos por palabra. Solo corre en Mac con Apple Silicon |
| Blender (opcional) | Escenas con objetos 3D, como `assets/ejemplo-3d/` |

## Uso

Abre Claude Code en la carpeta del video, con tus tomas adentro, y escribe:

```
/reel-editorial-pablo
```

Luego di de qué trata el reel, qué tomas usar, de dónde salen los datos y si lo quieres en 1080 o 4K.

### Qué pasa después

1. **Guion de escenas.** Claude transcribe, elige las tomas y arma una tabla con tiempo, texto, cámara, fondo y elemento de cada escena.
2. **Corte y voz.** Todo va a 1.2x, con unos 0.2 s entre frases y sin cortar palabras.
3. **Cuadros fijos.** Muestra la composición antes de animar.
4. **Página y render.** Construye las escenas en HTML y las renderiza.
5. **Sonido.** Mezcla voz, música y efectos. Solo suena un objeto que se ve y se mueve.
6. **Revisión.** Corre el verificador y un crítico a ciegas antes de enseñar cualquier versión.
7. **Entrega.** Sube la versión a la Sala de Revisión, una página privada donde Pablo deja notas por segundo.

### Qué decide Pablo

- El visto bueno a la tabla de escenas cuando hay algo que generar o pagar.
- Cualquier generación con IA. Se cotiza y se pide permiso antes.
- Los recursos especiales, como pixel art, 3D o gráficas de datos. Claude propone dos opciones por momento.
- El permiso de uso de fotos y videos de terceros.
- El sonido final. Claude mide la mezcla, pero no puede oírla.

## El estilo en corto

| Color | Hex | Uso |
|---|---|---|
| Ink | `#0A0A0F` | Fondo base y texto sobre claro |
| Blue | `#1D2DFF` | Fondo sólido o plano detrás de un recorte |
| Paper | `#F5F4EF` | Fondo claro y texto sobre oscuro |
| Orange | `#FF7A1A` | El acento: una palabra del titular o un golpe de fondo |
| Slate | `#9AA3B2` | Líneas secundarias |

- **Tipografía:** Space Grotesk en titulares e IBM Plex Mono en datos y créditos. Vienen en `assets/fuentes/`.
- **Cámara:** Pablo abre a pantalla completa y se le ve grande al menos la mitad del tiempo. Siempre va a color y nunca se le corta la cara.
- **Composición:** un fondo, un elemento principal y un bloque de texto por escena.
- **Fondos:** al menos cinco familias visuales por minuto, con un golpe naranja.
- **Subtítulos:** en todo el reel, desde la primera versión.

Para verlo con cuadros reales, abre [`assets/brand-guide/index.html`](assets/brand-guide/index.html) en el navegador.
Las reglas completas están en [`references/preferencias.md`](references/preferencias.md).

## Probar el motor sin una toma

El explainer trae todas sus imágenes y su música, así que sirve para comprobar la instalación:

```bash
S=~/.claude/skills/reel-editorial-pablo
cp -R $S/assets/ejemplo-explainer ~/prueba-reel && cd ~/prueba-reel
cp $S/scripts/render.mjs . && npm i playwright-core
node render.mjs 0 5.8 26                       # tres cuadros sueltos, en out/
python3 $S/scripts/mezcla.py mezcla.json       # mezcla de audio, en out/mix.wav
```

Para sacar el video completo, que tarda unos minutos:

```bash
node render.mjs                                # todos los cuadros, en frames/
$S/scripts/armar.sh out/mix.wav out/prueba.mp4
```

Los otros ejemplos no corren solos, porque sus tomas o imágenes no están en el repo. Sirven como plantilla de código.

## Verificador

```bash
python3 $S/scripts/verificar.py --html index.html --voz out/voz.wav --video out/reel-v1.mp4
```

Se corre desde la carpeta del proyecto y termina en PASA o NO PASA. Mide:

- la apertura y el tiempo con Pablo grande;
- la variedad de fondos;
- el hueco entre titular y elemento, y cuánto tiempo se puede leer el titular;
- las palabras repetidas en la voz;
- el volumen (−14 ± 1 LUFS, con pico de −2 dBFS o menos).

La página tiene que exponer `window.render(t)` y `window.ESTADO(t)`. El contrato está al inicio de
[`scripts/verificar.mjs`](scripts/verificar.mjs), y `assets/ejemplo-jeep94/index.html` es un modelo.

## Qué hay en la carpeta

```
SKILL.md        Lo que lee Claude: flujo completo y reglas que no se rompen
references/     Preferencias, identidad, cámara, fondos, recursos, sonido, revisión y aprendizajes
scripts/        Toma, encuadre, render, mezcla, armado, verificador y actualización
assets/
  brand-guide/        Guía visual con cuadros reales
  ejemplo-jeep94/     El reel final de referencia: código, guion y bitácora
  ejemplo-camara/     Formato con cámara
  ejemplo-explainer/  Formato sin cámara; corre completo
  ejemplo-3d/         Un objeto real modelado en Blender dentro de un reel
  modulos/            Pixel art y subtítulos reutilizables
  fuentes/ texturas/ sonidos/ audio/
  sala-revision/      Código de la Sala de Revisión
```

## Actualizar

```bash
node ~/.claude/skills/reel-editorial-pablo/scripts/actualizar_estilos.js check
node ~/.claude/skills/reel-editorial-pablo/scripts/actualizar_estilos.js apply
```

`check` avisa si hay una versión nueva sin cambiar lo instalado. `apply` actualiza este estilo y también instala o
actualiza los demás de `video-styles`. Si modificaste un estilo en tu computadora, lo deja como está.

## Cambiar una regla

Cada corrección de estilo va en `references/preferencias.md` y en el archivo de detalle que le toca. Si cambia cómo se
ve, actualiza también `assets/brand-guide/`. Lo que está probado y lo que falta por aprobar está al final de
[`SKILL.md`](SKILL.md).

## Créditos

Space Grotesk e IBM Plex Mono se distribuyen con licencia OFL, incluida en `assets/fuentes/`. Las fotos y videos de
terceros que aparecen en los ejemplos son de sus autores; confirma el permiso antes de reutilizarlos.
