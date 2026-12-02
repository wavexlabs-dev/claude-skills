---
name: reels-mirada-pausas-puntos
description: "Pablo's reel review notes — face only when he looks at camera, tight pauses, periods in captions, horizontal source without side bars"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2f3fe2b8-40da-4890-ae1f-28b00297859c
  modified: 2026-11-24T04:04:45.214Z
---

Notes Pablo gave on the C0884 reel (2026-11-18), to apply on every reel:

1. **Gaze:** show his face only where he looks at the lens. He reads in long stretches (eyes down); pick takes looking forward and cover the looking-down stretches with full-screen b-roll/graphics. Check with a sheet of eye crops every 0.5 s of the raw take before planning scenes. **Applies to long YouTube episodes too** (EP3 note, 2026-11-23: "me pones hablando hacia abajo"): any camera block where he looks down (even ~1 s glances are noticeable) goes to the screen layer (full screen + bubble). Measure it automatically: MediaPipe FaceLandmarker blendshape eyeLookDown on the face crop at 4 fps (median 1 s, blinks out) — threshold 0.33 calibrated on his set (pitch is useless). EP3 script: `_edicion/mirada.py` + `ve_abajo()` in `render_bruto.py`.
2. **Pauses:** cut real silences inside kept takes (ffmpeg `silencedetect=n=-38dB:d=0.25`), leaving ~0.14 s. Word-gap timing alone misses most of them.
3. **Captions read as real sentences**: final punctuation (. ? !) kept (build.py patched), a capital letter on the first word of every sentence, opening ¿ on questions. Parakeet often writes a comma where a sentence ends ("últimamente, cada…") — read the whole caption list before rendering and fix sentence breaks by hand. He repeated this note after v5.
5. **Never pad or shift an AI clip with black bars** to clear safe zones (v5 centauro had a black band on top and looked cut). Shrink it over a background made from its own empty area (e.g. a starfield crop) with feathered edges instead.
4. **He records horizontal on purpose** so vertical crops have room: never leave black side bars in the split speaker panel. Use a square proxy from the 4K (crop 2160x2160 around the face, scale 1920x1920, lanczos, crf 12) instead of a 9:16 proxy.

**Why:** he asked for each of these after watching v3.
**How to apply:** plan from these by default; related [[flujo-shorts-pablo]], [[reels-siempre-1-2x]], [[video-short-windows]] (re-transcription of the cut file is noisy on Windows — map the raw transcript's words onto the cut timeline for captions).
