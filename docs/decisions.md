# Decisions and corrections

Settled choices, so they are not undone later. Newest at the top of each section.

## Site and workflow

- 2026-12-29: The teacher's English (blue in the notebook and on the worksheets) has priority. If a dictionary (dict.cc first, then Duden or Langenscheidt) shows it is wrong, keep it visible and correct it with a note; the dictionary wins over the teacher, never memory or forums (Ahsan).
- 2026-12-29: The teacher's English comes first. If it is wrong, the dictionary (dict.cc first, then Duden or Langenscheidt) decides; the teacher's version stays visible with a correction note (Ahsan).
- 2026-12-29: Hints, tips and explanation notes are written in English so they are not missed; German stays for the words, examples and the Bedeutung (German synonym) itself (Ahsan).
- 2026-12-21: In C1 all adjective lists from the notebook live in the Adjektive tab, not as groups in Mein Themenheft or Lesen. Non-adjectives from those pages go to the Lesen group "Essen und weitere Wörter" (Ahsan).
- 2026-12-13: C1 tabs in this order: Wortschatz, NVV, Synonyme, Adjektive. The Adjektive tab holds the B2 adjectives and the C1 adjectives (copies of the notebook rows, notebook rows stay where they are) (Ahsan).
- 2026-12-13: The Synonyme groups live in C1 (own tab), not in B2, so B2 stays smaller (Ahsan).
- 2026-11-22: indem = by doing, by means of; dadurch, dass = as a result of, sometimes weil (teacher, via Ahsan).
- 2026-11-22: All teacher sentences from the PDF "Modalsätze" are on the site ("Alle Sätze aus dem Unterricht" per Grammatik topic), notebook mistakes fixed and tagged "korrigiert" (Heft wording in brackets). mithilfe: with an article always Genitiv; without an article Genitiv or von + Dativ (both as in the teacher's examples).
- 2026-11-22: Each connector gets its own Grammatik topic, it is easier to understand (Ahsan): 4 indem / dadurch, dass (with durch), 5 mithilfe / mithilfe von, 6 ohne, 7 (an)statt. The former overview topic and the former Modalsätze topic are merged into these.
- 2026-11-21: Verb families for all books (Ahsan): every notebook base verb with common prefix verbs (stellen: sich vorstellen, einstellen, ausstellen ...) gets 2 to 7 of the most common ones, folded under it. Prefix verbs already in the same list are not repeated but named ("Auch in dieser Liste"). The new rows are not counted in the numbers.
- 2026-11-21: Verb families (biegen: abbiegen, einbiegen, umbiegen, verbiegen) are extra rows marked "new", folded under the notebook verb and opened with a triangle, like "Lösung" in Grammatik (Ahsan). Trial with biegen first; other verbs only when Ahsan asks.
- 2026-11-21: Compound nouns in all three books show their parts (under "Teile" in the Nomen column, data/word_parts.csv; Ahsan: the noun of the part belongs in the Nomen column, not in the English box), German only, no English for the parts (a part alone can mislead: Folge in Reihenfolge is not "consequence"). Opaque words (Verbrauch, Begriff, Gehalt, Haushalt, Mittelalter, Rucksack) get no parts (Ahsan asked for parts to help memorize).
- 2026-11-21: Words that look similar but mean something else (stornieren / stören) get their own row directly below the notebook word, with a "Verwechslungsgefahr" note. The notebook order is not changed (Ahsan).

- 2026-11-21: Each meaning in meanings.csv shows at most the 3 most common synonyms; first from the three books, otherwise checked online (Duden). beibringen = to teach (Ahsan), so it belongs to vermitteln "to impart knowledge, to teach", not to "to convey".
- 2026-11-21: vermitteln also means to mediate (Ahsan). Multi-meaning words are listed in data/meanings.csv so every row shows the other meanings.
- 2026-11-21: Same word with the same meaning twice in one chapter or category: keep it once (Ahsan).
- 2026-11-21: Families compare German words (synonyms, Synonyme group, word family) to decide the meaning; English is only a fallback (Ahsan).
- 2026-11-21: C1 corrections checked: das Schönheitsbewusstsein (das Bewusstsein is neuter), Zweckentfremdung = use of housing for another purpose, einspeisen = feed electricity into the grid, die Förderung = promotion / funding, die Aufmerksamkeit = attention; added: Energieeffizienz (noun: energy efficiency), sich einen Vorteil verschaffen (to gain an advantage).
- 2026-11-21: A word with several meanings shows the synonyms of all its meanings: same meaning in Syn and Familie, other meanings in the "Auch" line, labelled with the meaning (Ahsan wants to see both when revising).
- 2026-11-20: Synonyms form one family across all three books: a pair linked in one book is linked in every book that has both words, and each word shows its family from the other books ("Familie" line).
- 2026-11-20: Home page numbers are always calculated from the data, never typed.
- 2026-11-20: Synonyms two-way everywhere. Exceptions only when the target row has a different meaning or the words are related but not equal; they are listed in one_way_synonyms.csv. Example: scheinbar lists anscheinend, but not the other way (standard German: scheinbar = only seemingly).
- 2026-11-20: Keep the toggle "My Notebook / Sort by Topics" (notebook order is the default). It appears in every category where all words have a topic (`theme` column).
- 2026-11-20: One page design for B1, B2 and C1 (site/B2.html). B1 chapters moved into the left sidebar like the B2 and C1 topics. Ahsan will review; undo with git revert if he does not like it.
- 2026-11-20: Content lives in `data/` tables; pages are built from it. The repo must be enough to rebuild the site without any outside service.
- 2026-11-20: C1 has two groups: "Mein Themenheft" (topics the teacher gave) and "Lesen" (words from the reading texts). The "Some NVV" page is its own category (Nomen-Verb-Verbindungen); the "Imp Adj" page is "Wichtige Adjektive". Lesen categories are named after the text they come from (the notebook only says "Lesen").
- 2026-11-12: Favicon is the German flag without a letter.
- 2026-11-01: Bookmark star dark blue (was gold). Total counter in the middle of the footer row, next to the copyright.
- 2026-11-03: B2 Nomen-Verb-Verbindungen: no Nomen column (it was empty).
- 2026-11-07: Under each verb, small lines link the matching Nomen-Verb-Verbindungen and adjectives that exist in the data.
- 2026-11-08: Synonyms are linked in both directions, no limit of two.

## Meanings and forms (B1, B2)

- stornieren = to cancel (a booking, an order). Different word from stören / die Störung (fault, disruption): the lift sticker "Störungen am Aufzug?" means "Problems with the lift?", not cancelling.

- aufgeregt sein = to be nervous, to be keyed up (with children: excited). For positive excitement German usually says begeistert sein.
- erreichen = to reach (a person, a place, a goal), not only by telephone.
- aufsteigen is the verb for der Aufstieg (career: to be promoted, to move up). It is not a synonym of die Gehaltserhöhung.
- das Erfordernis is neuter.
- Anforderung synonyms: Voraussetzung, Erfordernis, Forderung, Bedarf, Bedingung (Bedarf included on Ahsan's request).
- zusagen ~ akzeptieren, annehmen. beifügen, beilegen, anhängen are linked as synonyms (attach / enclose).
- einen Blick werfen = to take a quick look.
- Zugang vs Zugriff kept together in B2 Beruf: Zugang = access (to a system, room; account, credentials); Zugriff = access to data (read / write rights).
- Erlaubnis, Genehmigung, Zustimmung kept next to Berechtigung in B2 Beruf.
- die Rücksprache ~ die Beratung (consultation before deciding).
- brauchen = to need / to take (time), in B1 Kapitel 1 & 2.
- die Lüge has the verb line lügen, anlügen.

## C1 notebook corrections (shown on the site as "korrigiert")

- voraussetzen: notebook "to require / to presuppose / to support"; it does not mean to support (= unterstützen); third meaning is to suppose / to assume.
- "ein vielversprechende Lernmethode": die Lernmethode is feminine, so eine vielversprechende Lernmethode.
- Das Bewerbungsvideo: the notebook word is wechselnd (changing), not the verb wechseln; aufwändig is the notebook spelling (aufwendig is also correct).
- das Schönheitsbewusstsein: notebook wrote "die"; correct article is das.
- die Zweckentfremdung: notebook "misuse for another person"; means use for another purpose (for example a flat used as a holiday rental).
- einspeisen / eingespeist: notebook "einspeichern / to dissolve"; correct is einspeisen = to feed in (electricity into the grid).
- entlasten: notebook had no meaning; added "to relieve, to ease the burden".
- die Förderung: notebook "to promote" (that is the verb fördern); the noun = promotion, funding.
- die Aufmerksamkeit: notebook "ability to learn"; means attention.
- die Reaktionsfähigkeit herabsetzen: notebook "reduce performance"; more exact: to reduce the ability to react.
- der Medienwandel was written twice in a row (no. 43 and 44); kept once with a note.
- Words that appear in several topics (die Kostenübernahme, gewährleisten, anspruchsvoll, unterhaltsam, ermöglichen and others) stay in every topic and are counted once.
- Nomen-Verb-Verbindungen belong to C1 (Ahsan, 2026-11-26): the 190 entries from the B2 Redemittel PDF were moved into the C1 tab "Nomen-Verb-Verbindungen".
- Nomen-Verb-Verbindungen are not vocabulary (Ahsan, 2026-11-29): in C1 they have their own top section next to Wortschatz, in the order of the Kontext C1 list, then the Redemittel-only entries, then the C1 notebook entries.
- Grammar explanations are written in English (Ahsan, 2026-12-13): rules, notes, captions, reasons. Example sentences, grammar terms and connectors stay German.
- B2 Beruf has three CV categories: J14 Integration & Schnittstellen, J15 Elektronik & Machine Learning, J16 Aus B1, B2 & C1 (words from the three books first, new words only where the books have none). No job titles or sentences about his employers (Ahsan, 2026-12-30). Redemittel categories in Beruf are J10 to J13 (site/B2.html checks J1[0-3]).
- Urdu meanings (Ahsan, 2026-12-31): Urdu script, contextual meaning, not word-by-word; follows the corrected meaning when there is a korrigiert note. Column `urdu`, NVV first. Ahsan (native speaker) reviews on the live site; his corrections are final.
