# Strukturlektorat mit Ausführlichkeit – Nordägäis Band 1 (Reviergrundlagen)

Entwurfs-PR: #2769 · Stand 23.12.2026 · Buchbranch `buch/revier-nordaegaeis-grundlagen` (geprüft an 6b2e5bc) · Welle 3, Struktur Nordägäis · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` Abschnitt 2, 7 und 8, Startnachricht F.
Gelesen: alle 40 Abschnitte (Manuskript, Kopf), Kapitel-READMEs, INITIAL #1386.
Vorprüfung `ausfuehrlichkeit.py` mit Bandauszug: 40 Abschnitte, Bandmedian 137 Wörter, 21 Hinweise (kurz: 2.1, 3.1, 3.5, 6.1, 6.2, 6.8, 7.7; Aufzählung: 2.3, 2.4, 4.5, 5.2, 5.5, 7.4; Quellstellen ≥ 3× Text: 1.3, 1.4, 2.4, 3.1–3.3, 3.5, 3.6, 4.1, 4.3, 4.6, 6.2, 7.7).
Bandauszug: Die Zuordnung ist überwiegend Namenstreffer auf Hafenabschnitte (Pub. 132 17.x Thessaloniki/Kavala, 16.20–16.22 Volos, 3.1 Libanon für 2.4). Das ist Stoff der Regionalbände, kein Streckstoff für die Grundlagen; die „3×“-Hinweise sind deshalb meist kein Befund.
Quellenabgleich gezielt: Pub. 132 (17. Aufl. 2026) `quellen-extrakt/pub132-2026.json`, Sektoren 16–20, Stichwörter squall, gust, thunder, port of entry, rescue.

## Ergebnis kurz

- Gliederung folgt dem Grundgerüst (Gebrauch, Meltemi, weitere Winde, Strom/Seegang, Seezeichen/Funk, Formalitäten, Sperr- und Schutzgebiete). „Sicherheitslage“ ohne Fachgegenstand für Griechenland, kein Befund.
- 14 Strukturbefunde: S1–S11 im Entwurfs-PR behoben (nur Verschieben, Streichen, Verweise, Beschreibungen), S12–S14 offen.
- Ausführlichkeit: 27 ausreichend, 13 strecken, 0 knapp.
- Ergebnis: **bestanden mit Hinweisen** für die Struktur nach Merge; S12–S14 und „strecken“ offen.
- NACHARBEIT #1688 nicht abgehakt: Kein Abschnittspunkt im INITIAL #1386 ist erledigt (Startnachricht F). Automatisches Schließen damit ausgeschlossen.

## Strukturbefunde

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| S1 | 1.1 | „Die Kapitel folgen einer Route im Uhrzeigersinn“: Die Kapitel dieses Bandes sind Sachkapitel, die Route gilt für die Regionalbände. Schlusssatz verweist auf „den jeweiligen Abschnitt“. | „Die Regionalbände der Reihe folgen …“, Schlusssatz „im jeweiligen Regionalband“ (PR). |
| S2 | 2.2 / 2.1, 2.3 | „Die Seehandbücher nennen den Meltemi Etesien“ wiederholt 2.1; Kafireas „mit großer Kraft, auch bei gutem Wetter ringsum“ wiederholt 2.3. | Beides in 2.2 gestrichen, Verweis „siehe 2.3“ (PR). |
| S3 | 3.2 / 4.6 | Wasserstand Thessaloniki −0,6 m in 3.2 und 4.6. | In 3.2 gestrichen, Verweis „siehe 4.6“ (PR). |
| S4 | 3.3 / 2.3 | Steilküste Kafireas–Ochthonia, schwere See bei Nordost, doppelt. | In 3.3 gestrichen, Verweis „siehe 2.3“ (PR). |
| S5 | 3.4 / 3.6 | Limnos „April bis Juni wechselhaft“ doppelt; gehört zur Saison. | In 3.4 gestrichen (PR). |
| S6 | 3.6 / 4.3 | Frühjahrsstrom aus dem Thermaischen Golf mit Ursache in 3.6 und 4.3. | Ursache in 3.6 gestrichen, Verweis „siehe 4.3“ (PR). |
| S7 | 4.6 / 3.4 | Strom dreht Ankerlieger auf der Reede von Alexandroupolis quer zur See, doppelt. | In 4.6 gestrichen (PR). |
| S8 | 5.1 / 5.5; 5.3 / 1.3 | Verkehrstrennungsgebiet Thermaischer Golf in 5.1 und 5.5; „Maßgeblich sind die Seekarten …“ und Vermessungslücke Skiathos-Kanal in 5.3 und 1.3. | In 5.1 Verweis „siehe 5.5“, in 5.3 Satz gestrichen und Verweis „siehe 1.3“ (PR). |
| S9 | 6.7 / 6.3, 6.6, 7.4, 7.5 | 6.7 wiederholt Grenzverlauf in der Straße von Samos (7.5), die Liste der Grenzübergangsstellen (6.6), das Landeverbot am Müsellim-Kanal (7.4) und die TEPAI-Regel (6.3). | Grenzverlauf nach 7.5 verschoben (mit 1,6 km), Liste und Müsellim gestrichen, Verweise 6.6, 6.3, 7.5 (PR). |
| S10 | 7.1 / 5.3, 1.3; 7.3; 7.4 / 7.6 | 7.1 wiederholt „Karte genauer als Text“ (5.3) und Fischfarmen (1.3, kein Schutzgebiet). 7.3: Dafni wird bewertet, bevor es eingeführt ist (Lage im Schlussabsatz). 7.4/7.6: Prinos-Rohrleitung mit Ankerverbot doppelt. | 7.1 gestrichen; 7.3 Dafni-Satz vorgezogen; 7.4 Verweis „siehe 7.6“, Richtung NNO nach 7.6 verschoben (PR). |
| S11 | alle 40, Kap. 3 und 7 | „Ziel des Abschnitts“ war Platzhalter („Der Abschnitt erklärt …“), „Kurzbeschreibung“ die Kapitelbeschreibung. Kapitelbeschreibung 7 nannte nur Nationalpark, Athos, militärische Gebiete; Kapitel 3 ohne Saison. | Ziel und Kurzbeschreibung je Abschnitt nach dem Inhalt; Kapitelbeschreibungen 3 und 7 ergänzt (PR). |
| S12 | 7.4 | Titel „Militärische Sperrgebiete“ deckt Ölfeld Prinos mit CO₂-Speicher, Landeverbot Müsellim-Kanal und die Gebiete vor den Dardanellen nicht. | **Offen:** umbenennen (etwa „Sperrgebiete und Anlagen“; Kopf, `ghostwriter.yml`, README) oder Prinos nach 7.6; Sprachlektorat. |
| S13 | Kap. 6 | Nach Revierübersichten §7 fehlen die Liste der Ports of Entry mit Funktion und Bandverweis (6.6 hat nur die EU-Namensliste) und die Zwei-Fragen-Matrix (Türkei→GR, GR→Türkei, Bulgarien→GR); „Angaben ohne Gewähr“ fehlt (6.1 sagt nur „vor jeder Reise zu prüfen“). 6.1 beginnt mit der Meldepflicht der Handelsschiffe ohne Bezug zum Kapitel. | **Offen:** als „strecken“ in 6.1 und 6.6. |
| S14 | 1.2, 4.5, 7.3 | Referierende und interne Wendungen im Lesetext: „die offenen Punkte führt der Band als Befunde“ (1.2), „Ein Revierführer von 2026 beschreibt …“ (4.5), „nach demselben Bericht“ ohne Bezug (7.3). | **Offen:** Sprachlektorat. |

Hinweise ohne Befund (für Sprachlektorat): Prüfvermerke im Lesetext („ist hier noch nicht beschrieben“, rund 12 Stellen: 2.2, 3.5, 3.6, 5.3, 5.5, 6.4–6.8, 7.4, 7.5). Schlusssatz in 2.4 („Unter all diesen Küsten gilt: früh reffen …“) ist allgemeine Revierweisheit am Ende einer Liste. 7.2 Abs. 3 (Gioura, Piperi als Inselbeschreibung) steht nach den Regeln statt bei den Inseln. 1.4 („Eingeführte deutsche Namen … werden verwendet“): Autorentscheidung wie bei Ionisch.

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / Quelle |
|---|---|---|
| 1.1 Überblick | ausreichend | |
| 1.2 Grundlage und Stand | ausreichend | Abgleich 2026 als Nachlauf b-001 |
| 1.3 Grenzen des Buchs | ausreichend | Auszug 17.5–17.9 ist Hafendetail |
| 1.4 Namen, Maße und Richtungen | ausreichend | |
| 2.1 Überblick | ausreichend | Einleitung |
| 2.2 Zeit, Richtung und Stärke | strecken | Stärke und Tagesgang zwischen Lesbos und Samos (im Text als Lücke vermerkt): Pub. 132 (2026) Sektoren 19/20 „Winds—Weather“ Mytilini, Chios, Samos; HNMS/EMY Klimadaten. |
| 2.3 Wo der Meltemi voll trifft | ausreichend | Ortsliste mit Sätzen, richtig |
| 2.4 Fallböen an hohen Inseln und Halbinseln | strecken | Chios fehlt: Ormos Marmaro (Kardamyla) „very exposed and subject to violent squalls“, Pub. 132 (2026) 19.12, S. 277; Skyros-Bucht (Pub. 132 2026 16.5, S. 243) schon drin. |
| 3.1 Überblick | ausreichend | Einleitung |
| 3.2 Vardaris im Thermaischen Golf | ausreichend | Pub. 132 17.6 ausgewertet |
| 3.3 Fallböen von Euböa und den Bergen | ausreichend | |
| 3.4 Südwind und Winterlagen | ausreichend | |
| 3.5 Gewitter | strecken | Häufigkeit, Jahres- und Tageszeit der Gewitter über Chalkidiki, Athos, Thasos, Sporaden: HNMS/EMY Klimadaten. Pub. 132 (2026) Sektoren 16–20 ohne „thunder“. |
| 3.6 Saison | strecken | Saisonzeiten der Marinas/Charterbasen (Chalkidiki, Volos, Lesbos) und Wassertemperaturen: Betreiberseiten, HNMS/Copernicus. |
| 4.1 Überblick | ausreichend | |
| 4.2 Ostküste Euböas und Sporaden | ausreichend | |
| 4.3 Thermaischer Golf, Chalkidiki und Thasos | ausreichend | |
| 4.4 Dardanellen, Samothraki und Limnos | ausreichend | |
| 4.5 Lesbos, Chios und Samos | ausreichend | Aufzählung nach Durchfahrten, richtig |
| 4.6 Wasserstand und Seegang | ausreichend | |
| 5.1 Betonnung | ausreichend | |
| 5.2 Leuchtfeuer | ausreichend | Tabelle richtig; Bauwerkshöhen Nachlauf b-005 |
| 5.3 Seekarten | strecken | Neuere Ausgaben und private Kartenwerke (im Text als Lücke): Katalog HNHS (hnhs.gr), Verlagskataloge. |
| 5.4 Wetterberichte | ausreichend | |
| 5.5 Funk und Verkehrsdienste | strecken | Seenotrettung fehlt (JRCC Piräus, Notruf, DSC): Pub. 140 (2025) Griechenland; hcg.gr. Amtliche Kanalliste Nachlauf b-002. Aufzählung ist hier richtig. |
| 6.1 Überblick | strecken | Hinweis „Angaben ohne Gewähr“ (§7, S13). |
| 6.2 Hafenbehörden | strecken | Hafenämter des Reviers (Thessaloniki, Kavala, Alexandroupolis, Volos, Skiathos, Myrina, Mytilini, Chios, Vathy) mit Kontakt: Pub. 132 (2026) Contact-Information-Tabellen, hcg.gr-Verzeichnis. |
| 6.3 Kreuzfahrtsteuer (TEPAI) | ausreichend | |
| 6.4 Bootsdokumente: DEKPA und Transit Log | strecken | Kosten und Verfahren DEKPA (im Text als Lücke): aade.gr, Hellenic Coast Guard. |
| 6.5 Versicherung und Papiere an Bord | ausreichend | |
| 6.6 Einreise der Besatzung | strecken | Ports of Entry mit Funktion und Bandverweis, Zwei-Fragen-Matrix (S13); EES-Ablauf für Yachten. Quelle: EU-Liste Grenzübergangsstellen (Mai 2025, schon zitiert), `quellen-extrakt/port-of-entry-uebersicht-2026-12-09.md`, Bandtitel der Regionalbände. |
| 6.7 Seegrenze zur Türkei | ausreichend | TEPAI bei Abstechern Nachlauf b-003 |
| 6.8 Gebühren | strecken | Liegegebühren der größeren Häfen/Marinas und Gemeindegebühren (im Text als Lücke): Betreiberseiten, Gemeinden. |
| 7.1 Überblick | ausreichend | |
| 7.2 Meeresnationalpark Alonissos | ausreichend | Gebühren und Zonen Nachlauf b-004 |
| 7.3 Athos | ausreichend | |
| 7.4 Militärische Sperrgebiete | ausreichend | Aufzählung richtig; Titel S12 |
| 7.5 Grenzgewässer zur Türkei | strecken | Umgang der Küstenwachen mit Yachten in Grenznähe (im Text als Lücke): Pub. 140 (2025) Griechenland/Türkei, Reisehinweise Auswärtiges Amt. |
| 7.6 Kabel, Leitungen und Ankerverbote | ausreichend | |
| 7.7 Weitere Schutzgebiete | strecken | Natura-2000 Nestos-/Evros-Delta, Porto Lagos, Fourni; Ankerverbot über Seegraswiesen: YPEN/NECCA, Verwaltung Nationalpark Ostmakedonien-Thrakien. Auszug 17.19/17.22 ist Hafendetail. |

„Strecken“ ist je ein eigener Schreibauftrag mit Recherche (nur belegbare Angaben). Danach Struktur für diese Abschnitte kurz wiederholen.

## Rest (nicht Teil dieses Auftrags)

- INITIAL #1386: alle 40 Abschnittspunkte offen, Nachlauf b-001 bis b-005 offen; Altstand (amtliche griechische Stellen nicht abrufbar, Zitatnummern Sektor 18) offen.
