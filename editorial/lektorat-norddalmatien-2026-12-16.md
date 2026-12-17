# Lektorat Norddalmatien (Band 4) – Struktur, Sprache, Schlusskorrektur

- **Buch:** Norddalmatien, Buchbranch `buch/test-norddalmatien`
- **Datum:** 16.12.2026
- **Prüfarten:** Strukturlektorat (mit Ausführlichkeit), Sprachlektorat, Schlusskorrektur; dazu Schlusslektorat der Bandbeschreibung
- **Umfang:** alle 40 Abschnitte (nach der Teilung von Kapitel 7: 43) der Kapitel 1 bis 10, jeweils das vollständige Manuskript; Kapitelzusammenhang je Kapitel
- **Gelesene Referenzen:** `docs/LEKTORAT.md`, Kurzregel für Initialisierungs-Threads, Revierübersichten Abschnitt 8 („Ausführlichkeit je Abschnitt“), `templates/qa/ki-muster.yml`, `templates/qa/feuerkennungen.yml`, Stimme aus `assistant.yml`; Vorprüfung `ausfuehrlichkeit.py`; Abgleich der Ausführlichkeit mit NGA Pub. 132 (17. Aufl. 2026), Sektor 11, an den Stellen der kurzen Abschnitte
- **Nicht geprüft:** Faktenabgleich (gehört in den INITIAL-Issue), Drucklayout, Seitenumbrüche

## Gesamteinschätzung

Der Band ist sachlich, knapp und durchgehend nach Orten gegliedert. Die Stimme passt zur Kurzregel (sachliches Präsens, nautische Fachsprache). Wiederkehrende Schwächen waren Quellenreferate im Lesetext („nach dem Seehandbuch“, „nach dem Planungshandbuch Pub. 140“, „das Handbuch richtet sich an die Berufsschifffahrt“), uneinheitliche Feuerkennungen und einige unklare Bezüge. Diese sind behoben. Stehen geblieben sind Quellennennungen nur dort, wo sie einen Widerspruch zwischen Quellen sichtbar machen (Brückenhöhen, Signalregel Ljubačka vrata, Geschwindigkeit Kanal Sveti Ante, Telašćica nicht Teil des Nationalparks, Fähranleger Primošten).

Acht Abschnitte (nach der Teilung von Kapitel 7) sind für Yachten zu knapp, obwohl Betreiber- und Hafenquellen mehr hergeben („strecken“). Ihr Strukturlektorat ist nicht bestanden; das Ergänzen ist ein eigener Schreibauftrag mit Recherche.

## Ausgeführte Korrekturen (Commits 6ea8ddd und Vorgänger)

Bandweit:
- Feuerkennungen nach #1102 angeglichen (35 Abschnitte): `Fl W 5s` → `Fl.W 5 s`, `Fl(2)R 5s` → `Fl(2)R 5 s`, `Fl WR` → `Fl.WR`, `F W` → `F.W`.
- Quellenreferate im Lesetext entfernt, Stand bleibt als „(Stand …)“: 1.2, 1.5, 3.1, 3.3, 3.5, 4.1, 5.2, 5.3, 6.1, 6.3, 7.1, 8.1, 9.1, 9.4, 10.1, 10.2, 10.3.
- „gilt höchstens 8 kn“ → „gilt eine Höchstgeschwindigkeit von 8 kn“ (2.2, 2.4, 6.4, 9.2).
- Bildzeilen am Abschnittsanfang mit Leerzeile vom Text getrennt (4.1, 6.1, 9.1, 10.1).

Einzeln:
- 1.1: Adjektivreihe „lang, schmal und stark zerrissen“ und „tief, frei und leicht zu befahren“ aufgelöst; Verweissatz auf die Folgeabschnitte klarer.
- 1.3, 2.5: Wiederholung „kleine … kleiner“ entfernt.
- 1.5: Verzeichnisangaben der ACI Marina Šimuni sprachlich geordnet. Entfernung Šimuni–Novalja war widersprüchlich (8 sm im Ortsabsatz, 7 sm beim Tanken); nach den Positionen (Šimuni-Feuer 44°27,8'N 14°57,5'E, Novalja 44°33,3'N 14°53,0'E, Luftlinie etwa 6,5 sm) einheitlich „rund 7 sm“.
- 2.1: unklarer Bezug „auf seinem Gipfel“ (Turm oder Insel) → „auf dem Gipfel der Insel“.
- 2.4: „von Untiefen gesäumt, die betonnt sind“ → „von betonnten Untiefen gesäumt“.
- 4.1, 9.2: „Nordosteinfahrtskap“, „Nordeinfahrtskap“ → „nordöstliches“, „nördliches Einfahrtskap“.
- 5.2: Bezug „Die größte“ → „Das größte Inselchen“.
- 5.4: Eröffnungssatz wiederholte 5.1 fast wörtlich; auf die Durchfahrt hin umgestellt.
- 6.1: Sperrbuchten an der Nordostküste direkt beschrieben, unsichere Lage der Dumboka als „nicht gesichert“ statt „in der Quelle fehlerhaft“.
- 6.2: „vor allem von“ → „am ehesten von“ (Sinn: wenig benutzt).
- 6.3: Sonderformulierung zum Stand der Kennungen vereinheitlicht.
- 9.2: „steil und tief“ → „steilwandig und tief“.
- Bandbeschreibung (`project.description`): ohne interne Begriffe („interne Belegführung“, „Prüfgrenzen“) und als ganze Sätze neu gefasst, 485 Zeichen; `beschreibung.py`: ohne Befund.

## Ergebnis je Abschnitt

S = Strukturlektorat mit Ausführlichkeit, L = Sprachlektorat, K = Schlusskorrektur. „bestanden“ gilt für die Fassung nach den Korrekturen oben.

| Abschnitt | S | Ausführlichkeit | L | K |
|---|---|---|---|---|
| 1.1 Überblick | bestanden | ausreichend | bestanden | bestanden |
| 1.2 Paški zaljev und Pag-Stadt | bestanden | knapp, Quellen ausgeschöpft (Pub. 132 Abschn. 11.20 vollständig verwertet) | bestanden | bestanden |
| 1.3 Stara Novalja | bestanden | knapp, Quellen ausgeschöpft (Pub. 132 Abschn. 11.20) | bestanden | bestanden |
| 1.4 Rt Lun und Paški kanal | bestanden | ausreichend | bestanden | bestanden |
| 1.5 Westküste: Šimuni und Novalja | bestanden | ausreichend | bestanden | bestanden |
| 2.1 Südlicher Velebitski kanal | bestanden | ausreichend | bestanden | bestanden |
| 2.2 Ljubačka vrata und Ninsko-Ljubački kanal | bestanden | ausreichend | bestanden | bestanden |
| 2.3 Kanal Nove Povljane | bestanden | knapp, Quellen ausgeschöpft (Pub. 132 Abschn. 11.17) | bestanden | bestanden |
| 2.4 Novsko ždrilo | bestanden | ausreichend | bestanden | bestanden |
| 2.5 Novigradsko more und Karinsko more | bestanden | knapp, Quellen ausgeschöpft (Pub. 132 Abschn. 11.19) | bestanden | bestanden |
| 3.1 Überblick | bestanden | ausreichend | bestanden | bestanden |
| 3.2 Kvarnerićka vrata | bestanden | ausreichend (Gefahrenliste ist zulässige Liste) | bestanden | bestanden |
| 3.3 Silba und Olib | bestanden | ausreichend | bestanden | bestanden |
| 3.4 Premuda und Škarda | bestanden | ausreichend | bestanden | bestanden |
| 3.5 Ist | bestanden | ausreichend | bestanden | bestanden |
| 3.6 Molat | bestanden | ausreichend | bestanden | bestanden |
| 4.1 Zadarski kanal und Ansteuerung | bestanden | ausreichend (Landmarkenliste ist zulässige Liste) | bestanden | bestanden |
| 4.2 Zadar | **nicht bestanden** | **strecken** (L-01) | bestanden | bestanden |
| 4.3 Küste nördlich von Zadar | bestanden | knapp, Quellen ausgeschöpft (Pub. 132 Sektor 11) | bestanden | bestanden |
| 5.1 Überblick | **nicht bestanden** | **strecken** (L-02) | bestanden | bestanden |
| 5.2 Pašmanski kanal | bestanden | ausreichend | bestanden | bestanden |
| 5.3 Biograd und Tkon | bestanden | ausreichend | bestanden | bestanden |
| 5.4 Prolaz Ždrelac | bestanden | ausreichend | bestanden | bestanden |
| 5.5 Rivanjski kanal | bestanden | ausreichend | bestanden | bestanden |
| 6.1 Dugi otok | **nicht bestanden** | **strecken** (L-03) | bestanden | bestanden |
| 6.2 Srednji kanal | bestanden | ausreichend | bestanden | bestanden |
| 6.3 Prolaz Maknare | bestanden | ausreichend | bestanden | bestanden |
| 6.4 Telašćica | bestanden | ausreichend | bestanden | bestanden |
| 7.1 Überblick (Kornaten) | bestanden (nach Teilung) | ausreichend für Überblick und Regeln | bestanden | bestanden |
| 7.2 Kornat und Prolaz Proversa (neu) | **nicht bestanden** | **strecken** (L-04) | bestanden | bestanden |
| 7.3 Žut (neu) | **nicht bestanden** | **strecken** (L-04) | bestanden | bestanden |
| 7.4 Piškera (neu) | **nicht bestanden** | **strecken** (L-04) | bestanden | bestanden |
| 8.1 Žirjanski kanal | bestanden | ausreichend | bestanden | bestanden |
| 8.2 Vrgadski kanal | bestanden | ausreichend (Fahrwasserliste ist zulässige Liste) | bestanden | bestanden |
| 8.3 Murter und Vodice | **nicht bestanden** | **strecken** (L-05) | bestanden | bestanden |
| 9.1 Zufahrten nach Šibenik | bestanden | ausreichend | bestanden | bestanden |
| 9.2 Kanal Sveti Ante | bestanden | ausreichend | bestanden | bestanden |
| 9.3 Šibenik | **nicht bestanden** | **strecken** (L-06) | bestanden | bestanden |
| 9.4 Krka | bestanden | ausreichend | bestanden | bestanden |
| 10.1 Rt Movar und Hrid Mulo | bestanden | ausreichend | bestanden | bestanden |
| 10.2 Luka Rogoznica | bestanden | ausreichend | bestanden | bestanden |
| 10.3 Primošten | bestanden | ausreichend | bestanden | bestanden |
| 10.4 Blitvenica | bestanden | knapp, Quellen ausgeschöpft (Pub. 132 Sektor 11, List of Lights) | bestanden | bestanden |
| Bandbeschreibung | bestanden | – | – | – |

Sprache und Schlusskorrektur der sechs „strecken“-Abschnitte gelten für die heutige Fassung. Nach dem Ergänzen sind beide für die neuen Teile zu wiederholen und die Haken bis dahin zu entfernen.

## Offene Befunde (Strukturlektorat, Ausführlichkeit)

| Nr. | Abschnitt | Schweregrad | Befund | Richtung, vermutliche Quellen |
|---|---|---|---|---|
| L-01 | 4.2 Zadar | wesentlich | Marina Vitrenjak und Marina Borik bestehen nur aus Platzzahl (Vorprüfung: Orte unter 25 Wörtern). | Ansteuerung, Tiefen, Schutz, Versorgung, Tankstelle; Betreiberseiten, Hafenbehörde Zadar. |
| L-02 | 5.1 Überblick Ugljan und Pašman | wesentlich | Die Häfen der Ostseite von Ugljan (Preko, Olive Island Marina bei Sutomišćica, Kukljica) sind nur genannt; Häfen auf Pašman außer Tkon fehlen. Kein eigener Ortsabsatz. | Eigene Ortsabsätze (`###`) mit Ansteuerung, Liegeplätzen, Schutz; Pub. 132 Sektor 11, Betreiber, List of Lights. |
| L-03 | 6.1 Dugi otok | wesentlich | Marina Veli Rat ohne Plätze, Tiefen und Versorgung; Božava („drei Liegemöglichkeiten“) unbestimmt. | Betreiber Marina Veli Rat, Hafenbehörde Zadar, Gemeinde Sali. |
| L-04 | 7.2 bis 7.4 Kornaten | wesentlich | Ein einziger Abschnitt trug das ganze Kapitel; **erledigt:** nach Entscheidung des Koordinators (16.12.2026) in 7.1 Überblick und Regeln, 7.2 Kornat und Prolaz Proversa, 7.3 Žut, 7.4 Piškera geteilt, Text unverändert verschoben. Offen: Ankerbuchten auf Kornat (7.2) nur in der Liste von 7.1 genannt; ACI Marina Žut (7.3) und ACI Marina Piškera (7.4) ohne Liegeplatzangaben. | Buchten mit Schutz und Grund, Marinas mit Plätzen, Tiefen, Versorgung; Parkverwaltung, ACI, Pub. 132. |
| L-05 | 8.3 Murter und Vodice | wesentlich | Marinas Hramina, Betina, Pirovac, Tribunj und ACI Marina Vodice nur in einem Sammelabsatz. | Eigene Ortsabsätze; Betreiber, ACI, List of Lights. |
| L-06 | 9.3 Šibenik | wesentlich | D-Marin Mandalina, Solaris und Zaton nur mit Platzzahlen; Liegemöglichkeiten für Yachten im Stadthafen fehlen. | Betreiber, Hafenbehörde Šibenik. |

## Hinweise für den Faktenabgleich (INITIAL-Issue #1307, kein Lektoratsbefund)

- 2.5: „Zrmanja … auch für größere Yachten befahrbar“; Pub. 132 nennt nur „small craft“ bis Obrovac.
- 3.1: Der Olipski kanal führt zwischen Silba und Olib nach NNW; ob er als Zugang zum Zadarski kanal und Virsko more passt, prüfen.
- 3.6: Ankertiefe 35 bis 45 m im Brguljski zaljev „für kleine Fahrzeuge“ gegen Pub. 132 prüfen.
- 6.1: Im Abschnitt Dugi otok steht das Bild `img-04-06-telascica-abschnittsuebersicht`; Telašćica selbst ist 6.4 (Bildarbeit #265).

## Bearbeitungsreihenfolge

1. Schreibaufträge für L-01 bis L-06 mit Recherche (Opus), je Abschnitt, nur belegbare Angaben.
2. Danach Struktur, Sprache und Schlusskorrektur dieser sechs Abschnitte wiederholen.
3. Abschluss der Abschnitte durch Peter.
