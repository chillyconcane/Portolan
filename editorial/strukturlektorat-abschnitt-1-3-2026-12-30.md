# Strukturlektorat Abschnitt 1.3 – Grado

**Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
**Buchbranch:** `buch/test-golf-von-triest-slowenien-und-westistrien`
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit (Revierübersichten, Abschnitt 8)
**Datum:** 30.12.2026
**Geprüfte Fassung:** Commit `3410972` (Stand des Buchbranches am 30.12.2026)
**Umfang:** Abschnitt 1.3 vollständig (Manuskript, Ziel, Kurzbeschreibung, Rechercheblock) sowie die Nachbarabschnitte 1.2 und 1.4 zur Einordnung und der Kapitel-README.
**Gelesene Referenzen:** `ghostwriter.yml` (Stil, Gliederung, Projektbeschreibung), `chapters/01-grado-und-monfalcone/README.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8, „Ausführlichkeit je Abschnitt“), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Buchtext, Fakten je Ort), `templates/qa/ki-muster.yml`, Bericht `editorial/lektorat-restabschnitte-band-2-2026-12-16.md` (Strukturlektorat 1.3 vom 16.12.2026), Prüfprotokoll `editorial/checks.yml`, Abschnitt 1.4 (Küste von Grado bis Punta Sdobba).
**Nicht geprüft:** Fakten, Zahlen, Positionen und Quellen (Faktenabgleich gehört in INITIAL #1305), Sprache, Rechtschreibung und Zeichensetzung (eigene Prüfarten).

## Anlass

Das Prüfprotokoll führt für 1.3 das Strukturlektorat zuletzt mit Datum 16.12.2026 (pr-178) und zeigt seither „seit Prüfung geändert“. Der Text wurde danach zweimal geändert: am 22.12.2026 durch die Faktenprüfung Q3a zu INITIAL #1305 (Commit b338ff6: Ansteuerungsbake → Ansteuerungstonne, Kurs 035°/030°, Leitung mit Ankern- und Fischverbot, Verbotsgebiet mit Grundminen, Fl.Y-Feuer) und am 25.12.2026 durch das Lektorat A.4 (Commit 4b506a1). Die Abschnitte sind geschlossen (`status: approved`). Diese Prüfung wiederholt deshalb das Strukturlektorat auf der heutigen Fassung. Sechs weitere Abschnitte des Bandes tragen aus demselben Grund einen veralteten Lektoratsstand (2.1, 2.3, 7.2, 9.2, 9.3, 10.2); sie sind nicht Gegenstand dieses Laufs.

## Gesamteinschätzung

Der Abschnitt trägt und ist der ausführlichste des Bandes. Er deckt, was Ziel und Kurzbeschreibung ankündigen: Lagunenzufahrt und Fahrwasser mit Zeichen und Gefahren, die konkrete Ansteuerung für Yachten, die drei Marinas an der Zufahrt, den Stadthafen Porto Mandracchio mit Liege- und Gastplatzregelung sowie die Feuer. Die Gliederung ist schlüssig, der Ton sachlich und knapp, die Trennung von allgemeinem Fahrwasser und konkreter Yacht-Ansteuerung grundsätzlich sinnvoll. Die Ergänzungen vom 22.12.2026 sind inhaltlich eingebunden; die Ortsangaben zu Tonne, Einfahrtsfeuer und Leitung sind konkret und nachvollziehbar.

Vier Stellen tragen noch nicht ganz, alle geringen Gewichts und Autorenentscheidungen: Die neu ergänzte Leitung mit Ankerverbot und das Verbotsgebiet mit Grundminen wiederholen sich nahezu wörtlich in 1.4; innerhalb von 1.3 ist nicht klar, ob „Sperrgebiet mit Blindgängern“ und „kreisförmiges Verbotsgebiet mit Grundminen“ dieselbe oder zwei Flächen sind; das neue Fl.Y-Feuer steht im Fließtext statt in der Feuerliste; und die beiden Unterabschnitte „Ansteuerung und Fahrwasser“ und „Für Yachten“ überschneiden sich bei Tonne und fehlender amtlicher Mindesttiefe. Keiner dieser Punkte verhindert ein Bestehen.

## Ausführlichkeit (Vorprüfung)

Das Werkzeug `ausfuehrlichkeit.py` liegt in diesem Buchstand nicht vor; die Kennzahlen sind ersatzweise mit demselben Maß gezählt (Wörter im Manuskriptteil, Median der 38 Abschnitte des Bandes).

- 1.3: 1081 Wörter, 387 Prozent des Bandmedians (279,5 Wörter) und der längste Abschnitt des Bandes. Keine Meldung „unter 50 Prozent“.
- Anteil Aufzählung: gering; der Abschnitt besteht überwiegend aus Fließtext, die Listen gelten Feuer-, Funk- und Kontaktangaben sowie den Mandracchio-Fakten.
- **Ergebnis: ausreichend.** Für einen Hafen mit Lagunenzufahrt sind die üblichen Inhalte vorhanden (Ansteuerung mit Zeichen und Gefahren, Tiefen, Wetter und Strom, Marinas, Stadthafen, Versorgung, Funk und Kontakt, Feuer). Eine weitere Streckung wäre am Ort falsch; die offenen Punkte betreffen Zuordnung und Wiederholung, nicht fehlenden Umfang.

## Befunde

### Hinweise

**b-001 · 1.3, „Ansteuerung und Fahrwasser“, Absatz 1 („Zusätzlich verläuft eine Leitung …“)**
Die Leitung mit Anker- und Fischverbot sowie das südwestlich gelegene Verbotsgebiet mit Grundminen stehen fast wörtlich auch in 1.4 („Etwa 3 sm NO von Grado führt eine Abwasserleitung 3 sm nach SO; in ihrer Nähe sind Ankern und Fischen verboten. Südwestlich davon liegt ein kreisförmiges Sperrgebiet, in dem Grundminen vermutet werden.“). Die beiden benachbarten Abschnitte beschreiben dieselbe Gefahr mit abweichenden Wörtern: hier „Leitung“, „Verbotsgebiet“ und „Grundminen“ als Tatsache, dort „Abwasserleitung“, „Sperrgebiet“ und „Grundminen vermutet“. Der Recherchevermerk zu 1.3 hält ausdrücklich fest, dass die Quelle die Art der Leitung nicht nennt.
*Richtung:* die Gefahr an einer Stelle vollständig führen und in der anderen nur kurz darauf verweisen; die Bezeichnungen (Leitung/Abwasserleitung, Sperrgebiet/Verbotsgebiet) und die Aussage zu den Minen angleichen.
*Frage:* Soll die Leitung samt Sperrgebiet in 1.4 (Küstenstrecke) stehen und 1.3 nur die ansteuerungsrelevante Warnung mit dem Fl.Y-Feuer nennen, oder umgekehrt?

**b-002 · 1.3, „Ansteuerung und Fahrwasser“, Absatz 1 („Etwa 2 sm SW von Grado liegt ein Sperrgebiet mit Blindgängern …“ und „Südwestlich davon liegt ein kreisförmiges Verbotsgebiet mit Grundminen.“)**
Der Absatz nennt zwei Sperrflächen: ein „Sperrgebiet mit Blindgängern“ etwa 2 sm SW von Grado und ein „kreisförmiges Verbotsgebiet mit Grundminen“ südwestlich der Leitung. Ob beide dieselbe Fläche meinen oder zwei verschiedene, wird nicht klar; „südwestlich davon“ liegt räumlich nahe bei „2 sm SW von Grado“. Beide Angaben stammen aus Pub. 131, Abschn. 20.4.
*Richtung:* entweder zu einer Fläche zusammenführen oder die beiden Flächen mit Lage und Merkmal klar unterscheiden.
*Frage:* Sind Blindgänger-Sperrgebiet und Grundminen-Verbotsgebiet nach der Vorlage eine Fläche oder zwei?

**b-003 · 1.3, „Ansteuerung und Fahrwasser“, Absatz 1, letzter Satz („Das Ende der Leitung trägt ein gelbes Blinkfeuer, Fl.Y 3 s, …“)**
Der Abschnitt führt die Feuer in der eigenen Liste „Grado – Feuer“. Das neue Fl.Y 3 s am Leitungsende steht dagegen im Fließtext und fehlt in der Liste.
*Richtung:* das Feuer in die Feuerliste aufnehmen (mit Position) oder dort einen kurzen Hinweis auf das Leuchtfeuer am Leitungsende ergänzen, damit die Feuer an einer Stelle vollständig stehen.

**b-004 · 1.3, „Ansteuerung und Fahrwasser“ und „Für Yachten“**
Beide Unterabschnitte führen die Ansteuerungstonne etwa 2 sm SW der Stadt ein und behandeln die Einfahrt; die fehlende amtliche Mindesttiefe wird in „Für Yachten“ genannt, nachdem „Ansteuerung und Fahrwasser“ bereits die Tiefenhistorie (1988/1994) gebracht hat. Die genaue Position und der Kurs stehen nur in „Für Yachten“, die allgemeinen Gefahren und der Funk nur in „Ansteuerung und Fahrwasser“; die Grenze zwischen beiden ist nicht durchgehend scharf.
*Richtung:* die Rollen trennen (allgemeines Fahrwasser und Gefahren gegenüber konkreter Yacht-Ansteuerung mit Position und Kurs) und Tonne sowie fehlende Mindesttiefe nur einmal nennen.

## Bewertung (feste Skala, #339)

| Kriterium | Wert | Begründung |
|---|---|---|
| Erzählstimme | 4 | Durchgehend sachliches Präsens, nautische Fachsprache, gleichmäßiger Ton. |
| Kontinuität/Buchgedächtnis | 3 | Bezeichnungen und Aussage zu Leitung und Minen weichen von 1.4 ab (b-001). |
| Figurenwissen | 4 | Sachbuch; ersatzweise geprüft, keine Perspektiv- oder Wissensprobleme. |
| Tempo/Spannung | 3 | Zwei Unterabschnitte überschneiden sich, und die Gefahr wiederholt sich in 1.4 (b-001, b-004). |
| Sprache | 4 | Sauber; keine KI-typischen Muster in der Musterprüfung, keine störenden Wiederholungen innerhalb des Abschnitts. |

Alle Kriterien mindestens 3; keine Schleife nötig.

## Ergebnis

**bestanden mit Hinweisen.** Vier offene Hinweise geringen Gewichts (b-001 bis b-004), alle Autorenentscheidungen; kein blockierender oder wesentlicher Befund. Die Ausführlichkeit ist ausreichend (387 Prozent des Bandmedians). Der Abschnitt erfüllt Ziel und Kurzbeschreibung.

## Grenzen

- Keine Fakten-, Zahlen- oder Positionsprüfung; sie gehört in INITIAL #1305. Ob Blindgänger- und Grundminenfläche eine oder zwei sind (b-002) und ob die Leitung eine Abwasserleitung ist (b-001), sind Faktenfragen, hier nur als Klarheitsbefund geführt.
- Keine Sprach-, Rechtschreib- oder Zeichensetzungsprüfung.
- Geprüft ist allein Abschnitt 1.3. Der veraltete Lektoratsstand der übrigen sechs Abschnitte (2.1, 2.3, 7.2, 9.2, 9.3, 10.2) bleibt offen.

## Korrekturen und Freigaben

Keine Korrekturen beauftragt oder ausgeführt; kein Manuskripttext, keine Position, keine Quelle, keine Freigabe geändert. Der Abschnitt bleibt geschlossen; das Umsetzen der Hinweise wäre ein eigener Schreibauftrag mit ausdrücklichem Wiederöffnen, bei b-001 und b-002 gemeinsam mit 1.4.
