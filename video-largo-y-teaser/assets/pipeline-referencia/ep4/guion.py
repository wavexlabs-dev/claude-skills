"""guion.json (rangos de oraciones) -> cortes_guion.json (tramos de cámara) + GUION_EP4.md (para revisar).
Cada corte cae en un final de oración (o en una cláusula completa marcada con desde/hasta).
Silencios internos > 0.6 s quedan en 0.3 s. Uso: python guion.py"""
import json, os, re, unicodedata

D = os.path.dirname(os.path.abspath(__file__))
OR = json.load(open(f"{D}/oraciones.json", encoding="utf-8"))
G = json.load(open(f"{D}/guion.json", encoding="utf-8"))
SPEED, GAP, KEEP, PRE, POST = 1.2, 0.6, 0.15, 0.10, 0.20

POR_QUE = {  # motivo de cada oración que sale
    "918": "arranque de la intro que C0919 repite completo",
    "919-04": "repite los niveles; se nombran completos en 920-03 y 920-04",
    "919-09": "pregunta que se responde sola enseguida",
    "919-12": "repite la promesa (920-07 y 920-08)", "919-13": "repite la promesa (920-07 y 920-08)",
    "919-14": "frase trabada",
    "920-01": "arranque falso", "920-02": "anuncia lo que 920-03 y 920-04 ya dicen",
    "920-05": "va en el gancho", "920-13": "repite el aviso de 920-10 a 920-12",
    "921-01": "repite los tres niveles", "921-02": "repite los tres niveles", "921-03": "lo dice el separador",
    "921-11": "frase trabada; queda solo «como dice el nombre, es un canal de mensaje»",
    "921-14": "repite que es rápido con cuenta personal", "921-29": "frase trabada («¿cómo?»)",
    "921-30": "transición; la hace el separador",
    "922-07": "promesa que no se cumple enseguida", "922-11": "espera", "922-18": "frase trabada",
    "922-20": "narra la pantalla", "922-35": "repite 922-33", "922-36": "repite 922-33", "922-37": "repite 922-33",
    "922-48": "muletilla", "922-58": "repite 922-45 y 922-46", "922-59": "repite 922-45 y 922-46",
    "922-70": "cierre; lo hace el separador",
    "923-04": "repite 923-01", "923-10": "repite 923-05", "923-11": "repite 923-05", "923-12": "repite 923-05",
    "923-14": "frase sin terminar", "923-19": "frase trabada", "923-24": "frase suelta; 923-25 la completa",
    "923-27": "repite 923-26", "923-38": "transición; la hace el separador",
    "924-06": "frase trabada", "924-07": "frase trabada", "924-11": "confunde oficial y mediano",
    "924-34": "frase suelta",
}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9% ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).split()


_W = {}
def palabras(clip):
    if clip not in _W:
        d = json.load(open(f"{D}/transcripcion/{clip}.json", encoding="utf-8"))
        _W[clip] = [(w["word"].strip(), w["start"], w["end"]) for s in d["segments"] for w in s["words"]]
    return _W[clip]


def ids_en(r):
    a, b = r.split("..")
    clip = a.split("-")[0]
    ia, ib = int(a.split("-")[1]), int(b.split("-")[1])
    return [f"{clip}-{i:02d}" for i in range(ia, ib + 1) if f"{clip}-{i:02d}" in OR]


def clausula(oid, desde=None, hasta=None):
    """Tiempos de una oración recortada a una cláusula completa."""
    o = OR[oid]
    ws = [w for w in palabras(o["clip"]) if o["start"] - 0.01 <= w[1] < o["end"]]
    toks = [(t, i) for i, w in enumerate(ws) for t in norm(w[0])]
    def busca(fr, desde_i=0):
        p = norm(fr)
        for k in range(len(toks) - len(p) + 1):
            if toks[k][1] >= desde_i and [t for t, _ in toks[k:k + len(p)]] == p:
                return toks[k][1], toks[k + len(p) - 1][1]
        raise SystemExit(f"no encuentro «{fr}» en {oid}")
    i0 = busca(desde)[0] if desde else 0
    i1 = busca(hasta, i0)[1] if hasta else len(ws) - 1
    return ws[i0][1], ws[i1][2], " ".join(w[0] for w in ws[i0:i1 + 1])


def tramos_de(clip, partes):
    """partes: lista de (start, end) de oraciones/cláusulas seguidas -> tramos con silencios comprimidos."""
    ws = palabras(clip)
    tr = []
    for s, e in partes:
        seq = [w for w in ws if s - 0.01 <= w[1] < e]
        i0, i1 = ws.index(seq[0]), ws.index(seq[-1])
        prev_end = ws[i0 - 1][2] if i0 else 0.0
        nxt_ini = ws[i1 + 1][1] if i1 + 1 < len(ws) else 1e9
        # colas sin morder la palabra vecina que no entra en el corte (2026-11-24: «Entonc-» / «Aho-»)
        ini = max(0, seq[0][1] - PRE, min(prev_end, seq[0][1] - 0.03))
        for w0, w1 in zip(seq, seq[1:]):
            if w1[1] - w0[2] > GAP:
                tr.append([ini, w0[2] + KEEP]); ini = w1[1] - KEEP
        tr.append([ini, seq[-1][2] + min(POST, max(0.03, nxt_ini - seq[-1][2]))])
    out = []
    for s, e in tr:  # une tramos que se tocan
        if out and s <= out[-1][1] + 0.02:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([round(s, 3), round(e, 3)])
    return out


def main():
    cortes, usados, md = [], set(), []
    total = 0.0
    md.append("# Guion de corte · Mi Muse y Yo EP4 · WhatsApp dentro de Muse\n")
    md.append("Cada bloque es texto real de la grabación, completo. Los cortes caen al final de una oración. "
              "Al final de cada módulo está lo que sale y por qué. Duraciones ya a **1.2x**.\n")
    resumen = []
    for m in G["modulos"]:
        sec, md_m = 0.0, []
        for k, it in enumerate(m["items"]):
            if "pantalla_sola" in it:
                f, t0, dur = it["pantalla_sola"]
                cortes.append({"modulo": m["id"], "titulo": m["titulo"], "pieza": k, "clip": None, "pantalla_sola": [f, t0, dur],
                               "rotulo": it.get("rotulo"), "tramos": [], "dur": dur})
                sec += dur
                md_m.append(f"> 🖥 *Pantalla sin voz ({dur:.0f} s, con música):* {it.get('rotulo', '')}\n")
                continue
            ids = [i for i in ids_en(it["r"]) if i not in it.get("quita", [])]
            clip = OR[ids[0]]["clip"]
            partes, textos = [], []
            for j, oid in enumerate(ids):
                d = it.get("desde") if j == 0 else None
                h = it.get("hasta") if j == len(ids) - 1 else None
                if d or h:
                    s, e, txt = clausula(oid, d, h)
                else:
                    s, e, txt = OR[oid]["start"], OR[oid]["end"], OR[oid]["texto"]
                partes.append((s, e)); textos.append((oid, txt)); usados.add(oid)
            tr = tramos_de(clip, partes)
            dur = sum(e - s for s, e in tr)
            sec += dur / SPEED
            cortes.append({"modulo": m["id"], "titulo": m["titulo"], "pieza": k, "clip": clip, "tramos": tr, "dur": round(dur, 2),
                           "pantalla": it.get("pantalla"), "puente": it.get("puente"),
                           "texto": " ".join(t for _, t in textos)[:90]})
            if it.get("puente"):
                md_m.append(f"> ↪ *Rótulo puente:* «{it['puente']}»\n")
            if it.get("pantalla"):
                md_m.append(f"> 🖥 *Destello de pantalla:* {it['pantalla'][0]} desde {it['pantalla'][1]:.0f} s\n")
            nota = f" — *{it['nota']}*" if it.get("nota") else ""
            md_m.append(f"**{clip} · {ids[0]}–{ids[-1].split('-')[1]}** ({dur / SPEED:.0f} s){nota}\n\n" +
                        " ".join(f"<sup>{oid.split('-')[1]}</sup> {t}" for oid, t in textos) + "\n")
        total += sec
        resumen.append((m["id"], m["titulo"], sec))
        md.append(f"\n## {m['id']} · {m['titulo']}  ·  {int(sec // 60)}:{int(sec % 60):02d}\n")
        md.extend(md_m)
        # lo que sale de los clips de este módulo
        clips = {c["clip"] for c in cortes if c["modulo"] == m["id"] and c["clip"]}
        fuera = [oid for oid, o in OR.items() if o["clip"] in clips and oid not in usados]
        if m["id"] != "M0" and fuera:
            md.append("\n<details><summary>Lo que sale de estos clips</summary>\n")
            for oid in fuera:
                pq = POR_QUE.get(oid) or POR_QUE.get(oid.split("-")[0]) or "se usa en otro módulo o está fuera del tramo"
                md.append(f"- ~~{oid}~~ {OR[oid]['texto'][:110]} — *{pq}*")
            md.append("\n</details>\n")
    # clips completos que no se usan
    sin = sorted({o["clip"] for o in OR.values()} - {c["clip"] for c in cortes if c["clip"]})
    md.append("\n## Clips que no entran\n")
    for c in sin:
        md.append(f"- {c}: " + (POR_QUE.get(c[2:]) or "vacío"))
    tabla = "\n| Módulo | Duración (1.2x) |\n|---|---|\n" + "".join(f"| {i} · {t} | {int(s // 60)}:{int(s % 60):02d} |\n" for i, t, s in resumen)
    tabla += f"| **Total** (+ separadores ≈ {6 * 2.5:.0f} s) | **{int((total + 15) // 60)}:{int((total + 15) % 60):02d}** |\n"
    md.insert(2, tabla)
    open(f"{D}/GUION_EP4.md", "w", encoding="utf-8").write("\n".join(md))
    json.dump(cortes, open(f"{D}/cortes_guion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, t, s in resumen:
        print(f"{i} {t:28s} {int(s // 60)}:{int(s % 60):02d}")
    print(f"TOTAL ≈ {int((total + 15) // 60)}:{int((total + 15) % 60):02d} a 1.2x con separadores")


if __name__ == "__main__":
    main()
