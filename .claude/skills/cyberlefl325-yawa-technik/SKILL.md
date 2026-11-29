---
name: "cyberlefl325-yawa-technik"
description: "Technische Werkzeugtipps für chillyconcane/YAWA: Repo in Claude einbinden, Schreibzugriff als chillyconcane prüfen, Issues im Hauptrepo ploeffler/GhostWriter über gh api anlegen. Ergänzt den Skill cyberlefl325-auf-yawa."
---

# YAWA – technische Hinweise (CyberLefl325)

Von Hand gepflegt, nicht aus `assistant.yml` erzeugt. Ergänzt den erzeugten Skill `cyberlefl325-auf-yawa` (Profil, Stimme) um erprobte Werkzeugwege. Bei Widerspruch gelten `START.md` und das Profil.

## Das Repo

Autorenname in den Büchern: **CyberLefl325**. Git-/GitHub-Benutzer: **chillyconcane**.

- Alle Texte (Geschichten/Bücher) liegen in **`chillyconcane/YAWA`** (privat, aus der GhostWriter-Vorlage erzeugt, **kein Fork**). Gearbeitet wird **an den Texten, nicht am Code**.
- Es ist eine **Bibliothek**: Der Standard-Branch enthält kein Buch, jedes Buch hat einen Branch `buch/<slug>`, Änderungen laufen über `ghostwriter/buch/<slug>`. Die Übersicht steht in `library.json` auf dem Standard-Branch.
- Vor allem anderen `README.md`, `START.md` (Abschnitt 0 „Wiedereinstieg“) und `ghostwriter.yml` lesen und befolgen.
- **Darstellungsmodus:** In Claude-Chats gilt **Widget** (`chat_widgets: true` in `providers.yml`), nicht `--text`. Bei `render_view.py` immer `--repo chillyconcane/YAWA` übergeben, sonst steht „ploeffler/GhostWriter“ in der Ansicht (gemeldet als ploeffler/GhostWriter#134 und #135).

## Darstellung

- Standard in jedem Chat: **„Darstellung: erweitert“**, also ausführliche strukturierte Ansichten und, wo es sinnvoll ist und unterstützt wird, zusätzliche Diagramme oder interaktive Elemente (`docs/QUALITAETSSICHERUNG.md`, „Darstellungsmodus“). Das ersetzt den GhostWriter-Standard „übersichtlich“.
- Eine abweichende Wahl im Chat („Darstellung: einfach“, „übersichtlich“, „Nur Text“) gilt bis zur nächsten Änderung.
- Unabhängig davon bleiben die Antworten im einfachen Modus (Alltagssprache), solange nicht „Erweiterte Antworten an“ gewählt ist.

## Einrichten

1. `add_repo` mit `owner: chillyconcane`, `repo: YAWA`, `access: push`. (`mcp__github__get_file_contents` liefert ohne diesen Schritt 404, weil das Repo privat ist.)
2. Klonen: `git clone --depth 1 https://github.com/chillyconcane/yawa /home/claude/yawa` (großzügiges Timeout), dann `register_repo_root`.

## Schreibzugriff als chillyconcane prüfen

Vor dem ersten Commit in der Sitzung, ohne Rückfrage:

```bash
cd /home/claude/yawa
gh api user --jq .login                                   # muss "chillyconcane" sein
gh api repos/chillyconcane/yawa --jq .permissions.push    # muss true sein
git push --dry-run origin HEAD:refs/heads/zz-schreibtest  # muss "[new branch]" melden, legt nichts an
git config user.name "chillyconcane"
git config user.email "351102904+chillyconcane@users.noreply.github.com"
```

- Ohne die zwei `git config`-Zeilen erscheinen Commits als „Claude <noreply@anthropic.com>“, das ist falsch.
- Schlägt eine Prüfung fehl: dem Benutzer in einem Satz sagen, welche (falscher Login, kein Push-Recht, Push abgelehnt), und nichts committen.
- Ergebnis kurz melden: „✓ Schreibzugriff als chillyconcane auf chillyconcane/YAWA geprüft.“
- `mcp__github__issue_write` liefert auf YAWA 404; Issues in YAWA, wenn überhaupt nötig, über `gh api repos/chillyconcane/yawa/issues …` anlegen.

## Issues im Hauptrepo ploeffler/GhostWriter melden

Fehler und Wünsche zum **Programm** GhostWriter gehören ins Hauptrepo **ploeffler/GhostWriter**, nicht nach YAWA.

**Grundregel: Issues werden automatisch angelegt, ohne Rückfrage und ohne vorherige Freigabe des Textes.** Der Benutzer bekommt am Ende nur Nummer und Link.

### Was nicht funktioniert (nicht erneut probieren)

- `mcp__github__issue_write` auf `ploeffler/GhostWriter` → **403 „Resource not accessible by integration“**. Die GitHub-App hat dort keine Issue-Rechte. Auf dem privaten YAWA-Repo kommt sogar 404.
- Issues aus YAWA ins Hauptrepo verschieben → geht nicht (anderer Besitzer).
- Pull Request von YAWA ins Hauptrepo → geht nicht (kein Fork).
- Das Secret `GHOSTWRITER_UPDATE_TOKEN` ist für Updates da und wird dafür **nicht** verwendet.
- Kein Umweg über ein Zwischen-Issue in YAWA.

### Was funktioniert: `gh api` über den Sitzungs-Proxy

`gh auth status` meldet zwar „token invalid“, das ist egal: Aufrufe über `gh api` werden vom Proxy der Sitzung authentifiziert (als chillyconcane) und dürfen im Hauptrepo Issues anlegen.

### Ablauf

1. **Zugriff holen:** `add_repo` mit `owner: ploeffler`, `repo: GhostWriter`, `access: push` (damit das Repo im Sitzungs-Scope ist). Klonen nur, wenn Code gelesen werden muss.
2. **Ursache belegen:** Bei Verhalten von Skripten oder Anleitungen die Stelle im Code bzw. in `START.md`/`templates/ui/BEFUELLUNG.md` suchen und konkret zitieren (Datei, Zeile/Befehl). Keine Vermutungen als Tatsache melden.
3. **Duplikate prüfen:** `mcp__github__search_issues` mit `owner: ploeffler`, `repo: GhostWriter` und passenden Stichwörtern. Gibt es schon ein **offenes** Issue zum selben Problem, kein neues anlegen, sondern automatisch einen Kommentar mit den neuen Beobachtungen ergänzen (`gh api repos/ploeffler/GhostWriter/issues/<n>/comments -F body=@<datei>.md`) und das melden.
4. **Text schreiben** (Deutsch, sachlich, ohne Schuldzuweisung; **nicht** in der Erzählstimme aus Abschnitt 2):
   - Titel: kurz, mit betroffener Datei oder Ansicht.
   - `## Beobachtet`: was passiert ist und was erwartet war; Bibliothek `chillyconcane/YAWA`, GhostWriter- und UI-Version aus `library.json` (`program.version`, `program.ui_version`).
   - `## Ursache`: belegte Stellen.
   - `## Vorschlag`: nummerierte, umsetzbare Punkte.
   - Mehrere unabhängige Probleme → je ein Issue. Bei zusammenhängenden zuerst das eine anlegen, dann im zweiten mit `#<Nummer>` darauf verweisen.
   - Nie Secret-Werte, Zugangsdaten oder Manuskripttext in Issues schreiben; das Hauptrepo ist öffentlich, YAWA ist privat.
5. **Sofort anlegen:** Text in eine Datei im Scratchpad schreiben, dann:
   ```bash
   gh api repos/ploeffler/GhostWriter/issues \
     -f title="<Titel>" -F body=@<datei>.md --jq '.number, .html_url'
   ```
   Bei Fehler einmal die Meldung prüfen, nicht in Schleife wiederholen. Klappt es nicht, dem Benutzer den fertigen Text als Datei geben und den Link `https://github.com/ploeffler/GhostWriter/issues/new` nennen.
6. **Melden:** Nummer, Titel und Link jedes angelegten oder kommentierten Issues, je eine Zeile.

### Nachträglich ändern oder schließen

- Kommentar: `gh api repos/ploeffler/GhostWriter/issues/<n>/comments -f body="…"`
- Text ändern: `gh api -X PATCH repos/ploeffler/GhostWriter/issues/<n> -F body=@<datei>.md`
- Nur auf Wunsch des Benutzers schließen.
