# Pantelleria und die Pelagischen Inseln – Initialisierung

8. Dezember 2026. Ausgangscommit `873b7658` auf `buch/revier-sizilien-und-malta-pantelleria-und-die-pelagischen-inseln`. Auftrag Peter: Sizilien und Malta, Band 8, im 1. Lauf (Cloud) initialisieren. INITIAL-Issue #1465.

Ergebnisstufe: **Redaktionell ausgearbeitet.** Kein Abschnitt abgeschlossen; die wesentlichen Punkte hängen am Nachlauf im Browser.

## Ablauf

1. **Sichtung:** INITIAL-Issue #1465, Kurzregel, Prüfbericht des Ausgangsstands (2 Fehler: 4 Quellenmarker, Positionshinweis fehlte).
2. **Quellen:** Bandauszug je Abschnitt aus Pub. 131 (19. Aufl. 2025, berichtigt 05.07.2025, Abschn. 14.1–14.6, 14.36–14.37) und List of Lights Pub. 113 (November 2025), erzeugt mit `bandauszug.py` (Projektordner, nicht im Repo). Neu gelesen: Regolamento des Meeresschutzgebiets Isole Pelagie (DM 04.02.2008).
3. **Ausarbeitung:** alle drei Abschnitte in eigener Sprache neu gefasst und nach Orten gegliedert (rund 710 → 2.200 Wörter im Manuskript). Sichtbare Quellenmarker entfernt, Belege im Recherche-Block. Feuerkennungen mit „Stand 2025“.
4. **Vorwort** neu: „Gebrauch und Redaktionsstand“ und der Positionshinweis.
5. **Ortsgliederung** nach dem Text mit `ortsgliederung.py`, Vorschlag geprüft: Überschriften auf vorhandene Orte gelegt (Graham Shoal, Punta Bue Marino, Punta Spadillo, Porto Dietro Isola, Linosa, Lampedusa), Positionen für Porto di Pantelleria und die Insel korrigiert (Vorschlag nahm Pantelleria Shoal), neu `pl-porto-di-scauri`. 12 Zuordnungen in `research/ortsunterabschnitte.yml`, 12 von 24 Orten mit Übersichtspunkt.
6. **Quellen:** List of Lights (`src-nga-pub113-2025-11`) und Regolamento (`src-decree-amp-pelagie-regolamento`) ins Verzeichnis; 7 Belege mit `belege.py`.
7. **Prüfung:** `initialisierung_pruefen.py` (0 Fehler), Feuerabgleich `research/feuerabgleich-2026-12-08.yml` (0 abweichend, 0 unvollständig).

## Wesentliche Änderungen

- **1.1:** Skerki Bank mit Keith Reef (0,3 m) und Wracks, Adventure Bank mit Talbot Shoal und Pantelleria Shoal, Graham Shoal mit Strom, Terrible Bank mit Meldungen 1977/1980.
- **2.1:** Porto di Pantelleria mit Ankergebiets-Vorbehalt, Verbotsgebiete Bue Marino und Gadir, Ancoraggio di Campobello mit Vorbehalt Secca di Campobello (2025), Punta Spadillo und Punta Tracino (gleiche Kennung), Porto Dietro Isola, Scauri mit Molenfeuern, Lagertanker Tazerka.
- **3.1:** Regeln des Meeresschutzgebiets für Sportboote (Zonen, Geschwindigkeit, Ankern, Bojenfelder, Gebühren, Abstände), Linosa mit Feuern und Schlechtwetter-Anlegestellen, Lampione, Lampedusa mit Capo Grecale und Capo Ponente, Hafen Lampedusa mit Feuern, Grenzen, Meldepflicht.

## Offen

Einzeln in `editorial/initialisierung-pantelleria-2026-12-08.yml` (7 Befunde, davon 4 wesentlich: Zonen des Schutzgebiets, Liegeplätze und Meldepflicht Lampedusa, Secca di Campobello, Ankergebiete Pantelleria).
