### Plugins im Buch (#812)

Ist im Buchprofil `plugins.<name>` eingeschaltet und das Plugin eingespielt (`python scripts/plugins.py list`), gelten zusätzlich seine Befehle und Vorlagen; Plugins lockern keine Kernregeln (`docs/PLUGINS.md`).

- **Befehle:** Nach der Projektübersicht im Wiedereinstieg und bei `Hilfe` die Befehle der eingeschalteten Plugins nennen: `python scripts/plugins.py commands [--language en]` (Befehl, Kürzel, Plugin, Beschreibung; Hinweise zu doppelten Kürzeln nennen, der Kernbefehl hat Vorrang). Ein Plugin-Befehl führt den Ablauf aus der `ANLEITUNG.md` des Plugins aus (Hülle `.claude/skills/plugin-<name>/SKILL.md`).
- **Vorlagen:** Im Einstiegsdialog eines neuen Buchs (Abschnitt 1 ff.) und beim Anlegen eines Abschnitts `python scripts/plugins.py templates --for book|section` zeigen und als Auswahl anbieten; ohne Wahl bleibt der bisherige Weg. Buchvorlage: `python scripts/plugins.py apply-template <plugin>/<name>` (erst mit `--dry-run` zeigen; kopiert nach `plugins/<plugin>/`, überschreibt nie). Abschnittsvorlage: `python scripts/sections.py . add <kapitel> "<Titel>" --template <plugin>/<name>`. Vorlagen sind reine Dateien; nie ins Manuskript, in Freigaben oder ins Buchprofil schreiben.

