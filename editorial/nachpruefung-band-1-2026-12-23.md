# Nachprüfung Band 1 – Prüfstempel nachgezogen

**Buch:** Das Revier im Überblick (Serie Adria, Band 1)
**Datum:** 23.12.2026 · **Stufe:** gering · **Art:** Änderungsabgleich, keine vollständige Neulektüre
**Anlass:** Die Projektübersicht zeigt „Text seit der Prüfung geändert, neu prüfen“ und sieben „offene Hinweise“ (Kapitel 2: 5, Kapitel 3: 1, Kapitel 4: 1).
**Buchtext:** nicht geändert.

## Ursachen der Anzeige

1. **Berichte ohne Eintrag.** Das Strukturlektorat (`strukturlektorat-kapitel-2-5-2026-12-22.md`), das Sprachlektorat (`sprachlektorat-kapitel-2-4-2026-12-22.md`) und die Schlusskorrektur Kapitel 4 (`schlusskorrektur-kapitel-4-2026-12-22.md`) vom 22.12.2026 standen nie in `checks.yml`. Sie sind nachgetragen.
2. **Zähler „offene Hinweise“.** Er summiert das Feld `notes` aus den Einträgen vom 11.12.2026 (pr-192, pr-193, pr-195, pr-199, pr-202). Die zugehörigen Befunde (b-004, b-005, b-007 und weitere) sind in den Berichten `entschieden` und „bewusst belassen“. Die neuen Einträge ersetzen die alten je Prüfart und tragen `notes: 0`.
3. **Text nach der Prüfung geändert.** Das stimmt für Gedächtnis und Qualität (Stand 07.12.), die Analyse Sprache (Stand 07.12.) und die neu geteilten Abschnitte 5.1 bis 5.3 (Teilung am 23.12.). Dazu kommt 2.1 (Otranto-Satz, 23.12.).

## Was geprüft wurde

- **Änderungen seit dem Stand der Stempel (07.12.).** Wortgenauer Abgleich (`git diff 6108340c9 HEAD`) für 1.1 bis 4.2. Die Änderungen sind Verschiebungen (Funk und Sendezeiten nach 3.2, Windstau nach 1.2/2.2), Kürzungen, Entfernen der Quellenkürzel aus dem Lesetext und die Ergänzungen aus Q6 (#2308). Neue Tatsachenbehauptungen kommen nur in 2.2 (Tide, Windstau, Zufahrtsströme), 2.1 (Otranto, 23.12.) und in 4.1 und 4.2 (Sperr-, Schießgebiete, Verkehrstrennungsgebiete) vor.
- **2.1 und 2.2** stimmen mit der Belegtabelle in `research/kapitel-2-faktenabgleich-2026-12-11.md` überein (Pub. 140 S. 429 und 433, Pub. 131 §19.8 bis §19.10, Pub. 132 §9.1 und §11.1). Der Otranto-Satz von 23.12. entspricht dem Hinweis dort (Pub. 140 S. 429 und 431) und Peters Entscheidung. Es wurde keine Quelle neu gelesen.
- **5.1, 5.2, 5.3** vollständig gelesen (neue Teilung vom 23.12.): Gliederung, Querverweise (5.1, 5.2, 3.2 existieren), Begriffe und Schreibweise, Rechtschreibung.
- **Querverweise des ganzen Bandes:** alle „Abschnitt x.y“ lösen auf; keine Quellenkürzel, Platzhalter oder `[e]`-Reste im Manuskript. Tarent (H-01 vom 22.12.) ist in 4.2 berichtigt (liegt am Ionischen Meer).
- **Analyse Sprache** neu gelaufen (`analyze.py`, Musterprüfung ohne KI, run-017; kostenlos).

## Hinweise (keine Befunde, nicht umgesetzt)

- 5.3 (Italien): Der Satz „Fachlich abgeglichen anhand der italienischen Zollanweisung vom 15. Mai 2026; …“ und die Klammer „(Vortrag der Abteilung Hafengesundheit, September 2023)“ sind Arbeitsvermerke im Lesetext. Beim nächsten Schreibauftrag in die Quellenverwaltung verlagern. Der Satz zur libera pratica hat 57 Wörter.
- Kapitel-READMEs 4 und 5 (Dateien `04-` und `05-…/README.md`) tragen noch die Formel „Schreiben gemäß Wiederöffnungsregel gesperrt“ (kein Manuskript).

## Nicht nachgezogen (bleibt „geändert“)

- **Fact-Check Kapitel 3 und 4 (Navigation, Gefahren):** Die Sendezeiten der Küstenfunkstellen in 3.2 und die Aufzählungen nach Pub. 140 in 4.1 und 4.2 wurden heute nicht gegen die aktuelle Quelle geprüft. Eine Stichsuche zu den Sendezeiten ergab keine Bestätigung der Zeiten (die gefundenen Quellen nennen abweichende Zeiten und sind undatiert). Das ist ein offener Faktenpunkt, kein Stempelproblem.
- **Fact-Check 1.2 bis 1.4:** Die Texte wurden seit dem Fact-Check vom 06.12. gekürzt und umgeschrieben (Lektorate 09. bis 11.12.); es wurde heute kein neuer Faktenabgleich gemacht. 1.1 ist am 23.12. geprüft (pr-205).
- **Struktur 1.2 bis 1.4:** der Stempel von heute deckt nur 1.1; das Strukturlektorat Kapitel 1 liegt als eigener Bericht vor und ist nicht neu eingetragen.
- **Analyse nautical** (Stand 06.12.): braucht einen KI-Lauf.
- **Fact-Check 5.1 bis 5.3:** nicht neu geprüft (die Belege stammen aus den Commits vom 23.12.).

## Ergebnis

Gedächtnis und Qualität sowie Struktur, Sprache und Korrektur sind für die genannten Umfänge mit Änderungsabgleich bestanden. Kein Ergebnis ist eine Freigabe; Abschnitte schließt nur Peter (oder die automatische Schließung nach den Projektregeln).
