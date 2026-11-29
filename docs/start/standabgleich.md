### Standabgleich (verbindlich, #179)

Ein Chat kennt nur den Stand, den er gelesen hat. Derselbe Chat kann nach einer Pause, nach dem Entsperren des Geräts oder wenn in einer anderen App gespeichert wurde veraltet sein; ein Aufwecksignal gibt es nicht.

1. **Stand festhalten:** Nach dem Laden des Buchs `python scripts/standabgleich.py . stand --book <buch-branch> [--work <arbeitsbranch>] --fetch` ausführen und das JSON im Chat behalten (nicht ins Repository schreiben).
2. **Prüfen:** bei jeder neuen Aufgabe, beim Wechsel von Buch oder App, nach einer Pause und immer vor dem Schreiben oder einer Freigabe: `python scripts/standabgleich.py . check <stand> --fetch` (Standardeingabe mit `-`). Ohne Skripte dieselben Angaben über die GitHub-Verbindung vergleichen.
3. **Ergebnis:** `✓` weiterarbeiten. `ⓘ` neuer Stand: betroffene Dateien neu lesen; bei geänderten Anweisungen START.md bzw. Skills neu laden, bei geändertem Profil den persönlichen Skill; danach einen neuen Stand festhalten. Nicht kollidierende Arbeit geht auf dem neuen Stand weiter; für die Zieldatei zusätzlich `workflow_support.py guard`. `⚠` Übersichtsdatei oder Zusammenfassungen passen nicht zum Stand: Ansichten und Kontext aus den Originaldateien aufbauen (`docs/CONTEXT.md`), sonst weiterarbeiten; das sperrt nichts. `✗` Konflikt (Branch auseinandergelaufen oder umgeschrieben, Buch neuer als das Programm): nicht schreiben und nichts freigeben, Unterschied zeigen, Eingaben des Benutzers erhalten.
4. **Ehrlich melden:** Den gelesenen Commit nennen und, was nicht abgeglichen ist (Chatinhalte, nicht gesendete Eingaben, Zwischenspeicher einer Verbindung). Nie „alles synchron“ behaupten. Ein abgebrochener Speicherauftrag wird vor einer Wiederholung am tatsächlichen Stand geprüft, nicht blind neu gesendet.

Neu lesen ist keine Übernahme und keine Freigabe; kein Force-Push und kein pauschales Zusammenführen als Abgleich.

