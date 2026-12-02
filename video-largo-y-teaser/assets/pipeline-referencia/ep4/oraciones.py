"""Divide cada transcripción en oraciones numeradas con tiempo de cámara -> oraciones.json.
ID = <clip sin C0>-<n>, p. ej. 892-07. La EDL nueva se escribe con rangos de IDs: así cada corte cae en un final de oración."""
import glob, json, os
D = os.path.dirname(os.path.abspath(__file__))
out = {}
for f in sorted(glob.glob(f"{D}/transcripcion/C0*.json")):
    clip = os.path.basename(f)[:-5]
    ws = [w for s in json.load(open(f, encoding="utf-8"))["segments"] for w in s["words"]]
    frases, cur = [], []
    for w in ws:
        cur.append(w)
        if w["word"].strip()[-1:] in ".?!":
            frases.append(cur); cur = []
    if cur: frases.append(cur)
    for i, fr in enumerate(frases, 1):
        oid = f"{clip[2:]}-{i:02d}"
        out[oid] = {"clip": clip, "start": fr[0]["start"], "end": fr[-1]["end"],
                    "texto": "".join(w["word"] for w in fr).strip()}
json.dump(out, open(f"{D}/oraciones.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{D}/oraciones.txt", "w", encoding="utf-8") as t:
    for k, v in out.items():
        t.write(f"{k} [{v['end']-v['start']:4.1f}s] {v['texto']}\n")
print(len(out), "oraciones")
