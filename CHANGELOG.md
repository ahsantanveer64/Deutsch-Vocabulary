# Changelog

One line per change, newest first. Add a line here with every push.

## 2026-12-29
- 2026-12-31: C1 NVV audio: the word button now reads Infinitiv and Perfekt in German, then the Urdu meaning (when the Urdu column is on). Own speaker button in the Urdu cell. Uses an Urdu voice of the device (ur-PK); without one it says so.
- 2026-12-31: C1 NVV: Urdu column (اردو) next to Englisch for all 215 entries, meaning in context (from the checked English and Bedeutung, not word by word). Nastaliq font (Noto Nastaliq Urdu, OFL) saved in fonts/, right to left; on phones it shows under Englisch. Button اردو shows or hides it (remembered); Urdu is also searchable. Waiting for Ahsan's review.
- 2026-12-30: B2 Beruf: removed the CV sentences (Redemittel: Meine Projekte, no job titles or company lines). "Aus B1, B2 & C1: Projekte erklären" now holds 267 words already learned in the three books that fit the CV (documents and data, delivery and logistics, checking and changing, methods, problems, skills, learning), grouped by topic; synonyms linked both ways.
- 2026-12-30: B2 Beruf, built from Ahsan's CV: 4 new categories. Integration & Schnittstellen (EDI, SAP, migration, APIs, 53 words), Elektronik & Machine Learning (PCB, sensors, ML, 45), Projekte erklären (101 work words copied from B1, B2 and C1), Redemittel: Meine Projekte (31 sentences about Merck, Heraeus, AMROY and his projects). All meanings checked in dict.cc, genders and plurals in Wiktionary; synonyms linked both ways.
- 2026-12-29: C1: Kursbuch Modul 1 "Mein Beruf und ich" (1a, 1b). New Lesen group with 12 nouns (synonym pairs two-way, the 2 non-fitting words noted), 11 adjectives in the Adjektive tab (sorgfältig, präzise, unauffällig, unbemerkt, angestrengt, uninteressant, berufs-, krankheits-, alters-, ernährungs-, urlaubsbedingt) with an English note on -bedingt; komplex now lists vielschichtig.
- C1 NVV 4, 13, 25, 29: Verwechslungsgefahr note on Absicht / Ansicht / Aufsicht / Aussicht (Langenscheidt, LEO) (Ahsan).
- C1 NVV 29: note adds "to give hope of something" and "not: to encourage (= ermutigen)" (Ahsan).
- C1 NVV: every entry (215) now has a plain English explanation under the Bedeutung and a second own example sentence (Ahsan). NVV 194 mit etwas einhergehen: "px=mit + Dat" was in the synonym field, moved to the preposition field.
- C1 NVV 29 etw in Aussicht stellen: Bedeutung from the Kontext PDF added (was missing), English note in plain words (PONS: to promise sb sth).
- C1 NVV 23 / 24 (einen Auftrag geben / erteilen, etw in Auftrag geben): English notes on the difference (person vs thing), checked in Wiktionary.
- C1 NVV 21 sich etw zur Aufgabe machen: Bedeutung now as in the Kontext PDF ("aktiv sein für etw. / sich für etw. einsetzen") with an English note on this sense of sich einsetzen (Duden: sich zum Ziel setzen). NVV 19: English back to the teacher's "to report someone, to file a complaint", plus "(with the police)".
- All books: hints, notes and korrigiert texts translated to English (375 different texts, 433 rows), e.g. Wortfamilie, Verwechslungsgefahr, "Heft: ... Richtig: ..." now "Notebook: ... Correct: ...". The labels Wortfamilie and Verwechslungsgefahr and all German words, forms and examples inside the notes stay German (Ahsan).
- C1 NVV 19: Bedeutung note now in English (Ahsan: hints and tips in English).
- C1 NVV 19: the difference to Beschwerde einreichen now sits in the Bedeutung column (new field meaning_note, shown under the Bedeutung in the NVV tab) and as a second example sentence; English shortened to "to report to the police" (Ahsan).
- C1 NVV 19 Anzeige erstatten: English now "to report someone to the police, to press charges"; note on the difference to Beschwerde einlegen / einreichen (Duden).
- All books: rows are tinted more clearly on hover, and a tap or click on a row marks it (darker tint, lines above and below, thick left bar) so you can find your place again; tap again to unmark. The marked row is remembered per book (wb-sel-B1/B2/C1). Works on phone too.

## 2026-12-24
- C1: Kursbuch exercise "spannend": 12 adjectives in the Adjektive tab (interessant, fesselnd, mitreißend, packend, bewegend, aufwühlend, langweilig, schleppend, öde, einförmig, nichtssagend, ermüdend; theme Kunst, Musik & Medien, with Gegenteil and synonyms) and 6 expressions as Lesen group "Ausdrücke: spannend erzählen" (wie Pilze aus dem Boden schießen, einer Sache auf den Grund gehen, involviert sein, in eine Rolle schlüpfen, über etwas reflektieren, etwas in Ordnung finden). Meanings checked in dict.cc.

## 2026-12-21
- C1 NVV tab: page selector "Seite Alle 1 to 11, Weitere" in place of the word-type bar (Ahsan, to learn page by page). Pages follow the Kontext C1 PDF (Seite 1 = Nr. 1 to 15 ... Seite 11 = Nr. 166 to 180); Weitere = Nr. 181 to 215 (Redemittel and Heft). Page ranges are NVP in data/C1/book.json; the chosen page is remembered.
- C1 NVV tab: the word-type filter bar (Alle, Verben, Nomen, Andere, + Präp., sich, Markiert) is hidden there (Ahsan); search results still show it.
- C1: the adjective groups (Gehobene Adjektive, Wichtige Adjektive, Adjektive: Lernen und Sprache, Adjektive: Arbeit und Einkommen, Bewerten und Essen) moved into the Adjektive tab (Ahsan); same word twice there is kept once, with meanings, notes, corrections and synonyms merged. The 14 rows that are not adjectives (eating verbs, anstreben, die Quote, die Schattenseite, 3 noun phrases) are now the Lesen group "Essen und weitere Wörter". Adjektive tab: 507 words.
- C1: notebook pages 43 to 71 added (C1_1_Vocab_1.pdf), 521 rows in notebook order. Mein Themenheft: Leistungssport, Antibiotika-Alternativen, Berufswahl und Karriere. Lesen: Gleichberechtigung und Gender Pay Gap, Adjektive: Arbeit und Einkommen, Berufung und Berufswahl, Bewerten und Essen, Die Kartoffel, Das Grundgesetz, Sport als Allheilmittel, Der innere Schweinehund. 23 Wortfamilie rows (klagen, wählen, greifen, halten, steuern, werben, wecken, klären). 54 new adjectives also in the Adjektive tab. Genders, plurals and verb forms checked against Wiktionary, Duden and dict.cc; 31 notebook slips marked korrigiert (e.g. die Mannschaft, der Ernährungsplan, der Wirkmechanismus, westlich, beinhalten = to contain, knabbern / knacken: the k is spoken). Transcription in sources/C1/transcription/p43 to p69; sources/notebooks/C1_Heft_1.pdf now has all 71 pages.

## 2026-12-13
- B2 Grammatik: new topic 11 Konjunktiv II from the notebook (7 pages): own forms, würde + Infinitiv, Vergangenheit with hätte / wäre, modal verbs (Rule 1 and 2), Passiv (wäre + Partizip II + worden), Übung. Corrected: Pässierte, Kännte, in Kino, durftest, präzieren, English "if I would have known". Forms checked in Wiktionary conjugation tables and Duden.
- C1: new tab Adjektive (Wortschatz, NVV, Synonyme, Adjektive): the 319 B2 Adjektive rows moved to C1 (old_category B2-A), plus 131 C1 adjectives from the Themenheft and Lesetexte as copies (old_category C1-<cat>, sorted into the same themes, Gegenteil left empty for now). B2 has no Adjektive tab any more. Back-links: umweltfreundlich, nachhaltig, fortschrittlich / zukunftsorientiert; one-way: leidenschaftlich / begeistert, komplex / schwierig.
- C1: Synonyme tab placed after NVV (Wortschatz, NVV, Synonyme), also on the home page (Ahsan).
- Synonyme moved from B2 to C1 (Ahsan: B2 has too much): all 230 rows in 101 groups are now the C1 tab "Synonyme" (old_category B2-S); B2 has no Synonyme tab any more; home page card moved to C1; B1 "Auch in" links now point to C1. C1 back-links added where the moved words meet C1 rows (Datensicherheit, umsetzen, bewerten, überwinden ...); one-way pairs with reasons in data/C1/one_way_synonyms.csv; verarbeiten / bewältigen in C1 not_linked.
- C1 notebook: new topic 7 "Gehobene Adjektive" (59 rows: better words for gut, schlecht, wichtig, viel, einfach, schwierig, schön, interessant, alt, schnell, teuer, billig, richtig, falsch, modern, vielleicht, schlimm, möglich, plus die Schattenseite), the simple word as Syn, notebook English (missing ones from dict.cc), own examples; korrigiert: entscheident, Kostintensiv, unter Umstände, Katastraphal, überholt = traditional. NVV 214 Vorkehrungen treffen, 215 Konsequenzen in Kauf nehmen. Synonym back-links in C1, eventuell / vielleicht linked in B1, anspruchsvoll / schwierig listed in B2 not_linked.
- Grammar (B1 and B2): all explanations now in English (rules, notes, table captions and headers, explanation columns, "Why" in typical mistakes, picture boxes, decision paths, comparisons, verb cards, connector notes, B1 cheat sheet, the reason in brackets after Übung answers). German stays for example sentences, grammar terms (Nebensatz, Partizip II, Genitiv …) and the connectors themselves (Ahsan).

## 2026-12-12
- Audio voice chooser added and removed again (Ahsan): audio works as before.

## 2026-12-01
- C1 Nomen-Verb-Verbindungen: new "Bedeutung" column (as in the Kontext C1 list) between Partizip II and Englisch; it shows the German meaning that was the Syn line, so the Syn line is hidden in this tab. Search results keep the normal layout.

## 2026-11-29
- Nomen-Verb-Verbindungen numbered 1 to 213 (grey badge before each phrase, follows the list order). On phones the section tab reads "NVV" so the two C1 tabs fit.
- C1: Nomen-Verb-Verbindungen are now their own top section next to Wortschatz (not vocabulary, Ahsan). Removed from the "Mein Themenheft" sidebar group (topics renumbered 1 to 6); Wortschatz count no longer includes them. Shared design: optional "NV" section, shown only in books that have NV rows.
- C1 Nomen-Verb-Verbindungen tab now starts with the Kontext C1 list (180 entries in its order), then the 10 Redemittel-only entries, then the 23 entries from the C1 notebook page (their own order kept) (Ahsan).
- C1 Nomen-Verb-Verbindungen: the 180 entries from the Kontext C1 list now follow its order exactly (pages 1 to 11); the 10 entries that are only in the Redemittel notebook (Angst machen, Auffassung, Aufregung, Beweis, Einfluss, Gespräch führen, Schutz, Verabredung, Verlegenheit, Zweifel haben) moved to the end. zu dem Schluss kommen stays right after Schlüsse ziehen (same list entry).

## 2026-11-26
- Moved all 190 Nomen-Verb-Verbindungen from B2 (Redemittel, R1) to C1 "Nomen-Verb-Verbindungen" (now 213), after the 23 C1 notebook entries, order kept, old_c = B2-R1. B2 Redemittel now starts with Sprechen Teil 2; home card link updated. C1 back-links added for auffallen, beeinflussen, sich entschließen, hinterfragen, berücksichtigen, hervorheben, vereinbaren.

## 2026-11-23
- Konnektoren: dadurch, dass and indem now use the teacher's English from topic 4 (as a result of, sometimes = weil; by doing, by means of).
- Konnektoren: full re-check against dict.cc and Duden: aufgrund dessen = as a result of this; sodass also "with the result that"; als = when (past), wenn = when / whenever; bei = at, while (beim + Verb); wie wenn marked umgangssprachlich, zudem gehoben, zwecks formal; wegen / während + Genitiv (ugs. auch Dativ); removed unsourced notes (da "oft am Satzanfang", ehe "gehoben"); als ob / als wenn "meist Konjunktiv"; sondern and entweder … oder examples simplified; Pos. 0 note no longer says "only five".
- Konnektoren: nämlich in the Grund group now reads "because (gives the reason afterwards)", second meaning "namely, to be precise" as a note (Duden: begründend = denn; erläuternd = und zwar; dict.cc: 'cause, namely).
- B2 Grammatik: new group "Überblick" with topic 10 "Alle Konnektoren bis B2": 84 connectors in 11 meaning groups (Grund, Folge, Gegengrund, Gegensatz, Zweck, Zeit, Bedingung, Vergleich, Art und Weise, Aufzählung, Indirekte Frage) with English, word-order type (Pos. 0, Pos. 1, im Satz, Nebensatz, Präposition + Kasus, zweiteilig, zu + Infinitiv) and own example; filter by type and search. Word class and case checked in Duden. Design: new optional "kx" connector list in the grammar renderer.
- B2 Grammatik: new group "Modalverben" with topic 9 "Alternativen zu Modalverben" from the notebook (Kapitel 2): one card per modal verb and meaning with its zu-Infinitiv alternatives, 25 class translations, Übung (choose the modal verb). Notebook errors kept with korrigiert notes (Es ist verpflichtet, Wir haben Wunsch, Mann soll, Internet without article, die Lust, Ihnen/deiner). Design: verb cards can show modal sentence → alternatives and a korrigiert note.
- B2 Grammatik "Infinitiv ohne zu": removed the green "Achtung: mit zu" group (haben/sein + zu, es bleibt, scheinen, brauchen) and the Übung items, mistake card, notes and examples that belonged only to it.
- B2 Grammatik "Infinitiv ohne zu" reorganised: three colour groups of verb cards (red kein zu, orange mit oder ohne zu, green Achtung: mit zu), each with one example and English; typical mistakes as cards; flow, comparison and duplicate tables removed. Design: new optional "vg" verb-group block in the grammar renderer.
- B2 Grammatik: new group "Infinitiv" with topic 8 "Infinitiv ohne zu": verbs that never take zu (Modalverben, werden, würde, lassen, bleiben, gehen, hören, sehen, fühlen, spüren), verbs with or without zu (helfen, lernen, lehren), look-alikes that need zu (haben, sein, es bleibt, scheinen, brauchen), typical mistakes, Übung. Rules checked in each verb's Duden entry.

## 2026-11-22
- Full check (Wiktionary, Duden, LanguageTool): fixed B2 J9 "das Feld" example quote („Status“), B1 Kap. 4 "Fortbildung" example to Cloud-Computing (Duden), B2 Grammatik ohne dass example to "bemerkten" (matches "lief").
- Topic 5 boxes both say how they work with an adjective: Genitiv -er (mithilfe moderner Technologien), von + Dativ -en (mithilfe von modernen Geräten).
- Grammatik boxes: the round icon (G, D, 1, 2, 3 …) is centred again; the darker subtitle style had also hit the icon.
- B2 Grammatik topic 5 (mithilfe), final rule checked in dict.cc and Duden: rule table (article word → Genitiv; adjective / viele without article → both; only noun or name → von + Dativ) and "Typische Fehler" cards (von den Bemühungen, von meinem Manager, von USA, Kollegens, von externer Berater). CLAUDE.md: check every rule in dict.cc first.
- Grammatik boxes: the line under each box title (e.g. "mit Artikelwort (immer) oder Adjektiv") and the short explanation are now dark and bold enough to read, not light grey.
- B2 Grammatik topic 5: mithilfe + Genitiv also with possessive and kein- articles (meines Managers, meiner Chefin, keiner …): box, rule, path, a comparison example, one new gap (meines) and two sentences.
- B2 Grammatik list grouped: PASSIV (1 to 3) and MODALSÄTZE (4 to 7), with short titles (also in the phone menu); topic 4 title without "(Modalsätze)". Removed duplicates of the teacher lists ("Mehr Beispiele", "Im Beruf" rows) and the one-row table "Präposition (+ Nomen)" in topic 4.
- B2 Grammatik topic 4: meanings as the teacher gives them: indem = by doing, by means of (Mittel); dadurch, dass = as a result of, sometimes weil. Boxes, rule, path and the comparison (new example: Bürgermeister, dadurch, dass = weil) updated.
- B2 Grammatik: all 73 example sentences from the teacher's PDF "Modalsätze" (27 pages) added as "Alle Sätze aus dem Unterricht" in topics 4 (indem / dadurch, dass: 12), 5 (mithilfe: 16), 6 (ohne: 19) and 7 (statt: 26), in the PDF's order, with the teacher's English, audio and tags (aus dem Unterricht / korrigiert / besser mit zu). The old tables "Beispiele aus dem Unterricht" in 6 and 7 are replaced by these complete lists. mithilfe rule softened: without an article both Genitiv and von + Dativ are used (teacher: mithilfe von modernen Geräten).
- B2 Grammatik: mithilfe has its own topic 5 "mithilfe + Genitiv / mithilfe von + Dativ" (Ahsan: each connector in its own space): two boxes, "Genitiv oder von + Dativ?" (incl. the notebook mistake von den Bemühungen), 3-step path, rule table incl. mit ihrer Hilfe, mithilfe oder durch?, 7 clickable gaps (mithilfe / mithilfe von / der / des / eines), 20 own sentences. Topic 4 keeps indem, dadurch, dass and durch (3 more durch sentences). Now 7 topics: ohne 6, statt 7.
- B2 Grammatik: topic 4 is now only indem / dadurch, dass (Ahsan): the old overview "indem, ohne, (an)statt: das Grundmuster" is gone (ohne and statt have their own topics), and topic 5 "Modalsätze" is merged into it (all its tables, notes, corrections and exercises kept). Visual layout: three boxes (indem, dadurch, dass, durch / mithilfe), "Ein Satz, drei Versionen", 3-step path, 8 clickable gaps (incl. indem vs in dem), 30 own sentences (indem 12, dadurch, dass 12, durch / mithilfe 6). Now 6 topics: ohne is 5, statt is 6.
- B2 Grammatik topic 6 (ohne … zu / ohne dass) in the visual layout: three boxes (ohne … zu, ohne dass, ohne + Akkusativ), "Wer macht etwas nicht?" contrast, 3-step path, 8 clickable gap exercises (incl. gelesen zu haben, gefragt zu werden), and 24 own sentences (12 each) with Modalverb, Partizip II Perfekt / Passiv and Konjunktiv II Vergangenheit (incl. ohne dass … bemerkt hätte).
- B2 Grammatik topic 7: 33 new own sentences, 11 each for (an)statt … zu, (an)statt dass and stattdessen, each with English and a tag (Modalverb, Partizip II Perfekt / Passiv, Konjunktiv II Vergangenheit), audio and coloured blocks, in folds "Sätze mit …"; searchable. grammar.json: new optional field exsets.
- B2 Grammatik topic 7 ((an)statt … zu / (an)statt dass / stattdessen) in the visual layout: three boxes (zu + Infinitiv, dass + Verb am Ende, stattdessen + Verb auf Position 2), a contrast "anstatt dass oder stattdessen? Was wird gemacht?" (rejected action red, chosen action green), a 4-step path incl. statt + Genitiv, coloured blocks, and 7 new clickable gap exercises (incl. trotz vs statt). Renderer: three-box picture, own legend and contrast block per topic.
- C1 from new notebook pages: two new Lesen categories after "Das Bewerbungsvideo": "Wichtige Verben" (17, notebook "Imp verbs") and "Adjektive: Lernen und Sprache" (34, notebook "Adj", incl. 3 phrases). Words already elsewhere in C1 are kept (notebook) but counted once. Das Bewerbungsvideo: aufwendig → aufwändig (notebook spelling), wechseln → wechselnd (changing, as in the notebook). Corrections: voraussetzen ("to support" in the notebook), "ein vielversprechende Lernmethode" → eine. Synonyms linked: berücksichtigen, verdeutlichen ~ veranschaulichen, aussagekräftig ~ informativ, aufschlussreich.
- Copyright year changed to © 2024 Ahsan Tanveer (all pages and README).

## 2026-11-21
- B2 Grammatik, topic 1 (Passiv: wurde oder war?) in a new visual layout (trial): "Auf einen Blick" picture (Vorgang → Zustand), Hilfsverb and Partizip II as coloured blocks in the examples, a yes/no path instead of the decision table, 3 examples first, a clickable Übung (pick wurde / ist / war ..., turns green or red), mistakes as ✗ / ✓ cards, and the other tables, tips and more examples folded away.
- Wortfamilie closes by itself: a click on another word, row or anywhere else on the page closes the open family; only one family is open at a time. Clicks inside the family or in a pop-up card keep it open.
- Pop-up card for scheinen (B1, C1) now shows the noun der Schein, -e.
- scheinen (B2 Unregelmäßige Verben, C1 Streit schlichten): Wortfamilie with erscheinen and bescheinigen (in B2 erscheinen is already in the list, so it is named under the button); Adj line scheinbar, anscheinend; C1 row got the noun der Schein.
- Home page: on screens 1300 px and wider the three books stand side by side (B1, B2, C1 in one row); smaller screens unchanged.
- The "Verb" badge after the er/sie/es line is gone (the conjugation already shows it is a verb).
- Wortfamilie looks like a tree: when open, a line runs from the root verb down to each family verb (├ / └), the family rows have a light tint of the colour theme and are indented, and the prefix is coloured (**an**binden, **ein**binden) so the root verb stands out. On the phone the family cards are indented under the root verb.
- Book pages use more of a big monitor: maximum width 1880 px (was 1480 px); smaller screens unchanged.
- Column resizing fixed: a column now follows the mouse exactly (also with a larger font size, which used to make it jump), widening takes the space from all columns to the right instead of getting stuck at the next column, and tables without verbs (hidden Präteritum / Partizip II) keep their own widths. "Breiten zurücksetzen" resets both. Old saved widths (which could squeeze the Vokabel column after the verb columns were hidden) are dropped once, and saved widths that would make a column narrower than 50 px are ignored.
- B2 Wichtige Verben & Nomen: new row machen (to make, to do; marked "new", synonym tun) with its Wortfamilie folded under it: anmachen, ausmachen, aufmachen, zumachen, mitmachen, nachmachen, abmachen, vormachen, weismachen.
- Verb families for all three books: 60 notebook base verbs (B1 9, B2 49 with biegen, C1 2) now have 229 prefix verbs folded under them (e.g. stellen: sich vorstellen, einstellen, ausstellen, feststellen, bestellen, darstellen), each with all forms, meaning, own example and a "Wortfamilie" note on the difference. Prefix verbs already in the same list are named under the button ("Auch in dieser Liste"). New rows are not counted (Total back to 4.849) and are left out of the synonym checks.
- The tag on rows that are not from the notebook now says "new" instead of "ergänzt".
- Verb family rows fold under their notebook verb: B2 biegen shows a "Wortfamilie: 4 Verben" button, the triangle opens abbiegen, einbiegen, umbiegen, verbiegen below it. New column family_of in words.csv.
- B2 biegen (trial for verb families): Perfekt corrected to "hat gebogen / ist gebogen" (to bend = hat, to turn = ist) with a second example; abbiegen, einbiegen, umbiegen, verbiegen added directly below (marked "ergänzt", note "Wortfamilie: ..."); biegen in meanings.csv. Ahsan will decide after review whether to do this for other verbs.
- 147 more compound nouns got their parts (Mindestlohn, Medienkompetenz, Selbstreflexion, Kaltmiete, Hochschule ...), now 1,227 in total. Prefix words that are not real compounds (Ausbildung, Rückgabe, Überstunde, Mannschaft) are marked "-" in word_parts.csv. check.py warns about any new noun that looks like a compound and has no line yet. README: ready-made prompt for a new chat. Git remote updated to the repo's new address.
- Tables without any verb (for example C1 Schönheitsoperationen, or the "Nomen" filter) hide the empty Präteritum and Partizip II columns, so Nomen, Englisch and Beispielsatz get the space.
- Parts of compound nouns moved from the line under the word into the Nomen column ("Teile", one part per line with its article). C1 Spracherwerb and Sprachaneignung: the "Wortteil" note in the English box removed, the parts now stand in the Nomen column.
- Compound nouns in B1, B2 and C1 (1080 words) show their parts in a green "Teile" line, for example der Spracherwerb: die Sprache + der Erwerb, der Notendurchschnitt: die Note + der Durchschnitt (data/word_parts.csv).
- C1 Spracherwerb and Sprachaneignung: verb line (erwerben, sich etwas aneignen) and a note with the noun inside the word (der Erwerb, die Aneignung = acquisition).
- B2 Beschwerde: new row stören right below stornieren (look-alike words stay together, marked "Verwechslungsgefahr"); notebook order unchanged.
- stornieren (B1, B2): note added, not to be confused with stören / die Störung (fault). Ahsan saw "Störungen am Aufzug?" on a lift sticker.
- meanings.csv: at most 3 of the most common synonyms per meaning, taken from the three books first, otherwise from Duden; each synonym shown once. vermitteln now has 4 meanings: to convey (weitergeben, zum Ausdruck bringen, kommunizieren), to impart / to teach (beibringen, lehren, jmdm etw nahebringen), to mediate (schlichten, versöhnen, klären), to arrange / to find (verschaffen, beschaffen, besorgen).
- data/meanings.csv: words with several meanings (vermitteln, annehmen, raten, aufheben, umgehen, abstimmen, einstellen, schätzen) list each meaning with its synonyms; every row of such a word shows the other meanings in its "Auch" line (C1 vermitteln = to convey: Auch to mediate: schlichten; to arrange: beschaffen, besorgen). B2 umgehen (to deal with) and B1 zurückgehen (to go down) no longer carry synonyms of their other meaning.
- GitHub Action: edits to data/, site/ or build/ (also made on GitHub in the browser) are rebuilt, checked and published automatically.
- C1 second accuracy pass: two example sentences rewritten (mediale Darstellung, Wohnberechtigung), Prävention and Bevölkerung without plural, two more notebook corrections marked "korrigiert" (Energieeffizienz, sich einen Vorteil verschaffen).
- Same word with the same meaning twice in one category is kept once (B1 Kapitel 7 geheim; C1 Fernsehen macht dumm: anspruchsvoll, unterhaltsam); the second example is kept as example 2. check.py now stops on this.
- Families decide the meaning by German words first (synonyms, Synonyme group, noun / verb of the word); English only when a row has no German words to compare.
- Families also use the Synonyme groups (same meaning, without correction groups and words marked NOT). B1 raten (to advise) now shows beraten, empfehlen; raten (to guess) shows the advise family under "Auch", and the other way round.
- New "Auch" line: synonyms for a word's other meanings, grouped by meaning, from all three books (for example B1 annehmen = to accept shows "to assume: ausgehen von"). B1 50, B2 101, C1 13 words.

## 2026-11-20
- Word families across B1, B2 and C1: new "Familie" line under a word shows the same word and its synonyms in the other books, with a link (B1 438, B2 795, C1 196 words). Synonym pairs known in one book are now also linked inside the other books that have both words (384 rows; 15 pairs not linked because the meaning differs, see not_linked.csv).
- B1 sidebar: back to "Kapitel 1 & 2", "Kapitel 3" … on every line.
- Home page: every tile number (B1, B2, C1) is now calculated from the data with the same rules the book pages use (B2 Wortschatz corrected from 2667 to 2666).
- Synonyms two-way: 273 one-way links reviewed one by one (B1 68, B2 205). 203 genuine pairs now link back (333 rows updated, including copies in other tabs); 70 stay one-way on purpose, listed with the reason in data/B1 and data/B2 one_way_synonyms.csv. The check now stops on any new one-way link.
- Left pane width adjustable in B1, B2 and C1: drag the line next to it, double-click to reset; remembered per book in the browser.
- B1 sidebar: heading "Kapitel" with the chapter numbers only (1 & 2, 3 … 12). The sidebar uses TSHORT (short names) from book.json.
- Sidebar fits its text (max 270 px); long category names break with a hyphen instead of overlapping the count.
- Toggle "My Notebook / Sort by Topics" back in B1 chapters (My Notebook first); also shown in B2 categories where every word has a topic.
- B1 uses the shared design: chapters in the left sidebar (dropdown on phone), synonym pop-ups for nouns and adjectives. Same words and counts as before.
- Repo reorganised: all content now in data/ tables, page designs in site/, one build script (build/build.py), checks (build/check.py), rulebook for future sessions (CLAUDE.md), decision log (docs/decisions.md), notebook scans in sources/.
- Search fix (B1, B2, C1): words without a noun or example no longer match searches like "fine" or "def".
- Add C1 book: notebook topics and Lesen vocabulary

## 2026-11-13
- B2 Grammatik: indem, ohne, (an)statt (Grundmuster, Modalsätze, ohne, statt)

## 2026-11-12
- Add German flag favicon and home-screen icon

## 2026-11-10
- B2: Grammatik tab (Passiv), Beruf section Power BI / Power Automate / Daten with phrases

## 2026-11-08
- B2 Beruf: Nomen-Verb-Verbindungen with interview/meeting examples; Anforderung synonyms
- Two-way verb synonyms in B1 and B2; zusagen and beifügen/anhängen/beilegen synonyms
- Two-way verb synonyms without the 2-synonym limit (B1 + B2)
- B2 Beruf: Zugang vs Zugriff group (account, credentials, access rights)
- B2 Beruf: permission words (Erlaubnis, Genehmigung, Zustimmung) next to Berechtigung
- B2 Beruf: show Genehmigung and Zustimmung in the permission group
- B2: aufsteigen as verb for Aufstieg nouns; fuller meanings for erreichen
- B2 Beruf: erreichen no longer limited to telephone
- B2: review fixes (fuller meanings, natural examples, synonyms)
- B2: clearer meaning for aufgeregt sein
- B2: Gehaltserhöhung group (Lohnerhöhung, Gehaltsanpassung, anheben); Rücksprache synonyms

## 2026-11-07
- Link verbs to matching Nomen-Verb-Verbindungen and adjectives (B1 + B2)
- B2: verb line for die Lüge (lügen, anlügen) and 100+ more nouns

## 2026-11-03
- B1: add brauchen; B2: hide empty Nomen column in Nomen-Verb-Verbindungen
- B2 Nomen-Verb-Verbindungen: 190 entries with teacher's English and IT/job example sentences

## 2026-11-01
- Bookmark star: dark blue instead of gold
- Home: total word counter in footer (auto-updated on each deploy)

## 2026-10-31
- B2 Kindererziehung: add 40 verbs from notebook

## 2026-10-27
- B2: add Beruf & Meetings tab (job interviews, office, meetings, IT)
- B2 Beruf tab: add job and office words from B1 and B2 notebooks

## 2026-10-26
- Review fixes for B1 and B2 (synonyms, cards, meanings, examples); last-updated date on home page
- Startseite button: relative link so it works on Vercel and GitHub Pages
- Add Vercel Web Analytics to all pages
- Show 'site has moved' notice with button to Vercel for github.io visitors
- Footer: name and last-updated on one row
- Hard-code author name: guard restores name if edited, print attribution, author meta, byline space
- Update last-updated timestamp
- Auto-stamp 'Zuletzt aktualisiert' with deploy time on every Vercel deployment
- B2: topics exactly as in the category notebook (words and order); B2-Vocabulary-All under Allgemein in 13 categories
- Table headers wrap cleanly (Präte-ritum, Eng-lisch) in narrow columns
- B2: Redewendungen as its own tab next to Adjektive; mobile tabs in two rows
- B2: new Redemittel tab (Nomen-Verb-Verbindungen, Sprechen Teil 2 and 3, Beschwerdebrief) from the Redemittel notebook; home card tile
- Golden star on every row to bookmark difficult words (saved in the browser), B1 and B2
- Star after the speaker icon; '★ Markiert' filter shows only starred words
- B2: rename 'Allgemein' to 'Allgemein + Lesen' in the sidebar

## 2026-10-25
- Audio (B1, B2): prefer natural/neural German voices, add voice picker
- Audio: always Google Deutsch when available, remove voice picker
- B2 Adjektive: Partizip I / II column
- B2 Adjektive: remove Partizip I / II column
- Synonyme: show total words (B1 225, B2 230) on tabs and start page
- Start page: keep all boxes equal height
- B2: related noun for 274 verbs (e.g. stornieren - die Stornierung)
- Wortschatz (B1, B2): no separate row for a noun already shown in its verb's Nomen column
- Wortschatz (B1, B2): hide a noun row whenever a verb already shows that noun
- B2 Adjektive: topics in alphabetical order
- Full accuracy audit of B1 and B2; VERB pop-ups on B2 nouns
- Verb synonyms: max 2 per verb, notebook verbs first, checked against each example sentence (B1 + B2)
