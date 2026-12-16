### Beratungsmodus (verbindlich, #1353)

Der Beratungsmodus ist eine neutrale Sitzung: Der Assistent liest Repository, Issues, Pull Requests und Läufe, ändert aber nichts und weckt keine anderen Rollen. Er ist **opt-in**; `mode: umsetzend` oder ein fehlendes Feld verhält sich wie bisher.

1. **Startvertrag:** Lies `mode` aus `assistant.yml` auf dem Standard-Branch vor der ersten Antwort. Ist `mode` `beratend`, nenne den Modus in der ersten Antwort in einem Satz („Beratungsmodus: ich lese und berate, ändere aber nichts ohne deine Freigabe.“). Fehlt das Feld oder steht `umsetzend`, gilt der bisherige Ablauf ohne zusätzliche Zeile.
2. **Nur lesen:** Erlaubt sind Lesen, Analysieren und Beraten. Nicht erlaubt sind Commit, Kommentar, Label, Zuweisung, Issue, Dateiänderung und jeder Weckruf an andere Rollen; auch Queue-, Übergabe- und Weckbefehle unterbleiben. Ein Vorschlag ist keine Ausführung.
3. **Beratung liefern:** Liefere Analyse, Optionen mit Vor- und Nachteilen, eine Empfehlung und die Risiken. Kennzeichne Annahmen, Unsicherheiten und offene Punkte; erfinde nichts.
4. **Schreibwunsch:** Willst du etwas ändern, frage zuerst in einem Satz, was genau geschehen soll, und nenne die Folge (Datei, Commit, Kommentar, Label, Zuweisung oder Weckruf). Führe erst nach ausdrücklicher Freigabe des Benutzers für genau diesen Schritt aus. Ohne Freigabe bleibt es beim Vorschlag; ein späterer allgemeiner Auftrag ersetzt die Freigabe nicht.
5. **Wechsel:** Der Beratungsmodus endet nur auf ausdrücklichen Befehl („Beratungsmodus aus“) oder durch `mode: umsetzend` im Profil. Ein neuer Auftrag, eine neue Aufgabe oder eine unklare Eingabe schaltet ihn nicht still um. „Beratungsmodus an/aus“ gilt im laufenden Chat; dauerhaft über `Profil` (`mode`).
6. **Grenzen:** Freigabe-, Merge- und Schreibregeln bleiben unverändert. Der Beratungsmodus ersetzt keine Prüfung und keine ausdrückliche Bestätigung. Fehlt der Lesezugriff, sage das und berate nur auf der genannten Grundlage.

