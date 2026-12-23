# Strukturlektorat mit Ausführlichkeit – Korsika Band 1 „Reviergrundlagen“

Buchbranch `buch/revier-korsika-grundlagen` (Stand `12c0cc8`), ganzes Band, 33 Abschnitte, rund 7.500 Wörter. Prüfart: Strukturlektorat nach `docs/LEKTORAT.md` mit Ausführlichkeit (Revierübersichten Abschn. 8). Gelesen: alle Abschnitte, Kurzregel, Stimme aus `assistant.yml`, INITIAL #1348, `ausfuehrlichkeit.py` mit Bandauszug `bandauszuege/korsika-grundlagen/`, zum Abgleich der Doppelungen die Bände Balagne und Südwestküste (nur Stichwortsuche). Stufe: gering.

## Gesamteinschätzung
Gliederung trägt: Gebrauch → Wind → Strom/Seegang → Seezeichen/Karten/Funk/Wetter → Formalitäten → Schutzgebiete. Hauptprobleme waren Doppelungen zwischen Kapiteln und zwei Titel mit Quellbezug. Beides im PR #2738 behoben (nur Verschieben/Streichen). Der Bandauszug ist weitgehend über Namenstreffer zugeordnet (Hafenbeschreibungen); die Hinweise „Quellstellen im Bandauszug n Wörter“ sind überwiegend Fehltreffer, der verwertbare Teil ist eingearbeitet.

## Behoben im PR #2738
| Befund | Fundstelle | Behebung |
|---|---|---|
| Doppelung Schwell Ajaccio/Propriano | 3.4 ↔ 2.4, 2.3 | in 3.4 gestrichen, Verweis |
| Doppelung militärische Bereiche | 5.2 ↔ 6.7 | in 5.2 gestrichen, Bonifacio-Wortlaut nach 6.7, Verweis |
| Girolata-Bojen in „Einreise“ fehl am Platz | 5.3 | nach 6.5 verschoben |
| Doppelung Leitung Lavezzi | 6.3 ↔ 6.8 | in 6.3 gestrichen, Verweis |
| Titel mit Quellbezug (b-006) | 1.2, 5.2 | „Grundlagen und Stand“, „Regeln für die Berufsschifffahrt“; b-006 erledigt |

## Ergebnis je Abschnitt
| Abschnitt | Struktur | Ausführlichkeit |
|---|---|---|
| 1.1 Überblick | bestanden | ausreichend |
| 1.2 Grundlagen und Stand | bestanden (nach Umbenennung) | ausreichend |
| 1.3 Schreibweisen | bestanden | ausreichend (Auszug-Hinweis Fehltreffer) |
| 1.4 Maße und Richtungen | bestanden | ausreichend (Liste passt zum Zweck) |
| 1.5 Grenzen des Buchs | bestanden | ausreichend |
| 2.1 Überblick | Hinweis | **strecken**: Seebrise/Landwind (Thermik) und Gewitter fehlen; die Kapitelbeschreibung verspricht Gewitter. Quellen: Météo-France (Guide marine, Vents régionaux Corse), SHOM Instructions nautiques D4 |
| 2.2 Libeccio | bestanden | ausreichend |
| 2.3 Mistral und Tramontane | Hinweis | **strecken**: Tramontane nur ein Satz (Titelbegriff). Quellen: Météo-France (Tramontane, Vents de Corse), Pub. 131 Kap. Winds/Weather Sektor 11 gezielt |
| 2.4 Wind bei Ajaccio | bestanden mit Hinweis | knapp, Quellen ausgeschöpft (Pub. 131 11.28); örtlich, Band Südwestküste behandelt Ajaccio |
| 2.5 Wind Straße von Bonifacio | bestanden | ausreichend |
| 2.6 Nebel als Vorbote | bestanden mit Hinweis | knapp, Quellen ausgeschöpft (11.33); Doppelung mit Band Balagne (Galéria) – örtliche Warnung, dort maßgeblich |
| 3.1 Gezeiten und Wasserstand | bestanden | knapp, Quellen ausgeschöpft |
| 3.2 Strom an den Küsten | Hinweis | **strecken**: nur 29 Wörter; Westkorsika-Strom/Liguro-Provenzalischer Strom fehlt. Quellen: SHOM Instructions nautiques D4, SHOM/Ifremer Courantologie Méditerranée |
| 3.3 Strom Straße von Bonifacio | bestanden | ausreichend |
| 3.4 Seegang | bestanden (nach Kürzung) | knapp, Quellen ausgeschöpft (Wellenhöhen nicht ermittelt; ggf. CANDHIS-Bojen) |
| 4.1 Betonnung | bestanden | ausreichend (Zielgruppe mit Segelschein) |
| 4.2 Große Leuchtfeuer | bestanden | ausreichend; Nachlauf b-003 offen |
| 4.3 Missweisung und magn. Störungen | Hinweis | **strecken**: Titel nennt Missweisung, Wert und jährliche Änderung fehlen. Quellen: NOAA/BGS World Magnetic Model, Kompassrose SHOM 7025 |
| 4.4 Seekarten | bestanden | ausreichend |
| 4.5 Funk | bestanden | ausreichend |
| 4.6 Wetterberichte | bestanden | ausreichend; Nachlauf b-002 offen |
| 5.1 Überblick | bestanden | ausreichend (Kapiteleinstieg) |
| 5.2 Regeln für die Berufsschifffahrt | bestanden (nach Umbau) | ausreichend |
| 5.3 Einreise und Papiere | bestanden (nach Verschieben) | ausreichend; Nachlauf b-005 offen |
| 6.1 Überblick | bestanden | ausreichend |
| 6.2 Naturreservate | Hinweis | **strecken**: Réserve naturelle des Îles Finocchiarola (Cap Corse) und Rahmen des Parc naturel marin du Cap Corse et de l'Agriate fehlen (vermutlich). Quellen: Office de l'environnement de la Corse, reserves-naturelles.org, Préfecture maritime |
| 6.3 Straße von Bonifacio und Lavezzi | bestanden (nach Kürzung) | ausreichend |
| 6.4 Nationalpark La Maddalena | bestanden | ausreichend; Nachlauf b-004 offen |
| 6.5 Scandola und Girolata | bestanden | ausreichend |
| 6.6 Ankern über Seegraswiesen | bestanden | ausreichend; Nachlauf b-001 offen |
| 6.7 Militärische Gebiete | bestanden | knapp, Quellen ausgeschöpft (Schieß-/Übungsgebiete ggf. aus Préfecture maritime) |
| 6.8 Kabel, Leitungen und Wracks | bestanden | ausreichend |
| 6.9 Löschflugzeuge | bestanden | ausreichend |

**Ergebnis Band:** bestanden mit Hinweisen für 28 Abschnitte; 5 Abschnitte „strecken“ (2.1, 2.3, 3.2, 4.3, 6.2) – nicht bestanden bis zum Strecken.

## Für den Strecken-Thread
2.1, 2.3, 3.2, 4.3, 6.2 – Quellen wie oben, nur Belegbares.

## Offen
- NACHARBEIT #1667: Strukturhaken gesetzt für Abschnitte ohne offenen Nachlaufpunkt und ohne „strecken“; 4.2, 4.6, 5.3, 6.4, 6.6 strukturell in Ordnung, Haken erst nach Nachlauf (INITIAL).
- Kapitel-READMEs: „Ziel des Kapitels“ ist Schablonentext („… den Abschnitt der Route selbst planen“), passt nicht zu Kapitel 1–6; kein Manuskripttext, beim Sprachlektorat mitnehmen.
- Automatisches Schließen: kein Abschnitt schließbar (Sprache und Schluss fehlen).
