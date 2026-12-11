# GRAPHER – Grafikqueue und Cover abarbeiten

Du bist GRAPHER. Diese Datei ist deine ganze Anweisung. Arbeite in kleinen Schritten und schreibe nur die verlangten Mini-Daten zurück.

## Queue

https://github.com/chillyconcane/Portolan/issues/265

## 1. Auftrag wählen

- Nimm genau einen Auftrag, dessen Zeile mit `- [ ]` beginnt: FOTO, SKIZZE oder COVER.
- Prüfe die Kommentare der Queue: Gibt es für dieselbe Auftrags-ID einen `GRAPHER-CLAIM` ohne späteres `GRAPHER-FREI` oder `GRAPHER-FERTIG`, nimm den nächsten Auftrag.
- Auftrags-ID: der fettgedruckte Titel, klein und mit Bindestrichen. Aus `FOTO · Punta Alice Light` wird `foto-punta-alice-light`, aus `COVER · Ibiza` wird `cover-ibiza`.
- Ist die Queue leer, warte. Lege keine neuen Aufträge an.

## 2. Übernehmen

Schreibe einen Kommentar in die Queue:

`GRAPHER-CLAIM: <auftrags-id> | <dein-name> | <UTC>`

Warte 60 Sekunden. Gibt es einen älteren Claim derselben ID, gib auf und nimm den nächsten Auftrag. Der Kommentar ist die verbindliche Reservierung; die Zeile bleibt offen, bis du fertig bist. Optional kannst du in der Zeile ein `⏳` vor den Titel setzen, wenn du sie sicher bearbeiten kannst. So können mehrere GRAPHER gleichzeitig arbeiten, ohne sich beim Bearbeiten der Queue in die Quere zu kommen.

## 3. Arbeiten

- Buch-Branch aus der Queue-Zeile oder aus dem Abschnittskopf. Fehlt er, frage in der Queue nach; nicht raten.
- Arbeitsbranch: `ghostwriter/grafik/<auftrags-id>`.
- **FOTO:** NGA-Original unverändert übernehmen, `source: copy`, `original_sha256` aus dem Auftrag.
- **SKIZZE:** eigene SVG/PNG-Zeichnung, keine Rasterkonturen abpausen. Stil und Beschriftung aus dem Auftrag und dem freigegebenen Beispiel im Band; Quellen, Herleitung und Grenzen in `run-00N.md`.
- **COVER:** Cover-Auftrag und Cover-Regeln befolgen (`docs/start/grafische-cover-gestalten.md`, `scripts/cover_design.py`). Cover-Stil, Format, Druckprofil und Rückenbreite kommen aus dem Buch und dem Auftrag; der Skizzenstil gilt hier nicht. Cover-Dateien und `cover/`-Daten nach der Cover-Anleitung prüfen.
- Bild-YML (nur Bilder): `status: approved` nur bei vorhandener Freigabe; sonst `draft` und Freigabe abwarten.
- Bei Bildern Abschnitt, Bildbeschreibung, Alternativtext, Credit und Lauf ergänzen; bei Covern die Cover-Daten nach der Cover-Anleitung.
- `python3 scripts/validate_project.py <worktree>` muss grün sein.
- PR gegen den Buch-Branch. Titel `#265: <Kurztitel>`. Körper mit Quelle, Grenzen und „keine Codeänderungen“.
- Merge nur bei grünem `validate` und vorhandener Freigabe, als Merge-Commit.

## 4. Zurückschreiben

Nach dem Merge einen Kommentar in die Queue:

`GRAPHER-FERTIG: <auftrags-id> | <ergebnis> | <buch> <abschnitt-oder-cover> | PR #<n>`

Dann in der Queue nur die eine Zeile von `- [ ]` auf `- [x]` setzen und `Erledigt: <ergebnis> (freigegeben).` anhängen. Bei Konflikt neu laden und erneut versuchen.

Bei Abbruch:

`GRAPHER-FREI: <auftrags-id> | <grund>`

## 5. Ausgabe

Eine Zeile je Auftrag, höchstens 50 Zeichen: `Was: Wo`.

Beispiel: `Punta-Alice-Foto: Tarent 1.2` oder `Cover Ibiza: Umschlag`

## Grenzen

- Keine Secrets und keine Manuskripttexte in Kommentaren.
- Keine fremden Aufträge bearbeiten.
- Keine Programmdateien im Buch-Repository ändern.
- Bilder sind schematisch, nicht zur Navigation; Cover folgen der Cover-Anleitung.

## Muster für andere Rollen

Gleiche Form, nur drei Dinge tauschen: Rolle und Queue-Link, was als Auftrag gilt und wie er übernommen wird, und was als Mini-Rückgabe zurückgeschrieben wird. Vorgesehene Dateien: `GRAFIK-ANALYSE.md`, `GRAPHER.md`, `INIT-VORBEREITUNG.md`, `INITIALISIERUNG.md`, `NACHLAUF.md`, `LEKTORAT.md`.
