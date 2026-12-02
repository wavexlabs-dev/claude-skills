---
name: pantalla-estatica-alternar
description: "Long episodes - balance screen-share vs camera; screen while he demonstrates/looks at it, zoom on static screens, camera when he talks to the lens or shows the phone"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 78b3da4c-b246-4b6e-9b38-c1b07d28f4de
  modified: 2026-12-01T04:23:53.300Z
---

Balance between screen-share and camera in long episodes (video-largo-y-teaser). Two corrections on EP4 (2026-11-30):
1. V3: too much static screen. "No puedes dejar una pantalla fija de screen share tanto tiempo cuando no hay nada compartiéndose."
2. V4 (camera by default, screen only on measured changes): overcorrected. "Te fuiste al extremo… salgo demasiado en cámara… no se entiende porque no se ve la pantalla." Example: Wapissimo setup (read-only vs read/write) explained while it happened on screen, shown on camera.

**Why:** the viewer needs to see what he is doing when he demonstrates; a frozen text-heavy screen is tedious.

**How to apply:**
- Screen when something changes on it, when he looks down at it (gaze ≥ ~45 % of the sentence), or when he points at it ("aquí", "del lado izquierdo", "en pantalla") while looking at it.
- Camera when he talks to the lens or holds the phone up.
- A static screen gets movement instead of cutting away: zoom to the region that changes or that he names (e.g. "lado izquierdo"), smooth 0.6 s moves.
- Break screen runs > ~30 s with a camera beat only where he looks at the lens.
- Review the whole cut frame by frame before sending: he won't review 10 more minutes to find the same issue again.

Overrides the "face only when looking at the lens" rule ([[reels-mirada-pausas-puntos]]) only for long static screens.
