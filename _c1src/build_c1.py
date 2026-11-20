#!/usr/bin/env python3
"""Build C1/index.html from the C1 source files, reusing B2/index.html as the template.

Source line format (one entry per line, notebook order):
  g | en | forms | example | synonyms | key=value | key=value ...
forms: noun  -> plural without article, "-" (no plural) or "Pl" (plural only)
       verb  -> "er-form; Präteritum; Perfekt"
       other -> empty
Extra keys: n (noun of a verb), rf (Akk/Dat), px (Präposition), ds (note), fx (correction), cs (case), an (antonym)
Run from the repo root:  python3 _c1src/build_c1.py
"""
import json, re, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_c1src")

CATS = [  # code, file, name, group
    ("SO", "SO", "Schönheitsoperationen", "NB"),
    ("GB", "GB", "Geschwindigkeitsbegrenzung", "NB"),
    ("PB", "PB", "Papierloses Büro", "NB"),
    ("NV", "NV", "Nomen-Verb-Verbindungen", "NB"),
    ("WA", "WA", "Wohnsituation während der Ausbildung", "NB"),
    ("FS", "FS", "Fremdsprachen erwerben", "NB"),
    ("FD", "FD", "Fernsehen macht dumm", "NB"),
    ("L1", "L1", "Sehtest und Brillen", "LES"),
    ("L2", "L2", "Streit schlichten", "LES"),
    ("L3", "L3", "Klimaforschung auf der Zugspitze", "LES"),
    ("L4", "L4", "Wohnraum und Immobilien", "LES"),
    ("IA", "IA", "Wichtige Adjektive", "LES"),
    ("L5", "L5", "Ökostrom und Energie", "LES"),
    ("L6", "L6", "Minimalismus und Konsum", "LES"),
    ("L7", "L7", "Das Bewerbungsvideo", "LES"),
]
GROUPS = [("NB", "Mein Themenheft"), ("LES", "Lesen")]

ART = re.compile(r"^(der|die|das)( / (der|die|das))? ")


def parse():
    rows = []
    for code, fn, name, grp in CATS:
        for ln in open(os.path.join(SRC, fn + ".txt"), encoding="utf-8"):
            ln = ln.rstrip("\n")
            if not ln.strip():
                continue
            f = re.split(r" ?\| ?", ln)
            while len(f) < 5:
                f.append("")
            g, en, forms, ex, sy = [x.strip() for x in f[:5]]
            ext = {}
            for x in f[5:]:
                x = x.strip()
                if not x:
                    continue
                k, v = x.split("=", 1)
                ext[k.strip()] = v.strip()
            d = OrderedDict(c=code, g=g, en=en, ex=ex, src="U", hp=0, old_c=code, t="nb", kp=1)
            if forms.count(";") == 2:
                pr, pt, pp = [x.strip() for x in forms.split(";")]
                d["pr"], d["pt"], d["pp"] = pr, pt, pp
                if "n" in ext:
                    d["n"] = ext["n"]
            elif ART.match(g):
                if forms == "-":
                    d["n"] = g
                elif forms == "Pl":
                    d["n"] = g + " (Pl.)"
                else:
                    d["n"] = g + ", x"
                    d["pl"] = forms
            elif forms:
                sys.exit("unknown forms for %s: %r" % (g, forms))
            if sy:
                d["sy"] = sy
            for k in ("rf", "px", "ds", "fx", "cs", "an"):
                if k in ext:
                    d[k] = ext[k]
            rows.append(d)
    return rows


def key(g):
    return re.sub(r"\s+", " ", g.replace("​", "")).strip()


def link(rows):
    # synonyms: explicit pairs among words in this book are joined into groups (union-find)
    byg = {}
    for d in rows:
        byg.setdefault(key(d["g"]), []).append(d)
    par = {}

    def f(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for d in rows:
        for s in (d.get("sy") or "").split(", "):
            s = key(s)
            if s and s in byg and s != key(d["g"]):
                par[f(s)] = f(key(d["g"]))
    grp = {}
    for x in list(par):
        grp.setdefault(f(x), []).append(x)
    for d in rows:
        own = [s for s in (d.get("sy") or "").split(", ") if s]
        k = key(d["g"])
        mates = [m for m in grp.get(f(k), []) if m != k] if k in par else []
        out = []
        for s in own + sorted(mates, key=lambda m: min(rows.index(x) for x in byg[m])):
            if key(s) != k and s not in out:
                out.append(s)
        if out:
            d["sy"] = ", ".join(out)
        elif "sy" in d:
            del d["sy"]
    # noun -> verb link (nv) when a verb row of this book names the noun
    vnoun = {}
    for d in rows:
        if d.get("pt") and d.get("n") and len(key(d["g"]).split()) <= 2:
            vnoun.setdefault(d["n"].split(",")[0].strip(), []).append(d["g"])
    for d in rows:
        if not d.get("pt") and ART.match(d["g"]):
            vs = vnoun.get(key(d["g"]))
            if vs:
                d["nv"] = ", ".join(OrderedDict.fromkeys(vs))
    # repeated words: only the first one counts
    seen = set()
    for i, d in enumerate(rows):
        d["o"] = i
        k = key(d["g"]).lower()
        if k in seen:
            d["cp"] = 1
        seen.add(k)


def lex(rows):
    L = {}
    for d in rows:
        g = key(d["g"])
        if d.get("pt"):
            if g not in L:
                L[g] = [d["pt"], d["pp"], d.get("rf", ""), d.get("n", ""), d["en"]]
        else:
            k = "adj:" + g
            if k not in L:
                L[k] = ["", "", "", "", d["en"], d["ex"]]
    return L


def hy(rows, base):
    try:
        import pyphen
    except ImportError:
        return base
    dic = pyphen.Pyphen(lang="de_DE")
    H = dict(base)
    for d in rows:
        for fld in ("g", "n", "pt", "pp", "pl"):
            for w in re.findall(r"[A-Za-zÄÖÜäöüß]{9,}", d.get(fld) or ""):
                if w not in H:
                    h = dic.inserted(w, hyphen="­")
                    if h != w:
                        H[w] = h
    return H


def sub_const(h, name, value):
    pat = re.compile(r"^const " + name + r" = .*?;$", re.M)
    assert pat.search(h), name
    return pat.sub(lambda m: "const " + name + " = " + value + ";", h, count=1)


def rep(h, old, new, count=1):
    assert old in h, old[:80]
    return h.replace(old, new, count)


def build():
    rows = parse()
    link(rows)
    tpl = open(os.path.join(ROOT, "B2", "index.html"), encoding="utf-8").read()
    J = lambda x: json.dumps(x, ensure_ascii=False)
    CH = [c for c, _, _, _ in CATS]
    TN = {c: n for c, _, n, _ in CATS}
    h = tpl
    h = sub_const(h, "DATA", J(rows))
    h = sub_const(h, "LVL", J("C1"))
    h = sub_const(h, "CH", J(CH))
    h = sub_const(h, "BERS", J([[b, bn, [c for c, _, _, g in CATS if g == b]] for b, bn in GROUPS]))
    h = sub_const(h, "CAT2B", J({c: g for c, _, _, g in CATS}))
    h = sub_const(h, "TNAME", J(TN))
    h = sub_const(h, "TSHORT", J(TN))
    h = sub_const(h, "GR", "[]")
    h = re.sub(r"const GCATS = \[.*?\]\];", "const GCATS = [];", h, count=1, flags=re.S)
    h = sub_const(h, "SG", "[]")
    m = re.search(r"^const HY = (.*);$", h, re.M)
    h = sub_const(h, "HY", J(hy(rows, json.loads(m.group(1)))))
    h = sub_const(h, "LEX", J(lex(rows)))
    # texts
    h = rep(h, "<title>Deutsch B2 · Ahsan Tanveer</title>", "<title>Deutsch C1 · Ahsan Tanveer</title>")
    h = rep(h, "Deutsch B2: Wortschatz &amp; Grammatik</h1>", "Deutsch C1: Wortschatz</h1>")
    h = rep(h, '<p class="lede">Nach Themen · mit Beispielsätzen und Aussprache</p>',
            '<p class="lede">Themen aus meinem Heft und Wörter aus den Lesetexten · mit Beispielsätzen und Aussprache</p>')
    h = rep(h, "Erstellt für den B2-Kurs", "Erstellt für den C1-Kurs")
    h = rep(h, '"Wörter · 52 Themen",""]', '"Wörter · %d Kategorien",""]' % len(CH))
    h = rep(h, '].filter(x => x[0]!=="G" || GR.length);', '].filter(x => x[0]==="W" || x[2]);')
    h = h.replace('"wb-b2cat"', '"wb-c1cat"').replace('"wb-b2adj"', '"wb-c1adj"')
    h = rep(h, 'Grammatik B2', 'Grammatik C1')
    h = rep(h, '<span class="art die">die</span> ${esc(d.pl)}', '<span class="art die">die</span> ${esc(d.pl.replace(/[A-Za-zÄÖÜäöüß]{9,}/g, w => HY[w] || w))}')
    # synonyms and verb links: pop-up also for nouns and other words
    h = rep(h, 'if(d.pt && LEX[key]) return `<span class="si"><button class="vlink" data-v="${esc(key)}" aria-expanded="false">${esc(x)}</button></span>`;',
            'if(LEX[key] || LEX["adj:"+key]) return `<span class="si"><button class="vlink" data-v="${esc(LEX[key] ? key : "adj:"+key)}" aria-expanded="false">${esc(x)}</button></span>`;')
    os.makedirs(os.path.join(ROOT, "C1"), exist_ok=True)
    open(os.path.join(ROOT, "C1", "index.html"), "w", encoding="utf-8").write(h)
    return rows


if __name__ == "__main__":
    rows = build()
    print("rows", len(rows), "unique", sum(1 for d in rows if not d.get("cp")))
