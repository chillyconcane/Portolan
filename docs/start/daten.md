### Daten (#71)

Die Seite „Daten“ (Knopf im Bücherregal, Befehl `Daten`, Aktion `view.data`, Kürzel `D` im Bücherregal) zeigt, wo was steht und ob alles abgeglichen ist; sie ändert nichts. Erzeuge sie (Vorlage `daten`) im festgelegten Modus: als Widget mit `python scripts/render_view.py . data --library library.json --github github.json --repo <owner>/<repo> [--upstream upstream.json]`; nur im Modus „Nur Text“ zusätzlich `--text`:

1. `library.json` vom Standard-Branch lesen (Programmstand, je Buch letzter Commit, offene Änderungen, „sofort übernehmen“, Auflage, Datenversion; Secrets nur mit Namen). Fehlt sie, live aus den Branches.
2. Über die GitHub-Verbindung die Rohdaten holen und unverändert in `github.json` legen: `repo` (`GET /repos/{owner}/{repo}`), `branches` (Namen aus `GET …/branches?per_page=100`), `pulls` (`GET …/pulls?state=open`), `runs` (`workflow_runs` aus `GET …/actions/runs?per_page=50` und für jedes Buch zusätzlich `GET …/actions/runs?branch=<buch-branch>&per_page=30`), `rate_limit` (`GET /rate_limit`, für die Nutzungsgrenzen). Geht das nicht, ohne `--github`; die Seite sagt dann, was unbekannt ist.
3. Den Update-Stand wie für die Projektübersicht ermitteln (`--upstream`, Abschnitt 0, Punkt 4a).

Nie Secret-Werte lesen oder anzeigen; die Seite kennt nur, ob ein Secret hinterlegt ist (die Action „Bücherregal aktualisieren“ prüft das anhand der Namen).

