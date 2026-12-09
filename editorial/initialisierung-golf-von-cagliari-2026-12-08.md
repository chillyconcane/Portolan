# Golf von Cagliari und Südküste – Initialisierung

8. Dezember 2026. Ausgangscommit `3f10402` auf `buch/revier-sardinien-golf-von-cagliari-und-suedkueste`. Auftrag Peter: kleinsten noch nicht initialisierten Band suchen und im 1. Lauf (Cloud) initialisieren. Gewählt: Sardinien, Band 5 (3 Abschnitte, 18 Orte; gleich klein nur Sizilien und Malta, Band 8). INITIAL-Issue #1443.

Ergebnisstufe: **Redaktionell ausgearbeitet.** Kein Abschnitt abgeschlossen; die wesentlichen Punkte hängen am Nachlauf im Browser.

## Ablauf

1. **Sichtung:** INITIAL-Issue #1443, Kurzregel, Prüfbericht des Ausgangsstands (2 Fehler: 4 Quellenmarker, Positionshinweis fehlte).
2. **Quellen:** Bandauszug je Abschnitt aus Pub. 131 (19. Aufl. 2025, berichtigt 05.07.2025, Abschn. 12.27–12.32) und List of Lights Pub. 113 (November 2025), erzeugt mit `bandauszug.py` (Projektordner, nicht im Repo).
3. **Ausarbeitung:** alle drei Abschnitte in eigener Sprache neu gefasst und nach Orten gegliedert (rund 580 → 2.500 Wörter), Themen in Cagliari als `####`. Sichtbare Quellenmarker entfernt, Belege im Recherche-Block. Feuerkennungen mit „Stand 2025“.
4. **Vorwort** neu: „Gebrauch und Redaktionsstand“ und der Positionshinweis.
5. **Ortsgliederung** nach dem Text mit `ortsgliederung.py`, Vorschlag geprüft: Überschriften auf vorhandene Orte gelegt (Capo Carbonara, Capo Sant’Elia, Ölterminal, Cala Brigantina), Positionsvorschläge für Porto di Teulada und Capo Teulada verworfen bzw. korrigiert (der Absatz meinte den Golf), Sarroch-Ort ohne Terminalposition; neu `pl-isola-rossa`, `pl-kueste-capo-di-pula-bis-capo-spartivento`. 13 Zuordnungen in `research/ortsunterabschnitte.yml`, 9 von 20 Orten mit Übersichtspunkt.
6. **Quellen:** List of Lights (`src-nga-pub113-2025-11`) ins Verzeichnis; 6 Belege mit `belege.py`.
7. **Prüfung:** `initialisierung_pruefen.py` (0 Fehler), Feuerabgleich `research/feuerabgleich-2026-12-08.yml` (0 abweichend).

## Wesentliche Änderungen

- **1.1:** Golfo di Carbonara mit Ankerplatz (Vorbehalt Schutzgebiet), Capo Sant’Elia mit Steinschlagverbot, Marina Piccola, Cagliari mit Wind, Wasserstand, Molen, Tiefen (Abnahme 2012), Feuern, Racon, Porto Canale, Verkehrstrennung, VTS-Punkte P und Y, Lotsen, Reeden Bravo bis Mike.
- **2.1:** Ölterminal Sarroch mit Sperrfläche, Richtfeuerlinie 291°, Tankerreeden; Punta Zavorra, Capo di Pula mit San Macario, Küste bis Spartivento (1 sm Abstand), Capo Spartivento, Porto di Malfatano.
- **3.1:** Munitionsgebiet bei Capo Malfatano, militärisches Übungsgebiet Capo Teulada (Vorbehalt), Porto di Teulada mit Felsstelle und Ankerplatz, Isola Rossa, Capo Teulada mit Wrack und Felsen, Cala Brigantina und Porto Scudo nicht als Ankerplatz empfohlen.

## Offen

Einzeln in `editorial/initialisierung-golf-von-cagliari-2026-12-08.yml` (8 Befunde, davon 3 wesentlich: Schutzgebiet Capo Carbonara, Yachtliegeplätze Cagliari, Sperrungen Capo Teulada).
