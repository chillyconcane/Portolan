# Strukturlektorat mit Ausführlichkeit – Ionisches Meer Band 1 (Reviergrundlagen)

Entwurfs-PR: #2739 · Stand 23.12.2026 · Buchbranch `buch/revier-ionisches-meer-grundlagen` (geprüft an 0b5070d, Korrekturen 2f1a89c) · Welle 2, Struktur Ionisch · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` Abschnitt 2, 7 und 8, Startnachricht F.
Gelesen: alle 33 Abschnitte (Manuskript, Kopf), Kapitel-READMEs, INITIAL #1338.
Vorprüfung `ausfuehrlichkeit.py`: 33 Abschnitte, Bandmedian 146 Wörter, 8 Hinweise (2.1, 3.1, 3.4, 5.1, 5.3, 6.3 kurz; 4.5, 6.2 Aufzählung). Kein Bandauszug.
Quellenabgleich gezielt: Pub. 132 (17. Aufl. 2026) `quellen-extrakt/pub132-2026.json`, Sektoren 7/8, Stichwörter thunder, squall, fog, swell, heavy sea, port of entry, yen.gr; Abschn. 7.27; Pub. 140 (2025) Griechenland, SAR.

## Ergebnis kurz

- Gliederung folgt dem Grundgerüst (Gebrauch, Wind, Strom/Seegang, Seezeichen/Funk, Formalitäten, Sperr- und Schutzgebiete). „Sicherheitslage“ ohne Fachgegenstand für Griechenland, kein Befund.
- 11 Strukturbefunde: S1–S9 im Entwurfs-PR behoben (nur Verschieben, Streichen, Verweise und Beschreibungen), S10–S11 offen (brauchen neuen Text).
- Ausführlichkeit: 23 ausreichend, 7 strecken, 3 knapp (Quellen ausgeschöpft).
- Ergebnis: **bestanden mit Hinweisen** für die Struktur nach Merge; S10/S11 und „strecken“ offen.
- NACHARBEIT #1658 nicht abgehakt: Kein Abschnittspunkt im INITIAL #1338 ist erledigt (Startnachricht F). Automatisches Schließen damit ausgeschlossen.

## Strukturbefunde

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| S1 | 1.1 | Abs. 2 nennt die acht Regionalbände der Reihe „Kapitel“ (Rest aus dem Einzelbuch); dieser Band hat sechs Sachkapitel. Schlusszeile mit Leerzeichen am Anfang, verweist auf „Abschnitt“. | „Kapitel“ → „Regionalbände/Bände“, Schlusszeile auf „Regionalband“ (PR). |
| S2 | 3.4, 4.5 | „Einzelheiten in Kapitel 11“: Kapitel gibt es im Band nicht. | Verweis auf Band „Kanal von Korinth und Golf von Korinth“ (PR). |
| S3 | 2.5 / 2.3, 2.4 | Spiegelstriche „Messenischer Golf“ und „Golf von Korinth“ wiederholen 2.4 bzw. 2.3 fast wörtlich und sind keine Fallböen an Inseln/Kaps. | In 2.5 gestrichen (PR). |
| S4 | 2.3 / 3.6 | See im Ostteil des Golfs von Korinth steht in 2.3 und 3.6. Seegang gehört nach 3.6. | In 2.3 gestrichen, Verweis „siehe 3.6“ (PR). |
| S5 | 3.5 | Abs. 2 Satz 1 wiederholt die 3,5 kn aus Abs. 1. | Gestrichen (PR). |
| S6 | 6.1 / 4.3, 6.6 | Hinweis „Seekarte genauer als Text“ doppelt zu 4.3 und dreifach in 6.1 („abzugleichen“, „maßgeblich“); Wrackschutz (300 m) steht im Überblick, die archäologischen Zonen in 6.6. | Doppelungen in 6.1 gestrichen, Wracksatz nach 6.6 verschoben (PR). |
| S7 | 6.2 | Gebiete nicht in Nord-Süd-Folge (Pub.-132- und Pub.-140-Einträge getrennt); „siehe den entsprechenden Abschnitt“ ohne Ziel. | Nach Nord-Süd geordnet, „Dasselbe Handbuch“ → „Pub. 140“, Verweis „siehe 4.5“ (PR). |
| S8 | 5.2 / 5.7 | Satz zum Schengener Grenzkodex (Personen) steht im Zollabsatz von 5.2. | Nach 5.7 verschoben (PR). |
| S9 | alle 33 | „Ziel des Abschnitts“ war Platzhalter („Der Abschnitt erklärt …“), „Kurzbeschreibung“ die Kapitelbeschreibung. | Ziel und Kurzbeschreibung je Abschnitt nach dem tatsächlichen Inhalt (PR). |
| S10 | 1.2 | Widersprüchlicher Quellenstand: nennt Pub. 132 (2020, Stand 2024) als jüngste Abgleichsausgabe und Pub. 113 nur 2011; 3.5 und 6.3 zitieren Pub. 132 (2026), 4.2 eine Leuchtfeuerliste 2025. Abs. „Bisherige Textgrundlage“ und „Bearbeitungsstand“ überschneiden sich. | **Offen:** neu fassen (Einarbeiten/Sprache); Ausgaben Pub. 132 (2026), Pub. 113 (Nov. 2025) laut `quellen-extrakt/STAND.md`. |
| S11 | Kap. 5 | Nach Revierübersichten §7 fehlen die Liste der Ports of Entry des Reviers (mit Bandverweisen) und die Zwei-Fragen-Matrix (Albanien→GR, Italien→GR); der Hinweis „Angaben ohne Gewähr“ fehlt (5.1 sagt nur „vor jeder Reise zu prüfen“). | **Offen:** als „strecken“ in 5.2 und 5.1, braucht amtliche Quelle. |

Hinweise ohne Befund (für Sprachlektorat): referierende Wendungen („nach einer Revierbeschreibung“, „ein Segelportal“, „das stimmt mit der Angabe oben überein“ in 4.4) und Prüfvermerke im Lesetext („wurde nicht ermittelt“, rund 15 Stellen). 1.3 („eingeführte deutsche Namen werden verwendet“) weicht vom Stilprofil ab (Landesschreibweise, Exonym in Klammern): Autorentscheidung. 5.8 mischt Gebühren mit Kanalbetrieb (Öffnung, Sperre, Funk); Kapitelwahl vertretbar, kein Umbau.

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / Quelle |
|---|---|---|
| 1.1 Überblick | ausreichend | |
| 1.2 Grundlage und Stand | ausreichend | (S10) |
| 1.3 Namen, Maße und Richtungen | ausreichend | |
| 2.1 Überblick | ausreichend | Einleitung; kündigt Gewitterböen an, siehe 2.2 |
| 2.2 Sommer: Nordwest und Tagesgang | strecken | Sommergewitter (Jahreszeit, Tageszeit, Vorzeichen): in 2.1 angekündigt, nirgends behandelt. Pub. 132 nennt nur „local squalls“ (8.1); Quelle: HNMS/EMY Klimadaten, Pub. 140. |
| 2.3 Golf von Patras und Golf von Korinth | ausreichend | |
| 2.4 Winterhalbjahr | ausreichend | |
| 2.5 Fallböen an Inseln und Kaps | knapp, Quellen ausgeschöpft | Meganisi-Kanal, Kap Tenaro ohne Angaben; Pub. 132 8.2, 8.6, 7.20 ausgewertet. |
| 3.1 Überblick | ausreichend | Einleitung |
| 3.2 Allgemeine Strömung | ausreichend | |
| 3.3 Golf von Patras und Rio | ausreichend | |
| 3.4 Kanal von Korinth | strecken | Pub. 132 (2026) Abschn. 7.27, S. 127: vorherrschender Wind im Kanal NW, gelegentlich E und N; Tidenhub-Tabelle (HAT 0,9 m, MHWS 0,8 m, MLWS 0,2 m); Strom stark windabhängig. Maße und Verfahren bleiben im Regionalband. |
| 3.5 Preveza und Lefkas-Kanal | ausreichend | |
| 3.6 Seegang | knapp, Quellen ausgeschöpft | Pub. 132 (2026) Sektoren 7/8 (swell, heavy sea) ausgewertet; Rest ist Hafendetail für Regionalbände. |
| 4.1 Betonnung | ausreichend | |
| 4.2 Leuchtfeuer | ausreichend | Stand 2011; Abgleich mit Pub. 113 (Nov. 2025) ist Faktenpunkt. |
| 4.3 Seekarten | ausreichend | |
| 4.4 Wetterberichte | ausreichend | |
| 4.5 Funk und Verkehrsdienste | strecken | Seenotrettung fehlt: JRCC Piräus, RSC Patra (Ionisches Meer) mit Kontakt, Pub. 140 (2025) Griechenland, S. 327; Notruf/DSC aus Hellenic Coast Guard (hcg.gr). Aufzählung ist hier richtig. |
| 5.1 Überblick | strecken | Hinweis „Angaben ohne Gewähr“ (§7, S11). |
| 5.2 Ankunft aus Albanien oder Italien | strecken | Ports of Entry des Reviers mit Funktion und Bandverweis, Zwei-Fragen-Matrix (S11). Quelle: Hellenic Coast Guard/Ministerium für Schifffahrt, Grenzübergangsstellen; Pub. 132 nennt keine. |
| 5.3 Hafenbehörden | strecken | Hafenämter des Reviers (Kerkyra, Igoumenitsa, Preveza, Lefkada, Argostoli, Zakynthos, Patras, Pylos, Kalamata) mit Kontakt; Pub. 132 (2026) nennt einzelne, z. B. Pylos 7.10; hcg.gr Verzeichnis. |
| 5.4 Kreuzfahrtsteuer (TEPAI) | ausreichend | |
| 5.5 DEKPA und Transit Log | ausreichend | |
| 5.6 Versicherung und Papiere | ausreichend | |
| 5.7 Einreise der Besatzung | ausreichend | |
| 5.8 Gebühren | ausreichend | Offen in Fakten: Pub. 132 (2026) 7.27, S. 127 nennt die Dienstagssperre 06–18 Uhr weiterhin. |
| 6.1 Überblick | ausreichend | |
| 6.2 Militärische Sperr- und Übungsgebiete | ausreichend | Aufzählung ist hier richtig. |
| 6.3 Wasserflugzeuge | knapp, Quellen ausgeschöpft | Pub. 132 (2011/2026) ausgewertet. |
| 6.4 Kabel und Ankerverbote | ausreichend | |
| 6.5 Meeresnationalpark Zakynthos | ausreichend | |
| 6.6 Weitere Schutzgebiete | strecken | Stand des Meeresnationalparks Ionisches Meer (Verordnung, Grenzen, Yachtregeln): YPEN, ΦΕΚ; Natura-2000-Regeln Amvrakikos/Mesolongi. |

„Strecken“ ist je ein eigener Schreibauftrag mit Recherche (nur belegbare Angaben). Danach Struktur für diese Abschnitte kurz wiederholen.

## Rest (nicht Teil dieses Auftrags)

- INITIAL #1338: alle 33 Abschnittspunkte offen; Altstand-Punkte (Zitate auf neuere Ausgabe, Brückenhöhe 45/52 m in 4.5, Namensformen Sekania/Marathonisi) offen; bandweit EU-Grundlagen.
