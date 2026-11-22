# Genera subs3.js (una palabra por subtítulo) y code3.js (código Lean real de Mathlib) para index_v3.html
import json, html
d = json.load(open('out/voz.json', encoding='utf-8'))
FIX = {'Clod': 'Claude', 'Clod.': 'Claude?', 'Alpogue,': 'Alpöge,', 'Matleb': 'Mathlib', 'El': 'El', 'Si': '«Si', 'cumple.': 'cumple».'}
W = []
for s in d['segments']:
    for w in s['words']:
        t = w['word'].strip()
        W.append([t, round(w['start'], 2), round(w['end'], 2)])
# correcciones por posición
for i, (t, a, b) in enumerate(W):
    if t in FIX: W[i][0] = FIX[t]
    if t == 'El' and a > 55: W[i][0] = '¿El'
    if t == 'escribieron': W[i][0] = 'escribieron:'
    if t == 'cumple.' and a > 46: W[i][0] = 'cumple».'
open('subs3.js', 'w', encoding='utf-8').write('window.W=' + json.dumps(W, ensure_ascii=False) + ';')
code = open('web/RiemannZeta.lean', encoding='utf-8').read().splitlines()
open('code3.js', 'w', encoding='utf-8').write('window.CODE=' + json.dumps(code, ensure_ascii=False) + ';')
print(len(W), 'palabras;', len(code), 'líneas de código')
print([w for w in W if w[1] > 43.8 and w[1] < 47][:3], W[-3:])
