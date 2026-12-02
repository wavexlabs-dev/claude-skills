---
name: video-short-windows
description: "video-short skill was patched to run on Pablo's Windows PC; ffmpeg path and what to re-patch after updating the skill"
metadata:
  node_type: memory
  type: project
  originSessionId: 2f3fe2b8-40da-4890-ae1f-28b00297859c
  modified: 2026-11-27T18:27:47.016Z
---

On 2026-11-18 video-short (from wavexlabs-dev/claude-skills, Mac-oriented) was installed on Pablo's Windows 11 PC and patched in `~/.claude/skills/video-short/scripts/`: `common.py` defines `NPX = shutil.which("npx")` (subprocess can't find npx.cmd by bare name) used by render/capture/transcribe; `py` finds the venv python in `Scripts/python.exe`; `setup.sh` accepts `python`; `cut.py` uses `-/filter_complex` (ffmpeg 9 removed `-filter_complex_script`); `py` exports `PYTHONUTF8=1` (without it Parakeet's Spanish transcript is read as cp1252 and accents turn into "Ã‰l"/"mÃ¡s" mojibake — transcripts made before that fix need repairing with `.encode('cp1252').decode('utf-8')`). Unpatched originals: `C:\Users\Pablo\claude-skills\`.

ffmpeg 9.0.2 and yt-dlp came from winget; if a shell lacks them, prepend `C:\Users\Pablo\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin` to PATH.

Also: `py` prepends the winget ffmpeg to PATH when ffmpeg isn't found (video-short and es-real-o-es-hype).

**es-real-o-es-hype** (installed 2026-11-18 from the same repo; its `motor/scripts/` is an unpatched copy of video-short): after updating it, copy the patched `build.py capture.py common.py cut.py py render.py setup.sh transcribe.py` from video-short into `motor/scripts/`, and in `scripts/{apertura,mezcla_final,tira_cortes,copia_ligera}.sh` replace `python3` with `python` and add after `set -euo pipefail` the ffmpeg PATH guard + `export PYTHONUTF8=1` + `python() { command python "$@" | tr -d '\015'; }` (Windows python prints CRLF, which put `\r` in filenames). In `copia_ligera.sh` use `-f null -` instead of `/dev/null`. Convert `caja_*.sh` to LF (git autocrlf=true checks them out CRLF and they run on the Linux 4K box). Edit those files with a Python script, not sed: Git Bash eats `\r` escapes.

Since 2026-11-18 the repo keeps the video formats in `skills/video-styles/` (es-real-o-es-hype, short-explicativo, reel-editorial-pablo). short-explicativo gets the same patches (its delivery script is `entrega.sh`); the scratchpad script `patch_style.py` did both. reel-editorial-pablo was ported on 2026-11-18 (local only, not pushed): new `scripts/transcribir.py` (Parakeet via `npx hyperframes transcribe`, writes whisper-format JSON/TXT) used by piezas.py and verificar.py when `mlx_whisper` is missing; armar.sh/toma.sh shebang zsh→bash + ffmpeg guard; an ffmpeg-PATH guard at the top of mezcla/piezas/revisar/verificar/transcribir.py; setup.sh rewritten for Windows/Mac; SKILL.md says use `python`, not `python3`, on Windows; all files LF; numpy+pillow installed in system Python 3.13 (`pip --user`). Every script was tested on this PC. Chrome works with Playwright `channel: 'chrome'`. The ejemplo-3d page can't run anywhere because `tl.js` isn't shipped, and clip_giro.py uses a Mac Blender path. Old installed copy backed up in `C:\Users\Pablo\claude-skills-respaldo\`.

**Why:** reinstalling/updating the skill from the repo overwrites these patches and the scripts break on Windows again.
**How to apply:** after any update of video-short, re-apply the four patches. Related: [[flujo-shorts-pablo]].

**Local additions (2026-11-27, not in the repo):**
- `episodio.md`, the Shorts-from-episode mode (see [[shorts-desde-episodio]]).
- `scripts/fuente_episodio.py`.
- A new SKILL.md description and a «Default for Pablo» paragraph.
- A `fuente_episodio` line in reference.md.

Copies are in `C:\Users\Pablo\claude-skills-respaldo\video-short-episodio\`. Restore them after any update of video-short.
