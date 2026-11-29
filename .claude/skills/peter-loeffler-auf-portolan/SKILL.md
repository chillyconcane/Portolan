---
name: peter-loeffler-auf-portolan
description: Peter Löffler auf Portolan: Arbeit an der GhostWriter-Bibliothek chillyconcane/Portolan – Repo einrichten, Schreibzugriff als ploeffler prüfen, Texte in der Standard-Erzählstimme schreiben, Fehler oder Wünsche als Issue im Hauptrepo ploeffler/GhostWriter melden.
---

# Peter Löffler auf Portolan

Erzeugt aus `assistant.yml` mit `python scripts/assistant.py . skill` (#136). Nicht von Hand ändern: Änderungen gehören ins Profil (Befehl `Profil`), danach wird diese Datei neu erzeugt. Eigenes (etwa erprobte Werkzeugwege) gehört in den Bereich „Eigene Ergänzungen“ am Ende; er bleibt beim Neuerzeugen erhalten. Den allgemeinen Ablauf beschreibt der Skill `ghostwriter` (Einrichten, Schreibzugriff, Issues melden); dies hier sind nur die Angaben für dieses Repository. Dieser Skill hängt von Benutzer und Repository ab und lebt nur hier im Repository: nicht als Skill im Claude-Konto anlegen. Ist dort ein gleichnamiger Skill gelistet, gilt diese Fassung.

## Repository

- Repository: `chillyconcane/Portolan` (Bibliothek); bei jedem Aufruf von `scripts/render_view.py` `--repo chillyconcane/Portolan` mitgeben.
- Schreibzugriff prüfen, ohne etwas zu ändern: `gh api repos/chillyconcane/Portolan --jq .permissions.push`, mit Klon `git push --dry-run origin HEAD`.
- Git-Benutzer für Commits: `git config user.name "ploeffler"` und `git config user.email "2221521+ploeffler@users.noreply.github.com"` im Klon, damit Commits dem Benutzer zugeordnet sind.
- Darstellungsmodus: „Darstellung: übersichtlich“ ist der Standard dieses Repositorys, in jedem neuen Chat; eine Wahl im Chat geht für diesen Chat vor. In Claude Widgets (ohne `--text`), außer bei „Nur Text“.
- Antwortmodus: einfacher Modus als Standard dieses Repositorys; „Erweiterte Antworten an/aus“ im Chat geht vor.

## Autor und Stimme

- Autor: Peter Löffler (Vorbelegung bei „Neues Buch“; je Buch gilt `project.author`).

Standard-Erzählstimme:

> Dritte Person, Imperfekt, sachlicher Ton mit leichter Spitze über menschliche Unzulänglichkeiten. Seefahrtsbegriffe fachlich korrekt verwenden.

- Erzählperspektive: dritte Person
- Zeitform: Imperfekt
- Sprachebene: sachlich
- Ton:
  - leichte Spitze über menschliche Unzulänglichkeiten
- Stilmittel:
  - fachlich korrekte Seefahrtsbegriffe

Vorrang: Vorgaben im Abschnitt, dann das Stilprofil des Buchs (`style` in dessen `ghostwriter.yml`), dann diese Standard-Erzählstimme.

## Fehler und Wünsche

Fehler und Wünsche zum Programm ohne Rückfrage als Issue im Hauptrepo `ploeffler/GhostWriter` melden und dem Benutzer Nummer und Link nennen; der Ablauf (Duplikate, Gliederung **Beobachtet** / **Ursache** / **Vorschlag**, Werkzeugweg über `gh api`) steht in `START.md`, „Programmfehler melden“. Im Issue das Repository `chillyconcane/Portolan` nennen. Keine Manuskripttexte, keine Secrets.

## Eigene Ergänzungen

<!-- Eigene Ergänzungen: bleiben beim Neuerzeugen erhalten (#330) -->
<!-- Ende eigene Ergänzungen -->
