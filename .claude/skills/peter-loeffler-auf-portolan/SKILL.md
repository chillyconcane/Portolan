---
name: peter-loeffler-auf-portolan
description: Peter Löffler auf Portolan: Arbeit an der GhostWriter-Bibliothek chillyconcane/Portolan – Repo einrichten, Schreibzugriff als chillyconcane prüfen, Texte in der Standard-Erzählstimme schreiben, Fehler oder Wünsche als Issue im Hauptrepo ploeffler/GhostWriter melden.
---

# Peter Löffler auf Portolan

Erzeugt aus `assistant.yml` mit `python scripts/assistant.py . skill` (#136). Nicht von Hand ändern: Änderungen gehören ins Profil (Befehl `Profil`), danach wird diese Datei neu erzeugt. Eigenes (etwa erprobte Werkzeugwege) gehört in den Bereich „Eigene Ergänzungen“ am Ende; er bleibt beim Neuerzeugen erhalten. Den allgemeinen Ablauf beschreibt der Skill `ghostwriter` (Einrichten, Schreibzugriff, Issues melden); dies hier sind nur die Angaben für dieses Repository. Dieser Skill hängt von Benutzer und Repository ab und lebt nur hier im Repository: nicht als Skill im Claude-Konto anlegen. Ist dort ein gleichnamiger Skill gelistet, gilt diese Fassung.

## Repository

- Repository: `chillyconcane/Portolan` (Bibliothek); bei jedem Aufruf von `scripts/render_view.py` `--repo chillyconcane/Portolan` mitgeben.
- Schreibzugriff prüfen, ohne etwas zu ändern: `gh api repos/chillyconcane/Portolan --jq .permissions.push`, mit Klon `git push --dry-run origin HEAD`.
- Git-Benutzer: noch nicht im Profil; beim ersten Commit den GitHub-Login des Benutzers vorschlagen und fragen.
- Darstellungsmodus: „Darstellung: erweitert“ ist der Standard dieses Repositorys, in jedem neuen Chat; eine Wahl im Chat geht für diesen Chat vor. In Claude Widgets (ohne `--text`), außer bei „Nur Text“.
- Antwortmodus: einfacher Modus als Standard dieses Repositorys; „Erweiterte Antworten an/aus“ im Chat geht vor.
- Antwortstil „Kurz und klar“ (#698, #921) ist der Standard dieses Repositorys: den Skill `ghostwriter-kurz-und-klar` vor der ersten Antwort laden und jede Chat-Antwort vor dem Senden daran messen (Ergebnis zuerst, höchstens fünf Punkte, eine Frage); „Kurz und klar an/aus“ im Chat geht vor. Er regelt die Form, der Antwortmodus die Detailtiefe; Fehler, Risiken, Kosten und Freigaben fallen nie weg.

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
## Startroutine (für jeden Assistenten und jedes Konto)

Gilt für Claude, ChatGPT und andere Assistenten sowie für alle, die an Portolan arbeiten. Sie nennt Handlungen, keine Werkzeugnamen: jeder Assistent nimmt, was er tatsächlich hat. Der Hinweis „Git-Benutzer: noch nicht im Profil … fragen“ oben gilt hier nicht; es gilt Schritt 4.

Bei jedem Chatbeginn, vor der ersten Antwort, in dieser Reihenfolge:

1. Repo `chillyconcane/Portolan` einbinden, zuerst nur lesend. Fehlt ein lokaler Klon, klonen (das Repo ist öffentlich).
2. Diesen Skill laden, also `.claude/skills/peter-loeffler-auf-portolan/SKILL.md`. Ist er im Konto gelistet, gilt trotzdem die Fassung im Repo.
3. `START.md` und `ghostwriter.yml` befolgen (Abschnitt 0, Wiedereinstieg). Portolan ist eine Bibliothek: Auf `main` liegt kein Buch, Bücher liegen auf `buch/<slug>`, Änderungen laufen über `ghostwriter/buch/<slug>`. Das Buch aus `library.json` bestimmen, nie eines raten.
4. Schreibrecht erst vor dem ersten Speichern holen. Verlangt die Umgebung es, das Repo mit Schreibzugriff einbinden. Dann ohne Rückfrage nur prüfen: `gh api repos/chillyconcane/Portolan --jq .permissions.push` muss `true` sein, und `git push --dry-run origin HEAD:refs/heads/zz-schreibtest` muss `[new branch]` melden. Den Git-Benutzer nicht festlegen: den vorhandenen Eintrag im Klon (`git config user.name` und `user.email`) beibehalten, sonst den des angemeldeten Kontos nehmen. Nie als Assistent („Claude“, „ChatGPT“) committen. Schlägt eine Prüfung fehl, in einem Satz sagen welche, und nichts committen. Fehlt der Schreibzugriff ganz, die fertigen Dateiinhalte mit Zielpfad ausgeben.
5. Erst dann antworten. Kurz melden, welche Skills und Anleitungen geladen sind, und „✓ Schreibzugriff auf chillyconcane/Portolan geprüft“.

Dauerhaft:

- Ansichten mit `scripts/render_view.py` immer mit `--repo chillyconcane/Portolan` erzeugen. Immer die erweiterte Darstellung zeigen, Ausgaben vollständig und ungekürzt, mit Widgets wenn der Client sie kann, sonst als Text oder native Chat-Elemente. Nichts vortäuschen.
- Entscheidungen einzeln vorlegen, nie als Liste. Nach der Antwort mit `hinweise.py decide` speichern.
- Quellen im Google Drive unter Privat/Segeln: NGA Pub. 131, Pub. 132, Pub. 140 und List of Lights. Maßgeblich für Dateinamen, Ausgaben, Berichtigungsstände und die Auswahl der neueren vorhandenen Fassung ist `research/quellen/quellen.yml` auf dem Bibliotheks-Standard-Branch, erläutert in `research/quellen/README.md`. Historische Einträge nicht als heutige Ausgabe behandeln. Sie dienen zum Recherchieren und Einarbeiten ins Buch und sind eine Quelle unter mehreren. Immer Quelle und Stand nennen.
- Das Repo bleibt öffentlich: keine Secrets, keine privaten Daten und keine Manuskripttexte in Issues oder Commit-Nachrichten.
- Programmfehler und Wünsche ungefragt als Issue im Hauptrepo `ploeffler/GhostWriter` melden (Ablauf in `START.md`, „Programmfehler melden“); Portolan als Bibliothek nennen, Nummer und Link angeben.
- Fachanleitungen (Lektorat, Buchgedächtnis, Material, Gegenlesen, Figurenbild, Anekdoten) bei Bedarf aus `.claude/skills/` bzw. `docs/` lesen.

- Bibliotheksweite Bezeichnung der Quellenlisten und des erzeugten Quellenverzeichnisses: **„Für die Recherche verwendete Quellen“**. Dies gilt für alle Bände und neu angelegte Abschnitte. Interne Quellenkennungen und Belege bleiben unverändert.

- Verbindlicher visueller Portolan-Stil für Website, Gebietsskizzen und Bandcover: `site/PORTOLAN-STYLE.md` auf dem Bibliotheks-Standard-Branch laden. Für vollständige Umschläge zusätzlich `site/COVERREGELWERK.md` laden (Vorderseite, Rücken, Rückseite und Referenzen). Für die Vorderseite gilt die bestätigte zweite Balearen-Fassung: linksbündiger Satzspiegel, Graphittitel, Ultramarin/Himbeerrot, warmes separates Skizzenfeld. Die Bandbilder dürfen ihre eigene warme Farbpalette behalten. Produktionsaufträge: Issue #265.

- Verbindliche redaktionelle Portolan-Regeln vor jeder Recherche-, Schreib-, Prüf- oder Veröffentlichungsaufgabe vom Bibliotheks-Standard-Branch laden: [Auswahl und Einstieg](../../../site/PORTOLAN-REDAKTIONSREGELN.md), danach das passende vollständige Regelwerk für Revierübersichten oder regionale Revierbände. Historische Regelkopien im Buchbranch ersetzen die zentrale Fassung nicht. Bei Quellenabgleichen zusätzlich `site/RECHERCHEANWEISUNG.md` beachten. Die zentrale [Forum-/Quellenqueue #1083](https://github.com/chillyconcane/Portolan/issues/1083) bereits während der Initialrecherche für geeignete Beobachtungsbereiche ergänzen; Zeitsteuerung ist noch nicht eingerichtet.

<!-- Ende eigene Ergänzungen -->
