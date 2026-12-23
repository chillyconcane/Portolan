# Strukturlektorat mit Ausführlichkeit – Rund um Athen Band 1 (Reviergrundlagen)

Entwurfs-PR: #2770 · Stand 23.12.2026 · Buchbranch `buch/revier-rund-um-athen-grundlagen` (geprüft an 318a30b, Korrekturen 5ca912c) · Welle 3, Struktur Athen · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` Abschnitt 2, 7 und 8, Startnachricht F.
Gelesen: alle 33 Abschnitte (Manuskript, Kopf), Kapitel-READMEs, INITIAL #1421; Kapitelaufbau der Revierbände „Saronischer Golf“ und „Südlicher Euböischer Golf und Euripos“ (nur für Verweise).
Vorprüfung `ausfuehrlichkeit.py` mit Bandauszug `bandauszuege/athen-grundlagen/`: 33 Abschnitte, Bandmedian 121 Wörter, 16 Hinweise (2.1, 3.1, 3.4, 5.1, 5.2, 5.7, 6.1, 6.3 kurz; 2.5, 4.2, 4.5, 6.4 Aufzählung; 1.3, 2.1, 4.1, 4.6, 5.7, 6.2 lange Quellstellen). Die langen Quellstellen sind fast alle Namenstreffer aus fremden Revieren (Sizilien, Malta, Pub. 131) und belegen keinen fehlenden Inhalt.
Quellenabgleich gezielt: Pub. 132 (17. Aufl. 2026) `quellen-extrakt/pub132-2026.json`, Sektoren 11–15, Stichwörter sea breeze, land breeze, submarine, exercise area, winter, squall, swell, tidal range; Pub. 132 (2020) Abschn. 13.21 im Bandauszug 4.1.

## Ergebnis kurz

- Gliederung folgt dem Grundgerüst (Gebrauch, Wind, Strömung/Wasserstand/Seegang, Seezeichen/Karten/Funk, Formalitäten, Sperr- und Schutzgebiete). „Sicherheitslage“ ohne Fachgegenstand für Griechenland, kein Befund.
- 11 Strukturbefunde: S1–S9 im Entwurfs-PR #2770 behoben (nur Verschieben, Streichen, Verweise, Titel und Beschreibungen), S10–S11 offen (brauchen neuen Text).
- Ausführlichkeit: 20 ausreichend, 10 strecken, 3 knapp (Quellen ausgeschöpft).
- Ergebnis: **bestanden mit Hinweisen** für die Struktur nach Merge; S10/S11 und „strecken“ offen.
- NACHARBEIT #1705 nicht abgehakt: Kein Abschnittspunkt im INITIAL #1421 ist erledigt (Startnachricht F). Automatisches Schließen damit ausgeschlossen.

## Strukturbefunde

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| S1 | 2.2 / 3.3 | Sounion bei Meltemi: Durchfahrt für langsame Fahrzeuge und Schutz in der Bucht von Legrena stehen in 2.2 und 3.3. Gehört zum Strom (3.3). | In 2.2 gestrichen, Verweis „siehe 3.3“ (PR). |
| S2 | 2.2, 2.4 / 2.5 | Fallböen und Düsen stehen verstreut: Düse Euböa–Andros und Leeböen Kea (2.2), Böen in den Euböa-Golfen (2.2 Abs. 2), Böen in der Petasi-Straße (2.4, kein Land- und Seewind). 2.5 „Fallböen und Düsen“ hatte keine Düse. | Nach 2.5 verschoben (neue Spiegelstriche „Kafireas-Straße und Kea“, „Euböa-Golfe“; Petasi zu „Golf von Hydra“) (PR). |
| S3 | 2.3 / 3.6 | Schwell in Kapsali (SE–SW) doppelt in 2.3 und 3.6; Avlemonas (Schwell) nur in 2.3. Seegang gehört nach 3.6. | In 2.3 gestrichen, Avlemonas nach 3.6, Verweis „siehe 3.6“ (PR). |
| S4 | 4.3 / 6.1 | „Sperrflächen in der Karte genauer als im Text“ doppelt in 4.3 und 6.1. | In 4.3 auf einen Satz mit Verweis auf Kapitel 6 gekürzt (PR). |
| S5 | 4.1 / 6.4 | Sperrgebiet vor dem Treibstofflager der Marine bei Kap Petritis (Salamis) nur in 4.1 als Betonnungsbeispiel, fehlt in den Sperrgebieten. | Nach 6.4 (Salamis) verschoben, in 4.1 nur „Sperrgebiete der Marine (siehe 6.4)“ (PR). Quelle Pub. 132 (2020) 13.21, S. 214. |
| S6 | 6.4, 6.5 | Gebiete nicht in Fahrtrichtung der Reihe; 6.5 mischt zwei Listen (Poros, Psyttalia, Chalkida, Elefsina; dann Spetses … Steno). | 6.4 nach der Route (Dokos, Poros, Ägina, Salamis/Elefsina, Revithoussa, Vouliagmeni, Agia Marina); 6.5 in drei Absätze: allgemein, Argolischer/Saronischer Golf, Chalkida (PR). |
| S7 | 3.5, 4.5, 4.6 | Verweise auf Revierbände nur mit Kapitelnummer. 3.5: Avlida-Kanal (Strom) stand hinter dem Bandverweis. | Kapiteltitel ergänzt („Der Euripos und Chalkis“, „Die Küste von Athen bis Kap Sounion“), am Buchaufbau geprüft; Avlida-Satz zum Strom in Abs. 1 (PR). |
| S8 | Kap. 2 | Titel „Wind im Saronischen und Argolischen Golf“ zu eng: Kapitel behandelt Lakonien, Kythira, Attika und die Euböa-Golfe. | Titel „Wind rund um Athen“ in `ghostwriter.yml` und README; Ordner und Kennung bleiben (PR). `ghostwriter-index.json` zieht der Workflow nach. |
| S9 | alle 33, Kap. 1–6 | „Ziel des Abschnitts“ war Platzhalter („Der Abschnitt erklärt …“), „Kurzbeschreibung“ die Kapitelbeschreibung. Kapitel 1 nannte „Vorlage Pub. 132 von 2011“, Kapitel 3 „Seegang bei Meltemi“, Kapitel 5 „Einklarieren für Nicht-EU-Yachten“, Kapitel 6 „Sperrgebiete bei Euböa“: steht so nicht im Text. | Ziel und Kurzbeschreibung je Abschnitt und Kapitel nach dem Inhalt (PR). Dabei Satzzeichen „..“ in 2.4, 2.5, 3.2 berichtigt. |
| S10 | Kap. 5 | Nach Revierübersichten §7 fehlen die Liste der Ports of Entry des Reviers (mit Bandverweis) und die Zwei-Fragen-Matrix (z. B. Italien→GR, Türkei→GR, Malta→GR); der Hinweis „Angaben ohne Gewähr“ fehlt (5.1 sagt nur „vor jeder Reise zu prüfen“). | **Offen:** als „strecken“ in 5.1 und 5.2, braucht amtliche Quelle (hcg.gr; Vorarbeit `quellen-extrakt/port-of-entry-uebersicht-2026-12-09.md`). |
| S11 | 4.5 | Seenotrettung fehlt, obwohl die griechische Leitstelle (JRCC Piräus) im Revier liegt. | **Offen:** als „strecken“ in 4.5 (Pub. 140 (2025) Griechenland, hcg.gr). |

Hinweise ohne Befund (für Sprachlektorat): Prüfvermerke im Lesetext („hier noch nicht beschrieben“, „noch nicht eigens beschrieben“, „nicht bestätigt“, „führt der Band als Befunde“; 1.2, 2.2, 4.4, 5.4, 5.6, 6.6), referierende Wendung „nennt ein Segelportal“ (4.4). Namensformen Evripos/Euripos und Chalkida/Chalkis uneinheitlich (3.5 „Evripos“, Bandtitel „Euripos“): Schlusskorrektur, Bandtitel nicht ändern. 3.1 nimmt die 7 kn aus 3.5 vorweg: als Kapitelüberblick vertretbar.

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / Quelle |
|---|---|---|
| 1.1 Überblick | ausreichend | |
| 1.2 Grundlage und Stand | ausreichend | Faktenpunkt b-001 (Abgleich Kap. 2–6 mit Pub. 132 (2026)) |
| 1.3 Namen, Maße und Richtungen | ausreichend | Vorprüfungstreffer sind Namenstreffer |
| 2.1 Überblick | ausreichend | Einleitung |
| 2.2 Sommer: Nordwind | strecken | Meltemi in den Golfen (Saronischer, Argolischer, Euböa-Golfe): Stärke, Häufigkeit, Tagesgang; Text sagt selbst „noch nicht eigens beschrieben“ (b-002). Pub. 132 (2026) 12.1/13.1/15.1 ohne Angaben; Quelle: HNMS/EMY Klimadaten, Revierführer. |
| 2.3 Winterhalbjahr | strecken | Nur Saronischer Golf; Winterlagen im Argolischen Golf, um Kythira und in den Euböa-Golfen fehlen, ebenso Gewitter und Häufigkeit von Sturmtagen. Pub. 132 (2026) 13.1 ausgewertet; Quelle: HNMS/EMY, Pub. 140 (2025). |
| 2.4 Land- und Seewind | knapp, Quellen ausgeschöpft | Nur Argolischer Golf belegt; Pub. 132 (2026) 12.1, 12.18, 13.x, 15.x (sea/land breeze) ausgewertet. |
| 2.5 Fallböen und Düsen | ausreichend | Aufzählung ist hier richtig (Orte). |
| 3.1 Überblick | ausreichend | Einleitung |
| 3.2 Strömung in den Golfen und an den Kaps | ausreichend | |
| 3.3 Kafireas-Straße und Kea-Straße | ausreichend | |
| 3.4 Wasserstand | strecken | Nur Golf von Elefsina; Tidenhub Piräus und windbedingte Schwankungen in den übrigen Golfen fehlen. Quelle: HNHS Gezeitentafeln, Pub. 132 (2026) 13.15. |
| 3.5 Die Enge von Chalkida (Evripos) | ausreichend | Tidenhubtafel Pub. 132 (2026) 15.16, S. 237 gehört in den Revierband. |
| 3.6 Seegang | strecken | Seegang bei Meltemi auf den offenen Strecken (Sounion, Kafireas-, Kea-Straße, Kythira–Antikythira) fehlt; Kapitel 3 kündigte ihn an. Pub. 132 (2026) Sektor 14 nennt nur Strom; Quelle: HNMS-Seegangsstatistik, Revierführer. |
| 4.1 Betonnung | ausreichend | |
| 4.2 Leuchtfeuer | ausreichend | Liste ist hier richtig. |
| 4.3 Seekarten | ausreichend | HNHS-Katalog Stand 2017 (Altstand im INITIAL). |
| 4.4 Wetterberichte | ausreichend | NAVTEX-Stand 2011, UKW-Kanäle unbestätigt: Faktenpunkt b-005. |
| 4.5 Funk | strecken | Seenotrettung (S11): JRCC Piräus mit Kontakt, Notruf 108/112, DSC; Pub. 140 (2025) Griechenland, hcg.gr. Aufzählung ist hier richtig. |
| 4.6 Hafensignale in Piräus | ausreichend | Vorprüfungstreffer sind Namenstreffer (Malta). |
| 5.1 Überblick | strecken | Hinweis „Angaben ohne Gewähr“ (§7, S10). |
| 5.2 Hafenbehörden | strecken | Ports of Entry des Reviers mit Funktion und Bandverweis, Zwei-Fragen-Matrix (S10), Hafenämter (Piräus, Lavrio, Rafina, Chalkida, Nafplio, Kythira, Hydra, Poros, Ägina) mit Kontakt; Quelle: hcg.gr, `quellen-extrakt/port-of-entry-uebersicht-2026-12-09.md`. |
| 5.3 Kreuzfahrtsteuer (TEPAI) | ausreichend | Stand 2026 offen (Altstand). |
| 5.4 Bootsdokumente | strecken | DEKPA: Gebühr und Verfahren fehlen (Text sagt es selbst, b-003). Quelle: hcg.gr, Gesetz 4256/2014, AADE. |
| 5.5 Versicherung und Führerschein | ausreichend | |
| 5.6 Einreise der Besatzung | ausreichend | EES-Ablauf in Yachthäfen offen (Fakten). |
| 5.7 Gebühren in diesem Revier | strecken | Gebühr und Öffnungstage 2026 der Brücke von Chalkida (Altstand OLNE); Quelle: OLNE, Hafenbehörde Chalkida. |
| 6.1 Überblick | ausreichend | Einleitung |
| 6.2 Verkehrstrennungsgebiet | ausreichend | Vorprüfungstreffer sind Namenstreffer. |
| 6.3 U-Boot-Übungsgebiete | knapp, Quellen ausgeschöpft | Pub. 132 (2026) „submarine“, „exercise area“ ohne weitere Gebiete im Revier. |
| 6.4 Militärische Sperrgebiete | ausreichend | Aufzählung ist hier richtig. |
| 6.5 Kabel, Leitungen und Ankerverbote | knapp, Quellen ausgeschöpft | Pub. 132 (2020) im Bandauszug vollständig übernommen; Koordinate Rohrleitung Ägina–Salamis offen (Altstand). |
| 6.6 Schutzgebiete | strecken | Natura-2000-Gebiete und Auflagen, archäologische Zonen (Antikythira, Franchthi, Pavlopetri, Süd-Euböa) mit Tauch-/Ankerregeln (b-004). Quelle: YPEN, ΦΕΚ, Ephorie für Unterwasseraltertümer. |

„Strecken“ ist je ein eigener Schreibauftrag mit Recherche (nur belegbare Angaben). Danach Struktur für diese Abschnitte kurz wiederholen.

## Rest (nicht Teil dieses Auftrags)

- INITIAL #1421: alle 33 Abschnittspunkte offen; Nachlauf b-001 bis b-005 offen; Altstand-Punkte (Rohrleitung 6.5, VTS Lavrio/Rafina 4.5, Brücke Chalkida 5.7, TEPAI 2026, Kartenkatalog 4.3) offen; bandweit EU-Grundlagen.
