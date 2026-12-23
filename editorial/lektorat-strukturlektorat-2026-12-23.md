# Strukturlektorat mit Ausführlichkeit – Sardinien Band 1 „Reviergrundlagen“

Buchbranch `buch/revier-sardinien-grundlagen` (Stand `646cd18`), ganzes Band, 25 Abschnitte, rund 2.800 Wörter Manuskript. Prüfart: Strukturlektorat nach `docs/LEKTORAT.md` mit Ausführlichkeit (Startnachricht F). Gelesen: alle Abschnitte, INITIAL #1435, `ausfuehrlichkeit.py` (ohne Bandauszug, es gibt keinen), Pub. 131 (2026) Sektor 12 gezielt per Stichwort aus `quellen-extrakt/pub131-2026.json`. Stufe: gering.

## Gesamteinschätzung
Gliederung trägt: Gebrauch → Wind → Strom/Seegang → Seezeichen/Karten/Funk → Formalitäten → Schutzgebiete. Hauptprobleme: Doppelungen innerhalb und zwischen Abschnitten, eine verstreute Einleitungsliste in 6.1, ein zu enger Titel (5.4) und vage Verweise. Behoben im Entwurfs-PR (nur Verschieben/Streichen, Verweise). Ausführlichkeit: Kapitel 2 und 3 versprechen in den Kapitelbeschreibungen mehr (Ostküste, Scirocco/Libeccio, Gewitter, Strom an der Westküste), als die Abschnitte liefern; mehrere Abschnitte sind knapp, Pub. 131 Sektor 12 hat dafür verwertbare Stellen.

## Behoben im PR
| Befund | Fundstelle | Behebung |
|---|---|---|
| Doppelung Seegang Porto Torres | 2.1 ↔ 3.4 | in 2.1 gestrichen, Verweis auf 3.4 |
| Doppelung Meldepflicht 300 BRZ und Verbot gefährliche Ladung im selben Abschnitt | 4.3 Abs. 1 ↔ Abs. 2 | in Abs. 1 gestrichen |
| Doppelung PSSA 2013 | 4.3 ↔ 6.1 | in 4.3 gestrichen (gehört zu Schutzgebieten) |
| Einleitungsliste Caprera/Tavolara/Lavezzi doppelt zu den Gebietsabsätzen | 6.1 | Sätze zu Nationalpark La Maddalena, Tavolara und Straße von Bonifacio verschoben, Liste gestrichen |
| Doppelung Capo Frasca im selben Abschnitt | 6.2 Abs. 1 ↔ Abs. 2 | in Abs. 1 gestrichen |
| Titel zu eng („Von Korsika nach Sardinien“, Inhalt: Einreise und Zoll allgemein, auch aus Drittstaaten) | 5.4 | umbenannt in „Einreise und Zoll“ (Datei und id unverändert) |
| Vage Verweise („siehe unten“, „im entsprechenden Abschnitt“) | 5.3, 5.5 | auf 5.4, 5.5 und 6.1 präzisiert |

## Ergebnis je Abschnitt
| Abschnitt | Struktur | Ausführlichkeit |
|---|---|---|
| 1.1 Überblick | bestanden | ausreichend |
| 1.2 Woher die Angaben stammen | bestanden | ausreichend |
| 1.3 Maße und Namen | bestanden | ausreichend (Liste passt zum Zweck) |
| 1.4 Wofür das Buch nicht reicht | bestanden | ausreichend (Abgrenzung, knapp gewollt) |
| 2.1 Maestrale | bestanden (nach Kürzung) | ausreichend; Nachlauf b-001 offen |
| 2.2 Straße von Bonifacio | bestanden | ausreichend |
| 2.3 Süd- und Ostküste | Hinweis | **strecken**: nur Cagliari, Sant'Antioco, Portovesme; Ostküste fehlt ganz, ebenso Libeccio und Spätsommergewitter, die die Kapitelbeschreibung verspricht. Quellen: Pub. 131 12.22 (Ogliastra/Arbatax: NW- und NE-Winde plötzlich, sehr heftig, 4–5 Tage, Wolken auf Monte Santo; SW-Winde; im Sommer schwacher SE), 12.15 (Fallböen am Capo Figari bei NW); ARPAS Sardegna / Aeronautica Militare für Gewitter. Nachlauf b-006 |
| 3.1 Gezeiten | bestanden | knapp, Quellen ausgeschöpft |
| 3.2 Strömung Straße von Bonifacio | bestanden | ausreichend |
| 3.3 Strom an den übrigen Küsten | Hinweis | **strecken**: nur Hafenstrom; großräumiger Strom um die Insel und Westküste fehlen (Kapitelbeschreibung verspricht „Westküste“). Quellen: Pub. 131 Sektor 12 allgemein und 12.8, IIM Portolano; Widerspruch prüfen: Olbia „Gezeitenströme 3–4 kn“ (12.18) neben 0,6 m Tidenhub |
| 3.4 Seegang | bestanden | ausreichend |
| 4.1 Betonnung | Hinweis | **strecken** (b-010): 26 Wörter. Fehlen gelbe Badezonen-/Bojenfelder-Kennzeichnung (ordinanza balneare), Sperrgebiets-Baken (Molarotto, Pub. 131 12.19), befeuerte Superbojen bis 40 sm W/SW Capo San Marco (12.43). Quellen: Pub. 131 Sektor 12, ordinanze balneari der Capitanerie |
| 4.2 Leuchtfeuer | bestanden | ausreichend; Nachlauf b-007 offen |
| 4.3 Verkehrsregeln Straße von Bonifacio | bestanden (nach Kürzung) | ausreichend; Nachlauf b-008 offen; Metasatz „Bestätigung des Meldekanals … nicht“ beim Sprachlektorat |
| 4.4 Seekarten | Hinweis | **strecken**: Kartenliste lückenhaft (Ostküste Olbia–Carbonara, Südwest Spartivento–San Marco fehlen im 1:100 000). Quelle: IIM Catalogo generale 2025 |
| 4.5 Wetterberichte und Funk | bestanden | ausreichend |
| 5.1 Überblick | Hinweis | **strecken** (b-010): 44 Wörter, überblickt das Kapitel nicht (nur Handelsschifffahrt). Inhalt: was für EU-Yachten gilt, Wegweiser 5.2–5.5. Quellen: Abschnitte 5.2–5.5, np-20261207-eu-grundlagen |
| 5.2 Behörden auf Sardinien | bestanden | ausreichend |
| 5.3 Papiere | bestanden (Verweise präzisiert) | ausreichend |
| 5.4 Einreise und Zoll | bestanden (nach Umbenennung) | ausreichend; Nachlauf b-002 offen |
| 5.5 Nationalpark La Maddalena | Hinweis | **strecken**: 5.3 verweist auf strengere Regeln für Charter und Vermietung im Park, die kein Abschnitt enthält. Quellen: lamaddalenapark.it (Regolamento, Autorizzazioni), Verordnung 33/2026; Nachlauf b-003 (Gebühren 2026) |
| 6.1 Schutzgebiete | bestanden (nach Verschieben) | ausreichend; Nachlauf b-004, b-009 offen. Hinweis: mit 6,6 KB ein Viertel des Bandes; Teilung je Gebiet beim nächsten Umbau erwägen |
| 6.2 Militärische Übungsgebiete | bestanden (nach Kürzung) | ausreichend; ergänzbar: Munitionsreste SE Capo San Marco (Pub. 131 12.43) |
| 6.3 Seekabel und Rohrleitungen | Hinweis | **strecken** (b-010): 42 Wörter, Rohrleitungen fehlen trotz Titel. Quellen Pub. 131: Kabel Golfo di Cugnana (12.14), Golfo Spurlatta (12.19), Isola dei Cavoli (12.26), Cagliari-Ansteuerung (12.28), Carloforte Kabel und Abwasserleitung 1 sm (12.37), Porto Torres Starkstromkabel (12.49), Leitung Cala Battistone (12.4), Freileitung 25 m über dem Passaggio dei Fornelli (12.47, für Masten wichtig) |
| 6.4 Fischerei | bestanden | ausreichend; Nachlauf b-005 offen |

**Ergebnis Band:** 18 Abschnitte strukturell bestanden; 7 Abschnitte „strecken“ (2.3, 3.3, 4.1, 4.4, 5.1, 5.5, 6.3) – nicht bestanden bis zum Strecken.

## Für den Strecken-Thread
2.3, 3.3, 4.1, 4.4, 5.1, 5.5, 6.3 – Quellen wie oben, nur Belegbares. Pub. 131 Sektor 12 liegt in `quellen-extrakt/pub131-2026.json` (Feld `section`).

## Offen
- NACHARBEIT #1712: Strukturhaken nur für bestandene Abschnitte ohne offenen Nachlaufpunkt (1.1–1.4, 2.2, 3.1, 3.2, 3.4, 4.5, 5.2, 5.3, 6.2). 2.1, 4.2, 4.3, 5.4, 6.1, 6.4 strukturell in Ordnung, Haken erst nach Nachlauf.
- Schablonentexte außerhalb des Manuskripts: „Ziel des Abschnitts“ („Der Abschnitt erklärt Maestrale.“) und Kurzbeschreibungen in Kap. 2 und 3 sind vom Kapitel kopiert; „Ziel des Kapitels“ in allen READMEs Schablone. Beim Sprachlektorat mitnehmen.
- Automatisches Schließen: kein Abschnitt schließbar (Sprache und Schluss fehlen).
