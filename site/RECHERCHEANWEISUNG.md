# Rechercheanweisung: Abgleichslauf

Stand 05.12.2026. Gilt für jeden Recherche-, Abgleichs- und Prüflauf an Portolan-Bänden. Peter hat entschieden: Der nicht-optische Weg wird verwendet; die Regeln unten hat Peter am 05.12.2026 festgelegt.

**Start:** Ein Lauf liest zuerst den Stand und schlägt einen Wellenplan vor. Ausgeführt wird erst nach Peters „start“.

## Umfang und Ablauf

1. **Umfang:** Jeder Abschnitt in allen Bänden, ausgenommen Serien mit „XX-“ am Titelanfang. Bände vor dem Start frisch aus `library.json` zählen; PR-Stände, #265 und #556 neu lesen.
2. **In den Quellen finden:** Jeden Abschnitt in den Quellen finden, über die Daten der PDFs (Textebene und eingebettete Bildobjekte), nicht optisch. Werkzeuge aus den Projektdateien `quellenabgleich-test/werkzeuge/`: `sh lauf.sh <pdf-ordner> <band-checkout> "<Bandname>" [bilderordner]` (Voraussetzungen: python3, pymupdf, pyyaml, poppler-utils). Seitenzahlen mit `seiten.py` aus der Kopfzeile lesen; Bände ohne Zitate mit `zuordnung.py --seiten=…` zuordnen (Anleitung `LIESMICH-zitate.md`).
3. **Einpflegen:** Die Beschreibungen aus den Quellen ziehen, gegen die anderen Quellen prüfen und in den Buchtext des jeweiligen Abschnitts einpflegen. Erzählstimme aus `assistant.yml`, KI-typische Muster meiden, nichts erfinden.
4. **Geschlossene Kapitel und Abschnitte** dürfen dafür geöffnet werden.
5. **Wellen:** 3 bis 5 Bände je Welle, je Band ein Thread und ein Entwurfs-PR gegen den Buchbranch. Parallele Threads sind erlaubt. Bei einem Abbruch den Stand festhalten.
6. **Bericht von Hand durchgehen:** Zahlen, Wind, UKW-Kanäle, Daten, Zitate und Namen sind belastbar. Die Stufe „prüfen“ bei Warnhinweisen trifft nur in gut der Hälfte der Fälle: Leseliste, kein Befund. Beschreibende Aussagen über die Belegtabelle (`-belege.md`) gegenlesen.

## Quellen und Abgleich

7. **Hauptquellen:** NGA Pub. 131 (19. Aufl. 2025), Pub. 132 (16. Aufl. 2020, Stand 2024) und List of Lights Pub. 113. Sie sind eine Quelle unter mehreren, nicht die einzige.
8. **Zweitquellen je Abschnitt:** Zusätzlich mindestens eine amtliche und eine ergänzende Quelle prüfen (Rangfolge in `research/quellen/quellen.yml`: primary, official, supplementary; Werkzeuge wie OpenSeaMap unter `research/werkzeuge/`). „Vollständig geprüft“ heißt ein Abschnitt erst, wenn alle diese Quellen durch sind.
9. **Veränderliche Angaben:** Gebühren, Regeln, Kontakte, Funkkanäle und Schutzgebiete wirklich gegen aktuelle amtliche Stellen prüfen, nicht nur als offen vermerken.
10. **Feuer:** Es gilt die List of Lights. Vorhanden ist nur die Ausgabe 2011; diese Lücke immer benennen.
11. **Foren und Plattformen** (noonsite, Navily, Cruisers Forum u. a.) nur als Hinweis; Angaben vor der Übernahme amtlich gegenprüfen. Fakten in eigenen Worten, Nutzungsbedingungen beachten.

## Quellen nachweisen

12. **Quellenverzeichnis:** Jede verwendete Quelle steht in `sources/sources.yml` des Bands, mit Link; Webquellen zusätzlich mit Abrufdatum (`accessed`). Jedes Zitat im Text muss dort stehen (`zitate.py` legt fehlende NGA-Einträge selbst an).
13. **Zitat:** Am Absatzende, mit Quelle, Abschnitt und gedruckter Seite, z. B. `[@src-nga-pub131-2025, Abschn. 16.12, S. 416]`; Webquellen `[@src-web-…]`. Die Seite stammt aus der Kopfzeile der PDF; im Bericht zusätzlich die PDF-Seite.
14. **Recherche-Block:** Befunde datiert im Recherche-Block des Abschnitts festhalten, mit Quelle, Ausgabe, Abschnitt und Seite bzw. Link und Abrufdatum.

## Orte

15. Orte je Abschnitt in `story/places.yml`. Koordinaten nie raten: nur aus Quelltext (`source: text`), Feuerliste ±0,2 sm, Minutenangaben im Segelhandbuch ±1 sm. Keine Positionen für Inseln und Regionen. Bei gleichnamigen Orten den Eintrag prüfen, bevor etwas ergänzt wird.

## Bilder, Grafiken, Skizzen

16. Ist die Beschreibung eines Ortes in der Quelle mit Bild, Grafik oder Skizze versehen: das Bildobjekt analysieren und unverändert aus der Quelle nehmen, byte-gleich mit dem Bildobjekt der PDF, mit Seite, Abschnitt und SHA-256 in `fundstellen.json`. Keine neu kodierten oder zugeschnittenen Fassungen als Original ablegen.
17. Dazu einen Auftrag in der Auftragsqueue #265 anlegen, im selben Format wie die bisherigen Einträge (FOTO und SKIZZE getrennt).
18. Rohgrafiken sind keine Buchbilder: keine Bildfreigabe und keine Bearbeitung ohne Peter. Neue Ortsskizzen folgen der Stilvorlage für Ortsskizzen.
19. **Nutzungsrechte:** Pub. 131/132 sind gemeinfrei. APB- und Cagliari-Pläne nicht hochladen.

## Redaktion, Freigaben, Öffentlichkeit

20. **Redaktion:** Offene Befunde (fehlende Warnhinweise, nicht verwendete Quellabschnitte, zu prüfende Fakten, Namensformen) gehören in die Redaktionsqueue #556, neue Einträge über das Formular „Redaktioneller Befund“ (Label `redaktion`).
21. **Entwürfe:** Ergebnisse ins Buch nur als Entwurfs-PR gegen den Buchbranch, mit „keine Codeänderungen“ in der Beschreibung. Gemergt wird erst nach der Redaktion oder auf Peters ausdrückliches Wort. Abschnitts-, Bild- und Auflagenfreigaben gibt nur Peter.
22. **Öffentliches Repo:** Keine Manuskripttexte, Personen- oder Kontaktdaten in Issues und Commit-Nachrichten. Berichte und Werkzeuge bleiben in den Projektdateien.

## Bekannte Grenzen

- Pub. 132 und griechische Namensformen sind angebunden; neue Namensformen in `quellenabgleich-test/werkzeuge/namensformen.json` (Projektdateien) ergänzen.
- Bei rund einem Viertel der Feuer ist die Bauwerkshöhe in der Feuerliste nicht lesbar.
- Die Abschnittszuordnung von Grafiken und die Quellzuordnung über Ortsnamen sind Schätzungen (Gegenprobe Tarent: 7 von 8 richtig).

## Nachweis

Machbarkeitstest und Feinschliff: Claude Doc „Nicht-optischer Quellenabgleich – Machbarkeitstest“. Fehlertest Elba: 8 von 8 eingebaute Fehler gefunden. Werkzeuge, Berichte und Fehlertest liegen in den Projektdateien unter `quellenabgleich-test/`, nicht im Repository.
