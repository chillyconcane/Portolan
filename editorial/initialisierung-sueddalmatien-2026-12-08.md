# Initialisierungsprüfung – Adria, Band 6: Süddalmatien

Datum: 08.12.2026. Ausgangscommit: f5bae204cb45eb303b0dbf0fb211bb2828ece9ec (`buch/test-sueddalmatien`). Auftrag: Peter, Projekt-Thread 08.12.2026 („Das selbe gilt für Süddalmatien“: wie Golf von Triest und Mitteldalmatien in Unterabschnitte gliedern, überarbeiten und veröffentlichungsfertig machen). Angewandt: `site/PORTOLAN-REDAKTIONSREGELN.md` (Initialisierungsfolge) und `site/PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md`. Umfang: alle sieben Kapitel und 26 Abschnitte (25 vorhandene, neu 1.4), Kapitelbeschreibungen, Ortsregister, Bildzuordnungen und Quellenverzeichnis. Keine Parallelagenten oder kostenpflichtigen KI-Recherchen eingesetzt.

## Gesamtstand

Ortsbezogen gegliedert, redaktionell neu gefasst und fachlich gegen Seehandbuch und Feuerverzeichnis nachgeprüft. **Nicht veröffentlichungsfertig:** mehrere wesentliche Befundgruppen bleiben offen (unten und in `initialisierung-sueddalmatien-2026-12-08.yml`). Alle Abschnitte stehen auf `revision` (1.4 auf `writing`); keine neue Abschnitts-, Kapitel- oder Bildfreigabe.

## Abgrenzung

Band 6 reicht von der Neretvamündung (Grenze zu Mitteldalmatien bei Gradac) über Korčula, Pelješac, Neum und Ston, Lastovo mit Sušac und Palagruža und Mljet bis zu den Elaphiten mit Slano. Dubrovnik, Gruž, Rijeka dubrovačka, Zaton, Rt Bat, Velika vrata und Mala vrata sowie die ACI Marina Dubrovnik gehören zu Band 7 „Dubrovnik und Montenegro“ (Kapitel 1). Im Text in 1.1 und 7.1 genannt.

## Gliederung (Schritt 2 der Initialisierungsfolge)

- Orte als `###`, Themen als `####`. Unterteilt: 1.1, 1.2, 1.4, 2.1, 2.2, 2.3, 3.2, 4.1, 4.2, 4.3, 5.1, 5.2, 5.5, 6.1, 6.2, 7.2, 7.3, 7.4, 7.6. Ohne Unterteilung (reine Kanal- oder Gefahrenbeschreibung): 1.3, 3.1, 3.3, 5.3, 5.4, 7.1, 7.5.
- **Neuer Abschnitt 1.4 „Korčula-Stadt und Lumbarda“** (`sec-01-04-korcula-stadt-und-lumbarda`) mit `scripts/sections.py add` angelegt. Das Skript erzeugte die ID `sec-01-04-kor-ula-…` (diakritisches „č“ entfällt im Slug); ID und Dateiname von Hand auf `korcula` berichtigt. Programmfehler siehe Befund b-015; am 27.12.2026 als [ploeffler/GhostWriter#1942](https://github.com/ploeffler/GhostWriter/issues/1942) gemeldet.
- **Yachtangaben an den Ort verschoben.** Aus dem Quellband standen die Blöcke „Für Yachten“ am Kapitelende. Verschoben: Korčula-Stadt, ACI Marina, Westhafen, Uvala Luka, Lumbarda von 1.3 nach 1.4; Vela Luka (Marina) nach 1.2; Lovište und Trpanj von 2.3 nach 2.1; Orebić nach 2.2; Pelješac-Brücke aus 2.3 und 4.2 (Dublette) nach 4.1; Ploče-Hinweise aus 3.3 nach 3.2; Naturpark Lastovo nach 5.1; Ubli, Pasadur, Zaklopatica, Skrivena Luka (Bojen) aus 5.5 nach 5.2; Nationalpark Mljet nach 6.1; Polače, Sobra, Okuklje in 6.2 unter eigenen Überschriften; Lopud nach 7.3; Šipanska Luka, Suđurađ, Mišnjak nach 7.4; ACI Marina Slano in 7.6 unter Luka Slano.
- Abschnittstitel nachgezogen (IDs stabil): 2.1 „Überblick, Lovište und Trpanj“, 2.2 „Pelješki kanal und Orebić“, 5.2 „Skrivena Luka, Velji Lago und Zaklopatica“, 6.2 „Mljetski kanal und Häfen der Nordküste“, 7.6 „Koločepski kanal und Slano“.
- Querverweise des Quellbands berichtigt: „siehe 1.4“ (Seiches) → Grundlagenband, Gezeiten und Wasserstand; „siehe 1.8“ (Neum) → Grundlagenband, Bosnien-Herzegowina; „siehe 6.4“ entfällt (Brücke jetzt 4.1); „siehe 6.2“ in 6.2 → 2.3; „in 10.2 beschrieben“ (Palagruža) durch eigene Beschreibung ersetzt.

## Überarbeitung und fachliche Korrekturen

Alle 26 Abschnitte in eigenständiger Herausgebersprache neu gefasst. Sichtbare Quellenmarker, Prüfmarker und die sechs Abschnitts-Quellenlisten aus dem Lesetext entfernt; interne Übertragung in `research/beleguebertragung-2026-12-08.yml`. Genau ein Verzeichnis „Für die Recherche verwendete Quellen“ am Buchende (`sources/sources.yml`, 22 Einträge; `sources.enabled`, `bibliography.scope: all`). „Gebrauch und Redaktionsstand“ mit bestätigtem Positionshinweis vorne in 1.1.

Nach NGA Pub. 132 (2020, berichtigt bis 06.04.2024), Abschn. 9.31 und 10.1–10.20, korrigiert oder ergänzt:

- **Stonski kanal (4.3):** Brücke bei 42°49,5'N, 17°42,5'E auf dem Weg nach Ston, Durchfahrtshöhe unbekannt (Berichtigung 2023), neu mit Warnung.
- **Kanal Malog Stona (4.1):** Freileitung mit 20 m Durchfahrtshöhe bei Rt Čeljen (42°52,2'N, 17°40,8'E), neu.
- **Šipan (7.4):** Prolaz Harpoti und Freileitung Jakljan–Šipan mit 46 m Durchfahrtshöhe über die Uvala Luka, neu.
- **Pelješac-Brücke (4.1):** nach Pub. 132 über den Ostteil des Malo more (nicht über den Zaliv Malog Stona), 55 m; Eröffnung und Länge nach Wikipedia (Suchauszug).
- **Pelješki kanal (2.2):** 12 kn ergänzt; Verbot für Fahrzeuge über 500 BRT mit Ausnahme unter 5.000 BRT mit Lotse vom 1.10. bis 31.3. und Lotsenübernahmepunkten; „Stand 2011“ durch Berichtigungsstand 2024 ersetzt.
- **Koločepski kanal (7.6):** Verbot nur für Berufsschifffahrt über 500 BRT, Gefahrgut, nicht gasfrei; Öltanker-Ausnahme mit Lotse und Genehmigung vom 1.10. bis 31.3. Keine allgemeine Sperre. Die Mala-vrata-Sperre (1.4.–1.10.) betrifft die Zufahrt nach Gruž und gehört zu Band 7.
- **Rt Ražnjić (1.1):** Fahrverbot nur innerhalb 500 m um das Kap (nicht um Korčula); als Seehandbuchangabe ohne belegte Rechtsgrundlage gekennzeichnet. Ebenso Lastovo-Südwestküste 300 m (5.2), Rt Gruj 500 m (6.1), Palagruža 300 m (5.5).
- **Ploče (3.2):** Zufahrt Uvala Vela Posta 13 m außen und 10,5 m innen bei 600 m Breite (statt „1994 auf 10,9 m“); VTS Ploče (UKW 14) und Ploče Traffic (UKW 9) mit Sektoren, Hafenbehörde 10/16, Hafenaufsicht 9/16/70, Lotsenpflicht über 500 BRZ; Springtidenhub 0,4 m; Kanal Vlaška mit Windgrenzen; Bauarbeiten 2017.
- **Neretva (3.3):** Barre etwa 3 m nach Pub. 132 (2024) bestätigt, Prüfmarker aufgelöst; Bezeichnung bis Metković nach Pub. 113 (2025); Meldung bei der Hafenbehörde als nur durch Portale belegt gekennzeichnet.
- **Palagruža (5.5):** eigene Beschreibung nach Pub. 131 (2025), Abschn. 18.3, mit Palagruža Mali, Galijula, Fahrverbot 300 m, Meeresschutzgebiet und Verkehrstrennungsgebiet.
- **Pločica (1.3):** „25 m hoher Turm“ war die Feuerhöhe (Pub. 113, 2025); berichtigt. **Rt Struga (5.2):** „23 m hoher Turm“ nicht belegt; jetzt Feuerhöhe 104 m. **Sušac (5.5):** Bauwerkshöhe widersprüchlich (Pub. 132: 20 m, Pub. 113: 17 m); jetzt Feuerhöhe 94 m. **Sestrice (2.2):** etwa 13 m nach Pub. 113.
- **ACI Marina Korčula (1.4)** und **ACI Marina Slano (7.6):** Betreiberdaten nach der Nachrecherche vom 08.12.2026 (aci-marinas.com; #556): 166 + 16 Plätze, Gäste bis 50 m, ganzjährig, Tel. +385 98 398 854; Slano heute „ACI Marina Veljko Barbieri Slano“, 197 Plätze, Gäste bis 50 m, Tel. +385 99 478 8059.
- Feuer der genannten Orte ergänzt (Farbe der Hafenfeuer), ohne Kennungen im Lesetext (Serienkonvention).

## Quellen und tatsächlicher Prüfweg

- Pub. 132 als lokale PDF aus Peters Ordner (`quellen-recherche-20261204/pub132-2020.pdf`, Titelseite: berichtigt bis 06.04.2024) mit pdftotext elektronisch gelesen, PDF-S. 155–168.
- Pub. 131 (2025), Abschn. 18.3, als lokale Textfassung (`pub131-2025.txt`) gelesen.
- Pub. 113, November 2025, lokale PDF, Nr. 11052 und 13704–14036 elektronisch abgeglichen (`research/feuerabgleich-2026-12-08.yml`, 45 Feuer).
- ACI-Betreiberdaten aus der Nachrecherche vom 08.12.2026 (Projektdatei `nachrecherche-adria-ost-sued/nachrecherche-2026-12-08.md`, #556). Der Browser auf Peters Gerät war in diesem Thread nicht verfügbar; np-mljet.hr und pp-lastovo.hr aus der Cloud nicht erreichbar (#1076). Nationalpark Mljet und Pelješac-Brücke nur über Suchauszüge geprüft.
- **Quellbilder:** Pub. 132, PDF-S. 155–168, mit `pdfimages -list` geprüft. Einziges Bildobjekt im Sektor 10 ist die Kartenübersicht (PDF-S. 160, Objekt 653); keine Fotos oder Hafenpläne zu Orten dieses Bandes. Das vorhandene Foto `research/graphics/sueddalmatien/FOTO-dubrovnik-old-city-…-pdf157.jpeg` zeigt Dubrovnik und gehört zu Band 7; Zuordnung in `fundstellen.json` unverändert gelassen, als Hinweis b-012 geführt. Pub. 131, Abschn. 18.3, nicht auf Bilder geprüft (nur Textfassung gelesen).

## Ortsregister

`story/places.yml`: 84 Orte (vorher 16; alle IDs erhalten), 38 mit Position aus dem Manuskript- bzw. Quelltext (Übersichtspunkte, ±1 sm; Brücke Ston und Freileitung Rt Čeljen ±0,1 sm), 46 ausdrücklich ohne. Verknüpfungen (109) und Positionslücken mit Begründung in `research/ortsverknuepfungen-2026-12-08.yml`. Feuerpositionen nur als Ansteuerungsbezug genannt, nicht als Standort gespeichert. Kein OSM-Abgleich (erst im Korrekturlauf).

## Offene Befundgruppen

Siehe `initialisierung-sueddalmatien-2026-12-08.yml`. Wesentlich: b-001 Marina-Betriebsdaten (außer ACI), b-002 Fahrverbote ohne belegte Rechtsgrundlage (bandübergreifend, wie Mitteldalmatien b-011), b-003 Brücke vor Ston, b-004 Freileitung Šipan, b-005 Neum/Bosnien, b-007 Nationalpark Mljet, b-014 Einklarierungshäfen. Gering: b-006, b-008 bis b-013, b-015. Bandübergreifend außerdem EU-Grundlagen (`banduebergreifende-nachpruefungen.yml`, b-001) unverändert offen.

**Bandübergreifender Nachprüfbedarf (b-002):** Die Fahrverbote der Pub. 132 ohne kroatische Rechtsgrundlage betreffen mindestens Mitteldalmatien (Vis, Svetac, Jabuka), Süddalmatien und den Grundlagenband „Adria Ost“ (7.7 Fahrverbote); Norddalmatien, Kvarner und Dubrovnik und Montenegro sind zu prüfen. Ein Eintrag im zentralen Register `research/nachpruefungen.yml` auf `main` ist vorbereitet (Text im PR), aber nicht gespeichert, weil dieser Arbeitsbranch auf dem Buchbranch liegt.

## Prüfung

Alle 26 Abschnitte vollständig gelesen und neu gefasst. `scripts/validate_project.py` bestanden. KI-Muster-Liste (`templates/qa/ki-muster.yml` über `analyze.check_ai_patterns`) ohne Treffer. Querverweise geprüft (2.1, 1.3, 2.3, 5.2, 5.3, 6.2, 7.4, 7.6, Grundlagenband). Bildverweise und Bildordner auf die verwendenden Abschnitte berichtigt: Korčula-Hafenplan zu 1.4, Velji-Lago-Hafenplan zu 5.2, Polače-Hafenplan zu 6.2 (Bildbytes unverändert); Übersichtskarte bleibt in 1.1.

Alle 25 abgeschlossenen Abschnitte für den Auftrag wieder geöffnet und Schreiben erlaubt (`approvals.yml`, `by: chat`); keine neue Abschlussfreigabe. Satz und Drucklayout nicht geprüft. Technischer Erfolg ist keine Autorenfreigabe oder Veröffentlichung. Keine Codeänderungen.

## Nachtrag 08.12.2026: Neum (b-005)

Peter hat Revierkenntnis zu Neum geliefert: einziger Seehafen und Einreisehafen von Bosnien-Herzegowina, Abfertigung am Stadtkai nahe UniCredit Bank und Hotel Sunce, kaum Gästeliegeplätze, Teile der Bucht um 20 m tief. Er nannte als Belege Wikipedia und boatview.io, keine Behördenquelle. Abschnitt 4.2 nennt diese Angaben jetzt als Revierkenntnis und stellt sie getrennt neben die Behördenlage:

- Karte der Grenzübergänge der Grenzpolizei BiH (veröffentlicht 09.02.2026, Kartenstand Mai 2023): in Neum nur die Straßenübergänge, kein Seegrenzübergang.
- Ältere Mitteilung der Grenzpolizei (nur über Suchindex gelesen, Datum offen): Der Ministerratsbeschluss über die Grenzübergänge (Službeni glasnik BiH 39/12) hat in Neum keinen Grenzübergang für den Seeverkehr bestimmt; Grenzkontrollen über Antrag auf einen vorübergehenden Grenzübergang.
- Statistikamt BiH, Transport 2024, Tabelle 26: Personenbewegungen 2023 über „Pgp Neum za pomorski promet“.
- Grenzkontrollgesetz 2025 (Službeni glasnik BiH 7/2025), Art. 23–24: Genehmigung der Hafenbehörde für ausländische Sportboote; Grenzkontrolle in einem Hafen mit See- oder Flussgrenzübergang.

Bewertung: Ein ständiger Seegrenzübergang ist nicht belegt, ein zeitweiser Übergang für 2023 statistisch schon. Der heutige Abfertigungsweg für Yachten bleibt offen; b-005 bleibt offen, Abschnitt 4.2 bleibt auf Überarbeitung. Nicht abrufbar aus der Arbeitsumgebung: pogled.ba, podaci.net, boatview.io; der Browser auf Peters Gerät war in diesem Lauf nicht verfügbar.

## Nachtrag 20.12.2026: Fahrverbote ohne belegte Rechtsgrundlage (b-002)

b-002 ist geprüft und erledigt: Die vier Fahrverbote (Rt Ražnjić, Lastovo-Südwestküste, Rt Gruj, Palagruža) stehen im Original der Pub. 132 (2020, berichtigt 2024) und der Pub. 131 (2025). Die amtlichen kroatischen Grundlagen enthalten keine Sperre an diesen Stellen; Rt Ražnjić erscheint in der Verordnung NN 52/2025 nur als Grenzpunkt des Pelješki kanal. Lesetext nur in 1.1 nachgezogen, 5.2, 6.1 und 5.5 unverändert. Bericht: `editorial/fahrverbote-adria-b6-2026-12-20.md`. Neu aufgenommen: b-016 (Pelješki und Koločepski kanal gegenüber der Verordnung), b-017 (amtliche Meldepflicht auf der Neretva), b-018 (fehlender Grundlagenabschnitt zu Mindestabständen und Fahrverboten, bandübergreifend).
