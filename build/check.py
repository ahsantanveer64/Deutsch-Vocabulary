#!/usr/bin/env python3
"""Checks to run before every push (em-dashes, empty fields, verb forms, duplicates, two-way synonyms,
synonyms across books, compound nouns in word_parts.csv, stale pages):  python3 build/check.py
Errors stop the push (exit code 1). Warnings are listed for a human to look at.
"""
import glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

errors, warns = [], []
EMDASH = "—"

# 1. no em-dashes anywhere in content, design or docs
files = glob.glob(B.P("data", "*", "*")) + glob.glob(B.P("site", "*")) + glob.glob(B.P("docs", "*")) + \
        [B.P(f) for f in ("README.md", "CLAUDE.md", "CHANGELOG.md")]
for f in files:
    if os.path.isfile(f) and EMDASH in open(f, encoding="utf-8", errors="ignore").read():
        errors.append("em-dash in " + os.path.relpath(f, B.ROOT))

for book in B.BOOKS:
    # 2. JSON files parse
    for name in ("book", "grammar", "lexicon", "hyphenation"):
        try:
            B.jload("data", book, name + ".json")
        except Exception as e:
            errors.append(f"{book}/{name}.json does not parse: {e}")
    cfg = B.jload("data", book, "book.json")
    cats = set(cfg.get("CH", [])) | {"S", "P", "AX"}
    rows = B.read_words(book)
    seen, byg = {}, {}
    for i, d in enumerate(rows, start=2):  # line 1 is the header
        where = f"{book} words.csv line {i} ({d.get('g', '?')})"
        for k in ("c", "g", "en"):
            if not d.get(k):
                errors.append(f"{where}: empty {B.K2H[k]}")
        if d.get("c") and d["c"] not in cats and not d["c"].startswith("_"):
            errors.append(f"{where}: unknown category {d['c']}")
        forms = [k for k in ("pr", "pt", "pp") if d.get(k)]
        if forms and len(forms) != 3:
            errors.append(f"{where}: verb needs praesens, praeteritum and perfekt")
        if d.get("pp") and not re.match(r"^(hat|ist|sind|haben|es hat|es ist|.*\b(hat|ist|sind)\b)", d["pp"]):
            warns.append(f"{where}: perfekt without hat/ist: {d['pp']}")
        if d.get("pl") and not re.match(r"^(der|die|das)( / (der|die|das))? ", d["g"].replace("​", "")):
            warns.append(f"{where}: plural given but no article")
        key = (d.get("c"), d.get("g"), d.get("en"))
        if key in seen:
            errors.append(f"{where}: same word with the same meaning twice in one category (line {seen[key]}); keep it once")
        seen.setdefault(key, i)
        byg.setdefault(d.get("g", "").replace("​", ""), d)
    # 3. synonyms must go both ways, except pairs listed in one_way_synonyms.csv (with the reason)
    N = lambda x: re.sub(r"\s+", " ", re.sub(r"\s*\([^)]*\)", "", x.replace("\u200b", ""))).strip().lower()
    ok = set()
    ow = B.P("data", book, "one_way_synonyms.csv")
    if os.path.exists(ow):
        import csv
        with open(ow, encoding="utf-8-sig", newline="") as f:
            ok = {(N(r[0]), N(r[1])) for r in list(csv.reader(f))[1:] if len(r) >= 2}
    byn = {}
    for d in rows:
        if d.get("fo"):  # verb family rows ("new", folded under a notebook verb) take no part in synonym links
            continue
        byn.setdefault(N(d.get("g", "")), d)
    for k, d in byn.items():
        for s in (d.get("sy") or "").split(", "):
            ns = N(s)
            o = byn.get(ns)
            if o is not None and ns != k and (k, ns) not in ok and k not in {N(x) for x in (o.get("sy") or "").split(", ")}:
                errors.append(f"{book}: synonym only one way: {d['g']} lists {s}, but {s} does not list it (add it back, or add the pair to one_way_synonyms.csv with a reason)")

# 4. a pair linked in one book should also be linked in every other book that has both words
import csv as _csv
N2 = lambda x: re.sub(r"\s+", " ", re.sub(r"\s*\([^)]*\)", "", x.replace("\u200b", ""))).strip().lower()
allrows = {b: [d for d in B.read_words(b) if not d.get("fo")] for b in B.BOOKS}
pairs = {}
for b, R in allrows.items():
    for d in R:
        for s in (d.get("sy") or "").split(", "):
            if s and N2(s) != N2(d["g"]):
                pairs.setdefault((N2(d["g"]), N2(s)), b)
for b, R in allrows.items():
    have = {}
    for d in R:
        have.setdefault(N2(d["g"]), set()).update(N2(x) for x in (d.get("sy") or "").split(", "))
    sgm = {}
    for d in R:
        if d.get("c") == "S" and "sg" in d and "NOT" not in d.get("en", ""):
            sgm.setdefault(d["sg"], set()).add(N2(d["g"]))
    for m in sgm.values():
        for x in m:
            have[x] |= m
    skip = set()
    for fn in ("one_way_synonyms.csv", "not_linked.csv"):
        f = B.P("data", b, fn)
        if os.path.exists(f):
            with open(f, encoding="utf-8-sig", newline="") as fh:
                for r in list(_csv.reader(fh))[1:]:
                    if len(r) >= 2:
                        skip |= {(N2(r[0]), N2(r[1])), (N2(r[1]), N2(r[0]))} if fn == "not_linked.csv" else {(N2(r[1]), N2(r[0]))}
    for (a, s), src in pairs.items():
        if src != b and a in have and s in have and s not in have[a] and (a, s) not in skip:
            warns.append(f"{b}: {a} and {s} are synonyms in {src} but not linked here (link them, or list them in data/{b}/not_linked.csv with a reason)")

# 5. compound nouns: every noun that ends in another known noun needs a line in data/word_parts.csv
#    (its parts, or "-" when it is not a real compound or the parts would mislead, e.g. Ausbildung, Verbrauch)
wp = {}
with open(B.P("data", "word_parts.csv"), encoding="utf-8-sig", newline="") as fh:
    for i, r in enumerate(_csv.DictReader(fh), start=2):
        g, p = (r.get("german") or "").strip(), (r.get("parts") or "").strip()
        if not g or not p:
            errors.append(f"word_parts.csv line {i}: needs german and parts (use - for no parts)")
        elif g in wp:
            errors.append(f"word_parts.csv line {i}: {g} is listed twice")
        wp[g] = p
NOUN = re.compile(r"^(der|die|das) (\S+?)(,.*)?(\s*\(.*\))?$")
nouns = {}
for b, R in allrows.items():
    for d in R:
        m = NOUN.match(d["g"].replace("\u200b", "").strip())
        if m:
            nouns.setdefault(m.group(2), b)
heads = {w for w in nouns if len(w) >= 4}
for p in wp.values():
    heads |= {m.group(2) for m in (re.match(r"^(der|die|das) (\S+)$", x) for x in p.split(" + ")) if m and len(m.group(2)) >= 4}
for w, b in sorted(nouns.items()):
    if w not in wp:
        h = [H for H in heads if H != w and len(w) - len(H) >= 3 and w.lower().endswith(H.lower())]
        if h:
            warns.append(f"{b}: {w} looks like a compound noun (ends in {max(h, key=len)}): add it to data/word_parts.csv with its parts, or with - if it is not a compound")
for g in wp:
    if g not in nouns:
        warns.append(f"word_parts.csv: {g} is not a noun in any book (typo, or the word was renamed)")

# 6. committed pages match the data
r = subprocess.run([sys.executable, B.P("build", "build.py"), "--check"], capture_output=True, text=True)
if r.returncode:
    errors.append((r.stdout + r.stderr).strip())

for w in warns:
    print("warning:", w)
for e in errors:
    print("ERROR:", e)
print(f"{len(errors)} errors, {len(warns)} warnings")
sys.exit(1 if errors else 0)
