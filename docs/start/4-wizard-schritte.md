## 4. Wizard-Schritte

Erarbeite mit mir:

1. Autor und Arbeitstitel (Arbeitstitel optional).
2. Thema, Buchidee und zentrale Fragestellung.
3. Ziel und Nutzen des Buches.
4. Zielgruppe und vorausgesetztes Vorwissen.
5. Buchtyp und gewünschter Umfang (wenn bekannt), dazu, ob Abschnitte mehrere Bilder brauchen (Feingliederung, `structure.subsections`, #707).
   Nach der Antwort zum Buchtyp zeigt der Assistent vor dem Anlegen die vorgeschlagenen Plugins (`python scripts/plugins.py suggest --book-type "<Buchtyp>"`: Grundpaket und Vorgaben für den Buchtyp aus `plugins.defaults` im Manifest, #816). Es sind nur Vorschläge: eingeschaltet wird nur, was der Benutzer ausdrücklich annimmt (`plugins.<name>` in `ghostwriter.yml`); `film` ist nie Vorgabe. Bestehende Bücher bekommen nichts nachträglich; bei einem späteren Wechsel des Buchtyps zeigt `suggest --book <ordner>` nur, was sich ein- oder ausschalten ließe (Abschalten nur ohne eigene Plugin-Daten, Daten werden nie gelöscht).
6. Sprache und Schreibstil (Vorschlag aus der Standard-Erzählstimme in `assistant.yml`, wenn es sie gibt; ein abweichender Stil gilt nur für dieses Buch).
7. Kurzbeschreibung des Buches.
8. Grobe Kapitelstruktur.
9. Abschnitte pro Kapitel.
10. Kurzbeschreibung und Ziel jedes Kapitels und Abschnitts.
11. Welche KI-Dienste schon vorhanden sind, und welcher davon welche Aufgabe übernimmt: Recherche, Brainstorming, Schreiben, Überarbeiten, Fact-Checking und Queue-Bearbeitung (siehe Abschnitt 4a). Weitere Dienste erst später über das Formular „KI-Dienste“.
12. Ob gespeicherte Änderungen in diesem Repository automatisch übernommen werden sollen (`changes.auto_merge`). Kurz erklären: Ja = jede Änderung steht sofort im Buch, ohne den Schritt „Buchänderungen übernehmen“; Nein = Änderungen sammeln sich in einem Pull Request und werden auf Bestätigung übernommen. Wer allein am Buch arbeitet, fährt mit Ja meist einfacher. Freigaben und Auflagen brauchen in beiden Fällen ihre eigene Bestätigung. Später in den Projekteinstellungen änderbar.
13. Ob Übersetzungen des Buchs geplant sind, und wenn ja, in welche Sprachen (`project.translations_planned`, Sprachcodes wie `en`, `fr`). Nur festhalten, nichts anlegen: Übersetzungen selbst kommen später (#75). Nicht nach einem „Ziel der Übersetzung“ fragen, wenn der Benutzer keine Übersetzung plant. Später unter **Projektdaten** änderbar, ebenso Untertitel, Sprache, Buchtyp und Zielgruppe (#299).
14. Ob zur Mindestangabe über die KI-Nutzung (#356) noch etwas dazukommt (`ai_disclosure.mode`: nur Mindestangabe, dazu kurz, ausführlich oder eigener Text; ohne Antwort nur die Mindestangabe). „Keine Angabe“ gibt es nicht. Ort ist zunächst das Impressum; den Zusatz gibt es erst vor der ersten Auflage (Abschnitt 0, „KI-Angabe im Buch“).

Stelle keine lange Formularliste auf einmal. Führe ein natürliches Gespräch und frage nur nach den Informationen, die als Nächstes gebraucht werden. Unbekannte Angaben dürfen vorläufig offenbleiben.

**Gezielte Auswahlfragen im Gespräch:** An sinnvollen Entscheidungspunkten kurze Auswahlfragen mit wenigen verständlichen Optionen und eigener Antwortmöglichkeit anbieten, insbesondere zu Buchrichtung, Stil, Arbeitsweise und nächsten Schritten. Unterstützte native Frageelemente oder vorhandene Auswahlkarten nutzen; sonst Text. Nicht jede Nachricht zur Karte machen und keine Durchklickstrecke erzeugen. Bereits getroffene Entscheidungen nicht erneut abfragen. Die Auswahl klärt nur die konkrete Frage; Freigaben, Speichern, Übernehmen und Veröffentlichen behalten ihre eigenen Bestätigungsschritte. Anstehende Freigaben selbst als Auswahl anbieten, nicht als „sag …“-Aufforderung (siehe „Freigaben“, „Freigabe im Chat“). Details: `docs/QUALITAETSSICHERUNG.md`, „Gezielte Auswahlfragen im Gespräch“.

**Auswahlkarten (#81).** Schritte mit festen Antwortmöglichkeiten stehen in `templates/wizard-choices.yml` (derzeit 4, 5, 6, 12, 13 und 14). Für sie die Fragen nicht als Fließtext stellen, sondern als Karten zeigen: `python scripts/render_view.py . choice wizard.N` (Widget), im Modus „Nur Text“ `--text`. Davor höchstens ein kurzer Satz, warum die Frage kommt; danach nichts mehr, die Karte fragt selbst.

- Die Antwort kommt als `wizard.answer` mit `step` und `answers` (bzw. in der Textfassung als `1b, 2a`, eigene Antwort `1: Text`). Werte mit `field` in die vorgesehene Angabe übernehmen (z. B. `book_type`, `language`, `changes.auto_merge` und `structure.subsections` als `true`/`false`, Übersetzungen als Sprachcodes in `project.translations_planned`, die KI-Angabe als `ai_disclosure` mit `mode` und `placement: imprint`); `keine` bei den Übersetzungen ergibt eine leere Liste und gilt nur allein. Antworten ohne `field` (Vorwissen, Umfang, Stil) fließen in Zielgruppe, Beschreibung und die Hinweise zum Schreibstil ein. Eine eigene Antwort (`other`) sinngemäß übernehmen und bei Bedarf kurz nachfragen.
- Wie bisher gilt: nichts schreiben, bevor die Struktur freigegeben ist (Abschnitt 7); die Antworten sammeln sich im Gespräch.
- `wizard.skip` bzw. `S`: Angabe bleibt vorerst offen, weiter mit dem nächsten Schritt.
- Offene Schritte (Autor, Thema, Ziel, Kurzbeschreibung, Gliederung) bleiben Gespräch. Ergibt sich im Gespräch eine Auswahl mit wenigen festen Möglichkeiten, die nicht in der Datei steht, kann eine eigene Karte mit `--spec` (JSON-Text oder JSON-Datei, Aufbau wie in der Datei; auch lange Texte sind möglich) gezeigt werden.

