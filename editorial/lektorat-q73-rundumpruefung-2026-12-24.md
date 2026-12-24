# Rundumprüfung Chios, Oinousses und Psara (Q7.3, 24.12.2026)

Buch: Chios, Oinousses und Psara (Nordägäis, Band 10), Branch `buch/revier-nordaegaeis-chios-oinousses-und-psara`, Ausgangsstand `2a07457`. Prüfarten: Strukturlektorat mit Ausführlichkeit, Sprachlektorat, Schlusskorrektur. Umfang: alle 7 Abschnitte (rund 3.260 Wörter einschließlich Ziel und Kurzbeschreibung), vollständig gelesen. Gelesen wurden außerdem der Bandauszug (`nordaegaeis-chios`), die Ortsregister (`research/ortsunterabschnitte.yml`) und der Bericht der Initialisierung. Stufe gering, Sonnet. Ausführlichkeit nach Vorprüfung `ausfuehrlichkeit.py` (Bandmedian 232 Wörter).

## Gesamteinschätzung

Der Band ist ein nüchternes Revierbuch nach Pub. 132 und Pub. 113 und bleibt in dieser Stimme. Jeder Ort trägt eigene Angaben mit Feuer, Tiefen und Standvermerk. Lücken sind seit Q7.2 mit „nicht belegt (Stand 12/2026)“ gekennzeichnet. Erhalten bleiben soll diese Kennzeichnung, die quellennahen Formulierungen und die Gliederung nach Orten. Die Quellenlage gibt für Kap Anapomera, Egri Liman und Antipsara wenig her.

## Ergebnis je Abschnitt

| Abschnitt | Wörter | Ausführlichkeit | Struktur | Sprache | Schlusskorrektur |
|---|---|---|---|---|---|
| 1.1 Chios-Stadt | 888 | ausreichend | bestanden mit Hinweisen (b-010) | bestanden | bestanden |
| 2.1 Oinousses und die beiden äußeren Passagen | 455 | ausreichend; Egri Liman knapp (b-005) | bestanden mit Hinweisen | bestanden | bestanden |
| 3.1 Volissos und Nordwestküste | 346 | ausreichend; Kap Anapomera knapp, Quelle ausgeschöpft | bestanden mit Hinweisen (b-003) | bestanden | bestanden |
| 4.1 Mesta und die südliche Inselküste | 412 | ausreichend | bestanden mit Hinweisen (b-007) | bestanden | bestanden |
| 4.2 Südküste, Masticho und Kalamoti | 578 | ausreichend | bestanden mit Hinweisen (b-004, b-009) | bestanden | bestanden |
| 5.1 Psara und seine Reede | 375 | ausreichend | bestanden mit Hinweisen (b-006) | bestanden | bestanden |
| 5.2 Antipsara: Lageangabe der Quelle | 208 | knapp, Quellen ausgeschöpft (78 Wörter im Manuskript) | **nicht bestanden** (b-001) | bestanden | bestanden |

Struktur 6 von 7, Sprache 7 von 7, Schlusskorrektur 7 von 7.

## Befunde

Offen (zur Umsetzung in Q7.4):

- **b-001 (wesentlich, 5.2, Aufbau):** Der Titel „Antipsara: Lageangabe der Quelle“ nennt die Quelle und ist so nicht druckreif. Richtung: „Antipsara und Schutzgebiet“. Der Titel steht auch in `ghostwriter.yml`, `ghostwriter-index.json`, `story/places.yml`, `research/ortsunterabschnitte.yml`, `sources/belege.yml`, im Cover-Spezifikationsstand und in der Kapitelübersicht; die Abschnitts-ID und der Dateiname tragen ihn ebenfalls. Deshalb nicht als kleine Korrektur umgesetzt.
- **b-003 (gering, 3.1, Aufbau):** Der Absatz zu den Natura-2000-Gebieten GR4130003 und GR4130001 steht unter „Gertis“. Richtung: eigene Überschrift „Schutzgebiete im Norden“ mit Ortsregistereintrag (eine bloße Überschrift ohne Eintrag meldet die Initialisierungsprüfung als „ohne Ortszuordnung“).
- **b-004 (gering, 4.2, Aufbau):** Der Absatz zu den Molen von Vokaria, Kataraktis und Agia Ermioni steht unter „Megalos Limnionas“. Richtung: eigene Überschrift „Häfen der Südostküste“ mit Registereintrag.
- **b-005 (gering, 2.1, Fakt):** Der Ort „Egri-Liman-Kanal“ hat nur 23 Wörter und keine Position im Register. Der Bandauszug (Pub. 132, 2020/2024) nennt 38°31′N 26°20′E; gegen die 17. Auflage 2026 prüfen und ergänzen.
- **b-006 (gering, 5.1, Sprache):** „An der Westküste setzt er meist nach Süden … an der Westküste läuft er sogar häufig nach Norden“ liest sich als Widerspruch. Frage: Gibt Pub. 132, 19.15, beides so wieder? Danach Wortlaut klären.
- **b-007 (gering, 4.1, Aufbau):** Der Titel „Mesta und die südliche Inselküste“ verspricht mehr als der Abschnitt bietet (Kap Mesta und Ormos Mesta; die Südküste steht in 4.2). Richtung: „Kap Mesta und Ormos Mesta“.
- **b-009 (gering, 4.2, Schreibweise):** Titel und Ziel schreiben „Kalamoti“, die Überschrift „Ormos Kalamotis“. Eine Schreibweise festlegen, den Bucht- und den Ortsnamen unterscheiden.
- **b-010 (gering, 1.1, Aufbau):** „Der Pier von Kardamyla“ steht im Abschnitt Ormos Marmaro, der Ort Kardamyla wird erst im Absatz „Chios“ beiläufig genannt. Richtung: Lage des Orts (Nordostküste) bei der ersten Nennung des Piers angeben.

Entschieden, ohne Änderung:

- **b-002 (gering, 5.2, Ausführlichkeit):** „knapp, Quellen ausgeschöpft“; Pub. 132 gibt einen Satz zur Lage her, das Natura-Datenblatt den Rest. Hindert das Bestehen nicht.
- **b-008 (gering, Band, Sprache):** Die Wendung „kleine Fahrzeuge mit Ortskenntnis“ und der Zusatz „(Stand 2025)“ wiederholen sich. Sie folgen der Quelle und der Stand-Konvention des Bandes; so belassen.

## Ausgeführte Korrekturen (in diesem Lauf)

1. Feuerkennungen in allen 6 Abschnitten mit Feuern auf die Zielform gebracht (`Fl.W 3 s`, `Fl(2)W 15 s`, `Fl(2)WR 10 s`, `Fl.WR 5 s`, `Q.G`, `F.G`): 27 Stellen, Höhen und Tragweiten unverändert (`templates/qa/feuerkennungen.yml`).
2. 1.1 und 4.1: „Kai mit bis 4 m“, „mit 6,8 bis 7,8 m“ u. ä. zu „Tiefen bis …“ bzw. „Tiefen von …“ ergänzt (Bedeutung unverändert, Wortlaut fehlte).
3. 1.1: „2,5 sm südsüdöstlich von Chios“ zu „… des Hafens Chios“ (Bezug klargestellt).
4. 4.2: Reihenfolge der Orte geändert (Kap Nenita vor Ormos Kalamotis), damit der Bezug „4 sm südwestlich von Kap Nenita“ nicht vorgreift.
5. 5.2: „vor allem … vor allem“ im selben Absatz zu „hauptsächlich“.
6. Bandbeschreibung (`ghostwriter.yml`): „das unbewohnte Antipsara“ ersetzt durch „die 150 m hohe Insel Antipsara mit ihrem Vogelschutzgebiet“; „unbewohnt“ steht nicht im Buch. Nach der Änderung 425 Zeichen, keine internen Hinweise, Fakten wie im Buch. `description_short` unverändert (159 Zeichen).

## Schlusskorrektur

Rechtschreibung, Zeichensetzung, Zahlenform (Dezimalkomma, Punkt als Tausendertrenner), Koordinaten, „(Stand 2025)“ und „(Stand 12/2026)“ einheitlich; keine doppelten Wörter, Quellenmarker oder Platzhalter. `initialisierung_pruefen.py`: 0 Fehler, 3 Hinweise (Ausführlichkeit), 0 Überschriften ohne Ortszuordnung. Das ersetzt keine Fachprüfung der Fakten.

## Offene Autorenentscheidungen

Keine; die Befunde b-001 bis b-010 sind Umsetzungsarbeit für Q7.4. Abschlüsse gehören in Q7.5.

## Ergebnis

Struktur: **bestanden mit Hinweisen** (6 Abschnitte), **nicht bestanden** (5.2). Sprache: **bestanden**. Schlusskorrektur: **bestanden**. Offene Hinweise: 8.
