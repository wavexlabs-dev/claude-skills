"""Mirada por clip: ¿Pablo ve a cámara o hacia abajo (a su pantalla)?
Muestra a 4 fps el recorte de la cara (4K: crop 1500x1500 en 1150,350), corre MediaPipe FaceLandmarker
y guarda por cuadro: pitch de la cabeza (grados, + = abajo) y eyeLookDown medio (0-1).
  python mirada.py C0890 C0891 ...   → mirada/<clip>.json
"""
import json, subprocess, sys, os, math
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

RAIZ = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(RAIZ, "..")
FPS = 4
S = 512
os.makedirs(os.path.join(RAIZ, "mirada"), exist_ok=True)

opts = vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=os.path.join(RAIZ, "modelos", "face_landmarker.task")),
    output_face_blendshapes=True, output_facial_transformation_matrixes=True, num_faces=1)
det = vision.FaceLandmarker.create_from_options(opts)

for clip in sys.argv[1:]:
    src = os.path.join(CLIPS, clip + ".MP4")
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-vf",
                          f"fps={FPS},crop=1600:1600:1060:180,scale={S}:{S}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    out, i = [], 0
    while True:
        b = p.stdout.read(S * S * 3)
        if len(b) < S * S * 3:
            break
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=np.frombuffer(b, np.uint8).reshape(S, S, 3))
        r = det.detect(img)
        t = round(i / FPS, 2)
        if not r.face_landmarks:
            out.append([t, None, None, None])
        else:
            bs = {c.category_name: c.score for c in r.face_blendshapes[0]}
            down = (bs["eyeLookDownLeft"] + bs["eyeLookDownRight"]) / 2
            blink = (bs["eyeBlinkLeft"] + bs["eyeBlinkRight"]) / 2
            m = np.array(r.facial_transformation_matrixes[0])
            pitch = math.degrees(math.atan2(-m[1, 2], m[2, 2]))
            out.append([t, round(pitch, 1), round(down, 3), round(blink, 3)])
        i += 1
    p.wait()
    json.dump({"fps": FPS, "campos": ["t", "pitch", "lookdown", "blink"], "f": out},
              open(os.path.join(RAIZ, "mirada", clip + ".json"), "w"))
    print(clip, len(out), "cuadros", flush=True)
