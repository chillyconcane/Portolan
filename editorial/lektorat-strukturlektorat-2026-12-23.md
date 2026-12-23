# Strukturlektorat mit Ausführlichkeit – Marokko und Algerien Band 1 (Reviergrundlagen)

Entwurfs-PR: #2768 · Stand 23.12.2026 · Buchbranch `buch/revier-marokko-und-algerien-grundlagen` (geprüft an bcd9229, Korrekturen 89b41f9) · Welle 3, Struktur Marokko · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` Abschnitt 2, 7 und 8, Startnachricht F.
Gelesen: alle 33 Abschnitte (Manuskript, Kopf), Kapitel-README 5, Queue #2264 (kein offener Claim, kein Strukturauftrag in Arbeit).
Vorprüfung `ausfuehrlichkeit.py`: 33 Abschnitte, Bandmedian 118 Wörter, 10 Hinweise (1.5, 2.1, 3.1, 3.6, 5.1, 5.2, 6.6 kurz; 1.3, 6.3, 6.4 Aufzählung). Bandauszug enthält nur `pruefbericht.md`.
Quellenabgleich gezielt: Pub. 131 (2025) `quellen-extrakt/pub131.json`, Stichwörter current, Atlantic, sirocco, thunderstorm, mistral, SAR (keine Treffer zu Scirocco, Gewitter, Mistral, Einstrom).

## Ergebnis kurz

- Gliederung folgt dem Grundgerüst (Gebrauch, Wind, Strom/Seegang, Seezeichen/Funk, Formalitäten, Sperr-/Schutzgebiete und Sicherheit).
- 13 Strukturbefunde: S1–S11 im Entwurfs-PR behoben (nur Verschieben, Streichen, Verweise und Beschreibungen), S12–S13 offen (brauchen neuen Text).
- Ausführlichkeit: 19 ausreichend, 11 strecken, 3 knapp (Quellen ausgeschöpft).
- Ergebnis: **bestanden mit Hinweisen** für die Struktur nach Merge; S12/S13 und „strecken“ offen.
- NACHARBEIT #1682 nicht abgehakt: Kein Abschnittspunkt im INITIAL #1373 ist erledigt (Startnachricht F). Automatisches Schließen damit ausgeschlossen.

## Strukturbefunde

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| S1 | 1.1 | Abs. 1 nennt den Band als Küstenbeschreibung, Abs. 2 ordnet die Küstenteile den „Kapiteln 2 bis 6“ zu (Rest aus dem Einzelbuch); die Kapitel dieses Bandes sind Sachkapitel. | „Dieser Band“ → „Die Reihe“, Kapitelzuordnung durch die fünf Regionalbände ersetzt (PR). |
| S2 | 4.3, 6.1, 6.5, 6.6 | Querverweise auf alte Abschnittsnummern: 1.6 (Meldepflicht), 1.4 (Zentralen, Rettungsleitstelle), 1.5 (MITECO). | → 6.1, 4.3, 4.5, 5.4 (PR). |
| S3 | 2.4 / 2.2, 4.4 | 2.4 enthält Wetterberichtsfragen (ONM, DGM, AEMET über UKW, Verweis auf 1.4) und die Levante/Poniente-Statistik der Meerenge. | Levante/Poniente-Satz nach 2.2, AEMET gestrichen (steht in 4.4), ONM/DGM nach 4.4, Verweis „siehe 4.4“ (PR). |
| S4 | 4.4 | Abs. 1 („außer den Verkehrszentralen keine Wetterberichte ermittelt“) widerspricht Navtex- und SASEMAR-Tabellen desselben Abschnitts. | Gestrichen (PR). |
| S5 | 4.3 / 5.3, 5.5 | Marine-Aufsicht Smir/Kabila doppelt zu 5.3; UKW-Anruf Marokko und Küstenwache Kanal 16 doppelt zu 5.3/5.5; Oran/Annaba liegen nicht in der Meerenge. | In 4.3 gestrichen, Kanäle Oran/Annaba nach 5.5 verschoben, Verweis auf 5.3/5.5 (PR). |
| S6 | 4.1 / 1.6 | Warnung „Standort nie auf schwimmendes Seezeichen“ doppelt. | In 4.1 gekürzt, Verweis auf 1.6 (PR). |
| S7 | 5.3 | Abs. 1 wiederholt Einklarierungspflicht und nennt Smir/Al Hoceïma als Einklarierungshäfen; „Einklarierungshäfen“ darunter sagt es belegt und vorsichtiger. | Zwei Sätze in Abs. 1 gestrichen (PR). |
| S8 | 5.4 / 6.6 | Abs. 1 und 2 sagen beide „Ceuta/Melilla außerhalb der Zollunion“; Chafarinas-Schutzgebiet steht in 5.4 und 6.6. | Abs. 1 in Abs. 2 aufgegangen; Chafarinas-Text nach 6.6 verschoben, in 5.4 Verweis (PR). |
| S9 | 5.5 / 6.3, 6.5 | Abs. 1 (Sicherheitshinweis 1999, Mers el-Kébir) und AA-Teilreisewarnung doppelt zu 6.3/6.5; 6.5 wiederholt die täglichen Kontrollen aus 5.5. | Sicherheitshinweis nach 6.5, Mers-el-Kébir-Einzelheiten nach 6.3, in 5.5 Verweis; Kontrollsatz in 6.5 durch Verweis ersetzt (PR). |
| S10 | 6.3 | Tigzirt-Korridor und Kartenhinweis im Schlussabsatz statt beim Punkt „Östlich von Algier“; UKW-Kanal Tanger Med doppelt zu 4.3. | Zusammengeführt, Kanal durch Verweis auf 4.3 ersetzt (PR). |
| S11 | 5.6; alle 33 | 5.6 Abs. 1 und 2 sagen dasselbe (Grenze geschlossen, direkte Fahrt ungeklärt). „Ziel des Abschnitts“ war Platzhalter („Der Abschnitt erklärt …“), „Kurzbeschreibung“ die Kapitelbeschreibung. 5.1 sprach von „Abschnitt“ statt Kapitel. | Abs. 1 in Abs. 2 aufgegangen; Ziel und Kurzbeschreibung je Abschnitt nach dem Inhalt; „Kapitel“ (PR). |
| S12 | Kap. 5 | Nach Revierübersichten §7 fehlen die Liste der Ports of Entry je Land mit Bandverweis, die Zwei-Fragen-Matrix (Spanien/Gibraltar→MA, MA↔Ceuta/Melilla, MA→DZ, DZ→TN) und „Angaben ohne Gewähr“. | **Offen:** „strecken“ in 5.1/5.2; Quelle `quellen-extrakt/port-of-entry-uebersicht-2026-12-09.md`, ANP (anp.org.ma), Douane marocaine, Pub. 140 (2025) Marokko/Algerien. |
| S13 | 4.4 | „Küstenfunkstellen Algeriens nicht ermittelt“ steht neben dem algerischen Navtex-Sender Ain Taya. | **Offen:** im Sprachlektorat bzw. Fakten (Pub. 117/ITU-Liste) klären. |

Hinweise ohne Befund (für Sprachlektorat): viele Prüfvermerke im Lesetext („ist nicht ermittelt“, rund 20 Stellen); 6.1 „Ob das Meldesystem seit 2011 geändert wurde“ passt nicht mehr zum Abgleich 2025/2026; 2.2 und 3.3 beschreiben auch die Nordseite (Felsen, Trafalgar), als Vergleich vertretbar; 5.6 und 6.5 nennen beide die AA-Warnung zur Grenzregion (Grenze bzw. Sicherheit, vertretbar); 5.5 und 5.6 beide 12-sm-Regel (verschiedene Fälle).

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / Quelle |
|---|---|---|
| 1.1 Überblick | ausreichend | |
| 1.2 Grundlage und Stand | ausreichend | b-001 (amtliche Prüfung) bleibt INITIAL-Punkt |
| 1.3 Einheiten und Richtungen | ausreichend | Aufzählung ist hier richtig |
| 1.4 Ortsnamen | ausreichend | |
| 1.5 Was das Buch nicht beschreibt | ausreichend | knapp, Gegenstand klein |
| 1.6 Nicht zur Navigation | ausreichend | |
| 2.1 Überblick | ausreichend | Einleitung |
| 2.2 Straße von Gibraltar | strecken | Häufigkeit und Dauer von Levante/Poniente, Starkwindtage je Monat: AEMET Klimadaten Tarifa/Ceuta, Pub. 140 (2025) Mittelmeer Klima. |
| 2.3 Marokkanische Mittelmeerküste | ausreichend | |
| 2.4 Algerische Küste | strecken | Mistral-Ausläufer, Scirocco und Gewitter (in der Kapitelbeschreibung angekündigt, nirgends behandelt); Monatswerte Algier/Oran. Pub. 131 hat dazu nichts; Quelle: Pub. 140 (2025) Mittelmeer/Algerien, ONM (meteo.dz). |
| 3.1 Überblick | ausreichend | Einleitung |
| 3.2 Gezeitenströme in der Meerenge | strecken | Ständiger Oberflächen-Einstrom aus dem Atlantik nach Osten (in der Kapitelbeschreibung angekündigt, fehlt); Pub. 131 S. 2 nur Gezeitenstrom; Quelle: Pub. 140 (2025) Mittelmeer Currents, Instituto Hidrográfico de la Marina. |
| 3.3 Stromkabbelungen | ausreichend | |
| 3.4 Gezeiten | ausreichend | |
| 3.5 Küstenströme | ausreichend | |
| 3.6 Seegang | knapp, Quellen ausgeschöpft | Pub. 131 (2025) 1.1 und 6.13 ausgewertet (Initialisierung). |
| 4.1 Betonnung und Leuchtfeuer | ausreichend | Feuerabgleich Pub. 113 (Nov. 2025) ist Faktenpunkt |
| 4.2 Seekarten und Vermessung | strecken | Verfügbare amtliche Karten: SHOM (Marokko/Algerien), Admiralty-Katalog, Servicio Hidrográfico Marokko (DHOC). |
| 4.3 Verkehrsüberwachung und UKW | ausreichend | |
| 4.4 Wetterberichte und Küstenfunk | strecken | Seewetter DGM (marocmeteo.ma) und ONM, Küstenfunkstellen; ITU-Liste/Pub. 117 (S13). |
| 4.5 Seenotrettung | strecken | SAR-Gebiete und Kontakte MRCC Rabat, CNOSS/MRCC Alger: Pub. 140 (2025) Länderteile Marokko und Algerien; IMO GISIS SAR. |
| 5.1 Überblick | strecken | Hinweis „Angaben ohne Gewähr“ (§7, S12). |
| 5.2 Drei Staaten auf einer Küste | strecken | Ports of Entry je Land mit Bandverweis, Zwei-Fragen-Matrix (S12). |
| 5.3 Marokko | strecken | Aufenthaltsdauer der Yacht (Admission temporaire, Douane marocaine douane.gov.ma); Einreise Österreich/Schweiz (BMEIA, EDA). |
| 5.4 Ceuta, Melilla, spanische Inseln | knapp, Quellen ausgeschöpft | EU-Kommission, MITECO ausgewertet; Abfertigung aus Marokko nur über Revierportale. |
| 5.5 Algerien | ausreichend | Stand noonsite 2014–2018 ist Faktenpunkt |
| 5.6 Grenzübergänge auf See | knapp, Quellen ausgeschöpft | AA Algerien/Marokko ausgewertet |
| 6.1 Verkehrstrennungsgebiet | ausreichend | |
| 6.2 Thunfischnetze | ausreichend | Kennzeichnung MA/DZ offen (Fakten) |
| 6.3 Sperrgebiete | ausreichend | Aufzählung ist hier richtig |
| 6.4 Weitere Gefahren | strecken | U-Boot-Übungsgebiete und Seekabel: Pub. 131 (2025) Sektoren 5–7 (Stichwort submarine, cable), Pub. 140. Aufzählung bleibt. |
| 6.5 Sicherheit | ausreichend | |
| 6.6 Schutzgebiete | strecken | Regeln für Yachten im Nationalpark Al Hoceïma (ANEF Marokko), Îles Habibas (Schutzstatus laut Journal officiel Algerien), Nationalpark El Kala; RAC/SPA-Liste SPAMI. |

„Strecken“ ist je ein eigener Schreibauftrag mit Recherche (nur belegbare Angaben). Danach Struktur für diese Abschnitte kurz wiederholen.

## Rest (nicht Teil dieses Auftrags)

- INITIAL #1373: alle Abschnittspunkte offen, `b-001` (1.2) offen; bandweit EU-Grundlagen und Gibraltar-Phasen (Queue #2264).
- Queue #2264: Einträge „Band 1 Neufassung“ und „Band 1 Lektorate“ ohne Claim; nicht abgehakt, da dieser Lauf nur Struktur umfasst.
