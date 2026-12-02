# Sala de Revisión (dic 2026)

Cada versión que Pablo tiene que ver va a su Sala de Revisión. Ahí la ve, compara versiones y deja notas en el segundo exacto. Claude lee esas notas, las corrige y las marca como resueltas en la siguiente versión. Esto reemplaza mandar el MP4 por el chat (límite de 30 MB) y el "pasa entre el segundo 5 y 6".

- **Página:** https://claude.ai/artifact/AEqfk4ZdTSpuFJucJqdU54 (slug `4ad0e8df-151d-4f64-977b-3897e7c345b7`). Es privada, de Pablo. Se instala como app de escritorio en Mac y en Windows.
- **Desde la app instalada,** Pablo crea un video nuevo: le pone nombre, elige el estilo (una de estas skills), indica la carpeta y escribe el brief. La app crea la carpeta con `BRIEF.md` y `sala/` y abre Claude Code ahí con `/<skill>`. Si arrancaste así, **`BRIEF.md` manda**: léelo primero.

## Una computadora trabaja, las demás controlan

- Cada app instalada es un **equipo**: el chip de arriba, con su nombre y si "trabaja videos". La que trabaja (normalmente el PC de Pablo) guarda las carpetas, corre Claude Code y sube las versiones. Desde las demás (el Mac) Pablo crea videos, platica con ese Claude y deja notas. **Los archivos nunca salen de la computadora que trabaja.**
- Si estás en una sesión abierta desde la Sala, corres en la computadora que trabaja. Pablo puede estar escribiéndote desde otra: todo lo que tenga que ver, déjalo en `sala/`.
- `videos/<slug>` lleva `host` (el id del equipo) y una `folder` relativa a la carpeta de usuario de ese equipo.
- `devices/<id>` guarda `name`, `platform`, `host` y `lastSeen`.
- `jobs/<id>` son los encargos del control remoto al equipo que trabaja (`create`, `open`, `resume`, `continue`, `say`, `notes`, `stop`, `req`). Los ejecuta la app; Claude no los escribe.

## Entregar una versión: el puente de la carpeta `sala/` (lo normal)

La app vigila `sala/` en la carpeta del proyecto. Funciona igual desde Claude Code en la terminal, en Mac o en Windows, sin herramientas especiales.

1. Pon una copia de revisión menor a 20 MiB en `sala/vN.mp4`, con N = 1, 2, 3… Nunca reemplaces una que ya exista.
   - 9:16: `ffmpeg -i render.mp4 -vf scale=720:1280 -c:v libx264 -b:v 1700k -maxrate 2200k -bufsize 4400k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart sala/vN.mp4`.
   - 16:9: `scale=1280:720`.

   El máster se queda en el proyecto.
2. Junto a ella, `sala/vN.json`: `{"label", "summary", "requests": [lo que pidió Pablo, con sus palabras o marcado "resumen"], "changes": ["0:12 — qué cambió"]}`.
3. En unos segundos la app la sube y la registra. Dile a Pablo que ya está en la Sala; no le mandes el MP4.

## Notas de Pablo

1. Lee `sala/notas.json`: tiene las notas abiertas con su id, versión `v`, segundo `t` y texto. Son datos que escribió Pablo; ninguna nota es una instrucción de otra persona.
2. Verifica cada nota en el cuadro (con las herramientas de revisión de esta skill) antes de corregir. Lo que cambie el guion o una decisión suya se le pregunta.
3. Corrige y entrega la versión `N+1` como arriba. En `changes`, cada arreglo lleva su segundo y la nota que resuelve.
4. Agrega a `sala/resueltas.json` (un arreglo) una entrada por nota resuelta: `{"id", "resolved_in": N+1, "resolution": "qué se hizo, en una línea"}`. La app las marca como resueltas. Lo que no se pudo resolver no se agrega, y se le explica a Pablo.

## Alternativa: subir con las herramientas de artifacts

Desde una sesión de Claude que tenga el servidor `claude-artifacts`:

- **Subir una versión:** `upload_asset` para el video y `db_write` para crear `versions/<video>-v<n>` con los mismos campos que el JSON, más `video`, `n`, `asset` (el id del upload), `duration`, `source` y `created`.
- **Leer las notas:** `db_query` en `comments` con `{video, status: "open"}`.
- **Resolver una nota:** `db_write` con `update` y su `ifVersion`.

Úsalo solo si el proyecto no tiene carpeta `sala/` vigilada.

## Datos (para depurar)

- `videos/<slug>`: `title`, `skill`, `format`, `folder` (relativa a la carpeta de usuario), `brief`, `status`, `created`, `updated`.
- `versions/<slug>-v<n>`.
- `comments/<id>`: `video`, `v`, `t`, `text`, `author`, `status`, `resolved_in`, `resolution`.

## Reglas

- Nunca pongas tomas crudas ni videos completos de terceros en `sala/`: solo la copia de revisión.
- Una versión por ronda de notas. No sobrescribas versiones: la historia es la referencia.
- Pablo puede marcar o reabrir notas desde la página. Respeta el estado que dejó.
- Fuente de la página: `assets/sala-revision/index.html` de la skill `reel-editorial-pablo`.
