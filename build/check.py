#!/usr/bin/env python3
"""Checks to run before every push:  python3 build/check.py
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
        if key in seen and not d.get("cp"):
            warns.append(f"{where}: same word twice in one category (line {seen[key]})")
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
        byn.setdefault(N(d.get("g", "")), d)
    for k, d in byn.items():
        for s in (d.get("sy") or "").split(", "):
            ns = N(s)
            o = byn.get(ns)
            if o is not None and ns != k and (k, ns) not in ok and k not in {N(x) for x in (o.get("sy") or "").split(", ")}:
                errors.append(f"{book}: synonym only one way: {d['g']} lists {s}, but {s} does not list it (add it back, or add the pair to one_way_synonyms.csv with a reason)")

# 4. committed pages match the data
r = subprocess.run([sys.executable, B.P("build", "build.py"), "--check"], capture_output=True, text=True)
if r.returncode:
    errors.append((r.stdout + r.stderr).strip())

for w in warns:
    print("warning:", w)
for e in errors:
    print("ERROR:", e)
print(f"{len(errors)} errors, {len(warns)} warnings")
sys.exit(1 if errors else 0)
