# Strukturlektorat mit Ausführlichkeit – Sizilien und Malta Band 1 (Reviergrundlagen)

Entwurfs-PR: #2795 · Stand 23.12.2026 · Buchbranch `buch/revier-sizilien-und-malta-grundlagen` (geprüft an 07e1649, Korrekturen 0c91c01) · Welle 4, Struktur Sizilien · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` Abschnitt 2, 7 und 8, Startnachricht F.
Gelesen: alle 32 Abschnitte (Kopf, Manuskript), alle 6 Kapitel-README, INITIAL #1452.
Vorprüfung `ausfuehrlichkeit.py`: 32 Abschnitte, Bandmedian 122 Wörter, 19 Hinweise (kurz: 1.4, 2.6, 3.6, 5.7; Aufzählung: 1.3, 2.4, 3.3, 4.5, 5.3, 6.1, 6.2; Quellstellen ≥ 3×: 1.1, 2.3, 2.4, 2.5, 3.1, 3.2, 4.2, 5.1, 6.4). Die Quellstellen im Bandauszug sind Namenstreffer (z. B. 3.2: Hafenangaben Marsala), daher meist kein Streckhinweis.
Quellenabgleich gezielt: Pub. 131 (2025) `quellen-extrakt/pub131.json`, Stichwörter marrobbio, fog/haze, heavy sea/swell; `quellen-extrakt/port-of-entry-uebersicht-2026-12-09.md` (Italien: EU-Liste Art. 39 noch nicht ausgewertet).

## Ergebnis kurz

- Gliederung folgt dem Grundgerüst (Gebrauch, Wind, Strom/Seegang, Seezeichen/Funk, Formalitäten, Sperr-/Schutzgebiete); es fehlt ein Teil zu Sicherheitslage und Seenotrettung (S9).
- 10 Strukturbefunde: S1–S7 im Entwurfs-PR behoben (nur Verschieben, Streichen, Verweise, Beschreibungen), S8–S10 offen (brauchen neuen Text oder Faktenklärung).
- Ausführlichkeit: 14 ausreichend, 16 strecken, 2 knapp (Quellen ausgeschöpft).
- Ergebnis: **bestanden mit Hinweisen** für die Struktur nach Merge; S8–S10 und „strecken“ offen.
- NACHARBEIT #1720 nicht abgehakt: Kein Abschnittspunkt im INITIAL #1452 ist erledigt (Startnachricht F). Automatisches Schließen damit ausgeschlossen.

## Strukturbefunde

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| S1 | 2.5 / 3.6 | 2.5 (Wind) enthielt Seegang: Mistrallagen 5–6 m an der Nordküste, Wellenboje Mazara del Vallo 2022; 3.6 wiederholte nur Kapitel 2. | Beide Sätze nach 3.6 verschoben, Kurzbeschreibungen angepasst (PR). |
| S2 | 2.1 | Abs. 3 beschreibt Südküste, Straße von Sizilien und Gregale vor Malta (Thema von 2.5/3.6, außerhalb „Nordküste“). | Gestrichen, Verweis auf 2.3–2.5 bleibt (PR). |
| S3 | 4.5 | Hafenkanäle doppelt (Aufzählungspunkt „Große Häfen …“ und Schlusssatz „Hafenkapitel“). | Aufzählungspunkt gestrichen, Schlusssatz „Hafenkapitel der jeweiligen Bände“ (PR). |
| S4 | 4.5 / 6.3 | „Ankern ist in der Meerenge verboten“ stand im Funkabschnitt. | Nach 6.3 zu den Seekabeln verschoben (PR). |
| S5 | 6.1 / 6.3 | Warngebiet mit Munitionsresten und Wracksperrkreise der Ägadischen Inseln stand bei den Meeresschutzgebieten. | Nach 6.3 verschoben, Kurzbeschreibung 6.3 ergänzt (PR). |
| S6 | 5.4 / 5.1, 5.5 | „Gemeinsame EU-Grundlagen“ (Zollstatus, VO 2015/2446) gelten für Italien und Malta, standen aber in „Einreise nach Italien“; 5.4 Satz 1 wiederholte 5.1; Schlusssatz Grenzkodex doppelt zu 5.1. | Absatz nach 5.1 verschoben, Doppelsätze gestrichen, Verweis in 5.5 auf 5.1 und 5.4 (PR). |
| S7 | 5.6; Kapitel-README | 5.6 nannte Hafengebühren Malta als Lücke (Thema 5.5). Kapitelbeschreibungen 1–6 kündigten Nicht-Vorhandenes an (Kap. 1 „Pub. 131 von 2011“, Kap. 2 Gewitter und Marrobbio, Kap. 3 Ströme in der Straße von Sizilien, Kap. 4 Guardia-Costiera-Berichte und Küstenfunkstellen, Kap. 6 Ölterminals). | Lücke in 5.6 gestrichen; Kapitelbeschreibungen nach dem Inhalt (PR). |
| S8 | Kap. 5 | Nach Revierübersichten §7 fehlen die Liste der Ports of Entry je Land (Italien/Sizilien, Malta) mit Bandverweis, die Zwei-Fragen-Matrix (Tunesien→Italien, Tunesien→Malta, Malta↔Italien, Libyen) und der Hinweis „Angaben ohne Gewähr“. | **Offen:** „strecken“ in 5.1/5.4/5.6; Quellen EU-Liste Art. 39 Schengener Grenzkodex, Transport Malta, Malta Customs (servizz.gov.mt), Pub. 140 (2025) Italien/Malta. |
| S9 | Kap. 4/6 | Grundgerüst §2 „Sicherheitslage“: Seenotrettung (MRCC Roma, RCC Malta, SAR-Gebiete) und Lage um Lampedusa (Migration, Rettungseinsätze) fehlen ganz. | **Offen:** neuer Text, Platz 4.5 oder neuer Abschnitt (Programm); Pub. 140 (2025) Italien/Malta SAR, Auswärtiges Amt, Transport Malta. |
| S10 | 4.4 / 4.5 | Valletta VTS: 4.4 nennt UKW-Kanal 11 für Wetterberichte, 4.5 und 6.2 Kanal 12 als Arbeitskanal. Vermutlich Ansage auf 12, Sendung auf 11, nicht belegt. | **Offen:** Fakten (Transport Malta Bekanntmachung 05/2026, Pub. 131 (2025) 14.7). |

Hinweise ohne Befund (für Sprachlektorat): 2.1 Abs. 2 („Zwischen den Hauptlagen …“) ohne Beleg und allgemein; 2.2 Schlusssatz (Fallböen Ostküste/Messina) berührt 2.3/2.4, als Ausblick vertretbar; 4.2 Schlusssatz wiederholt 1.4; 2.4 als Aufzählung vertretbar (Ortsliste), Fließtext wäre besser; rund 20 Prüfvermerke „ist hier noch nicht beschrieben“ im Lesetext; Ziel der Kapitel 1–6 ist eine Schablone („den Abschnitt der Route selbst planen“); 5.7 ist ein Kleinstabschnitt neben 5.2 (Zusammenlegen bräuchte das Programm).

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / Quelle |
|---|---|---|
| 1.1 Überblick | ausreichend | Quellstellen sind Namenstreffer |
| 1.2 Grundlage und Stand | ausreichend | |
| 1.3 Einheiten und Schreibweisen | ausreichend | Aufzählung ist hier richtig |
| 1.4 Was das Buch nicht leistet | ausreichend | knapp, Gegenstand klein |
| 2.1 Jahreszeiten an der Nordküste | ausreichend | |
| 2.2 Land- und Seewind | ausreichend | |
| 2.3 Straße von Messina | knapp, Quellen ausgeschöpft | Pub. 131 (2025) 15.32 ausgewertet |
| 2.4 Ostküste und Ätna | ausreichend | |
| 2.5 Straße von Sizilien und Malta | strecken | Häufigkeit Scirocco/Mistral, Monatswerte (b-001): Pub. 140 (2025) Mittelmeer Klima, Malta Met Office (Klimadaten Luqa), Aeronautica Militare Klimaatlas. |
| 2.6 Nebel und Sicht | strecken | Nebelhäufigkeit je Monat: Pub. 140 (2025) Klima, Malta Met Office; Pub. 131 hat nur Einzelstellen. |
| 3.1 Gezeiten | ausreichend | |
| 3.2 Marrobbio | ausreichend | Pub. 131 (2025) 14.13, 14.19, 14.21, 15.1 ausgewertet |
| 3.3 Strom an den Küsten | ausreichend | Hurd Bank ist Faktenpunkt (b-009) |
| 3.4 Straße von Messina | strecken | Kenterzeiten und Stromtafeln (b-002): IIM „Tavole di marea e delle correnti di marea“. |
| 3.5 Untiefen in der Straße von Sizilien | ausreichend | |
| 3.6 Seegang | strecken | Wellenklima (Höhen je Wetterlage): ISPRA Rete Ondametrica (Bojen Mazara, Catania, Palermo), Pub. 140 (2025). |
| 4.1 Betonnung | ausreichend | |
| 4.2 Leuchtfeuer | strecken | Nur 4 Feuer für das ganze Revier; weitere Hauptfeuer (z. B. Capo San Vito, Capo Zafferano, Capo Milazzo, Capo Murro di Porco, Pantelleria, Lampedusa, Gozo Giordan) aus Pub. 113 (Nov. 2025). |
| 4.3 Seekarten | strecken | Westküste/Egadi, Palermo und Südküste fehlen in der IIM-Tabelle; Admiralty-Karten Malta (b-003): IIM Catalogo generale 2025, UKHO-Katalog. |
| 4.4 Wetterberichte | strecken | Sendezeiten Guardia Costiera/Küstenfunk, Seewetter Malta (b-004, S10): IIM Radioservizi Teil I, Malta Met Office. |
| 4.5 Funk | ausreichend | Aufzählung ist hier richtig; Seenotrettung siehe S9 |
| 5.1 Überblick | strecken | „Angaben ohne Gewähr“, Zwei-Fragen-Matrix (S8). |
| 5.2 Zuständige Stellen | strecken | Capitanerie in Sizilien und Bezirke, Fundstellen der ordinanze: guardiacostiera.gov.it (Direzioni Marittime Palermo, Catania). |
| 5.3 Papiere an Bord | strecken | Papiere Malta, Mindestdeckung (b-005): Transport Malta, servizz.gov.mt. Aufzählung bleibt. |
| 5.4 Einreise nach Italien | strecken | Ports of Entry Sizilien (S8): EU-Liste Art. 39 Schengener Grenzkodex. |
| 5.5 Gebühren und Steuern | strecken | Liegegebühren staatlicher Häfen, Hafengebühren Malta: Transport Malta (Port dues), Betreibertarife Grand Harbour/Msida. |
| 5.6 Zwischen Italien und Malta | strecken | Vorübergehende Verwendung Malta, Crew ohne Visum (b-006), Ports of Entry Malta (S8): Malta Customs, servizz.gov.mt. |
| 5.7 Anlaufen von Häfen | knapp, Quellen ausgeschöpft | Pub. 131 (2025) 14.2 und 14.21 ausgewertet; weitere Häfen mit Ankergenehmigung gehören in die Regionalbände. |
| 6.1 Meeresschutzgebiete | strecken | Regeln Plemmirio, Capo Milazzo, Ustica, Gebühren Egadi (b-007): Regolamenti der AMP (plemmirio.eu, ampcapomilazzo.it, ampustica.it, ampisoleegadi.it). Aufzählung bleibt. |
| 6.2 Malta | ausreichend | Liste Badesaison 2026 ist Faktenpunkt (b-008) |
| 6.3 Militärische und sonstige Sperrgebiete | strecken | Weitere Übungs- und Schießgebiete um Sizilien: Pub. 131 (2025) Sektor 15 (firing/exercise area), IIM „Avvisi ai Naviganti“; Sperrgebiet Lampedusa (b-009). |
| 6.4 Fischerei | ausreichend | Quellstellen sind Namenstreffer |

„Strecken“ ist je ein eigener Schreibauftrag mit Recherche (nur belegbare Angaben). Danach Struktur für diese Abschnitte kurz wiederholen.

## Rest (nicht Teil dieses Auftrags)

- INITIAL #1452: alle Abschnittspunkte offen, Nachlauf b-001 bis b-009 offen, bandweit EU-Grundlagen offen.
