# Golf von Tarent – Initialisierung

8. Dezember 2026. Ausgangscommit `c56741d` auf `buch/test-golf-von-tarent`. Auftrag Peter: Band 9 der Serie Adria als Probe nach dem token-sparenden Ablauf (`site/PORTOLAN-INITIALISIERUNG-TOKENSPAREND.md`) initialisieren; Abschnitte nur abschließen, wenn veröffentlichungsfertig.

Ergebnisstufe: **Redaktionell ausgearbeitet.** Kein Abschnitt abgeschlossen (Gründe unter „Offen“).

## Ablauf

1. **Sichtung:** INITIAL-Issue #1312, Kurzregel, Prüfbericht des Ausgangsstands (`initialisierung_pruefen.py`).
2. **Quellen:** Bandauszug je Abschnitt aus Pub. 131 (19. Aufl. 2025, berichtigt 05.07.2025) und List of Lights Pub. 113 (November 2025), erzeugt mit `bandauszug.py` (Projektordner, nicht im Repo).
3. **Ortsgliederung:** Orte als `###`, Themen in 1.6 als `####`. Vorschlag mit `ortsgliederung.py`, geprüft (Sinni auf `pl-fiume-sinni`; Positionsvorschläge für Leuca und Rossano verworfen, weil der Quellabsatz das Kap bzw. San Angelo di Rossano meint), angewendet: 23 Zuordnungen in `research/ortsunterabschnitte.yml`, neue Orte `pl-ginosa`, `pl-punta-rondinella`, `pl-passagio-piccolo`, Positionen für Sinni und Punta Rondinella aus Pub. 131.
4. **Ausarbeitung:** alle acht Abschnitte in eigener Sprache neu gefasst (rund 830 → 3.100 Wörter), sichtbare Quellenmarker entfernt, Belege im Recherche-Block je Abschnitt. Feuerkennungen mit „Stand 2025“ aus der Liste.
5. **Vorwort** neu: „Gebrauch und Redaktionsstand“ und der bestätigte Positionshinweis.
6. **Quellen:** List of Lights (`src-nga-pub113-2025-11`) ins Quellenverzeichnis; ein Verzeichnis am Buchende.
7. **Prüfung:** `initialisierung_pruefen.py`, Feuerabgleich `research/feuerabgleich-2026-12-08.yml`.

## Wesentliche Änderungen

- **Ortsgliederung** in 1.2–1.5, 1.7, 1.8; 1.1 als Überblick und 1.6 als Sachabschnitt ohne Ortsüberschriften.
- **Neu aufgenommen** aus Pub. 131: Torre Policaretto, Fischzucht vor Capo Trionto, Punta Coscio mit Feuer, Montegiordano, Scoglio Cervaro, Torre Lizzana, Ginosa mit aufgegebenem Feuer, Torpedostrecke, Porto Industriale Esterno, Wellenmessboje, Leitlinien und Funk im Passagio Piccolo (UKW 67), Port Informer (UKW 11), Lotsen (UKW 12), Ankerverbote im Hafen Tarent, Richtfeuer Porto Cesareo (034°), Gallipoli (Ankerplätze, UKW 11/16, Wracks, Sperrgebiete, Thunfischnetze), Isola Sant'Andrea, Punta del Pizzo bis Torre San Giovanni mit Sperrgebiet und Wrack, Felsrücken Scoglio Tondo, Punta Ristola.
- **Feuer:** Punta Alice, Capo Trionto, Punta Coscio, Sibari, Capo San Vito, Porto Cesareo, Gallipoli, Seno del Canneto, Isola Sant'Andrea, Torre San Giovanni, Secche d'Ugento, Capo Santa Maria di Leuca mit Kennung Stand 2025.
- **Sibari:** die Kanaltiefe 4 m nur als Quellangabe, mit Hinweis auf Versandung; keine Tiefengarantie.
- **Saisonales Ankerverbot Tarent** (1.5.–1.10.) bleibt ausdrücklich unbestätigt.

## Prüfungen

Siehe `editorial/pruefbericht-initialisierung-2026-12-08.md`: Projektstruktur, Quellen, Positionen, Ortsverweise bestanden; KI-Muster 0; keine Marker; Positionshinweis und Redaktionsstand vorhanden. Satzkontrolle und PDF-Probedruck nicht durchgeführt (kein LaTeX in der Arbeitsumgebung).

## Offen

Einzeln in `editorial/initialisierung-golf-von-tarent-2026-12-08.yml`.
