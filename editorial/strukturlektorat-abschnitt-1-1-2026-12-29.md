# Strukturlektorat Abschnitt 1.1 – Überblick

**Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
**Buchbranch:** `buch/test-golf-von-triest-slowenien-und-westistrien`
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit (Revierübersichten, Abschnitt 8)
**Datum:** 29.12.2026
**Geprüfte Fassung:** Commit `a88535e` (Stand des Buchbranches am 29.12.2026)
**Umfang:** Abschnitt 1.1 vollständig (Manuskript, Ziel, Kurzbeschreibung, Rechercheblock) sowie die Nachbarabschnitte 1.2, 1.3 und 1.4 zur Einordnung und der Kapitel-README.
**Gelesene Referenzen:** `ghostwriter.yml` (Stil, Gliederung, Projektbeschreibung), `chapters/01-grado-und-monfalcone/README.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8, „Ausführlichkeit je Abschnitt“), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Buchtext, Fakten je Ort), `site/PORTOLAN-REDAKTIONSREGELN.md` (Positionshinweis), `templates/qa/ki-muster.yml`, Bericht `editorial/strukturlektorat-kapitel-1-2026-12-09.md` samt Korrekturschleife, Prüfprotokoll `editorial/checks.yml`, Abschnitt 5.1 (Namensform Rt Gornja Savudrija).
**Nicht geprüft:** Fakten, Zahlen, Positionen und Quellen (Faktenabgleich gehört in den INITIAL-Issue #1305), Sprache, Rechtschreibung und Zeichensetzung (eigene Prüfarten).

## Anlass

Das Prüfprotokoll führt für 1.1 die drei Lektorate zuletzt mit Datum 11.12.2026 und zeigt seither „seit Prüfung geändert“. Der Text wurde am 15.12.2026 (Commit `1efd98c`, Q6 zu #2308) um einen Satz im Redaktionsstand ergänzt; die Abschnitte sind am 25.12.2026 geschlossen worden, ohne dass für 1.1 ein neues Strukturlektorat eingetragen wurde. Diese Prüfung wiederholt deshalb das Strukturlektorat auf der heutigen Fassung. Acht weitere Abschnitte des Bandes tragen aus demselben Grund einen veralteten Lektoratsstand (1.3, 2.1, 2.3, 7.2, 9.2, 9.3, 10.2); sie sind nicht Gegenstand dieses Laufs.

## Gesamteinschätzung

Der Abschnitt trägt. Er leistet, was Ziel und Kurzbeschreibung ankündigen: Er ordnet den Golf von Triest als Ganzes ein, umreißt das Gebiet von Kapitel 1 und erklärt unter „Gebrauch und Redaktionsstand“, wie Positionen, Tiefen, Skizzen und der Prüfstand des Bandes zu lesen sind. Die Reihenfolge — Revier, Kapitelweg, Gebrauch, Prüfstand, Grenzen der Angaben — ist schlüssig, der Ton bleibt sachlich und knapp. Dass die allgemeinen Grundlagen zu Wetter, Wasserstand, Funk und Einreise ausdrücklich an Band 1 der Serie verweisen, ist richtig und begrenzt die Wiederholung mit dem Überblicksband. Der verbindliche Hinweis zu Positionsangaben steht wörtlich und vollständig; die Befunde S-01 und S-10 des Berichts vom 09.12.2026 sind weiterhin erledigt.

Drei Stellen tragen noch nicht ganz: die erste Entfernungsangabe des Bandes ist ohne Bezugswort doppeldeutig, der neu ergänzte Satz lässt offen, welche Küste gemeint ist, und der Wechsel von der Kapitel- zur Bandebene geschieht ohne Übergang. Alle drei sind Hinweise geringen Gewichts und Autorenentscheidungen; keiner verhindert ein Bestehen.

## Ausführlichkeit (Vorprüfung)

Das Werkzeug `ausfuehrlichkeit.py` liegt in diesem Buchstand nicht vor; die Kennzahlen sind ersatzweise mit demselben Maß gezählt (Wörter im Manuskriptteil, Median der 38 Abschnitte des Bandes).

- 1.1: 307 Wörter, 113 Prozent des Bandmedians (272 Wörter). Keine Meldung „unter 50 Prozent“.
- Anteil Aufzählung: keiner; der Abschnitt besteht aus Fließtext und einem Bildverweis.
- **Ergebnis: ausreichend.** Für einen einleitenden Überblick sind die üblichen Inhalte da (Lage und Gliederung des Golfs, Abgrenzung des Kapitelgebiets, Gebrauch des Bandes, Prüfstand, Grenzen der Positions- und Tiefenangaben). Eine Ergänzung um Wind, Strom und Gefahren wäre am Ort falsch, weil diese Grundlagen nach den Redaktionsregeln in Band 1 stehen und hier richtig verwiesen wird.

## Befunde

### Hinweise

**b-001 · 1.1, erster Satz („Der Golf von Triest … öffnet sich zwischen Grado und Rt Gornja Savudrija, 11,5 sm SSO.“)**
Der Satz nennt zwei Punkte und dahinter eine Entfernung mit Richtung. Im Band bezeichnet diese Stellung sonst den Abstand des zweiten Punktes vom ersten (1.4: „Zwischen Grado und Punta Sdobba, 7 sm ONO“). Auf der ersten Textseite des Bandes ist die Regel noch nicht eingeführt, und „öffnet sich“ legt nahe, 11,5 sm sei die Weite der Golföffnung. Beide Lesarten führen zu verschiedenen Bildern; die Angabe ist damit an der wichtigsten Stelle des Abschnitts mehrdeutig.
*Richtung:* den Bezugspunkt ausdrücklich machen (etwa „… zwischen Grado und Rt Gornja Savudrija, 11,5 sm SSO von Grado“) oder Weite der Öffnung und Lage des Kaps in zwei Sätzen trennen.
*Frage:* Soll die Öffnung als Strecke zwischen beiden Punkten benannt werden, oder ist die Lage des Kaps von Grado aus gemeint?

**b-002 · 1.1, „Gebrauch und Redaktionsstand“, dritter Absatz, zweiter Satz („Die Ausgabe 2026 des Segelhandbuchs … enthält für diese Küste keine inhaltlichen Änderungen.“)**
Der Absatz gilt dem ganzen Band, der Abschnitt steht aber in Kapitel 1. „Diese Küste“ kann deshalb die Küste des Kapitels oder die des Bandes meinen; der Vergleich aus Q6 (#2308) betraf den Sektor 20 und damit den ganzen Band. Der Satz ist die einzige Ergänzung seit dem letzten Strukturlektorat und trägt den Prüfstand an der empfindlichsten Stelle des Abschnitts.
*Richtung:* den Geltungsbereich ausdrücklich nennen, etwa „für die Küsten dieses Bandes“.
*Frage:* Gilt der Vergleich für den ganzen Band oder nur für den in Kapitel 1 beschriebenen Abschnitt?

**b-003 · 1.1, dritter Absatz, erster Satz („Dieser Band behandelt die Küste von Porto Buso und Grado über Triest, Slowenien und die Westküste Istriens bis Rt Marlera.“)**
Der Absatz davor schließt mit dem Weg von Kapitel 1 (Porto Buso, Grado, Isonzo-Mündung, Golfo di Panzano, Monfalcone, Duino). Der nächste Satz springt auf den ganzen Band und beginnt mit denselben Ortsnamen („Porto Buso und Grado“). Der Ebenenwechsel von Kapitel zu Band ist nicht markiert, und die Wiederholung der beiden Namen lässt den Absatz zunächst wie eine zweite Fassung des Kapitelwegs lesen.
*Richtung:* den Ebenenwechsel in einem halben Satz ankündigen (etwa „Über Kapitel 1 hinaus führt der Band …“) und die Doppelung der Ortsnamen auflösen.
*Frage:* Soll der Bandumfang hier stehen bleiben, oder genügt an dieser Stelle der Verweis auf die Kapitel folgende Übersicht?

## Hinweise aus der Vorprüfung (nicht Teil dieses Lektorats)

Die Sprachanalyse für Kapitel 1 meldet für 1.1 drei Wortwiederholungen innerhalb von 80 Wörtern: „Grado“ (3×), „berichtigt“ (3×, davon einmal neu im ergänzten Satz) und „Angaben“ (3×). Sie gehören in das Sprachlektorat und sind hier nicht als Befunde geführt.

## Ergebnis

**bestanden mit Hinweisen.** Drei offene Hinweise geringen Gewichts (b-001 bis b-003), alle Autorenentscheidungen; kein blockierender oder wesentlicher Befund. Die Ausführlichkeit ist ausreichend. Der Abschnitt erfüllt Ziel und Kurzbeschreibung; die Befunde S-01 und S-10 des Berichts vom 09.12.2026 bleiben erledigt.

## Grenzen

- Keine Fakten-, Zahlen- oder Positionsprüfung; sie gehört in den INITIAL-Issue #1305. Die Aussagen des Abschnitts wurden nur auf Tragfähigkeit und Bezüge geprüft, nicht gegen Quellen.
- Keine Sprach-, Rechtschreib- oder Zeichensetzungsprüfung; die drei Wiederholungen oben sind ein Vorbefund der Maschinenanalyse.
- Geprüft ist allein Abschnitt 1.1. Der veraltete Lektoratsstand der übrigen sieben Abschnitte (1.3, 2.1, 2.3, 7.2, 9.2, 9.3, 10.2) bleibt offen.

## Korrekturen und Freigaben

Keine Korrekturen beauftragt oder ausgeführt; kein Manuskripttext, keine Position, keine Quelle, keine Freigabe geändert. Der Abschnitt bleibt geschlossen; das Umsetzen der Hinweise wäre ein eigener Schreibauftrag mit ausdrücklichem Wiederöffnen.
