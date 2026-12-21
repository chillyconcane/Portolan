# Initialisierungsprüfung – Adria, Band 7: Dubrovnik und Montenegro

Datum: 08.12.2026. Ausgangscommit: 6dae29c4561282141c7a849b46dc1cc01e841fd0 (`buch/test-dubrovnik-und-montenegro`). Auftrag: Peter, Projekt-Thread 08.12.2026 („Beginnen mit Initialisierung und fertigmachen zur Veröffentlichung: Dubrovnik und Albanien“; dieser Arbeitsgang nur Band 7, Albanien in eigenem Thread). Angewandt: `site/PORTOLAN-REDAKTIONSREGELN.md` (Initialisierungsfolge) und `site/PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md`; Vorbilder PR #1252 (Mitteldalmatien) und PR #1271 (Süddalmatien). Umfang: alle sieben Kapitel und 29 Abschnitte, Kapitelbeschreibungen, Ortsregister, Bildzuordnungen und Quellenverzeichnis. Keine Parallelagenten oder kostenpflichtigen KI-Recherchen eingesetzt.

## Gesamtstand

Ortsbezogen gegliedert, redaktionell neu gefasst und fachlich gegen Seehandbuch, Feuerverzeichnis und das amtliche kroatische Berichtigungsverzeichnis nachgeprüft. **Nicht veröffentlichungsfertig:** mehrere wesentliche Befundgruppen bleiben offen (unten und in `initialisierung-dubrovnik-und-montenegro-2026-12-08.yml`). Alle Abschnitte stehen auf `revision`; keine neue Abschnitts-, Kapitel- oder Bildfreigabe.

## Abgrenzung

Band 7 reicht von Rt Bat und der Luka Zaton über Dubrovnik mit Gruž und der Rijeka dubrovačka, Cavtat und Molunat bis Rt Oštro, dann durch die Boka Kotorska und entlang der montenegrinischen Küste bis zur Bojana. Die Elaphiten, Slano und der Koločepski kanal gehören zu Band 6 „Süddalmatien“, die Bojana und die albanische Küste zu Band 8 „Albanien“. Beides steht im Text in 1.1, 1.5 und 7.4.

## Gliederung (Schritt 2 der Initialisierungsfolge)

- Orte als `###`, Themen als `####` (Funk, Einklarieren, Marinas, VTS Montenegro, Einreisehäfen, Strom, Wind). Ohne Unterteilung (ein Ort oder reine Gewässerbeschreibung): 4.1, 4.4, 5.1, 5.3, 6.1, 6.2, 6.3.
- Abschnittstitel nachgezogen (IDs stabil): 1.1 „Gebrauch und Ansteuerung von Dubrovnik“, 1.4 „Stara luka und Altstadt“, 1.5 „Rt Bat und Luka Zaton“, 3.1 „Boka Kotorska und Einreise nach Montenegro“, 3.2 „Einfahrt in die Boka Kotorska“, 4.3 „Tivat und Porto Montenegro“, 6.6 „Petrovac und Rt Crvena Stijena“, 7.3 „Rt Mendre“, 7.4 „Ulcinj und die Grenze zu Albanien“.
- Yachtangaben an den Ort verschoben (aus den Blöcken „Für Yachten“ am Kapitelende des Quellbands): Einklarieren Gruž und ACI Marina Dubrovnik von 1.5 nach 1.3, Ankern vor der Altstadt nach 1.4, Cavtat mit Ein- und Ausklarieren von 2.3 nach 2.2, Einreise Montenegro mit Vignette von 3.3 nach 3.1, Porto Montenegro aus 3.3 und 4.4 nach 4.3, Marina Budva von 6.6 nach 6.4, Marina Bar aus 7.4 nach 7.2; Portonovi in 3.3 neu.
- Querverweise berichtigt: „Die Küste südöstlich bis zur Bojana ist in 8.1 beschrieben“ (7.4, Verweis ins Leere) → Band „Albanien“; Formalitäten Montenegro → Grundlagenband, Kapitel „Länder und Formalitäten“.

## Überarbeitung und fachliche Korrekturen

Alle 29 Abschnitte in eigenständiger Herausgebersprache neu gefasst. Sichtbare Quellenmarker, sieben Prüfmarker und die sieben Abschnitts-Quellenlisten aus dem Lesetext entfernt; interne Übertragung in `research/beleguebertragung-2026-12-08.yml`. Genau ein Verzeichnis „Für die Recherche verwendete Quellen“ am Buchende (`sources/sources.yml`, 11 Einträge; `sources.enabled`, `bibliography.scope: all`). „Gebrauch und Redaktionsstand“ mit dem Positionshinweis aus dem Regelwerk vorne in 1.1.

Nach NGA Pub. 132 (2020, berichtigt bis 06.04.2024), Abschn. 9.1, 9.12–9.31 und 10.2, korrigiert oder ergänzt, unter anderem:

- **Hridi Grebeni (1.1):** 0,2–0,6 sm W von Rt Petka (Abschn. 9.28); die alte Registerposition 42°35'N, 18°13'E stammte aus einem Tippfehler im Seehandbuch und ist nach Pub. 113 auf 42°39,1'N, 18°02,9'E berichtigt.
- **Dubrovnik (1.2–1.4):** Verkehrsleitung mit Manövriersektor (Dubrovnik Traffic UKW 9, VTS Dubrovnik UKW 12), Hafenamt UKW 9/10/16, Ankerplatz W von Daksa, Rohrleitung bei Rt Petka, Kabel Rt Oštro–Grebeni, Brücke über die Rijeka dubrovačka mit 49 m Durchfahrtshöhe, Ankerverbote.
- **Montenegro (3.1–7.4):** VTS Montenegro UKW 11/87 mit Teilnahmepflicht nach Pub. 132; Seekartenwarnung (9.1); Lotsen in der Boka; Herceg Novi und Zelenika (Erdbebenschaden); Tivatski zaliv mit Marinestützpunkt, Torpedoschießbahn und Baugebiet Denovići (Stand 2015, als Seehandbuchangabe gekennzeichnet); Kotor mit 12 kn und der Warnung von 1999; Versenkungsgebiet 14 sm SW Rt Platamuni; Bar mit Funk, Lotsen, Kaitiefen und Ankerverbot östlich Volujica–Rotac; Ulcinj mit Lotsenpflicht, Hrid Deran und Grenze an der Bojana.
- **Feuer:** 40 Einträge der Pub. 113 (November 2025), Nr. 14036–14276, abgeglichen (`research/feuerabgleich-2026-12-08.yml`): 30 bestätigt, 3 ergänzt, 2 berichtigt (Grebeni-Turm 13 m, Katići seit 2013 gelöscht), 1 Abweichung (Rt Kantafig, ACI), 4 nicht im Text. Kennungen stehen nicht im Lesetext (Serienkonvention).

Nach dem HHI-Berichtigungsverzeichnis zum Küstenhandbuch für kleine Fahrzeuge, II. Teil (Stand OZP 3/2026), am 08.12.2026 mit Peters Zustimmung geladen und gelesen:

- **Mala vrata (1.2):** Verbot für Fahrzeuge über 20 m nach der kroatischen Verordnung über die Sicherheit der Seeschifffahrt bestätigt. Die Sommersperre für alle Fahrzeuge (1.4.–1.10.) steht nur in Pub. 132 und ist als nicht belegt gekennzeichnet.
- **Cavtat (2.2):** ständiger Grenzübergang für den internationalen Personenverkehr; Turmfarben der Kaifeuer.
- **Rijeka dubrovačka (1.3):** Ankern und Tauchen im Kreis von 100 m östlich des Anlegers Batahovina verboten (historisches Wrack).
- **Lokrum (1.1):** vorübergehende Rohrleitungsarbeiten im Nordteil des Lokrumski prolaz.
- **Mlini (2.3)** neues Feuer; **Molunat (2.1)** befeuerte Messboje rund 5 sm SW.

Betreiber- und Behördenseiten am 08.12.2026 in Peters Chrome gelesen: ACI Marina Dubrovnik, Porto Montenegro, Portonovi, luckekapetanije.me (digitale Vignette seit März 2025). Die Betreiberseite der Marina Budva (dukleymarina.com) leitet auf eine fremde Seite um; nicht verwendet. Übrige Marina-, Gebühren- und Verfahrensangaben aus der Recherche vom 27.11.2026 (Revierportale), im Text mit Stand gekennzeichnet.

## Quellen und tatsächlicher Prüfweg

- Pub. 132 als lokale PDF (Titelseite: berichtigt bis 06.04.2024), mit pdftotext elektronisch gelesen, PDF-S. 146–161.
- Pub. 113, November 2025, lokale PDF, Nr. 14032–14276 elektronisch abgeglichen.
- HHI, Peljar za male brodove II. dio, Pregled ispravaka (OZP 3/2026), PDF von hhi.hr, mit pdftotext gelesen. Das Küstenhandbuch selbst (2020) lag nicht vor.
- Yachtgesetz Montenegro (Änderungsstand 2016) wie im Grundlagenband (PR #1257); Einreisehäfen nach noonsite (28.03.2025, Nachrecherche #556).
- **Quellbilder:** Pub. 132, PDF-S. 146–160, mit `pdfimages -list` geprüft. Vorhanden: Budva-Skizze (S. 154, bereits abgelegt), zwei Fotos auf S. 157, Übersichtskarten S. 146 und 160, S. 149 betrifft Albanien. Neu abgelegt: „Brdo Srd from SE“ (S. 157, Objekt 639, byte-gleich). Das Altstadtfoto „Dubrovnik (Old City) from SE“ von 1.1 nach 1.4 umgeordnet (Datei umbenannt, Bytes unverändert).

## Ortsregister

`story/places.yml`: 76 Orte (vorher 21; alle IDs erhalten), 36 mit Position aus dem Manuskript- bzw. Quelltext (Übersichtspunkte, ±1 sm; Zehntelminuten ±0,2 sm), 40 ausdrücklich ohne. Verknüpfungen (141) und Positionslücken mit Begründung in `research/ortsverknuepfungen-2026-12-08.yml`. Keine Bojana-Position aus Pub. 132 übernommen (Quellfehler, Hinweis aus Band „Albanien“). Kein OSM-Abgleich (erst im Korrekturlauf).

## Bilder

Hafenpläne an die verwendenden Abschnitte verschoben (Bildbytes unverändert, `section_id` nachgeführt): Cavtat von 2.1 nach 2.2, Budva von 6.1 nach 6.4, Bar von 7.1 nach 7.2. Übersichtskarte bleibt in 1.1. Die Ablaufprotokolle `run-001.md` behalten ihre historischen Abschnittsangaben aus dem Quellband. Alle Bilder Entwurf; Bildqueue #265 ergänzt.

## Offene Befundgruppen

Siehe `initialisierung-dubrovnik-und-montenegro-2026-12-08.yml`. Wesentlich: b-001 Marina Frapa, b-002 Abfertigung Gruž, b-003 Öffnungszeiten Cavtat, b-004 Sommersperre Mala vrata, b-005 Lokrum-Regeln und Gebühr vor der Altstadt, b-007 Einreisehäfen Montenegro, b-008 VTS-Pflicht und Vignettenbeträge, b-009 Marina-Betriebsdaten Montenegro, b-010 Sperrgebiete Tivat, b-011 Warnung 1999 und 12 kn Kotor. Gering: b-006, b-012 bis b-020. Bandübergreifend außerdem EU-Grundlagen (`banduebergreifende-nachpruefungen.yml`, b-001) unverändert offen.

**Bandübergreifender Nachprüfbedarf (b-004, b-020):** Sperren nur aus Pub. 132 betreffen auch diesen Band (Mala vrata, Tivatski zaliv, Bar). Der Eintrag im zentralen Register `research/nachpruefungen.yml` auf `main` (vorbereitet in PR #1271) ist um Dubrovnik und Montenegro zu ergänzen; er wird nicht auf dem Buchbranch gespeichert.

## Prüfung

Alle 29 Abschnitte vollständig gelesen und neu gefasst. `scripts/validate_project.py` bestanden (ein Hinweis: Fassungsdatum des Yachtgesetzes fehlt). KI-Muster-Liste (`templates/qa/ki-muster.yml` über `analyze.check_ai_patterns`) ohne Treffer. `scripts/assemble.py manuscript` erzeugt das Manuskript ohne Quellen- oder Prüfmarker. Querverweise geprüft (1.1, 1.5, 2.1, 3.1, 7.4, Grundlagenband, Band „Süddalmatien“, Band „Albanien“).

Alle 29 abgeschlossenen Abschnitte für den Auftrag wieder geöffnet und Schreiben erlaubt (`approvals.yml`, `by: chat`); keine neue Abschlussfreigabe. Satz und Drucklayout nicht geprüft. Technischer Erfolg ist keine Autorenfreigabe oder Veröffentlichung. Keine Codeänderungen.

## Nachrecherche 08.12.2026 (nach Übernahme von PR #1281)

Auf Peters Hinweis zwei Verzeichnisse geprüft: harbourmaps.com zeigt Karten nur mit Benutzerkonto (nicht angelegt, nicht genutzt). boatzip.com führt für Montenegro nur die Lazure Marina, deren Kontaktdaten der Betreiberseite widersprechen, und für Dubrovnik nur die ACI Marina; als Quelle nicht übernommen. Stattdessen Betreiberseiten gelesen: Marina Frapa Dubrovnik (b-001 erledigt, 1.3 nachgeführt) und Lazure Marina (Teil von b-009 erledigt, 3.3 nachgeführt, Ort im Register ergänzt). Die Seite marina-bar.me ist eine geparkte Domain; Marina Bar nach dem Verzeichnis mySea als Verzeichnisangabe in 7.2 ergänzt. Marina Budva nach dem Verzeichnis mySea als Verzeichnisangabe in 6.4 ergänzt; Bestätigung beim Betreiber offen. Keine Freigabe. Keine Codeänderungen.

Die mySea-Angaben zu Marina Budva und Marina Bar stehen nach Autorenentscheidung von Peter (08.12.2026) als Verzeichnisangaben im Text, obwohl die Nutzungsbedingungen von mySea eine Veröffentlichung nur mit schriftlicher Erlaubnis zulassen (#1083, fq-007). Befund b-009 bleibt bis zur Betreiberbestätigung offen.

## Nachprüfung 21.12.2026 (Lokrum und Mala vrata)

Siehe `editorial/lokrum-mala-vrata-2026-12-21.md`. b-005 (Lokrum) und b-004 (Mala vrata) sind erledigt; die Gebühr vor der Altstadt ist als b-021 abgetrennt und bleibt offen. 1.1 und 1.2 im Text nachgeführt, die Redaktionsstand-Zeile um die 17. Auflage 2026 und das OZP 11/2026 ergänzt. Kein Abschnittsabschluss, keine Freigabe.

