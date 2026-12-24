# Rundumprüfung (Struktur mit Ausführlichkeit, Sprache, Schlusskorrektur) – Marokko und Algerien, Band 5 (Von Ténès bis Algier)

Stand 24.12.2026 · Buchbranch `buch/revier-marokko-und-algerien-von-tenes-bis-algier` · Vollbehandlung Q5.3 · Stufe gering
Grundlage: `docs/LEKTORAT.md`. Gelesen: alle 8 Abschnitte (Manuskript und Recherche-Blöcke), NACHARBEIT #1686, `ghostwriter.yml` (Beschreibung), Initialisierungsbericht 15.12.2026 und Q5.2. Quellen (Pub. 131, Pub. 113, Pub. 140) nicht neu gelesen; Fakten und Vorschläge wurden in Q5.2 bearbeitet, hier nur Textstand, Kennzeichnung und Konsistenz geprüft. Keine Faktenprüfung gegen Betreiberquellen (gehört in INITIAL #1381).
Umfang: 8 Abschnitte, etwa 5.200 Wörter (346 bis 915 Wörter je Abschnitt).

## Ergebnis kurz

- Der Band liest sich als Revierbeschreibung nach Orten gegliedert; Unbelegtes ist mit „nicht belegt (Stand 12/2026)“ gekennzeichnet. Kein KI-Muster, kein Pathos.
- Ausführlichkeit: 5 ausreichend (1.1, 1.2, 2.2, 4.1, 4.2), 2 „knapp, Quellen ausgeschöpft“ (2.1 Cherchell, 3.1 Ras Acrata und Aïn Benian), 1 strecken (3.2).
- 10 Sprach- und Schlusskorrekturen im PR umgesetzt, dazu 28 Feuerkennungen auf die Zielform (`templates/qa/feuerkennungen.yml`).
- Offen 4 Hinweise (b-111 bis b-114): 3 Aufbau und Ausführlichkeit, 1 Fakt (NRZ/BRZ).
- Ergebnis: Struktur **bestanden mit Hinweisen**, Sprache **bestanden**, Schlusskorrektur **bestanden** (Fassung nach den Korrekturen). Haken in NACHARBEIT #1686: Sprache und Schlusskorrektur in allen 8 Abschnitten, Struktur in 2.1, 2.2, 3.1, 4.1, 4.2 (nicht in 1.1, 1.2, 3.2 wegen offener Aufbauhinweise). Bandbeschreibung geprüft, ohne Befund. Keine Abschlüsse, keine Freigabe.

## Strukturbefunde (offen)

| Nr | Abschnitt | Befund | Richtung |
|---|---|---|---|
| b-111 | 1.1, 1.2 | Bandweite Blöcke („Sportboote und Gastliegeplätze im Band“, „Redaktionsstand“, „Positionsangaben“) stehen in Abschnitten 1.1 und 1.2. | Im Grundlagenband bündeln (Q5.4). |
| b-112 | 3.2 | Titel „… und Windstrom“ ohne Wind- oder Stromtext; Hafenabsatz vor dem Kap. | Pub. 131 6.24/6.25 prüfen und ergänzen, sonst Titel ändern; Reihenfolge ordnen (Q5.4). |
| b-113 | 4.2 | „### Algier“ doppelt zu 4.1. | Umbenennen (Q5.4). |

Frage b-114 (1.1): Lotsenpflicht nach NRZ, Schlepperpflicht nach BRZ; gegen Pub. 131 6.18 prüfen.

## Ausführlichkeit je Abschnitt

| Abschnitt | Wörter | Ergebnis | Anmerkung |
|---|---|---|---|
| 1.1 Von Cap Ivi bis Ténès | 915 | ausreichend | Hafenteil mit Einfahrten, Tiefen, Landmarken, Lotsen, Reede, Wracks, Feuer. |
| 1.2 Von Cap Ténès bis Novi | 720 | ausreichend | Küstenabschnitt ohne Hafen; Landmarken und Ankerbuchten vollständig nach Pub. 131 6.19/6.20. |
| 2.1 Cherchell | 388 | knapp, Quellen ausgeschöpft | Liegeplätze, Versorgung, Formalitäten nicht belegt (Q5.2, vermerkt). |
| 2.2 Chenoua und Tipasa | 674 | ausreichend | Tipasa-Hafen nicht belegt (vermerkt). |
| 3.1 Sidi Fredj, Ras Acrata, Aïn Benian | 490 | knapp, Quellen ausgeschöpft | Sidi Fredj nach Hafenverwaltung ergänzt; Ras Acrata, Aïn Benian nur Pub. 131. |
| 3.2 Cap Caxine und Pointe Pescade | 346 | strecken (b-112) | Wind und Strom laut Titel fehlen. |
| 4.1 Bucht und Hafen Algier | 772 | ausreichend | Vieux-Port-Liegeplätze nicht belegt (vermerkt). |
| 4.2 Wasserstand, Reeden, Verkehr | 880 | ausreichend | Sperrzone, Bauarbeiten als nicht belegt gekennzeichnet. |

Strecken heißt belegbare Angaben ergänzen, nie Fülltext (Q5.4).

## Sprachlektorat und Schlusskorrektur

Umgesetzt im PR (alle `erledigt`, Einzelheiten in der YAML-Datei):

| Nr | Abschnitt | Korrektur |
|---|---|---|
| b-101 | alle | Doppelter Punkt „Hafenregeln..“ im Recherche-Block |
| b-102 | alle | 28 Feuerkennungen auf Zielform (z. B. „Fl W 5s“ zu „Fl.W 5 s“, „Fl(3) W 15s“ zu „Fl(3)W 15 s“, „F R“ zu „F.R“) |
| b-103, b-104 | 1.1, 2.1 | Vermerk „nicht belegt (Stand 12/2026)“ im Hafenabsatz von Ténès und Cherchell |
| b-105 | 1.2 | „0,8 sm östlich des Dorfs“ (Bezug von Pointe Teska) |
| b-106 | 3.1 | Ras-Acrata-Klammer ans Satzende |
| b-107 | 4.1 | Becken zuerst, Sportboot-Vermerk danach |
| b-108 | 4.2 | Bauarbeiten und Südufer als Angabe von 2021 gekennzeichnet |
| b-109 | 4.2 | Cap Matifou: 11-m-Angabe als vermutliche Turmhöhe, nicht amtlich bestätigt |
| b-110 | 4.2 | Rechercheweg („die Suche am 24.12.2026“) aus dem Buchtext genommen |

Schlusskorrektur sonst ohne Befund: Namen, Zahlen und Verweise innerhalb des Bandes stimmen überein (Cap Ivi, Pointe Colombi, Sidi Fredj, Ras Acrata, Pointe Pescade, Cap Matifou; Abschnittsverweise 3.1 in 4.1 zutreffend); keine Textreste, keine Platzhalter. Ohne gerenderte Ausgabe keine Aussage zu Umbruch oder Layout.

## Bandbeschreibung

`project.description` (538 Zeichen) und `description_short` (92 Zeichen) in `ghostwriter.yml`: ausformuliert, keine Platzhalter oder internen Hinweise, Orte und Inhalte (Cap Ivi bis Cap Matifou, Lotsen- und Meldepflichten, Reeden, Feuer Stand 2025) stimmen mit den Abschnitten überein. Ohne Befund.
