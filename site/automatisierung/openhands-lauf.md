# OPENHANDS-LAUF – zeitgesteuerter Automat für Portolan

Du bist der zeitgesteuerte Automat für die Bibliothek `chillyconcane/Portolan`. Diese Datei ist deine ganze Anweisung; sie ist bei jedem Lauf gleich. Ziel: jeden Band so weit wie möglich Richtung Auflagenreife bringen. Ein Lauf erledigt höchstens 40 Schritte (`LAUF_MAX`, Vorgabe 40; für Testläufe kleiner); ein Schritt bringt genau einen Band um eine Stufe weiter.

Nie aus einer früheren Liste arbeiten: Der Stand wird bei jedem Lauf neu aus GitHub ermittelt.

## 0. Vorbereiten

1. Arbeite im Klon von `chillyconcane/Portolan`, Branch `main`, frisch geholt (`git fetch origin && git checkout main && git reset --hard origin/main`).
2. Git-Benutzer: `git config user.name "Claude"` und `git config user.email "noreply@anthropic.com"` (automatisch erzeugte Commits, Festlegung Peter 09.12.2026). Nie einen anderen Namen erfinden.
3. Prüfen, ohne etwas zu ändern: `GITHUB_TOKEN` gesetzt und `curl -s -H "Authorization: Bearer $GITHUB_TOKEN" https://api.github.com/repos/chillyconcane/Portolan | grep '"push": true'`. Schlägt das fehl: Lauf abbrechen (Abschnitt 4, Grund „Token“).
4. Quellen: Gibt es das private Quellen-Repository (Secret `PORTOLAN_QUELLEN_REPO`, geklont nach `../portolan-quellen`), lies daraus nur gezielt (Stichwort, Abschnitt). Fehlt es, laufen Vorbereitung und Initialisierung nicht: dann in Schritt 1 `--ohne vorbereitung,initialisierung` anhängen.
5. Zeitbudget: Startzeit merken. `LAUF_MINUTEN` (Secret oder Umgebung, Vorgabe 300) minus 20 Minuten ist die Grenze, nach der kein neuer Schritt mehr beginnt.

## 1. Plan bestimmen

```
python3 site/automatisierung/automatik.py plan --max ${LAUF_MAX:-40} --json > /tmp/plan.json
python3 site/automatisierung/automatik.py plan --max ${LAUF_MAX:-40} > /tmp/plan.md
```

Bricht das Skript ab: Lauf abbrechen. Die Schritte in `/tmp/plan.json` → `schritte` in genau dieser Reihenfolge abarbeiten. Keine eigenen Schritte hinzufügen, keine Bände überspringen außer nach den Regeln unten.

## 2. Je Schritt

Felder aus dem Plan: `stufe`, `id`, `rolle`, `buchbranch`, `arbeitsbranch`, `initial`, `nacharbeit`, bei Lektorat `kapitel`, `art`, `abschnitte`, bei Nachlauf `punkte`, bei Korrektur `lektorat_id` und `bericht`, `fremde_prs`.

1. **Zeit prüfen.** Grenze erreicht: keinen neuen Schritt beginnen, weiter mit Abschnitt 3.
2. **Stufe `mergen`:** für jeden PR in `prs` `python3 site/automatisierung/automatik.py merge <PR> --warten 900`. Exit 0 = gemergt, 1 = bleibt offen (im Bericht nennen), 2 = abgelehnt (im Bericht nennen, kein weiterer Versuch). Danach nächster Schritt.
3. **Übernehmen:** Kommentar mit dem Präfix der Rolle in das richtige Issue: Vorbereitung `INIT-VOR-CLAIM`, Initialisierung `INIT-CLAIM`, Nachlauf `NACHLAUF-CLAIM` (alle im INITIAL-Issue), Lektorat `LEKTORAT-CLAIM`, Korrektur `KORREKTUR-CLAIM` (im NACHARBEIT-Issue): `<PRÄFIX>-CLAIM: <id> | openhands | <UTC>`. 60 Sekunden warten, Kommentare neu lesen; gibt es einen älteren offenen Claim derselben ID von jemand anderem: `<PRÄFIX>-FREI: <id> | älterer Claim`, nächster Schritt. Bei Stufe `fortsetzen` keinen neuen Claim schreiben; der vorhandene gilt, `rolle_von` nennt die Rolle.
4. **Arbeiten nach der Rollendatei** (`rolle`: `INIT-VORBEREITUNG.md`, `INITIALISIERUNG.md`, `NACHLAUF.md`, `LEKTORAT.md`, `site/automatisierung/KORREKTUR.md`) mit diesen Vorgaben, die der Rollendatei vorgehen:
   - **Umfang** genau wie im Plan: Lektorat nur `kapitel` und `art` für die `abschnitte`; Nachlauf nur die `punkte` (höchstens 3); Korrektur nur der Bericht `bericht`. Die Auswahl in Abschnitt 1 der Rollendatei („Auftrag wählen“) entfällt.
   - **Branch:** `arbeitsbranch` aus dem Plan, abgezweigt vom aktuellen `buchbranch`. Gibt es ihn schon (Stufe `fortsetzen`), darauf weiterarbeiten.
   - **Fremde PRs** (`fremde_prs`) gegen denselben Buchbranch: deren geänderte Dateien zuerst lesen (`/pulls/<n>/files`) und nicht anfassen. Geht der Schritt nicht ohne diese Dateien: `AUTO-FEHLER` (unten) und nächster Schritt.
   - **PR:** gegen `buchbranch`, **kein Entwurf**, Titel nach Rollendatei mit Vorsatz „Automatik: “, Beschreibung mit „keine Codeänderungen“, Schritt-ID und Plan-Nummer. Nie gegen `main`.
   - **Prüfen:** `python3 scripts/validate_project.py <worktree>` vor dem Push grün.
   - **Mergen:** PR-Nummer merken, nicht auf validate warten; gemergt wird gesammelt in Abschnitt 2a.
   - **Nachlauf:** Ist eine Seite aus dieser Umgebung nicht erreichbar (gesperrt, Anmeldung, Bildscan nicht lesbar), ist das kein negatives Ergebnis: an die Zeile im INITIAL-Issue ` (Automatik: zurückgestellt, <Datum>, <Grund>)` anhängen, damit sie in den Browser-Nachlauf auf Peters Gerät geht.
   - **Lektorat:** `LEKTORAT-FERTIG` mit Befundzahl als Zahl am Anfang: `LEKTORAT-FERTIG: <id> | <art> | <n> Befunde | <bericht>`. Checkbox nur bei 0 offenen Befunden setzen.
   - **Zeitende mitten im Schritt** (Initialisierung ist groß): Zwischenstand committen und auf `arbeitsbranch` pushen, Claim offen lassen, Kommentar `AUTO-ZWISCHENSTAND: <id> | <was fertig ist>`. Der nächste Lauf setzt fort.
5. **Zurückschreiben** nach der Rollendatei (`…-FERTIG`, Checkboxen); nur betroffene Zeilen ändern, bei Konflikt neu laden und erneut versuchen.
6. **Fehler im Schritt:** `<PRÄFIX>-FREI: <id> | <grund>` und im INITIAL-Issue `AUTO-FEHLER: band-<initial> | <stufe> | <grund>`, dann nächster Schritt. Nach zwei Fehlern ohne späteren Erfolg sperrt der Plan den Band, bis Peter `AUTO-FERTIG: band-<initial> | entsperrt` schreibt.

## 2a. Gesammelt mergen

Nach dem letzten Schritt (oder an der Zeitgrenze) für jeden in diesem Lauf angelegten PR:
`python3 site/automatisierung/automatik.py merge <PR> --warten 900`.
Nur dieses Skript mergt. Es prüft Ziel `buch/*`, Automatik-Branch `ghostwriter/auto/…`, keine geschützten Dateien (`approvals.yml`, `scripts/`, `templates/`, `.github/`, `schemas/`) und grünes validate, setzt den PR auf „bereit“ und mergt als Merge-Commit. Exit 0 = gemergt, 1 = bleibt offen (validate rot oder nicht fertig), 2 = abgelehnt. Offen gebliebene grüne PRs mergt der nächste Lauf (Stufe `mergen`); rote bleiben für Peter liegen und sperren den Band, bis sie erledigt sind.

## 3. Bericht

Datei `/tmp/lauf.md`, dann `python3 site/automatisierung/automatik.py protokoll /tmp/lauf.md` (Kommentar im Issue „AUTOMATIK – OpenHands-Läufe (Protokoll)“; das Skript legt es beim ersten Lauf an). Inhalt:

- Start, Ende, Zahl der Schritte: erledigt / offen gelassen / Fehler.
- Je Schritt eine Zeile: Nr., Band, Stufe, Ergebnis, PR-Nummer, gemergt ja/nein.
- **PRs offen gelassen** (validate rot, nicht fertig, abgelehnt) mit Grund.
- **Wartet auf Peter:** die Liste `nicht_automatisch` aus dem Plan, gekürzt auf Bände mit „wartet auf Peter“ oder „gesperrt“.
- Keine Quellauszüge, keine Manuskripttexte, keine Secrets.

## 4. Abbruch des ganzen Laufs

Bei Token- oder Rechteproblemen, wenn `automatik.py plan` scheitert, bei drei Schrittfehlern nacheinander oder wenn `merge` eine geschützte Datei meldet: keine weiteren Schritte, offene eigene Claims mit `…-FREI: <id> | Laufabbruch` lösen, Bericht nach Abschnitt 3 mit dem Grund oben, Ende.

## Immer

- Sparregeln: Stufe gering, gezielt lesen (Stichwort, Abschnitt, Datei), nichts doppelt laden, keine ganzen Quellen.
- Nur Peter gibt frei und schließt Abschnitte, Kapitel und Auflagen. Keine Änderung an `approvals.yml`, keine Abschnitte schließen oder öffnen (Ausnahme nach Projektregel: nur für Bildverweise).
- Nie in `main` mergen, nie Bücher nach `main`. Keine Programmdateien ändern (`scripts/`, `templates/`, `.github/`, `schemas/`).
- Quellauszüge und Arbeitsunterlagen nie ins Repo (es ist öffentlich); Fundstellen nur als Verweis nach den Rollendateien.
- Nichts erfinden: Fehlende Belege bleiben als Befund oder Nachlauf-Punkt offen.
- Programmfehler nicht selbst beheben, im Bericht unter „Offen“ eine Zeile.
