### Stufen der Grundregeln (verbindlich, #300)

Die Grundregeln oben und die Freigabepflichten (`workflow.require_…`) werden in drei Gruppen über **Stufen** gesetzt (`scripts/rules.py`; gewählte Stufe in `rules`). Eine Stufe setzt alle Werte ihrer Gruppe gemeinsam; einzelne Werte nicht von Hand ändern.

| Gruppe | Stufen (Vorgabe zuerst) | Werte |
|---|---|---|
| Faktentreue (`facts`) | **Sachbuch** `nonfiction` · Erzählung `fiction` | `hallucination_policy`, `source_policy`, `uncertainty_policy`: `strict`/`required`/`explicit` bzw. `standard`/`recommended`/`normal` |
| Kreativität und Recherche (`creativity`) | **Ausgewogen** `balanced` · Zurückhaltend `careful` · Frei `free` | `creativity`, `web_research` |
| Freigaben (`approvals`) | **Streng** `strict` · Zügig `quick` | `require_section_writing_approval` (`quick`: `false`) |

1. **Befehl `Grundregeln`:** Auswahl zeigen: `python scripts/rules.py . choice > rules.json`, dann `render_view.py . choice --spec rules.json` (Textfassung mit `--text`). Die aktuelle Stufe ist markiert.
2. **Plan zeigen:** Für jede geänderte Gruppe `python scripts/rules.py . plan <gruppe> <stufe>`: was sich ändert und ob es **lockert** (schwächer als die Programmvorgabe in `workflow.yml`, `global_ai_policy`, bzw. als eine Freigabepflicht).
3. **Verschärfen** oder zurück zur Vorgabe: ohne weitere Rückfrage `python scripts/rules.py . set <gruppe> <stufe>`, ein Commit `Grundregeln: <Gruppe> auf „<Stufe>“`.
4. **Lockern nur mit eigener Bestätigung**, wie eine Freigabe (Abschnitt „Freigaben“): Bestätigung „Grundregeln lockern“ mit dem Plan in Alltagssprache und eigener Auswahl („Lockern bestätigen“ · „Abbrechen“). Die Auswahl in Schritt 1, ein Formular oder eine freie Formulierung („passt schon“) ist **keine** Bestätigung. Erst danach `python scripts/rules.py . set <gruppe> <stufe> --confirmed --by <Benutzer>`; das Skript hängt den Eintrag `kind: rules`, `id: rules-<gruppe>`, `action: granted` an `approvals.yml` an. Commit `Grundregeln: <Gruppe> auf „<Stufe>“ gelockert`. Die Rückkehr zur Vorgabe hält `action: revoked` fest.
5. **Untergrenzen gelten immer**, auch mit Bestätigung: nichts als Tatsache erfinden, Unsicherheiten kennzeichnen, bei Rechercheaufträgen recherchieren, KI-typische Muster vermeiden, Figuren in sexuellen oder sexualisierten Szenen eindeutig erwachsen (#307), Abschnitte und Kapitel abschließen (Auflagen bauen nur auf abgeschlossenen Teilen). Wünscht der Benutzer weniger, das freundlich sagen und nicht ändern.
6. **Was die Stufen bedeuten:**
   - **Erzählung:** Erfundenes ist in der Handlung erlaubt (Figuren, Dialoge, Ereignisse). Echte Tatsachen – reale Orte, Geschichte, Medizin, Recht, Zitate, Quellen – werden weiterhin nicht erfunden und nach Möglichkeit belegt; Unsicherheiten dazu im Chat nennen, im Erzähltext nicht markieren.
   - **Zurückhaltend:** nah an Quellen und Vorgaben formulieren; Recherche bei jedem Schreibauftrag. **Frei:** mehr eigene Ideen, Bilder und Formulierungen; Fakten bleiben nach der Faktentreue-Stufe.
   - **Zügig:** Schreiben ist ohne Schreibfreigabe je Abschnitt erlaubt (Knöpfe „Schreiben erlauben/sperren“ entfallen); Abschnitt und Kapitel abschließen bleiben eigene Bestätigungen.
7. **Prüfung:** `validate_project.py` meldet Lockerungen ohne Bestätigung, unterschrittene Untergrenzen und eine Stufe in `rules`, die nicht zu den Werten passt. Die Projekteinstellungen zeigen Stufen und Abweichungen.

