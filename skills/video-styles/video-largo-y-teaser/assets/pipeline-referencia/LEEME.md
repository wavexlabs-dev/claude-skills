# Pipeline de referencia (ejemplo de otra persona)

Es el código real del EP1 de "Mi Muse y Yo" (nov 2026). Sirve para ver **cómo** se resolvió cada paso, no para
copiar su look. Antes de reutilizar un archivo:

- **Colores y fuentes** (p. ej. `0x0b0a12`, morados, Inter Tight / JetBrains Mono en `escenas/`) → cambiarlos por los
  tokens de la marca de la persona (su skill de marca o `assets/plantilla-marca/assets/tokens.ts`).
- **Textos** ("Mi Muse y Yo", "Episodio 1", "Link en bio", títulos de capítulo) → los de la persona.
- **Personaje** (Cody, mapas `CODY = {...}`, `personaje/`) → solo si la persona tiene uno; si no, quitar esas ramas.
- **Encuadres y mezcla** (`CERRADO` 1.2×, columna x ≤ 600, −4/+5 dB) → preferencias del ejemplo; usar las de la marca.
- **Notas "de Pablo"** en comentarios → decisiones de ese dueño, no reglas.
- **Rutas, nombres de clip y tiempos** → fijos al proyecto original; adaptarlos.
- **Privacidad** (`blur.py`, `privacy_check.py`) → los patrones son ejemplos genéricos; poner los de la persona.

## `ep4/`: el pipeline del EP4 (dic 2026)
Es la versión más reciente y la que conviene copiar como base. Corrige los problemas de cámara ↔ pantalla, zoom,
privacidad y voz que se listan en `references/reglas-aprendidas.md` (sección EP3/EP4).
- `oraciones.py` + `guion.py`: transcripción → oraciones → guion con cortes marcados (`cortes_guion.json`).
- `mirada.py`: hacia dónde mira la persona en cada oración (lente o abajo).
- `actividad_bbox.py`: qué fracción de la pantalla cambia cada medio segundo y dónde (para elegir capa y zoom).
- `render_bruto.py`: bloques, sincronía y palabras (lo importa `final.py`).
- `final.py`: plan de capas A/P/X, zoom, difuminado de privacidad (`TAPAR`), píldora, rótulos, módulos, mezcla y master.
- `mapa_voz.py`: pasa la voz mejorada (Adobe) a un corte nuevo por pedazos, con fundidos de 3 ms.
- `render_v10.sh`: el orden de las fases de un render completo.
- `thumb.html` + `render_thumb.mjs`: miniatura (base generada + título + ícono + píldora) → JPG 1280×720 y prueba a 320 px.
Las zonas de `TAPAR`, los encuadres y las rutas son del EP4: cambiarlos.
