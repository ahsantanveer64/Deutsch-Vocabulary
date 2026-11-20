#!/usr/bin/env python3
"""Refresh the home page after a book changes: C1 entries in search.json, the C1 card and the Total counter.
Total rule: unique lowercased headwords across B1, B2 and C1, without Synonyme/Präpositionen (S, P, AX) and without copies (cp).
Run from the repo root:  python3 _c1src/site_index.py
"""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)


def page(lv):
    h = open(P(lv, "index.html"), encoding="utf-8").read()
    D = json.loads(re.search(r"^const DATA = (.*);$", h, re.M).group(1))
    if lv != "C1":
        return D, None, None
    T = json.loads(re.search(r"^const TNAME = (.*);$", h, re.M).group(1))
    B = json.loads(re.search(r"^const BERS = (.*);$", h, re.M).group(1))
    return D, T, B


def words(D):
    return {d["g"].replace("​", "").strip().lower() for d in D
            if d["c"] not in ("S", "P", "AX") and not d.get("cp")}


def main():
    D1, _, _ = page("B1")
    D2, _, _ = page("B2")
    D3, T3, B3 = page("C1")
    total = len(words(D1) | words(D2) | words(D3))

    # search.json: replace the C1 part
    S = [x for x in json.load(open(P("search.json"), encoding="utf-8")) if x[0] != "C1"]
    S += [["C1", d["g"].replace("​", ""), d["en"], T3[d["c"]], ""] for d in D3 if not d.get("cp")]
    json.dump(S, open(P("search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # home page
    h = open(P("index.html"), encoding="utf-8").read()
    uniq = [d for d in D3 if not d.get("cp")]
    grp = {b: cs for b, _, cs in B3}
    nb = sum(1 for d in uniq if d["c"] in grp["NB"] and d["c"] != "NV")
    nv = sum(1 for d in uniq if d["c"] == "NV")
    les = sum(1 for d in uniq if d["c"] in grp["LES"])
    ntop = len([c for c in grp["NB"] if c != "NV"])
    card = ('<div class="lvl" id="lvl-c1">\n'
            '      <a class="top" href="C1/"><span class="badge">C1</span><span><h2>Niveau C1</h2><p>Themenheft &amp; Lesetexte</p></span><span class="go">Öffnen &rarr;</span></a>\n'
            '      <div class="parts">\n'
            f'        <a class="part" href="C1/#k{grp["NB"][0]}"><b>{nb}</b><span>Mein Themenheft</span><small>Wörter in {ntop} Themen aus dem Unterricht, mit Verbformen, Plural und Beispielsätzen</small></a>\n'
            f'        <a class="part" href="C1/#k{grp["LES"][0]}"><b>{les}</b><span>Lesen</span><small>Wörter aus {len([c for c in grp["LES"] if c != "IA"])} Lesetexten der Kapitel</small></a>\n'
            f'        <a class="part" href="C1/#kNV"><b>{nv}</b><span>Nomen-Verb-Verbindungen</span><small>Feste Wendungen für Schreiben und Diskussion</small></a>\n'
            '      </div>\n'
            '    </div>')
    if 'id="lvl-c1"' in h:
        h = re.sub(r'<div class="lvl" id="lvl-c1">.*?\n    </div>(?=\n  </div>\n  <footer>)', lambda m: card, h, count=1, flags=re.S)
    else:
        anchor = "\n  </div>\n  <footer>"
        assert h.count(anchor) == 1
        h = h.replace(anchor, "\n    " + card + anchor)
    fmt = f"{total:,}".replace(",", ".")
    h = re.sub(r'<b id="totN">[^<]*</b>', f'<b id="totN">{fmt}</b>', h)
    h = h.replace('title="B1 + B2 zusammen, jedes Wort nur einmal gezählt"', 'title="B1 + B2 + C1 zusammen, jedes Wort nur einmal gezählt"')
    h = h.replace('placeholder="Wort suchen in B1 und B2, Deutsch oder Englisch …" aria-label="In B1 und B2 suchen"',
                  'placeholder="Wort suchen in B1, B2 und C1, Deutsch oder Englisch …" aria-label="In B1, B2 und C1 suchen"')
    h = h.replace('["B1","B2"].forEach(function(l){', '["B1","B2","C1"].forEach(function(l){')
    open(P("index.html"), "w", encoding="utf-8").write(h)
    print("total", fmt, "| C1: Themenheft", nb, "Lesen", les, "NVV", nv, "| search", len(S))


if __name__ == "__main__":
    main()
