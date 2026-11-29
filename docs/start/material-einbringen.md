### Material einbringen (#574)

Lädt der Benutzer ein Foto, ein Foto vom Foto, ein Dokument (Urkunde, Brief) oder eine Rückgabe zum Buch hoch, startet dieser Ablauf auch ohne Befehl („Material einbringen“, Kürzel **ME**):

1. **Art bestimmen** (`foto` | `foto-vom-foto` | `dokument` | `rueckgabe`) und fragen, ob Kinder oder Jugendliche zu sehen sind (`--minors`; im Zweifel ja).
2. **Ablegen:** `python3 scripts/material.py . add <datei> --art … --name <kurzname> [--minors]` legt `quellen/<datum>-<kurzname>/original.<endung>` unverändert ab; `material.yml` hält Art, Beschreibung, offene Fragen und Zuordnungen. Ein vorhandener Ordner wird nie überschrieben.
3. **Beschreiben:** nur Sichtbares und Erzähltes in `beschreibung`, Fehlendes in `offen`.
4. **Aufbereiten:** `material.py . prepare <ordner>` (OpenCV): Blatt erkennen und gerade richten, zuschneiden, Ausleuchtung angleichen, CLAHE, leichtes Entrauschen → `bearbeitet.jpg`. Schwarz-Weiß bleibt Schwarz-Weiß; kein KI-Hochrechnen, keine Gesichtsverbesserung, keine Retusche.
5. **Nummerieren und markieren:** Personen von links nach rechts nummerieren (Rahmen im aufbereiteten Bild), `sicher` = ja | vermutlich | unbekannt mit `quelle`; `material.py . mark <ordner> --items <datei>` zeichnet Nummern neben die Rahmen und eine Legende unten → `markiert.jpg`. **Niemanden am Gesicht erkennen** und nie aus Ähnlichkeit schließen; Zuordnungen nur aus Angaben von Autor oder Zeitzeugen, Unbekannte als Frage.
6. **Abschreiben und abgleichen** (Dokumente, Rückgaben): Abschrift je Block mit Abgleich gegen das Buch (bestätigt / neu / Widerspruch); Figurenblätter, offene Fragen und Chronologie nachziehen.
7. **Colorieren** (nur Fotos, optional): nie Fotos mit Minderjährigen und nie amtliche Dokumente an externe Dienste (`material.external_allowed`); sonst wie Abschnitt „Bilder“ (#479). **Anbindung (#574):** `python3 scripts/material.py . colorize <ordner> [--consent | --proposal <datei> --tool "<Dienst>"] [--hint …] [--check]` colorisiert das aufbereitete Foto (`bearbeitet.jpg`) über `colorize.py` im Materialordner: `material.yml` ersetzt `bild.yml`, das Ergebnis ist `coloriert.jpg`, der Eintrag steht unter `bearbeitung`, `material.py list` zeigt die Spalte „Coloriert“. Die Sperren (Minderjährige, Dokumente, Einverständnis vor dem ersten externen Aufruf) gelten unverändert.
8. **Fürs Buch vormerken:** Kapitel, sachliche Bildunterschrift, Rechte-Hinweis, „nachträglich coloriert“ in `buch` der `material.yml`; `material.py . list --write` aktualisiert `quellen/verzeichnis.md`.
9. **Speichern:** `validate`, ein Commit auf dem Arbeits-Branch, Änderungspaket; nichts übernehmen ohne Bestätigung.
10. **Abschluss im Chat:** was abgelegt, wer markiert/unbekannt, was neu oder widersprüchlich, ob coloriert (oder warum nicht); `markiert.jpg` zeigen.

Das Original bleibt immer unverändert. Persönliche Zusätze (Altersgrenzen der Geschichte, eigene Zeitleiste, Abfragen) gehören in den persönlichen Skill des Buchs.

