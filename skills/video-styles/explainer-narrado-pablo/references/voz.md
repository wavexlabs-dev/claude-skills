# Voz

## Voz de Pablo
La meta es que Pablo grabe. Mientras no pueda, voz IA.

## Voz IA (ElevenLabs, conector creative)
- Voz: **«Pablo - Energetic Mexican Spanish»**, `voice_id` `qKiF0EEU7wtRm1G2mLMh` (confirmar con `creative_list_voices` buscando "Pablo", idioma `es`). Pablo la eligió sobre "Diego".
- Modelo `eleven_v4`, `generations_count: 1`.
- Costo medido: ~1,150 créditos por un guion de ~185 palabras. **Cotizar y pedir permiso** antes de cada toma.
- Bajar el mp3 desde `creative_get_generations` (`full_res_url`) a `audio/`.
- Escribir números con letra ("ciento sesenta y siete") para que los lea bien.
- Pronunciación pendiente: dice "Clod" (Claude) y "Matleb" (Mathlib). Probar escribirlos fonéticamente o un diccionario de pronunciación antes de la próxima toma.

## Proceso
`scripts/prep_voz.py`: detecta silencios (−40 dB, ≥0.25 s), deja cada pausa en 0.24 s (≈0.2 s después de acelerar) y aplica `atempo=1.2`. 77 s crudos → ~58 s.
`scripts/transcribir.py`: Parakeet local (vía `npx hyperframes`), JSON estilo whisper con tiempo por palabra. La primera vez baja ~600 MB.
