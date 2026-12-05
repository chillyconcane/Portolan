# Rechercheanweisung: nicht-optischer Quellenabgleich

Stand 05.12.2026. Gilt für jeden Recherche- und Prüfauftrag an einem Portolan-Band, der die NGA-Handbücher nutzt. Peter hat entschieden: Der nicht-optische Weg wird verwendet.

## Ablauf je Band

1. Werkzeuge aus den Projektdateien (`quellenabgleich-test/werkzeuge/`) verwenden (`sh lauf.sh <pdf-ordner> <band-checkout> "<Bandname>" [bilderordner]`). Voraussetzungen: python3, pymupdf, pyyaml, poppler-utils. Laufzeit wenige Sekunden je Band.
2. Gelesen werden nur die Textebene und die eingebetteten Bildobjekte der PDFs (Seite, Position, Bildunterschrift, SHA-256). Bilder werden nicht angesehen; OCR nur für gerasterte Pläne, und dort nicht für Tiefen.
3. Bericht von Hand durchgehen. Zahlen, Wind, UKW-Kanäle, Daten, Zitate und Namen sind belastbar. Die Stufe „prüfen“ bei Warnhinweisen trifft nur in gut der Hälfte der Fälle: als Leseliste behandeln, nicht als Befund. Beschreibende Aussagen über die Belegtabelle (`-belege.md`) gegenlesen.
4. Ergebnisse ins Buch nur als Entwurfs-PR gegen den Buchbranch, mit „keine Codeänderungen“ in der Beschreibung.

## Regeln

- **Quellen:** Pub. 131 (2025), Pub. 132 (2020) und die List of Lights Pub. 113 sind eine Quelle unter mehreren, nicht die einzige. Immer Quelle, Ausgabe, Abschnitt und Seite nennen.
- **Veraltete Angaben:** Gebühren, Regeln und Kontakte sind in den Pubs oft veraltet; gegen aktuelle amtliche Quellen prüfen.
- **Feuer:** Für Leuchtfeuer gilt die List of Lights. Vorhanden ist nur die Ausgabe 2011; diese Lücke immer benennen.
- **Orte:** Orte je Abschnitt in `story/places.yml`. Koordinaten nie raten: nur aus Quelltext (`source: text`), Feuerliste ±0,2 sm, Minutenangaben im Segelhandbuch ±1 sm. Keine Positionen für Inseln und Regionen. Bei gleichnamigen Orten (z. B. zwei Cap Blanch) den Eintrag prüfen, bevor etwas ergänzt wird.
- **Recherche-Block:** Befunde datiert im Recherche-Block des Abschnitts festhalten. Den Manuskripttext dabei nicht ändern.
- **Grafiken:** FOTO und SKIZZE aus den Pubs unverändert sichern, byte-gleich mit dem Bildobjekt der PDF, mit Seite, Abschnitt und SHA-256 in `fundstellen.json`. Keine neu kodierten oder zugeschnittenen Fassungen als Original ablegen. Grafikaufträge gehören in Issue #265.
- **Redaktion:** Offene Befunde (fehlende Warnhinweise, nicht verwendete Quellabschnitte, zu prüfende Fakten, Namensformen) gehören in die Redaktionsqueue #556, neue Einträge über das Formular „Redaktioneller Befund“ (Label `redaktion`).
- **Nutzungsrechte:** Pub. 131/132 sind gemeinfrei. APB- und Cagliari-Pläne nicht hochladen.
- **Öffentliches Repo:** Keine Manuskripttexte, Personen- oder Kontaktdaten in Issues und Commit-Nachrichten. Berichte und Werkzeuge bleiben in den Projektdateien.
- **Freigaben:** Keine Abschnitts-, Bild- oder Auflagenfreigabe und kein Merge ohne Peters ausdrückliche Freigabe. Buch-PRs gibt Peter erst nach der Redaktion frei.

## Bekannte Grenzen

- Pub. 132 und griechische Namensformen sind angebunden, aber an einem griechischen Band noch nicht erprobt. Neue Namensformen in `quellenabgleich-test/werkzeuge/namensformen.json` (Projektdateien) ergänzen.
- Bei rund einem Viertel der Feuer ist die Bauwerkshöhe in der Feuerliste nicht lesbar.
- Die Abschnittszuordnung von Grafiken ist eine Schätzung über die Seite.

## Nachweis

Machbarkeitstest und Feinschliff: Claude Doc „Nicht-optischer Quellenabgleich – Machbarkeitstest“. Fehlertest Elba: 8 von 8 eingebaute Fehler gefunden. Werkzeuge, Berichte und Fehlertest liegen in den Projektdateien unter `quellenabgleich-test/`, nicht im Repository.
