# Working on this repo (read first)

Ahsan Tanveer's German learning site (B1, B2, C1). Live: https://ahsantanveer.vercel.app/
Read `README.md` for the folder layout and the column meanings, and `docs/decisions.md` before changing any meaning, form or synonym.

## Workflow

1. Change content only in `data/<BOOK>/` (mostly `words.csv`). Change design only in `site/` (one design, `site/B2.html`, for all books, so a change there affects B1, B2 and C1). Never edit `B1/`, `B2/`, `C1/`, `index.html` or `search.json` by hand: they are build output.
2. `python3 build/build.py` then `python3 build/check.py` (must show 0 errors; read the warnings).
3. Look at the result in a browser (desktop and phone width) for anything visual.
4. Add a line to `CHANGELOG.md`. If Ahsan settled a meaning or rule, add it to `docs/decisions.md`.
5. Commit, but **push only when Ahsan says "push"**. After pushing, check the Vercel status:
   `gh api repos/ahsantanveer64/Deutsch-Vocabulary/commits/<sha>/statuses --jq '.[0].state'` until `success`.

A GitHub Action (`.github/workflows/build.yml`) also rebuilds and checks on every push that touches `data/`, `site/` or `build/`, so edits Ahsan makes on GitHub go live by themselves. Still build and check locally before committing.

## Ahsan's rules

- **No em-dashes anywhere** (content, examples, notes, design, commit messages, replies). Use commas, colons or "to".
- **Light backgrounds** only.
- **Never remove anything that comes from his notebook.** Keep the notebook's order and structure. If a notebook entry is wrong, keep it and fix it with a `correction` note (red "korrigiert"), showing what the notebook said.
- **English meanings:** follow the teacher's English (written in blue in the notebook). The teacher is not a native speaker and can be wrong: his English has priority, but when dict.cc (then Duden or Langenscheidt) shows it is wrong or misleading, keep his version visible and fix it with a `correction` note citing the dictionary. Meanings must be correct in context; do not narrow a meaning to one situation (for example, erreichen is not only "to reach by phone").
- **Examples:** always own sentences, never copied from Klett, Netzwerk or any book. Where natural, set them in IT / corporate / job-interview contexts.
- **Synonyms:** two-way. If A lists B and B is a row in the same book, B must list A. More than two synonyms is fine when they exist in the data. A link may stay one-way only if the pair is listed in `data/<BOOK>/one_way_synonyms.csv` with the reason (for example: the other row means something else); `check.py` fails on any other one-way link. Across books: if two words are synonyms in one book and both exist in another book, link them there too (or list the pair in that book's `not_linked.csv` with the reason); check.py warns otherwise. The "Familie" line (same word and same-meaning synonyms in the other books) and the "Auch" line (synonyms for the word's other meanings, from any book, grouped by meaning) are built automatically. Synonyms that are only similar get a note on the difference. A word with several meanings goes into `data/meanings.csv` (one line per meaning with its synonyms); when a word appears in several rows with different meanings, each row only lists synonyms of its own meaning.
- **Look-alike words** (stornieren / stören): add the look-alike as a new row directly below the notebook word (order value + 0.5), note starting with "Verwechslungsgefahr:". Never reorder the notebook.
- **Nouns** with article and plural; **verbs** with Präsens (er-form), Präteritum, Perfekt with hat/ist; reflexive and fixed prepositions marked.
- Accuracy first: "there should be no mistake". When unsure about a form or meaning, check and say so.
- **Check every grammar rule, meaning or form in a dictionary before stating it** (Ahsan): dict.cc first, then Duden or Langenscheidt. Never from memory, forums or blog posts. If the dictionary cannot be opened, say so instead of guessing. Do not state a rule more strictly than the dictionary does (example: mithilfe von + Dativ is also correct with an adjective, as in the teacher's "mithilfe von modernen Geräten").
- Bookmark stars are dark blue and stored per book (`wb-stars-B1`, `-B2`, `-C1`).
- Home page: the footer "Total" counts every word once across all books (no Synonyme/Präpositionen copies). The build computes it.

## Adding things

- **New words:** add rows in notebook order with the next `order` value (decimals like `12.5` are fine for inserts), `group` = `nb`.
- **New category:** add the code to `CH`, its name to `TNAME` and `TSHORT`, and to a group in `BERS` (and `CAT2B`) in `book.json`.
- **New book (e.g. C2):** create `data/C2/` like `data/C1/`, add `"C2": "B2"` to `BOOKS` in `build/build.py`, a `site/C2-overrides.json` with its texts (copy `C1-overrides.json`), a card in `site/home.html`, and the level to the search loop in `site/home.html`.
- **Verb family (Wortfamilie):** every notebook base verb with common prefix verbs has one (B1, B2, C1; in B2 under the row in "Unregelmäßige Verben"). When a new base verb is added, add its family too. Add the related prefix verbs as rows directly below the notebook verb (order + 0.1, 0.2 ...), with `added_synonym` = 1 ("new"), `family_of` = the notebook verb, full verb forms, own example and a note starting "Wortfamilie:" on the difference. `copy` = 1 if the verb is already a notebook word somewhere. A prefix verb that is already a row in the same category is not repeated; the page lists it as "Auch in dieser Liste". Family rows are not counted in any number (tabs, sidebar, Total) and take no part in the synonym checks. The page folds them under the notebook verb (triangle "Wortfamilie: n Verben"); in search they show as normal rows.
- **Compound noun:** add a line to `data/word_parts.csv` (`Spracherwerb`, `die Sprache + der Erwerb`; `-` for a word that is not a real compound, e.g. `Ausbildung`). check.py warns when a noun looks like a compound and is missing. Use the correct noun of each part with its article (Studien- = das Studium, Noten- = die Note); a verb or adjective only when there is no fitting noun. Leave out words whose parts mislead.
- **Pop-up card for a new word:** add it to `lexicon.json` (verbs: `"word": [Präteritum, Perfekt, reflexive, noun, english]`; other words: `"adj:word": ["", "", "", "", english, example]`).

## Sources

Notebook scans are in `sources/notebooks/`. The C1 notebook transcription is in `sources/C1/transcription/` (one file per page range, `#` lines mark topic and Lesen headings).
