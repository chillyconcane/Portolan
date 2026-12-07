# Rechercheanweisung: Abgleichslauf

Stand 07.12.2026. Gilt für jeden Recherche-, Abgleichs- und Prüflauf an Portolan-Bänden. Peter hat entschieden: Der nicht-optische Weg wird verwendet; die Regeln unten hat Peter am 05.12.2026 festgelegt.

**Gemeinsame Redaktionsregeln:** Vor der Bucharbeit die [zentrale Auswahl](PORTOLAN-REDAKTIONSREGELN.md) und das passende Regelwerk für [Übersichtsbände](PORTOLAN-REVIERUEBERSICHTEN.md) beziehungsweise [regionale Revierbände](PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md) vom Bibliotheks-Standard-Branch laden. Für Herausgebersprache, Quellen im Lesetext, Ortsgliederung, Redaktionsstand und laufende Quellenbeobachtung gelten die dort festgehaltenen Vorgaben.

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
10. **Feuer:** Mit der tatsächlich verfügbaren neueren List of Lights abgleichen. Der zentrale Quellenbestand führt Pub. 113 vom November 2025; Dateiname, Vorwort und Berichtigungsstand vor jedem Lauf prüfen. Historische Angaben von 2011 nicht als aktuellen Bestand ausgeben. Ein neuer Abruf allein bestätigt keinen aktuellen Betriebszustand.
11. **Foren und laufend aktualisierte Quellen:** Geeignete Bereiche bereits bei der Initialrecherche in der zentralen [Beobachtungsqueue #1083](https://github.com/chillyconcane/Portolan/issues/1083) vormerken, auch ohne konkreten Buchbeitrag. Keine Einzelissues pro Beobachtungsauftrag. Suchauftrag, Buchbezug, Intervall und Prüfstand nach den dortigen Anweisungen pflegen; tatsächliche Funde, Nullbefunde und Zugriffslücken als Kommentare dokumentieren. Konkrete Beiträge mit Direktlink, Threadtitel, öffentlichem Benutzernamen, Beitrags-/Abrufdatum, Aussage, Buchstelle und Prüfergebnis festhalten. Inhalt vor der Übernahme fachlich beziehungsweise amtlich gegenprüfen. Eigene Formulierung, Nutzungsbedingungen beachten. Zeitsteuerung folgt später; die Queue startet keine Recherche.

## Quellen nachweisen

12. **Quellenverzeichnis:** Tatsächlich verwendete Quellen in `sources/sources.yml` des Bands eindeutig mit Ausgabe/Stand, Link und bei Webquellen Abrufdatum (`accessed`) erfassen. Genau ein Verzeichnis „Für die Recherche verwendete Quellen“ am Buchende. Vorgemerkte Forenbereiche ohne verwendeten Beitrag gehören nicht allein wegen der Vormerkung ins Buchverzeichnis.
13. **Interne Belege:** Aussage, Quelle, Abschnitt und gedruckte Seite beziehungsweise Direktlink intern nachvollziehbar verbinden; im Prüfbericht zusätzlich die PDF-Seite nennen. Keine sichtbaren Einzelzitate, Quellenmarker, Zitierfußnoten oder zusätzlichen Abschnitts-/Kapitelquellenlisten im Lesetext. Ein Werkzeug, das solche Marker erzeugt, liefert nur einen internen Zwischenstand, keine fertige Buchfassung.
14. **Recherche-Block:** Befunde datiert im Recherche-Block des Abschnitts festhalten, mit Quelle, Ausgabe, Abschnitt und Seite bzw. Link und Abrufdatum.

## Orte

15. **Orte und Positionen:** Behandelte Locations in `story/places.yml` erfassen und mit Abschnitten beziehungsweise ergänzend Unterabschnitten verknüpfen. Gleichnamige Orte, Insel/Stadt und Marina/Hafeneinfahrt sauber unterscheiden. Belegte Positionen aus Ausgangsdaten mit Herkunft, Zweck, Genauigkeit und Prüfstatus übernehmen; Genauigkeit nicht pauschal aus der Quellenart behaupten. Geeignete Übersichtspunkte auch für Inseln/Buchten als solche kennzeichnen, keine Navigationswegpunkte daraus ableiten. Fehlende Positionen dokumentieren. Ergänzender OSM-Koordinatenabgleich erst im Korrekturlauf, nicht bei der Initialisierung; Zugriffsfehler sind keine negativen Ortssuchergebnisse.

## Bilder, Grafiken, Skizzen

16. Ist die Beschreibung eines Ortes in der Quelle mit Bild, Grafik oder Skizze versehen: das Bildobjekt analysieren und unverändert aus der Quelle nehmen, byte-gleich mit dem Bildobjekt der PDF, mit Seite, Abschnitt und SHA-256 in `fundstellen.json`. Keine neu kodierten oder zugeschnittenen Fassungen als Original ablegen.
17. Dazu die aktuellen Anweisungen in [Bildqueue #265](https://github.com/chillyconcane/Portolan/issues/265) lesen und einen passenden Auftrag ergänzen (FOTO/SKIZZE unterscheiden). Vorhandene Aufträge zuerst prüfen, keine Dubletten. Originaldateinamen und maschinenlesbare Metadaten dem Band/Kapitel/Abschnitt/Unterabschnitt eindeutig zuordnen.
18. Rohgrafiken sind keine Buchbilder: keine Bildfreigabe und keine Bearbeitung ohne Peter. Neue Ortsskizzen folgen der Stilvorlage für Ortsskizzen.
19. **Nutzungsrechte:** Pub. 131/132 sind gemeinfrei. APB- und Cagliari-Pläne nicht hochladen.

## Redaktion, Freigaben, Öffentlichkeit

20. **Redaktion:** Offene Befunde (fehlende Warnhinweise, nicht verwendete Quellabschnitte, zu prüfende Fakten, Namensformen) gehören in die Redaktionsqueue #556, neue Einträge über das Formular „Redaktioneller Befund“ (Label `redaktion`).
21. **Entwürfe:** Ergebnisse ins Buch nur als Entwurfs-PR gegen den Buchbranch, mit „keine Codeänderungen“ in der Beschreibung. Gemergt wird erst nach der Redaktion oder auf Peters ausdrückliches Wort. Abschnitts-, Bild- und Auflagenfreigaben gibt nur Peter.
22. **Öffentliches Repo:** Keine Manuskripttexte, Secrets oder unnötigen persönlichen Daten in Issues und Commit-Nachrichten. Öffentliche Benutzernamen, Beitragslinks und erforderliche Quellenmetadaten für die Beobachtungsqueue nach deren Anweisungen erfassen; keine privaten Profile oder ganzen Threads kopieren. Interne Belege und Prüfberichte im jeweiligen Buch-Repository dokumentieren; externe Projektdateien und ältere Werkzeuge nicht als bereits vorhandene Repository-Dateien ausgeben.

## Bekannte Grenzen

- Pub. 132 und griechische Namensformen sind angebunden; neue Namensformen in `quellenabgleich-test/werkzeuge/namensformen.json` (Projektdateien) ergänzen.
- Bei rund einem Viertel der Feuer ist die Bauwerkshöhe in der Feuerliste nicht lesbar.
- Die Abschnittszuordnung von Grafiken und die Quellzuordnung über Ortsnamen sind Schätzungen (Gegenprobe Tarent: 7 von 8 richtig).

## Nachweis

Machbarkeitstest und Feinschliff: Claude Doc „Nicht-optischer Quellenabgleich – Machbarkeitstest“. Fehlertest Elba: 8 von 8 eingebaute Fehler gefunden. Werkzeuge, Berichte und Fehlertest liegen in den Projektdateien unter `quellenabgleich-test/`, nicht im Repository.
