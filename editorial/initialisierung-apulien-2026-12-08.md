# Apulien – Initialisierung

8. Dezember 2026. Ausgangscommit `9f916eb` auf `buch/test-apulien`. Auftrag Peter: Band 10 der Serie Adria nach dem neuen Ablauf initialisieren (1. Lauf in der Cloud, `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md`); Abschnitte nur abschließen, wenn veröffentlichungsfertig.

Ergebnisstufe: **Redaktionell ausgearbeitet.** Kein Abschnitt abgeschlossen. Die 23 im Testlauf vom 04.12.2026 abgeschlossenen Abschnitte waren ohne fachliche Prüfung geschlossen worden; sie sind für die Initialisierung wieder geöffnet (`approvals.yml`).

## Ablauf

1. **Sichtung:** INITIAL-Issue #1313, Kurzregel, Prüfbericht des Ausgangsstands (3 Fehler: 29 Quellenmarker, 2 Querverweise auf den Quellband, Positionshinweis fehlt; 9 QUELLE-PRÜFEN-Vermerke).
2. **Quellen:** Bandauszug je Abschnitt aus Pub. 131 (19. Aufl. 2025, berichtigt 05.07.2025) und List of Lights Pub. 113 (November 2025), erzeugt mit `bandauszug.py` (Projektordner, nicht im Repo).
3. **Ausarbeitung:** alle 27 Abschnitte in eigener Sprache neu gefasst (Manuskript rund 3.600 → 6184 Wörter), Orte als `###`, Themen an den großen Häfen als `####`. Marker, QUELLE-PRÜFEN-Vermerke und Abschnittsquellenlisten entfernt, Belege im Recherche-Block je Abschnitt. Feuerkennungen mit „Stand 2025“.
4. **Ortsgliederung:** Vorschlag mit `ortsgliederung.py` nach dem Schreiben, geprüft und angewendet: 21 neue Orte, Positionen für die großen Häfen aus den Kopfzeilen der Hafenbeschreibungen in Pub. 131, `research/ortsunterabschnitte.yml`. Punta San Cataldo bei Lecce und bei Bari getrennt (vorher ein Ort).
5. **Vorwort** neu: „Gebrauch und Redaktionsstand“ und der Positionshinweis.
6. **Quellen:** List of Lights 2025 (`src-nga-pub113-2025-11`) ins Quellenverzeichnis, Belege in `sources/belege.yml` (46).
7. **Prüfung:** `initialisierung_pruefen.py` 0 Fehler, 0 Hinweise; `validate_project.py` bestanden; Feuerabgleich `research/feuerabgleich-2026-12-08.yml`.

## Wesentliche Änderungen

- **Nach Ausgabe 2025 berichtigt oder ergänzt:** Brindisi (Höchstgeschwindigkeit 10/6 kn, Brindisi VTS auf Kanal 10, Vorrang im Canale Pigonati und im Porto Medio, Munitionsgebiet, Ankergebiete), Bari (VTS-Meldungen auf Kanal 16, Ankergebiete, Munitionsfund 2018), Otranto (Verkehrstrennungsgebiet mit 10 kn, Ankergebiete N1–N6 und C), Molfetta (Ankerplätze F1–F10, Tiefen 2020), Barletta (Ankergebiete, Abwasserleitung berichtigt), Manfredonia (Industriehafen, Ankergebiete A1–A7, Schutzzone), Hindernis und Fischzucht vor Giovinazzo.
- **Verschoben:** Mola di Bari nach 17.11 (war 5.1 zugeordnet), Wrack vor Bisceglie nach 6.3, Brindisi-Feuer nach 3.3.
- **Gestrichen:** Arbeitskanäle mit Stand 2011 (Otranto, Brindisi, Bari Kanal 14), Schießgebiet bei Punta San Cataldo, Verweise auf Abschnitte des Quellbands (1.2, 1.5, 4.1).
- **Titel** 5.4 „Verkehrsregeln (Stand 2011)“ → „Verkehrsregeln“ (Kennung unverändert).
- **Ungeklärt im Lesetext:** Lage des Verbotsgebiets vor Monopoli (Position der Quelle rund 47 sm auf See).

## Prüfungen

Siehe `editorial/pruefbericht-initialisierung-2026-12-08.md`. Satzkontrolle und PDF-Probedruck nicht durchgeführt (kein LaTeX in der Arbeitsumgebung).

## Offen

Einzeln in `editorial/initialisierung-apulien-2026-12-08.yml` (b-001 bis b-012); Punkte für den Browser stehen im INITIAL-Issue unter „Nachlauf“.
