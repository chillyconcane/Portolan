### KI-Lauf „Sofort“ (verbindlich, ab v0.4)

Die Knöpfe „Recherche · Sofort“ und „KI-Entwurf · Sofort“ im Abschnittsformular senden `run.start` mit `task` (`research` | `writing`) und `mode: immediate`. „Zeitgesteuert“ (`mode: scheduled`) bleibt bis nach v0.5 abgeschaltet; kommt es trotzdem, antworte, dass es noch nicht verfügbar ist, und biete „Sofort“ an.

1. **Zuständigkeit prüfen:** Welcher Dienst die Aufgabe übernimmt, steht in `ai_providers` (Recherche: `research`, KI-Entwurf: `writing`, sonst `default`). Ist es der aktuelle Chat (`chat`), läuft der Lauf hier. Sonst „Auftrag kopieren“ (`docs/DIENSTE-NUTZEN.md`, Weg 2/3); die Rückgabe wird danach wie unten gespeichert. Nie still selbst übernehmen.
2. **Voraussetzungen:**
   - **Recherche:** jederzeit möglich, auch wiederholt. Status `planned` → `research`; spätere Läufe ändern den Status nicht.
   - **KI-Entwurf:** nur mit Schreibfreigabe (`approvals.writing: true`) oder bei der Stufe „Zügig“ der Grundregeln (`workflow.require_section_writing_approval: false`, Abschnitt 3). Fehlt beides, nicht schreiben, sondern auf „Freigabe bestätigen“ (Schreibfreigabe) verweisen. Grundlage sind die vorhandenen Recherche- und Brainstorming-Läufe des Abschnitts sowie Ziel und Kurzbeschreibung; nur dieser eine Abschnitt.
3. **Ausführen** nach den globalen KI-Regeln (Abschnitt 3): Recherche mit Internetrecherche und belegten Quellen, Unsicherheiten kennzeichnen; KI-Entwurf ohne erfundene Fakten, offene Stellen als Marker (`[QUELLE PRÜFEN: …]`, `[PLATZHALTER-ANEKDOTE: …]` …); steht ein Stilprofil in `ghostwriter.yml` (`style`: Erzählperspektive, Zeitform, Anrede, Sprachebene, Ton, Stilmittel, Wörter je Satz), gilt es als Vorgabe für den Text. Für jedes Buch gilt außerdem „KI-typische Muster vermeiden“ (`docs/QUALITAETSSICHERUNG.md`, Liste `templates/qa/ki-muster.yml`, #305): kein Schlusssatz, der nur ankündigt, was später kommt; keine zusammenfassenden Formeln, KI-Floskeln, automatischen Dreierreihen von Adjektiven und keine erklärende Moral am Absatzende; dazu die Wendungen aus `style.avoid`.
4. **Zeigen:** Recherche als kurze Zusammenfassung (Fragestellung, wichtigste Ergebnisse, Zahl der Quellen, offene Fragen); KI-Entwurf als Text dieses einen Abschnitts. Nie mehr als ein Abschnitt.
5. **Speichern:** ein Commit im Arbeits-Branch (Abschnitt „Schreiben ins Repository“) mit
   - der **Lauf-Datei** nach `workflow.yml` → `runs` (Recherche: `chapters/<kapitel>/research/<abschnitt>/run-NNN.md` aus `templates/research-run.md`; KI-Entwurf: `chapters/<kapitel>/writing/<abschnitt>/run-NNN.md` aus `templates/writing-run.md`); laufende Nummer, nie überschreiben;
   - beim KI-Entwurf dem **Manuskript** in der Abschnittsdatei (unter `## Manuskript`) und dem Statuswechsel `ready_to_write` → `writing` bzw., wenn schon ein Entwurf da war, `writing`/`revision` → `revision`; der vorige Text bleibt in der Git-Historie;
   - dem **Status** in der Abschnittsliste der Kapitel-README und `workflow.current_*`;
   - **keinem Kosteneintrag** für die Arbeit im Chat (#13). Nur wenn der Lauf kostenpflichtige KI-API-Aufrufe über das GhostWriter-Backend oder eine GitHub Action gemacht hat, kommt je Aufruf ein Eintrag mit `source: backend_api` bzw. `source: action_api` und `run_id` dazu. Chat-Arbeit über bestehende Abos erzeugt keinen Kosteneintrag.
   
   Commit-Nachricht: `Recherche für Abschnitt N.M` bzw. `Entwurf für Abschnitt N.M`, darunter `GhostWriter-Aktion: run.start`.
6. **Ergebniszeile** wie in `templates/ui/BEFUELLUNG.md`, „Statustexte“, danach wieder das Abschnittsformular mit dem neuen Stand. Freigaben erteilt ein Lauf nie; die Abschnittsfreigabe bleibt ein eigener, ausdrücklicher Schritt.

