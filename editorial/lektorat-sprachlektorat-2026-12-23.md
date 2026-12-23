# Sprachlektorat – Rund um Athen Band 1 (Reviergrundlagen)

Stand 23.12.2026 · Buchbranch `buch/revier-rund-um-athen-grundlagen` (geprüft an `f53abec`, nach #2770 und #2774) · Welle 3, Sprache Athen · Stufe gering
Grundlage: `docs/LEKTORAT.md` (Sprachlektorat), Kurzregel Buchtext (`site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` auf `main`), Stimme aus `assistant.yml`, `templates/qa/ki-muster.yml`, Hinweise aus `strukturlektorat-2026-12-23.md`.
Umfang: alle 33 Abschnitte (Manuskript) vollständig gelesen. Keine Quellen nachgeschlagen; Fakten nicht geprüft.

## Ergebnis kurz

- Stimme: sachliches Präsens nach Kurzregel (Imperfekt aus `assistant.yml` gilt für erzählende Texte, keine Abweichung). Register durchgehend sachlich, Fachbegriffe korrekt; keine KI-Muster (Schlussankündigung, Moral, Dreierreihen) gefunden.
- 24 Sprachbefunde (L-01 bis L-24), alle im PR behoben. Hauptmuster: Prüfvermerke und Quellenreferate im Lesetext (1.2, 4.4, 5.2, 5.4, 5.6), dazu Satzbau und Wiederholungen.
- 4 Hinweise ohne Änderung (H-01 bis H-04), davon zwei für die Fakten-Einarbeitung.
- Ergebnis: **bestanden** für alle 33 Abschnitte nach Merge (Sprache).
- Kein Haken in NACHARBEIT #1705: Kein Abschnittspunkt im INITIAL #1421 ist erledigt (Startnachricht F). Abhaken, sobald der INITIAL-Punkt erledigt ist. Nichts geschlossen.

## Befunde

| Nr | Abschnitt | Fundstelle | Problem | Korrektur |
|---|---|---|---|---|
| L-01 | 1.2 | „die offenen Punkte führt der Band als Befunde“ | interner Begriff im Lesetext | gestrichen |
| L-02 | 1.3 | „Tiefen und Höhen … über bzw. unter“ | „bzw.“ passt nicht zur Reihenfolge | „Höhen und Tiefen …“ |
| L-03 | 2.3 | „Während im Sommer die Gewitter …, auch über Attika, liegen sie …“ | eingeschobener Nachsatz, schwer lesbar | zwei Hauptsätze mit Semikolon |
| L-04 | 2.4 | „Danach folgt … ; danach ist es still“ | Wortwiederholung | „Dann folgt … ; anschließend bleibt es still“ |
| L-05 | 3.4 | „von Antikythira und der benachbarten Felsen“ | Kasus (Dativ nach „von“) | „den benachbarten Felsen“ |
| L-06 | 3.5 | „schwingt … in kleinen Eigenschwingungen“ | Pleonasmus | „pendelt … in kleinen Eigenschwingungen“ |
| L-07 | 3.6 | „Ein Südwind … läuft ungehindert in den Golf“ | falsches Subjekt (die See läuft ein) | „Bei Südwind … läuft die See …“ |
| L-08 | 3.6 | Abs. 2, Satz mit „…, und … nicht sicher, und …“ | Kettensatz, dreimal „schwerer Schwell“ | geteilt; Kapello mit „dagegen“ abgesetzt |
| L-09 | 4.4 | „zu diesen Zeiten (UTC)“ / „Die Liste hat den Stand 2011; eine neuere Fassung ist hier noch nicht eingearbeitet.“ | Prüfvermerk | Stand in den Einleitungssatz, Satz an den Leser: „vor der Reise an der aktuellen Fassung … zu prüfen“; UTC steht im Tabellenkopf |
| L-10 | 4.4 | „nennt ein Segelportal …“, „das ITU-Verzeichnis führt …“ | Quellenreferat | „sind unter Seglern … verbreitet“; „amtlich verzeichnet ist nur DSC-Kanal 70“; Unsicherheit bleibt im Text |
| L-11 | 4.5 | „hört man Kanal 16 ständig und … mitzuhören“ | Satz grammatisch gebrochen | „empfiehlt es sich, … mitzuhören“ |
| L-12 | 4.6 | „Die Liegeplätze … liegen“ | Wortdopplung | „Yachten liegen …“ |
| L-13 | 5.2 | Tabelle Glyfada „Hafen dort noch nicht beschrieben“ | Prüfvermerk | „(ohne eigene Hafenbeschreibung)“ |
| L-14 | 5.2 | „ein Port of Entry“ (zweimal) | Begriffswechsel; Abschnitt sagt sonst „Grenzübergang“ | „ein Grenzübergang … einer“ |
| L-15 | 5.2 | „fertigt … ab“ | falsche Rolle (Behörde fertigt ab, Yacht klariert ein) | „klariert … ein“ |
| L-16 | 5.3 | „eine Steuer fällig“ | Name TEPAI fehlt beim ersten Nennen, 5.4 setzt ihn voraus | „eine Steuer fällig, die TEPAI“ |
| L-17 | 5.3 | „Boote an Land sind befreit, solange sie nicht im Wasser liegen.“ | Pleonasmus | „Für die Zeit an Land ist ein Boot befreit.“ |
| L-18 | 5.4 | „Verkehrsdokument für Yachten … für private Yachten“ | Wortdopplung | Satz umgestellt |
| L-19 | 5.4 | „ein Bußgeld von 300 € ist dokumentiert“ | referierend, Bezug unklar | „wer das versäumt, riskiert ein Bußgeld (dokumentiert sind 300 €)“ |
| L-20 | 5.6 | „braucht keine Grenzkontrolle“ | schief | „wird nicht an der Grenze kontrolliert“ |
| L-21 | 5.6 | „ist hier noch nicht beschrieben“ | Prüfvermerk | „ist vorher bei der Hafenbehörde zu erfragen“ |
| L-22 | 6.4 | Ägina: „dürfen sich … auf einer Strecke von 2 sm … der Küste nicht auf weniger als 50 m nähern“ | verschachtelt | „gilt auf je 2 sm … ein Mindestabstand von 50 m zur Küste“ |
| L-23 | 6.4 | Salamis: „…, ein Einfahrverbot ohne Erlaubnis gilt für …“ | Kommaverbindung zweier Hauptsätze | neuer Satz „Ohne Erlaubnis gesperrt ist auch …“ |
| L-24 | 6.5 | „Vor Piräus betrifft es …“ | „es“ ohne klaren Bezug | „gilt das Ankerverbot …“ |

## Hinweise ohne Änderung

- **H-01 (Fakten, 5.2):** Matrix Türkei → Griechenland „noch zu prüfen (türkische Vorschriften)“ bleibt als offene Angabe stehen; gehört zur Fakten-Einarbeitung (INITIAL #1421).
- **H-02 (Fakten, 5.4):** „Wie lange es gilt, hängt von … ab“ und „gilt es 18 Monate“ stehen nebeneinander; Rückfrage, ob die 18 Monate nur für einen Fall gelten. Nicht geändert, weil Bedeutung betroffen.
- **H-03 (Schlusskorrektur):** Namensformen Evripos/Euripos und Chalkida/Chalkis uneinheitlich (3.5, 4.5, 5.2); Maßstäbe „1: 100.000“ mit Leerzeichen nach dem Doppelpunkt (4.3). Bandtitel nicht ändern.
- **H-04 (3.5):** „tritt im Evripos rund eine Stunde und zwölf Minuten später ein“: Bezug (später als im südlichen Becken?) beim Fakten-Abgleich an Pub. 132, 15.17 klären.

## Ausgeführte Korrekturen

Alle 24 Befunde im PR gegen den Buchbranch behoben (nur Manuskript, 16 Abschnittsdateien, Inhalt und Fakten unverändert). Danach die geänderten Absätze im Zusammenhang nachgelesen.
