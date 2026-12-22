"""Pasa los highlights de una versión del corte a la siguiente, vía tiempo de cámara.
python recorre_highlights.py cortes_v1.json cortes_v2.json highlights.json > highlights_v2.json
Los que apuntan a algo que ya no está se quitan y se avisan."""
import json, sys
from comun import tramos, mapea, lee
v, n = tramos(sys.argv[1]), tramos(sys.argv[2]); out = []
for h in lee(sys.argv[3]):
    a, b = mapea(h["a"], v, n), mapea(h["b"], v, n)
    if a is None or b is None or b <= a: print("fuera del corte nuevo:", h["n"], file=sys.stderr); continue
    out.append({**h, "a": round(a, 3), "b": round(b, 3)})
print(json.dumps(out, ensure_ascii=False, indent=1))
