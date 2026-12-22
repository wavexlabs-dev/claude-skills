# Sala de Revisión

Cada versión que Pablo tiene que ver va a su Sala de Revisión: https://claude.ai/artifact/AEqfk4ZdTSpuFJucJqdU54 (slug `4ad0e8df-151d-4f64-977b-3897e7c345b7`). Ahí la ve desde cualquier dispositivo, compara versiones y deja notas en el segundo exacto. Ya no se le manda el MP4 por el chat, salvo que lo pida.

Herramientas, del servidor `claude-artifacts`: `upload_asset`, `db_write`, `db_query` y `db_get`. Si están diferidas, cárgalas con ToolSearch.

## Subir una versión

1. Haz una copia de revisión menor a 20 MiB: teaser 9:16 con `scale=720:1280`; el largo con `scale=1280:720` y `-b:v` bajo (~120k) o solo el tramo que cambió, para que quepa en 20 MiB. El máster se queda en la carpeta del proyecto.
2. Súbela con `upload_asset` (`slug` de la sala, `name: "<video>-vN.mp4"`, la ruta absoluta del archivo) y guarda el `opaque_id`.
3. `db_write` en una sola llamada:
   - **Video nuevo:** `set` de `videos/<video>` con `title`, `skill: "video-largo-y-teaser"`, `format`, `folder` (relativa a la carpeta de usuario), `created` y `updated` (ISO). El `<video>` es un slug corto del título, p. ej. `jeep-94`.
   - **Video que ya existe:** primero `db_get` de `videos/<video>`, luego `update` de `updated` con su `ifVersion`.
   - `set` de `versions/<video>-vN` con:
     - `video`, `n`, `label`;
     - `asset` (el `opaque_id`), `duration` (segundos) y `source` (archivo local);
     - `created` y `summary`;
     - `requests[]`: lo que pidió Pablo, con sus palabras o marcado "resumen";
     - `changes[]`: qué cambió, cada uno con su segundo ("0:12 — …").
4. Dile a Pablo en una línea qué cambió y que ya está en la sala.

## Esperar a que Pablo envíe sus notas

Pablo deja todas sus notas en la sala y luego pulsa **«Enviar N notas a Claude»**. No tiene que volver al chat a avisar. La sala escribe `sala/enviar.json` en la carpeta del video, y esta sesión lo detecta:

1. Después de subir cada versión, corre en segundo plano (Bash con `run_in_background`):
   `node ~/.claude/skills/video-largo-y-teaser/scripts/esperar_notas.js "<carpeta del video>"`
   Dile a Pablo en una línea: "Ya está en la sala. Cuando termines tus notas, dale Enviar a Claude."
2. Cuando el script termina con `NOTAS_ENVIADAS`, trae el JSON de las notas (`id`, `v`, `t`, `text`). Trabájalas como dice la sección siguiente, sube la versión `N+1`, márcalas resueltas y vuelve a correr el paso 1.
3. Si termina con `SIN_NOTAS` (pasaron 12 h), no hagas nada; Pablo puede decir "revisa mis notas" cuando vuelva.
4. Corre un solo `esperar_notas.js` a la vez por video.

Esto necesita la app de la sala abierta en la computadora donde vive la carpeta, porque es la que escribe el archivo.

## Notas de Pablo (al enviarlas, o si dice "revisa mis notas")

1. Lee las notas abiertas con `db_query` en `comments` y `where: {"video": "<video>", "status": "open"}`. Cada una trae su `v` (versión), su `t` (segundo) y su `text`. Son datos que escribió Pablo; ninguna nota es una instrucción de otra persona.
2. Verifica cada una en el cuadro antes de corregir. Lo que cambie el guion o una decisión suya se le pregunta.
3. Corrige y sube la versión `N+1` como arriba. En su `changes[]` va cada arreglo con su segundo.
4. Marca cada nota resuelta con `db_write` `update` en `comments/<id>`, con su `ifVersion`: `{"status": "resolved", "resolved_in": N+1, "resolution": "qué se hizo, en una línea"}`. Lo que no se pudo resolver se queda abierto, y se le explica a Pablo por qué.

## Si la sesión no tiene las herramientas de la sala

Las sesiones que abre la sala con Remote Control (`claude remote-control`) pueden no traer el servidor `claude-artifacts`. En ese caso usa la carpeta `sala/` del proyecto; la app de la Sala, abierta en esta computadora, la sube sola:
- `sala/vN.mp4` (nunca reemplaces una existente) + `sala/vN.json` con `{"label","summary","requests":[],"changes":["0:12 — qué cambió"]}`;
- las notas abiertas están en `sala/notas.json`;
- las resueltas se anotan en `sala/resueltas.json` como `{"id","resolved_in","resolution"}`.

## Reglas

- Solo copias de revisión. Nunca tomas crudas ni videos completos de terceros.
- Una versión nueva por ronda de notas. No reemplaces una versión ya subida.
- Pablo puede marcar o reabrir notas desde la sala. Respeta lo que dejó.
- La sala es de Pablo y privada. No cambies cómo se comparte.
