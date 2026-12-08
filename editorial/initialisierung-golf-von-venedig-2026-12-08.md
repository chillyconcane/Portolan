# Golf von Venedig – Initialisierung

8. Dezember 2026. Ausgangscommit `df8e963e` auf `buch/test-golf-von-venedig`. Auftrag Peter: Band 12 der Serie Adria als Messlauf nach dem token-sparenden Ablauf (`site/PORTOLAN-INITIALISIERUNG-TOKENSPAREND.md`) initialisieren; Abschnitte nur abschließen, wenn veröffentlichungsfertig.

Ergebnisstufe: **Redaktionell ausgearbeitet.** Kein Abschnitt abgeschlossen; die 15 im Testlauf abgeschlossenen Abschnitte sind für die Initialisierung wieder geöffnet (`approvals.yml`).

## Ablauf

1. **Sichtung:** INITIAL-Issue #1315, Kurzregel, Prüfbericht des Ausgangsstands (2 Fehler: 19 Quellenmarker, Positionshinweis fehlt; 7 QUELLE-PRÜFEN-Vermerke).
2. **Quellen:** Bandauszug je Abschnitt aus Pub. 131 (19. Aufl. 2025, berichtigt 05.07.2025) und List of Lights Pub. 113 (November 2025), erzeugt mit `bandauszug.py` (Projektordner, nicht im Repo).
3. **Ortsgliederung:** Vorschlag mit `ortsgliederung.py`, geprüft und angewendet. Die Überschriften „Quellen“ als Orte verworfen. Neue Orte: Po di Levante und LNG-Terminal (mit Position aus Pub. 131), Adige und Brenta, vier Kanäle in Venedig, Cortellazzo, Falconera, Baseleghe. Positionen für Sacca di Goro und Laguna Veneta (Übersichtspunkte). Einzelorte mit Themen (Chioggia, Zufahrten, Lido, Malamocco) mit `####`.
4. **Ausarbeitung:** alle 17 Abschnitte in eigener Sprache neu gefasst (rund 2.940 → 4.100 Wörter), Marker, QUELLE-PRÜFEN- und Kontinuitätsvermerke und Abschnittsquellenlisten entfernt, Belege im Recherche-Block je Abschnitt. Feuerkennungen mit „Stand 2025“.
5. **Vorwort** neu: „Gebrauch und Redaktionsstand“ und der Positionshinweis.
6. **Quellen:** List of Lights 2025 (`src-nga-pub113-2025-11`) ins Quellenverzeichnis; Pub. 132 nicht aufgenommen, weil der Band sie nicht verwendet.
7. **Prüfung:** `initialisierung_pruefen.py` (0 Fehler, 0 Hinweise), `validate_project.py` bestanden; Feuerabgleich `research/feuerabgleich-2026-12-08.yml`.

## Wesentliche Änderungen

- **Nach Ausgabe 2025 berichtigt:** Position des historischen Wracks vor Caorle (45°35,6'N, 12°52,9'E); das Verbotsgebiet 11,5 sm südlich der Punta del Tagliamento entfällt, neu das Hindernisgebiet 5 sm ESE; Wracks vor Piave Vecchia; Nachtbeschränkung im Kanal Malamocco–Marghera; Wasserstandsvorhersage der Stadt Venedig.
- **Gestrichen:** Sätze zu den Bauarbeiten 2008/2010 (veraltet), der unbelegte 250-m-Sperrkreis vor Malamocco (Befund b-004), die fragliche Position von Porto Caleri im Lesetext (b-005).
- **Querverweise** in 4.1 und 3.1 auf die richtigen Abschnitte gesetzt (vorher auf 5.2, 5.3, 5.4 und 1.3).
- **Feuer** mit Kennung Stand 2025: Punta della Maestra, Albarella, Chioggia (Forte San Felice, Molenköpfe), Lido (Nordmole, Südmole, Richtfeuer Murano), Malamocco (Forte Rocchetta, Molenköpfe, Ansteuerungsbake), Piave Vecchia, Sile, Cortellazzo, Caorle, Punta del Tagliamento, Lignano.
- **Bild:** freigegebene Küstenansicht Caorle in 5.3 eingebunden.

## Prüfungen

Siehe `editorial/pruefbericht-initialisierung-2026-12-08.md`. Satzkontrolle und PDF-Probedruck nicht durchgeführt (kein LaTeX in der Arbeitsumgebung).

## Offen

Einzeln in `editorial/initialisierung-golf-von-venedig-2026-12-08.yml` (b-001 bis b-010).
