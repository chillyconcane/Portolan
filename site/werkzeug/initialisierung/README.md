# Initialisierungswerkzeuge im Repo (ohne KI, ohne Quellauszüge)

Eigene Werkzeuge der Bibliothek Portolan, kein GhostWriter-Programm. Kopien der gleichnamigen Skripte aus dem
Projektordner (`initialisierung/werkzeuge/`, Stand 08.12.2026 abends), damit der Workflow
„Initialisierung: mechanische Schritte (ohne KI)“ (`.github/workflows/own-initialisierung-mechanisch.yml`) sie
auf GitHub ausführen kann. Ändert sich ein Skript im Projektordner, die Kopie hier mitziehen (und umgekehrt).

| Datei | Zweck |
|---|---|
| `freigabe.py` | Abschnitte öffnen (`oeffnen alle --grund …`), Stand (`status`); Schließen nur mit Peters Freigabe |
| `belege.py` | Belege aus den Recherche-Notizen nach `sources/belege.yml` |
| `quellen_eintrag.py` | hier nur `--aufraeumen`: Quellen ohne Bezug auflisten (die Standardquellen-Funktion braucht den Projektordner) |
| `initialisierung_pruefen.py` | Prüfbericht (Projektprüfung, Quellen, Positionen, Ortsverweise, KI-Muster, Reste, Ortsregister, Status, Beschreibung, Ausführlichkeit; `--pflicht-beschreibung` in Stufe abschluss und bei initialisiertem Band) |
| `beschreibung.py` | Band- und Serienbeschreibung prüfen (Platzhalter, interne Begriffe, Mindestlänge 300/500); vom Prüfbericht benutzt, allein mit `--git <checkout>` Übersicht über alle Buchbranches |
| `ausfuehrlichkeit.py` | Vorprüfung „Ausführlichkeit“ je Abschnitt (Wortzahl gegen Bandmedian, knappe Orte, Aufzählungen, mit `--auszug` Quellvergleich; immer Hinweis); vom Prüfbericht benutzt, allein mit `--git <checkout>` Übersicht über alle Buchbranches mit Serienmedian |
| `befund.py` | Befundliste `editorial/<name>.yml` (vom Workflow nicht benutzt, für Threads) |
| `gemeinsam.py` | gemeinsame Hilfen; die Funktionen für Quellextrakte werden hier nicht aufgerufen |

Nicht im Repo, weil sie die Quellextrakte (`quellen-extrakt/`) brauchen, die nicht ins öffentliche Repo gehören:
`bandauszug.py`, `feuerabgleich.py`, `ortsgliederung.py` (Positionskandidaten aus dem Auszug), `init.py`.

Bandauswahl für den Workflow: `site/werkzeug/initialisierung_baende.py` (Buchbranch, Slug, INITIAL-Nummer oder Serie).
