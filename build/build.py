#!/usr/bin/env python3
"""Build the website from the data tables.

    python3 build/build.py           rebuild B1/, B2/, C1/, index.html and search.json
    python3 build/build.py --check   rebuild in memory only and fail if the committed pages are out of date

Inputs:  data/<BOOK>/words.csv, book.json, grammar.json, lexicon.json, hyphenation.json
         site/B2.html (shared page design), site/<BOOK>-overrides.json, site/home.html
Outputs: <BOOK>/index.html, index.html, search.json
Only the Python standard library is needed.
"""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

BOOKS = {"B1": "B2", "B2": "B2", "C1": "B2"}  # book -> page design in site/ (all three share site/B2.html)

# CSV column header -> key used inside the page code. Order = column order in the tables.
COLUMNS = [
    ("category", "c"), ("german", "g"), ("english", "en"),
    ("praesens", "pr"), ("praeteritum", "pt"), ("perfekt", "pp"),
    ("noun", "n"), ("plural", "pl"), ("example", "ex"), ("example_2", "ex2"),
    ("synonyms", "sy"), ("verb_link", "nv"), ("nvv_link", "nvl"), ("adj_link", "adl"),
    ("preposition", "px"), ("reflexive", "rf"), ("case", "cs"), ("case_note", "cn"),
    ("note", "ds"), ("meaning_note", "bd"), ("urdu", "ur"), ("correction", "fx"), ("question_pronoun", "q"), ("prep_no", "no"),
    ("antonym", "an"), ("antonym_english", "ae"),
    ("participle", "pz"), ("participle_type", "pzt"), ("participle_english", "pze"),
    ("everyday_word", "al"), ("who", "who"),
    ("group", "t"), ("order", "o"), ("theme", "th"), ("redemittel_theme", "rt"),
    ("origin_category", "oc"), ("synonym_group", "sg"),
    ("copy", "cp"), ("keep", "kp"), ("class_first", "cf"), ("added_synonym", "xt"),
    ("source", "src"), ("hp", "hp"), ("old_category", "old_c"), ("family_of", "fo"),
]
H2K = dict(COLUMNS)
K2H = {k: h for h, k in COLUMNS}
INT_KEYS = {"sg", "no", "hp", "kp", "cf", "cp"}
NUM_KEYS = {"o"}
BOOL_KEYS = {"xt"}


# ---------- reading and writing the tables ----------
def read_words(book):
    rows = []
    with open(P("data", book, "words.csv"), encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            d = {}
            for h, v in r.items():
                if v is None or v == "":
                    continue
                k = H2K.get(h, h)
                if k in INT_KEYS:
                    v = int(v)
                elif k in NUM_KEYS:
                    v = int(v) if re.fullmatch(r"-?\d+", v) else float(v)
                elif k in BOOL_KEYS:
                    v = v.strip().lower() in ("1", "true", "yes", "ja")
                d[k] = v
            rows.append(d)
    return rows


def write_words(book, rows):
    keys = [k for _, k in COLUMNS]
    extra = sorted({k for d in rows for k in d} - set(keys))
    used = [k for k in keys + extra if any(k in d for d in rows) or k in ("c", "g", "en", "ex")]
    with open(P("data", book, "words.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow([K2H.get(k, k) for k in used])
        for d in rows:
            out = []
            for k in used:
                v = d.get(k, "")
                if isinstance(v, bool):
                    v = 1 if v else ""
                out.append(v)
            w.writerow(out)


def jload(*a):
    with open(P(*a), encoding="utf-8") as f:
        return json.load(f)


def J(x):
    return json.dumps(x, ensure_ascii=False)


# ---------- building one book ----------
def book_page(book, rows=None):
    design = BOOKS[book]
    h = open(P("site", design + ".html"), encoding="utf-8").read()
    cfg = jload("data", book, "book.json")
    gram = jload("data", book, "grammar.json")
    vals = dict(cfg)
    vals["DATA"] = rows if rows is not None else read_words(book)
    vals["GR"] = gram.get("topics", [])
    vals["GCATS"] = gram.get("categories", [])
    vals["LEX"] = jload("data", book, "lexicon.json")
    vals["HY"] = jload("data", book, "hyphenation.json")
    ov = P("site", book + "-overrides.json")
    if os.path.exists(ov):  # per-book text changes to the shared design
        for old, new in jload("site", book + "-overrides.json"):
            assert old in h, book + " override not found in design: " + old[:70]
            h = h.replace(old, new, 1)

    def fill(m):
        name = m.group(1)
        if name not in vals:
            sys.exit("%s: no value for {{%s}}" % (book, name))
        return J(vals[name])
    return re.sub(r"\{\{([A-Z0-9_]+)\}\}", fill, h), vals


# ---------- word families across books ----------
STOP = set("to the a an and or of in on for with by at as be sth sb someone something oneself one's ugs formal from about up out off into over".split())


def norm(x):
    return re.sub(r"\s+", " ", re.sub(r"\s*\([^)]*\)", "", x.replace("\u200b", ""))).strip().lower()


def en_words(en):
    return {w for w in re.findall(r"[a-z]{3,}", (en or "").lower()) if w not in STOP}


def query(g):
    g = re.sub(r"\s*[\(\[][^)\]]*[\)\]]", "", g.replace("\u200b", ""))
    return re.sub(r"^(der|die|das|sich) ", "", g).split(" / ")[0].strip()


def families(books):
    """For every word: the same word and its synonyms in the OTHER books ("Familie" line on the page).
    A synonym from another book is shown only if that book's row has the same meaning (shared English word),
    so a link made for another sense (annehmen = to assume vs to accept) does not leak in."""
    import csv as _csv
    rows = {b: {} for b in books}
    for b, R in books.items():
        for d in R:
            rows[b].setdefault(norm(d["g"]), d)
    oneway = set()
    for b in books:
        f = P("data", b, "one_way_synonyms.csv")
        if os.path.exists(f):
            with open(f, encoding="utf-8-sig", newline="") as fh:
                oneway |= {(norm(r[0]), norm(r[1])) for r in list(_csv.reader(fh))[1:] if len(r) >= 2}
    edges = {}  # a -> {s: [source rows of a]}
    for b, R in books.items():
        for d in R:
            a = norm(d["g"])
            for s in (d.get("sy") or "").split(", "):
                s = norm(s)
                if not s or s == a:
                    continue
                edges.setdefault(a, {}).setdefault(s, []).append(d)
                if s in rows[b]:  # reverse direction; context = the row that made the link
                    edges.setdefault(s, {}).setdefault(a, []).append(d if (a, s) in oneway else rows[b][s])
    groups = {}  # (book, group no) -> rows of one Synonyme group (same meaning)
    for b, R in books.items():
        sg = jload("data", b, "book.json").get("SG", [])
        for d in R:
            if d.get("c") == "S" and "sg" in d:
                st = sg[d["sg"]]["st"] if d["sg"] < len(sg) else "ok"
                # "fix" groups are corrections (opposites, not synonyms); rows marked NOT are not synonyms either
                if st != "fix" and "NOT" not in d.get("en", ""):
                    groups.setdefault((b, d["sg"]), []).append(d)
    for (b, _), G in groups.items():
        for d in G:
            for o in G:
                if o is not d and norm(o["g"]) != norm(d["g"]):
                    edges.setdefault(norm(d["g"]), {}).setdefault(norm(o["g"]), []).append(d)
    senses = {}  # data/meanings.csv: word -> [(meaning, [synonyms])]
    mf = P("data", "meanings.csv")
    if os.path.exists(mf):
        with open(mf, encoding="utf-8-sig", newline="") as fh:
            for r in list(_csv.reader(fh))[1:]:
                if len(r) >= 3 and r[0].strip():
                    senses.setdefault(norm(r[0]), []).append((r[1].strip(), [x.strip() for x in r[2].split(",") if x.strip()]))
    order = list(books)

    def item(ob, o):
        return [ob, o["g"].replace("\u200b", ""), o["en"], query(o["g"])]

    def label(en, mine=None):
        en = re.sub(r"\s*\([^)]*\)", "", en or "").strip()
        if mine and ";" in en:  # several meanings: name the one that differs from this row
            parts = [p for p in en.split(";") if not (en_words(p) & mine)]
            if parts:
                en = parts[0]
        return ", ".join(p.strip() for p in re.split(r"[,;/]", en)[:2] if p.strip())

    def german(row, book):
        """German words that pin down this row's meaning: its synonyms, its Synonyme group, its noun / verb (word family)."""
        G = {norm(x) for x in (row.get("sy") or "").split(", ") if x}
        G |= {norm(x) for x in (row.get("nv") or "").split(", ") if x}
        if row.get("n"):
            G.add(norm(row["n"].split(",")[0]))
        if row.get("c") == "S":
            G |= {norm(o["g"]) for o in groups.get((book, row.get("sg")), [])}
        G.discard(norm(row["g"]))
        return G

    ctx_book = {}
    for b, R in books.items():
        for d in R:
            ctx_book[id(d)] = b

    for b, R in books.items():
        for d in R:
            a, mine = norm(d["g"]), en_words(d["en"])
            own = {norm(x) for x in (d.get("sy") or "").split(", ")}
            mates = groups.get((b, d.get("sg")), []) if d.get("c") == "S" else []
            for o in mates:  # a Synonyme group fixes the meaning: raten (to advise) + empfehlen (to recommend)
                mine |= en_words(o["en"])
                own.add(norm(o["g"]))
            gmine = german(d, b)

            def same_meaning(x, s):
                """German first: same meaning if the word, or the words around it, are shared.
                English only as a fallback, because many rows have no German synonyms to compare."""
                gx0 = german(x, ctx_book.get(id(x), b))
                gx = gx0 | {norm(x["g"])}
                if s in gmine or (gmine & (gx - {a, s})):
                    return True
                if gmine and (gx0 - {a, s}):
                    return False  # both rows have German words and none is shared: another meaning
                return bool(en_words(x["en"]) & mine)
            fam, other = [], {}
            for ob in order:  # the same word in the other books
                if ob != b and a in rows[ob]:
                    o = rows[ob][a]
                    if (german(o, ob) & gmine) or en_words(o["en"]) & mine or not mine:
                        fam.append(item(ob, o))
                    else:
                        other.setdefault(label(o["en"]), []).append(item(ob, o))
            for s, ctx in sorted(edges.get(a, {}).items(), key=lambda kv: kv[0]):
                same = [x for x in ctx if same_meaning(x, s)]
                if same:  # same meaning: show it from the other books (the own book has it in Syn / its group)
                    fam += [item(ob, rows[ob][s]) for ob in order if ob != b and s in rows[ob]]
                elif s not in own:  # synonym for another meaning of this word
                    lab = label(ctx[0]["en"], mine)
                    other.setdefault(lab, []).extend(item(ob, rows[ob][s]) for ob in order if s in rows[ob])

            def dedup(xs, n):
                seen, res = set(), []
                for x in xs:
                    k = (x[0], norm(x[1]))
                    if k not in seen:
                        seen.add(k)
                        res.append(x)
                return res[:n]
            fam = dedup(fam, 10)
            oth = [[l, dedup(xs, 6)] for l, xs in other.items() if l and xs][:4]
            if a in senses:  # word with several meanings listed in data/meanings.csv: use that list
                own_s = [m for m, syn in senses[a] if en_words(m) & mine or ({norm(x) for x in syn} & (gmine | own))]
                if own_s:
                    others = [(m, syn) for m, syn in senses[a] if m not in own_s]
                    bad = {norm(x) for _, syn in others for x in syn}
                    fam = [x for x in fam if norm(x[1]) not in bad]
                    oth = []
                    for m, syn in others:
                        it = []
                        for w in syn:
                            hits = []
                            for ob in order:  # "ausgehen von" also finds the row "ausgehen (von + Dativ)"
                                k = norm(w) if norm(w) in rows[ob] else next((r for r in rows[ob] if norm(w).startswith(r + " ") and len(r) > 3), None)
                                if k:
                                    hits.append(item(ob, rows[ob][k]))
                            it += hits or [["", w, "", query(w)]]
                        seen_w, one = set(), []  # each synonym once (first book that has it), at most 3
                        for x in it:
                            if norm(x[1]) not in seen_w:
                                seen_w.add(norm(x[1]))
                                one.append(x)
                        oth.append([m, one[:3]])
            for k, v in (("xb", fam), ("xo", oth)):
                if v:
                    d[k] = v
                elif k in d:
                    del d[k]

def word_parts(books):
    """Compound nouns: the two words they are made of ("Teile" line), from data/word_parts.csv."""
    import csv as _csv
    f = P("data", "word_parts.csv")
    if not os.path.exists(f):
        return
    with open(f, encoding="utf-8-sig", newline="") as fh:
        parts = {r["german"].strip(): r["parts"].strip() for r in _csv.DictReader(fh) if r.get("parts", "").strip() not in ("", "-")}  # "-" = no parts on purpose
    for R in books.values():
        for d in R:
            m = re.match(r"^(der|die|das) (\S+?)(,.*)?(\s*\(.*\))?$", d["g"].strip())
            if m and m.group(2) in parts:
                d["wt"] = parts[m.group(2)]


def family_also(books):
    """Verb family: prefix verbs of the same root that are already their own row in the same category
    (stehen: verstehen, entstehen) are named under the "Wortfamilie" button ("fa")."""
    pre = ("ab an auf aus be bei dar durch ein emp ent er fehl fest ge heraus herein her hervor hin hoch los miss mit nach "
           "statt um unter ver voraus vor weg weiter wider wieder zer zu zurecht zurück zusammen über").split()
    core = lambda g: re.sub(r"^sich (etwas )?", "", re.sub(r"\s*\(.*?\)", "", g)).strip()
    for R in books.values():
        parents = {(d["c"], d["fo"]) for d in R if d.get("fo")}
        for d in R:
            if (d.get("c"), d.get("g")) not in parents:
                continue
            b = core(d["g"])
            also = []
            for x in R:
                if x is d or x.get("fo") or x.get("c") != d["c"] or not x.get("pt"):
                    continue
                c = core(x["g"])
                if c != b and c.endswith(b) and c[:-len(b)] in pre and c not in also:
                    also.append(c)
            if also:
                d["fa"] = ", ".join(also)


# ---------- home page, search and total ----------
def label(book, c, tname):
    if c == "S":
        return "Synonyme"
    if c == "P":
        return "Präpositionen"
    if book == "B1":
        return "Kapitel 1 & 2" if c == "1-2" else "Kapitel " + c
    return tname.get(c, c)


def page_counts(v):
    """The same numbers the book page shows on its tabs (same rules as the page code in site/B2.html)."""
    D = [dict(d) for d in v["DATA"]]
    vb = {d["n"].split(",")[0].strip() for d in D if d.get("pt") and d.get("n") and d["c"] not in ("S", "P", "A")}
    for d in D:  # a noun already shown in a verb's Nomen column gets no row of its own
        if d["c"] not in ("S", "P", "A") and not d.get("pt") and not d.get("kp") and re.match(r"^(der|die|das) ", d["g"]) \
                and re.sub(r"\s*\(.*?\)", "", d["g"]).strip() in vb:
            d["c"] = "_" + d["c"]
    base = [d for d in D if d["c"] not in ("S", "P") and not d["c"].startswith("_") and not d.get("fo")]
    rj = lambda c: re.fullmatch(r"[RJ]\d+", c)
    return {
        "W": sum(1 for d in base if not d.get("cp") and not rj(d["c"])),
        "S": sum(1 for d in D if d["c"] == "S"),
        "P": sum(1 for d in D if d["c"] == "P"),
        "A": sum(1 for d in base if d["c"] == "A"),
        "RM": sum(1 for d in base if re.fullmatch(r"R\d", d["c"])),
        "BJ": sum(1 for d in base if re.fullmatch(r"J\d+", d["c"])),
        "G": sum(1 for g in v["GR"] if not g.get("cs")),
        "SG": len(v.get("SG", [])),
        "base": base,
    }


def site_files(vals):
    search, words = [], set()
    for book in BOOKS:
        v = vals[book]
        for d in v["DATA"]:
            search.append([book, d["g"].replace("​", ""), d["en"], label(book, d["c"], v.get("TNAME", {})), d.get("px", "")])
            if d["c"] not in ("S", "P", "AX") and not d.get("cp"):
                words.add(d["g"].replace("​", "").strip().lower())
        for g in v["GR"]:
            search.append([book, g["t"], "Grammatik-Thema", "Grammatik", ""])
    total = f"{len(words):,}".replace(",", ".")

    tok = {"TOTAL": total}
    for book in BOOKS:
        pc = page_counts(vals[book])
        for k in ("W", "S", "P", "A", "RM", "BJ", "G", "SG"):
            tok[f"{book}_{k}"] = pc[k]
        grp = {b: cs for b, _, cs in vals[book].get("BERS", [])}
        for b, cs in grp.items():
            tok[f"{book}_N_{b}"] = len(cs)
        if book == "C1":
            uniq = [d for d in pc["base"] if not d.get("cp")]
            tok["C1_THEMENHEFT"] = sum(1 for d in uniq if d["c"] in grp["NB"] and d["c"] != "NV")
            tok["C1_THEMEN"] = len([c for c in grp["NB"] if c != "NV"])
            tok["C1_LESEN"] = sum(1 for d in uniq if d["c"] in grp["LES"])
            tok["C1_LESETEXTE"] = len([c for c in grp["LES"] if c != "IA"])
            tok["C1_NVV"] = sum(1 for d in uniq if d["c"] == "NV")
    home = open(P("site", "home.html"), encoding="utf-8").read()
    home = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: str(tok[m.group(1)]), home)
    # keep the deploy time that stamp.js wrote last, so a rebuild does not show a fake time
    try:
        old = open(P("index.html"), encoding="utf-8").read()
        m = re.search(r"Zuletzt aktualisiert: [^<]*? Uhr", old)
        if m:
            home = re.sub(r"Zuletzt aktualisiert: [^<]*? Uhr", m.group(0), home)
    except FileNotFoundError:
        pass
    return home, json.dumps(search, ensure_ascii=False, separators=(",", ":")), tok


def build_all():
    out, vals = {}, {}
    books = {b: read_words(b) for b in BOOKS}
    families({b: sorted(R, key=lambda d: bool(d.get("fo"))) for b, R in books.items()})  # notebook rows first, verb family rows last
    word_parts(books)
    family_also(books)
    for book in BOOKS:
        out[book + "/index.html"], vals[book] = book_page(book, books[book])
    home, search, tok = site_files(vals)
    out["index.html"], out["search.json"] = home, search
    return out, tok


def main():
    out, tok = build_all()
    if "--check" in sys.argv:
        stale = [f for f, s in out.items() if not os.path.exists(P(f)) or
                 (f != "index.html" and open(P(f), encoding="utf-8").read() != s)]
        if stale:
            sys.exit("Out of date, run python3 build/build.py: " + ", ".join(stale))
        print("Pages are up to date.")
        return
    for f, s in out.items():
        os.makedirs(os.path.dirname(P(f)) or ROOT, exist_ok=True)
        with open(P(f), "w", encoding="utf-8") as fh:
            fh.write(s)
    print("Built B1, B2, C1, index.html, search.json | Total", tok["TOTAL"])


if __name__ == "__main__":
    main()
