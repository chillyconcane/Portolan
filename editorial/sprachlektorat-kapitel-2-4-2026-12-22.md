# Sprachlektorat Kapitel 2 bis 4 – Restabschnitte

**Buch:** Das Revier im Überblick (Serie Adria, Band 1)
**Prüfart:** Sprachlektorat nach `docs/LEKTORAT.md` (Stimme, Register, Verständlichkeit, Bezüge, KI-Muster)
**Datum:** 22.12.2026 · **Stufe:** gering
**Geprüfte Fassung:** Buchbranch `buch/das-revier-im-ueberblick` (`8edce1a`) mit den Verschiebungen aus dem Strukturlektorat #2570 (`83c0c18`)
**Umfang:** 2.1, 2.2, 3.1, 3.2, 3.3, 4.1, 4.2. Nicht geprüft: 5.1 (Kürzen und Teilen stehen aus, S-03 in `editorial/strukturlektorat-kapitel-2-5-2026-12-22.md`), Kapitel 1 (bestanden, #1831).
**Gelesene Referenzen:** `assistant.yml` (Stimme), `templates/qa/ki-muster.yml`, Sprachlektorate vom 11.12.2026.
**Vorgehen:** Gegen den Stand des letzten Sprachlektorats abgeglichen (`git diff 23b1adb`). Kapitel 2 und 3 sind seitdem unverändert; ihre Ergebnisse vom 11.12.2026 gelten weiter. In Kapitel 4 kamen am 15.12.2026 (#2308) je ein Absatz in 4.1 und 4.2 hinzu; beide Abschnitte wurden vollständig neu gelesen.

## Ergebnis je Abschnitt

| Abschnitt | Ergebnis | Grundlage |
|---|---|---|
| 2.1 Küstenströme | **bestanden** (Hinweis b-004 vom 11.12. bewusst belassen) | `editorial/sprachlektorat-kapitel-2-2026-12-11.md`, Text unverändert |
| 2.2 Gezeiten, Windstau, Einfahrten | **bestanden** (Hinweis b-007 vom 11.12. bewusst belassen) | wie 2.1 |
| 3.1 Seekarten und NfS | **bestanden** | `editorial/sprachlektorat-kapitel-3-2026-12-11.md`, Text unverändert |
| 3.2 Wetter- und Verkehrsdienste | **bestanden** | wie 3.1 |
| 3.3 Offline und Online | **bestanden** | wie 3.1 |
| 4.1 Gefahren und Warnungen | **bestanden** nach Korrektur L-01 bis L-03, L-06 | neu gelesen |
| 4.2 Schutzgebiete und VTG | **bestanden** nach Korrektur L-04 bis L-06 | neu gelesen |

## Gesamteinschätzung Kapitel 4

Die alten Absätze tragen weiter den sachlichen, unpersönlichen Ton des Bandes; die Korrekturen vom 11.12. sind erhalten. Die beiden neuen Absätze aus dem Quellenabgleich sind inhaltlich klar, aber sprachlich weniger sauber eingefügt: ein elliptischer Gewässername, ein Quellenhinweis mit falschem Bezug, ein Wort, das im Band sonst nicht vorkommt, und in 4.2 ein überladener Satz mit doppelter „Adria“ und einer Wiederholung des vorigen Absatzes. KI-typische Muster (Ankündigungsschluss, Dreierreihen, Moral am Absatzende) habe ich nicht gefunden.

## Befunde

### L-01 · gering · 4.1 – elliptischer Gewässername
- **Fundstelle:** „im Korčulanski und Lastovski kanal“
- **Problem:** Die Ellipse folgt der kroatischen Grammatik; im deutschen Satz liest sich „kanal“ als Rest eines Namens und das „und“ verbindet scheinbar zwei Adjektive.
- **Korrektur:** „im Korčulanski kanal und im Lastovski kanal“.

### L-02 · mittel · 4.1 – Quellenhinweis mit falschem Bezug
- **Fundstelle:** „Lage und Grenzen stehen in den Ortsbänden und in der aktuellen Karte (Planungshandbuch Pub. 140, Stand 2026).“
- **Problem:** Die Klammer hängt an „Karte“ und liest sich, als sei Pub. 140 die Karte. Gemeint ist die Quelle der Aufzählung davor.
- **Korrektur:** Quellenhinweis an die Aufzählung binden: „Die Aufzählung folgt dem Planungshandbuch Pub. 140 (Stand 2026); Lage und Grenzen stehen …“. Schreibweise wie in 5.1 („Das Planungshandbuch Pub. 140 (Stand 2026) nennt …“).

### L-03 · gering · 4.1 – „Ortsbänden“
- **Problem:** Das Wort kommt im Band sonst nicht vor und ist ohne Erklärung unklar (Bände zu Orten?).
- **Korrektur:** „in den Bänden zu den einzelnen Revieren“.

### L-04 · gering · 4.2 – überladener Satz, doppelte „Adria“
- **Fundstelle:** „In der Adria bestehen Verkehrstrennungsgebiete in der nördlichen Adria und vor Koper nach IMO-Regelung, in Kroatien zusätzlich nach nationaler Regelung …; an der italienischen Ostküste liegen …“
- **Problem:** Drei Aussagen in einem Satz, „nach IMO-Regelung“ steht weit hinter seinem Bezug, „Adria“ zweimal.
- **Korrektur:** in drei Sätze geteilt (IMO, Kroatien national, Italien). Inhalt unverändert.

### L-05 · gering · 4.2 – Wiederholung
- **Fundstelle:** „Ihre genaue Lage ist der aktuellen Karte zu entnehmen.“
- **Problem:** Der vorige Absatz beginnt mit derselben Aussage („Für die Planung müssen Lage und Verlauf … aus den aktuellen Unterlagen bekannt sein.“).
- **Korrektur:** Satz gestrichen.

### L-06 · Hinweis · 4.1 und 4.2 – Stand-Zeile (S-04 aus dem Strukturlektorat)
- **Problem:** „Stand der beschriebenen Regeln: 7. Dezember 2026.“ deckt die Ergänzungen nach Pub. 140 (Stand 24.09.2026) nicht ab.
- **Korrektur:** Stand-Zeile um die Ergänzung und ihren Quellstand erweitert.

### H-01 · Hinweis (Fakten, nicht Sprache) · 4.2 – Tarent
- „An der italienischen Ostküste … vor Bari, Brindisi und Tarent“ im Satz über die Adria: Tarent liegt am Golf von Tarent (Ionisches Meer), nicht an der Adriaküste. **Nicht geändert**, gehört in den Faktenabgleich (INITIAL #1304).

## Grenzen

Kapitel 2 und 3 übernehmen das Ergebnis vom 11.12.2026 nach Textabgleich, ohne erneute Lektüre (Stufe gering). Rechtschreibung und Zeichensetzung sind mitgelesen, ersetzen aber die Schlusskorrektur nicht; diese ist für 4.1 und 4.2 zu wiederholen. Keine gerenderte Ausgabe. Kein Ergebnis setzt eine Freigabe.

## Korrekturschleife

L-01 bis L-06 sind in einem eigenen Commit nach dieser Diagnose behoben (4.1, 4.2, Kapitel-README). Nachlesen beider Abschnitte nach der Korrektur: kein neuer Befund. Offen bleibt H-01 für den Faktenabgleich.
