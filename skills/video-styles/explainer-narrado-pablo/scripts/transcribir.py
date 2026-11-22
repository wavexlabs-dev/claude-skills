"""Transcripción por palabra con Parakeet (local, vía HyperFrames): el reemplazo de mlx_whisper en Windows y Linux.
Escribe en el formato de whisper para que piezas.py y verificar.py lo lean igual:
  DIR/<nombre>.json  {"text", "segments": [{"start", "end", "text", "words": [{"word", "start", "end"}]}]}
  DIR/<nombre>.txt   el texto corrido
Uso:  python transcribir.py <audio_o_video> [--output-dir DIR]
Parakeet, a diferencia de whisper, conserva titubeos y repeticiones ("de ahí… de ahí"), que es lo que hay que encontrar.
La primera vez descarga el modelo (~600 MB) con: npx -y hyperframes@0.8.169 transcribe --help"""
import os as _o, shutil as _s   # parche Windows: ffmpeg de winget si no está en PATH
_W = r'C:\Users\Pablo\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin'
if not _s.which('ffmpeg') and _o.path.isdir(_W): _o.environ['PATH'] = _W + _o.pathsep + _o.environ['PATH']
import argparse, json, os, shutil, subprocess, sys, tempfile

HF = "hyperframes@0.8.169"


def parakeet(path):
    npx = shutil.which("npx") or shutil.which("npx.cmd")   # en Windows subprocess no encuentra npx.cmd por nombre
    if not npx:
        sys.exit("falta Node.js (npx)")
    with tempfile.TemporaryDirectory() as tmp:
        p = subprocess.run([npx, "-y", HF, "transcribe", os.path.abspath(path), "--engine", "parakeet", "--json", "-d", tmp],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if p.returncode:
            sys.exit("falló la transcripción:\n" + (p.stdout + p.stderr)[-800:])
        words = json.load(open(json.loads(p.stdout)["transcriptPath"], encoding="utf-8"))
    return [{"word": " " + w["text"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3)} for w in words if w["text"].strip()]


def segmentos(words, gap=0.5):
    segs, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if nxt is None or nxt["start"] - w["end"] >= gap or w["word"].rstrip()[-1:] in ".?!":
            segs.append({"start": cur[0]["start"], "end": cur[-1]["end"], "text": "".join(x["word"] for x in cur), "words": cur})
            cur = []
    return segs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("--output-dir", default=".")
    a, _ = ap.parse_known_args()   # acepta y descarta las opciones de whisper (--model, --language…)
    words = parakeet(a.entrada)
    os.makedirs(a.output_dir, exist_ok=True)
    base = os.path.join(a.output_dir, os.path.splitext(os.path.basename(a.entrada))[0])
    texto = "".join(w["word"] for w in words).strip()
    json.dump({"text": texto, "segments": segmentos(words), "language": "es"}, open(base + ".json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    open(base + ".txt", "w", encoding="utf-8").write(texto + "\n")
    print(f"{len(words)} palabras -> {base}.json y .txt")


if __name__ == "__main__":
    main()
