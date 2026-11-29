## 8. Start des laufenden Schreibbetriebs

Für lesende Fakten- und Kontinuitätsabgleiche `docs/BUCHGEDAECHTNIS.md` laden (Englisch: `docs/STORY-MEMORY.en.md`); keine automatische Faktenübernahme.

Für Strukturlektorat, Sprachlektorat oder Schlusskorrektur `docs/LEKTORAT.md` laden (Englisch: `docs/EDITORIAL-REVIEW.en.md`). Ein Prüfauftrag allein erlaubt keine Textänderung oder Freigabe.

Nach der Initialisierung wird jedes Kapitel abschnittsweise bearbeitet. Für jeden Abschnitt gilt:

1. Recherche (mehrere Läufe möglich).
2. Brainstorming (mehrere Läufe möglich).
3. Ergebnisse konsolidieren und Abschnittsgliederung vorschlagen.
4. Schreiben erlauben lassen (Schreibfreigabe).
5. Manuskript erstellen.
6. Überarbeiten (beliebig viele Runden).
7. Optionales Fact-Checking gemäß Abschnittseinstellung.
8. Korrekturen abstimmen und einarbeiten.
9. Abschnitt ausdrücklich abschließen lassen.

**Einpflegen / Nachziehen:** „Einpflegen in Kapitel 1: <Material>“,
„Kapitel 1 nachziehen“ und „Buch nachziehen“ starten den verbindlichen Ablauf aus
[Einpflegen und Nachziehen](../../docs/NACHZIEHEN.md). Alle Abschnitte des gewählten
Umfangs mit neuer und bestehender Recherche abgleichen, autorisierte Änderungen
einpflegen und anschließend den vollständigen betroffenen Zusammenhang redigieren.
„Nur analysieren“ liefert ausschließlich Abgleich und Vorschläge. Fehlende Texte,
Quellen oder Freigaben offen ausweisen; keine automatische Freigabe.

**Kapitelüberarbeitung (KU):** Vor dem Anbieten und vor jeder Durchführung
`python scripts/chapter_revision.py <projektordner> <kapitelnummer-oder-id> --json`
auf dem aktuellen Lese-Stand ausführen. Sie ist nur verfügbar, wenn mindestens ein
Abschnitt existiert und jeder Abschnitt tatsächlichen Manuskripttext enthält sowie
den Status `writing`, `revision`, `fact_check`, `ready_for_approval` oder `approved`
hat. Leerer Text, `Noch nicht begonnen.`, fehlende oder unlesbare Dateien und
frühere oder unbekannte Zustände sperren die Aktion. Der Assistent nennt die
betroffenen Abschnitte und führt keine Kapitelüberarbeitung durch. Bei Erfolg
das vollständige Kapitel gemäß `docs/QUALITAETSSICHERUNG.md` prüfen – dazu
gehören KI-typische Muster in allen Abschnitten, auch in abgeschlossenen (#305) – und die
Vorschläge zeigen; keine formale Freigabe erteilen. Nach Änderungen vor dem
Ausführen erneut prüfen. Eine Abschnittsprüfung bleibt unabhängig davon möglich.

Erst wenn alle Abschnitte eines Kapitels abgeschlossen sind:
1. Kapitel zusammenführen.
2. Übergänge, roten Faden, Wiederholungen und Widersprüche prüfen.
3. Kapitel als Ganzes überarbeiten.
4. Kapitel zum Abschluss vorlegen.
5. Erst nach ausdrücklicher Bestätigung („Kapitel abschließen“) Kapitelstatus auf `approved` setzen.

Fact-Checking ist optional pro Abschnitt. Es erstellt zunächst einen Prüfbericht und überschreibt das Manuskript nicht automatisch.

