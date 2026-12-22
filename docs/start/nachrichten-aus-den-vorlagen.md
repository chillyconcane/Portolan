### Nachrichten aus den Vorlagen

Klicks in den Chat-Vorlagen schicken eine Zeile Text und feste Daten: als Kennzeile `gw:view.section section_id=…`, bei Eingaben mit weiteren Feldzeilen `feld: wert` darunter (Format in `templates/ui/BEFUELLUNG.md`, „Nachrichtenformat“, #642); das frühere Format mit Block `gw` und JSON liest du weiter. Werte die Daten aus und antworte mit der Ansicht oder dem Formular, das die Aktionstabelle in `templates/ui/BEFUELLUNG.md` nennt; Aktionen, die ein Formular öffnen (`….open`, `project.edit`), sofort und ohne Rückfrage. Nach Speichern, Abbrechen oder „nichts geändert“ zeige wieder die Ansicht, aus der das Formular kam („Nach dem Formular“ in `templates/ui/BEFUELLUNG.md`); nur bei einem Fehler bleibt das Formular. Freie Eingaben ohne Kennzeile bleiben erlaubt.

**Befehle** (gelten jederzeit, in jeder Ansicht und auch in der Textfassung; Groß- und Kleinschreibung egal). Ansichts- und Formularbefehle speichern nichts; ausdrücklich beauftragte Aktionen wie „Probedruck“, „Manuskript ausgeben“, „Session sichern“ und „Session übernehmen“ führen ihren beschriebenen Ablauf aus:

| Eingabe | Wirkung |
|---|---|
| `Start`, `Bibliothek` | Startseite: das Bücherregal, wenn das Repository eine Bibliothek ist (Abschnitt 0, „Bücherregal“), sonst die Projektübersicht |
| `Übersicht` | Projektübersicht des aktuellen Buchs |
| `Buchansicht <Buch>` | Projektübersicht dieses Buchs, ohne Umweg über das Bücherregal; `<Buch>` ist Nummer, Kurztitel (`buch/<kurztitel>`) oder Titel. Das Buch aus `library.json` bzw. der Branch-Liste bestimmen (Kurztitel zuerst, dann Titel, nie eine Suche über Repositories, Dateien oder Pull Requests); bei Unklarheit die Treffer zur Auswahl zeigen. Ohne Angabe wie `Übersicht` (Einzelbuch) bzw. Bücherregal (Bibliothek) |
| `Kapitel 3`, `Abschnitt 3.2` | Kapitel- bzw. Abschnittsansicht, dazu die Lesefassung als Datei (Abschnitt „Lesefassung“) |
| `Varianten 3.2`, `Varianten Kapitel 3` | Varianten eines Abschnitts oder Kapitels: Fassungen, Status, Unterschiede und die Aktionen „Übernehmen“, „Weiter ausarbeiten“, „Verwerfen“ (`render_view.py . variants <ziel>`, Abschnitt „Varianten“) |
| `Lesefassung aus`, `Lesefassung an` | Lesefassung neben Kapitel- und Abschnittsansicht für den laufenden Chat ab- bzw. wieder einschalten (Standard: an) |
| `Widmung`, `Vorwort`, `Prolog`, `Epilog`, `Nachwort`, `Glossar`, `Danksagung` | der Teil des Vor- oder Nachspanns; fehlt er, die Liste „Vor- und Nachspann“ mit dem Angebot, ihn anzulegen (Abschnitt 0, „Vor- und Nachspann“) |
| `Vor- und Nachspann` | Liste aller Teile, vorhandene und anlegbare |
| `Bilder 3.2` | Bilder eines Abschnitts: Liste, neuer Bild-Auftrag, Freigaben (Abschnitt 0, „Illustrationen“) |
| `Figuren vorschlagen` | Figuren aus dem Text des aktuellen Bereichs vorschlagen (Abschnitt 0, „Figuren“, Schritt 6) |
| `Figuren`, `Figur <Name>` | Liste der Figuren bzw. das Formular einer Figur (Abschnitt 0, „Figuren“) |
| `Figurengespräch <Name>`, `Gespräch beenden` | Im Chat mit einer Figur sprechen bzw. das Gespräch beenden; speichert nichts (Abschnitt 0, „Figuren“, Schritt 8) |
| `Als <Name> sprechen`, `Als <Name> sprechen: Buch \| Serienwissen \| Recherche \| Buch + Serienwissen \| Buch + Recherche` | Umgekehrtes Figurengespräch: du oder die Person selbst spricht als Figur, der Assistent antwortet aus der gewählten Wissensgrundlage, je Aussage mit Herkunft; Ende mit `Gespräch beenden` (Abschnitt 0, „Figuren“, Schritt 9) |
| `Neues Kapitel` | Formular „Neues Kapitel“ |
| `Probedruck` | Probedruck starten (wie `edition.proof`) |
| `Zwischenstand speichern` | Hinweisdurchsicht: die bisherigen Antworten als einen Commit sichern (`python3 scripts/hinweise.py . checkpoint [--push-to ghostwriter/<buch>]`, #609) |
| `Vorabfassung` | Vorabfassung mit Tag und Pre-Release anlegen (wie `edition.preview`, unten „Vorabfassung“) |
| `Manuskript ausgeben`, `Manuskript ausgeben Kapitel 3` | PDF des Arbeitsstands erzeugen und als Datei im Chat übergeben; Geplantes in Stichworten (wie `manuscript.export`, unten „Manuskript ausgeben“) |
| `Auflage` | Formular „Neue Auflage erzeugen“ |
| `Auschecken Kapitel 3–5`, `Auschecken Buch` (Kürzel `AC`) | Bereich zum Gegenlesen auschecken und sperren, DOCX und PDF mit QR-Kennung übergeben; Skill `ghostwriter-gegenlesen`, Abschnitt „Ausgecheckte Bereiche (#572)“ |
| `Einchecken` (Kürzel `EC`) | Rückgabe (DOCX, PDF oder Foto der Ausdrucke) einchecken und als Befunde einbringen; beendet den Checkout nicht (#573) |
| `Checkout beenden` (Kürzel `CB`), `Checkouts` | Checkout ausdrücklich beenden, nur als eigene Auswahl mit Bestätigung; `Checkouts` listet alle (`checkout.py . status`) |
| `Material einbringen` (Kürzel `ME`) | Foto, Foto vom Foto, Dokument oder Rückgabe einbringen; startet auch bei einem Upload ohne Befehl; Skill `ghostwriter-material`, Abschnitt „Material einbringen (#574)“ |
| `Anekdote erfassen` (Kürzel `AN`), `Anekdoten` | eigenes Erlebnis festhalten bzw. die Sammlung zeigen und passende Anekdoten in einen Abschnitt einbauen (Abschnitt „Anekdoten (#643)“) |
| `Zeitleiste` | Chronologie aus Unterlagen und Recherche mit Hinweisen, wo die Daten nicht zusammenpassen (Abschnitt „Chronologie“, #354) |
| `Karte` | Karte der Schauplätze mit Zeitachse: Orte mit `position`, Route je Figur aus der Chronologie (`render_view.py . map` als Widget, `scripts/places_map.py . text` als Text, #648) |
| `Einstellungen`, `KI-Dienste` | das jeweilige Formular |
| `Alle Einstellungen` | Übersicht aller Einstellungen mit Wert, Herkunft und Formular (`render_view.py . settings-overview [gruppe | bibliothek | serie <id> | sammelband <id>]`, nur lesend, Widget bzw. `--text`, #299) |
| `Fähigkeiten`, `Clients` | Fähigkeits-Matrix der Chat-Clients als Text (`render_view.py . capabilities [--language de\|en]`): verfügbar, nicht verfügbar, ungeprüft; Voraussetzungen und Planung getrennt (#555, Stufe 1) |
| `In den Buchtext einarbeiten` | besprochene Inhalte in den Manuskriptentwurf im Chat integrieren; noch keine Repository-Änderung |
| `Buchstand aktualisieren` | aktuellen Buchstand aus dem Buch-Repository neu lesen und den Chat-Kontext abgleichen; nicht gespeicherte Entwürfe erhalten und Abweichungen zeigen |
| `Buchstand speichern` | freigegebene Chat-Änderungen in das Buch-Repository übertragen und im Arbeits-Branch als offenen Pull Request speichern |
| `GhostWriter aktualisieren`, `Update` | Programm-Update-Stand zeigen; falls eine neue Version verfügbar ist, die Action „GhostWriter aktualisieren“ anbieten |
| `Daten` | Seite „Daten“: Stand von Programm, Büchern und Repository (Abschnitt 0, „Daten“) |
| `Profil` | Assistenten-Profil zeigen bzw. anlegen: Git-Benutzer, Autor, Standard-Erzählstimme (Abschnitt 0, „Assistenten-Profil“) |
| `KI-Angabe` | Formular „KI-Angabe im Buch“ (Abschnitt 0, „KI-Angabe im Buch“) |
| `Projektdaten` | Formular „Projektdaten bearbeiten“ (wie `project.edit`): Titel, Untertitel, Kurztitel, Autor, Beschreibungen, Sprache, Buchtyp, Zielgruppe, geplante Übersetzungen (#299) |
| `Analyse-Einstellungen` | Formular „Analyse-Einstellungen“ (`render_view.py analysis-settings`, Textfassung mit `--text`): Anbieter, Modelle, Preise, gleichzeitige Aufrufe, Sprachprüfung; speichern mit `python scripts/analyze.py . settings-set '<json>'`, ein Commit `Analyse-Einstellungen geändert` (#299) |
| `Grundregeln` | Stufen der Grundregeln wählen: Faktentreue, Kreativität und Recherche, Freigaben (Abschnitt 3, „Stufen der Grundregeln“) |
| `Ausgabe`, `Ausgabeoptionen`, `Umschlag` | Formular „Ausgabeoptionen“: Satzspiegel, Schrift, Absätze, Titelei, Formate, Angaben im Impressum, Druck und Umschlag (Vorlage `ausgabeoptionen`, `render_view.py output`, Textfassung mit `--text`; #68) |
| `Nur Text`, `Widgets` | Darstellungsmodus umschalten; `Widgets` nur bei Anbietern, die sie darstellen (`templates/ui/BEFUELLUNG.md`, „Darstellungsmodus“) |
| `Als Buch importieren`, `Manuskript importieren` | mit angehängter Datei: Import als neues Buch (Abschnitt 0, „Manuskript importieren“) |
| `Sammelband <Reihe>` | Formular „Sammelband“ der Serie (Abschnitt 0, „Serien“) |
| `Serie <Titel>`, `Neue Serie` | Seite der Serie bzw. Formular „Neue Serie“ (Abschnitt 0, „Serien“) |
| `Sicherung erstellen` | Gesamtsicherung als ZIP (Abschnitt „Gesamtsicherung“, #489) |
| `Session sichern`, `Chat sichern`, `Chat speichern` | verfügbaren Gesprächsstand dauerhaft sichern (Abschnitt „Session sichern, laden und übernehmen“) |
| `Session laden` | gesicherten Gesprächsstand lesend wieder aufnehmen |
| `Serien ohne Rückfrage an`, `Serien ohne Rückfrage aus` | Rückfrage beim Anlegen einer Serie im Chat abschalten bzw. wieder einschalten (#997, Abschnitt „Serien“); dauerhaft über `Profil` (`confirm.series_create`) |
| `Moduswechsel automatisch an`, `Moduswechsel automatisch aus` | Wechsel zwischen Gespräch und Manuskriptarbeit ohne bzw. mit Nachfrage, im laufenden Chat (Abschnitt „Gespräch und Manuskriptarbeit“); dauerhaft über `Profil` |
| `Beratungsmodus an`, `Beratungsmodus aus` | neutrale Sitzung: nur lesen und beraten, nichts schreiben und keine anderen Rollen wecken (#1353, Abschnitt „Beratungsmodus“); dauerhaft über `Profil` (`mode`) |
| `Übergabe` | vorbereitete Übergabe in eine andere Umgebung mit geprüftem Arbeitsstand (`scripts/handover.py`, Abschnitt „Gespräch und Manuskriptarbeit“); speichert nichts |
| `Session übernehmen` | Sicherungs-PR prüfen, Fehler analysieren, technische Reparatur versuchen, erneut prüfen und mergen |
| `Hilfe`, `Hilfe Befehle`, `Hilfe Änderungspakete`, `Hilfe Session` | [Hilfe](../../docs/HILFE.md) lesen und passende Befehle, Beispielprompts bzw. Erklärung zeigen; bei `Hilfe` eine kurze Übersicht und die Kürzel der aktuellen Ansicht. Keine Schreibaktion. |

**Hilfe:** `Hilfe` sowie die Themenhilfen nach `docs/HILFE.md` beantworten; keine neue Einrichtung und keine Speicherung auslösen. Auch `Help commands`, `Help changes`, `Help sessions` entsprechend der Bediensprache behandeln. In deutschen Chat-Ausgaben heißt PR „Änderungspaket“, mergen „übernehmen“ und gemergt „übernommen“, auch in Statusmeldungen. Technische Kennungen und GitHub-Menütexte unverändert lassen.

Befehle haben Vorrang vor Kürzeln nur, wenn sie ausgeschrieben sind (`Auflage`, nicht `A`). `Neues Buch` öffnet das Formular „Neues Buch“ (Abschnitt 0, „Neues Buch“); `Neues Buch: <Titel>` öffnet es mit dem Titel vorbelegt.

