# Sprachlektorat – Sizilien und Malta Band 1 (Reviergrundlagen)

Stand 23.12.2026 · Buchbranch `buch/revier-sizilien-und-malta-grundlagen` (geprüft an a52372e, nach Merge von Struktur #2795 und Strecken #2799) · Welle 4, Sprache Sizilien · Stufe gering
Grundlage: `docs/LEKTORAT.md` (Sprachlektorat), Startnachricht F, Stilprofil `ghostwriter.yml` → `style` (Präsens, sachlich, Hafenhandbuch-Ton, keine Leseransprache als Grundform, Landesschreibweise), `templates/qa/ki-muster.yml`, `templates/qa/feuerkennungen.yml`.
Gelesen: Manuskript aller 32 Abschnitte (6 Kapitel), Strukturbericht `strukturlektorat-2026-12-23.md` (Hinweise für die Sprache). Pub. 131 (2025) nur gezielt für zwei Bedeutungsfragen (15.32 Messina-Winde, 15.40 Capo Molini); kein Faktenabgleich.

## Ergebnis kurz

- Der Band ist sprachlich solide: Präsens, sachlicher Ton, kurze Sätze, keine Werbeformeln. Schwächen waren Wiederholungen, einzelne Bezugs- und Kongruenzfehler, uneinheitliche Begriffe und die Feuerkennungen in alter Form.
- 30 Sprachbefunde in 27 Abschnitten, alle im selben PR behoben. Inhalt und Angaben unverändert.
- Ergebnis: **bestanden mit Hinweisen** (H1–H5 offen, keine blockierend).
- NACHARBEIT #1720 **nicht abgehakt**: Im INITIAL #1452 ist kein Abschnittspunkt erledigt (Startnachricht F). Nichts geschlossen.

## Befunde und Behebung

| Nr | Abschnitt | Befund | Behebung (PR) |
|---|---|---|---|
| L1 | 1.2 | „ändern sich. Angaben, die sich erfahrungsgemäß ändern, …“ (Wiederholung). | „ändern sich; solche Angaben tragen deshalb ein Datum“. |
| L2 | 1.3, 4.2 | Feuerkennungen in alter Form (`Fl(2) G 10s`, `LFl W 6s`), #1102. | 19 Kennungen auf Buchform (`Fl(2)G 10 s`, `LFl.W 6 s`, `Fl(3)WR 10 s`, `Fl.W 7,5 s`). |
| L3 | 2.1 | „erreichen häufig Stärke 7 oder kommen in Böen“. | „oder wehen böig“. |
| L4 | 2.1 | Schlusssatz mit Planungsmoral („zählt weniger die Jahreszeit als …“), KI-Muster. | „Maßgeblich für die Planung ist die aktuelle Großwetterlage; Wetterberichte siehe Abschnitt 4.4.“ |
| L5 | 2.3 | „ringen Ost- und Südwestwind miteinander“ (bildhaft). | „treffen mitunter … aufeinander“ (Pub. 131 15.32 „clash“). |
| L6 | 2.4 | „Südwestwinde bringen Unruhe“ (unbestimmt). | „wehen kurze, heftige Südwestwinde“. |
| L7 | 2.5 | „Valletta kündigt … an“ (Ort als Handelnder); „gefährlich“ viermal in fünf Sätzen. | Signale als Subjekt; Porto Empedocle, Marsala und Catania in einem Satz. |
| L8 | 3.2 | „Strömungen“ neben sonst „Strom“. | „Ströme“. |
| L9 | 3.3 | „der südlichsten Insel“ ohne Namen. | „Vulcano“ ergänzt. |
| L10 | 3.4 | Einheit km/h vor kn; Ortsbegriffe teils mit, teils ohne Anführung („Taglio“, „garofoli“). | „knapp 11 kn (20 km/h)“; einheitlich „…“. |
| L11 | 3.5 | „Kap Bon“ statt Landesschreibweise; „brechen nicht immer“ doppelt zu „fehlen oft die Brecher“. | „Cap Bon“; Aussage einmal, beim Echolot-Satz. |
| L12 | 3.6 | „bauen … auf“ in zwei Sätzen nacheinander. | „Bei starken Mistrallagen wird die See … 5 bis 6 m hoch.“ |
| L13 | 4.1 | „schnelles Blinken“ (kein Fachwort). | „Funkelfeuer“. |
| L14 | 4.2 / 2.4, 6.1 | „Capo Molini“ (NGA-Form) neben „Capo Mulini“. | Landesschreibweise „Capo Mulini“. |
| L15 | 4.3 | ENC-Satz ohne klares Subjekt („gibt es über …, amtlicher Vertrieb ist IC-ENC“). | „vertreibt amtlich IC-ENC über zugelassene Händler“. |
| L16 | 4.4 | Navtex-Satz Sellia Marina mit vier Kommaeinschüben. | Doppelpunkt, Kennungen nebeneinander. |
| L17 | 4.5 | „vermeidet Ärger“ (umgangssprachlich). | „Eine kurze Meldung vor der Einfahrt erspart Rückfragen.“ |
| L18 | 4.5 | Malta VTS: Kanäle 16/69 doppelt; „Die Teilnahme … gilt“ (Kollokation). | Kanäle nur in der Liste; „ist … Pflicht“. |
| L19 | 4.5 | „Innerhalb 1 sm von der Küste gilt … höchstens 10 kn“. | „Innerhalb von 1 sm vor der Küste laufen … höchstens 10 kn“. |
| L20 | 5.1 | „dass jede Einreise aus einem Drittstaat entfällt“ (Bezug schief). | „noch, dass bei der Ankunft aus einem Drittstaat die Kontrollen entfallen“. |
| L21 | 5.1, 5.4 / 5.6 | „Grenzkontrollstelle“ neben „Grenzübergangsstelle“. | „Grenzübergangsstelle“. |
| L22 | 5.1 | Schlusssatz kündigt nur die Abschnitte 5.2–5.7 an (KI-Muster). | Gestrichen. |
| L23 | 5.2, 5.5 | „Capitanerie di Porto“ / „Capitaneria di Porto“ neben „di porto“. | Einheitlich „di porto“. |
| L24 | 5.2 | „… und in Sizilien verhängt die Guardia Costiera solche Bußgelder auch“. | Semikolon, „auch tatsächlich“. |
| L25 | 5.3 | „Ein Befähigungsnachweis wird verlangt … Vorgeschrieben ist ein Führerschein …“ (zwei Begriffe für dasselbe). | „Vorgeschrieben ist er …“. |
| L26 | 5.4 | „kommt in die vorübergehende Verwendung“. | „fällt unter die vorübergehende Verwendung“. |
| L27 | 5.6 / 4.5 | „Valletta Port Control“ mit Verweis auf 4.5, dort „Valletta VTS“. | „Valletta VTS …, in den Seehandbüchern auch Valletta Port Control“. |
| L28 | 5.7 | „wird … geankert“ zweimal; „Kapitel zu den Häfen“ statt Form aus 4.5. | „ist das Ankern … zulässig“; „Hafenkapiteln der jeweiligen Bände“. |
| L29 | 6.1 | „Sportschiffe“; Ciclopi „reicht von … bis zu 1 sm vom Ufer“ (Längs- und Seeausdehnung vermengt); „ist das Ankern und Fischen … verboten“. | „Yachten über 24 m“; „erstreckt sich von dicht südlich Capo Mulini nach SW und reicht bis 1 sm auf See“ (Pub. 131 15.40); „sind“. |
| L30 | 6.2, 6.3, 6.4 | „ist Ankern und Festmachen verboten“; „ihr Heck hält man … frei“; „ebenso … Stellnetze“ (Satzbau). | „sind“; „zu ihrem Heck … Abstand“; „außerdem Stellnetze“. |

## Hinweise (offen, nicht blockierend)

- **H1 Prüfvermerke im Lesetext** („ist hier noch nicht beschrieben/ausgewertet“, rund 20 Stellen, z. B. 2.5, 2.6, 3.4, 3.6, 4.4, 5.3–5.6, 6.1, 6.2, 6.4): bewusst nach 1.2, nicht geglättet. Fallen mit Fakten und Einarbeiten weg.
- **H2 2.1 Abs. 2** („Zwischen den Hauptlagen …“) bleibt ohne Beleg (Strukturbericht); sprachlich gekürzt, Inhalt nicht gestrichen.
- **H3 Doppelungen Kap. 5:** Crewliste statt Pässe stempeln (5.3 und 5.6), Formulare beim Zoll im Seehafen (5.3 und 5.6). Vertretbar als Querschnitt, beim Einarbeiten auf eine Stelle mit Verweis kürzen.
- **H4 5.6** Gelbe Flagge Q „beim Einlaufen in Malta“ steht ohne Einschränkung, der nächste Satz befreit Ankünfte aus EU-Häfen vom Zoll: Bedeutungsfrage für den Faktenabgleich (gilt Q nur aus Drittstaaten?).
- **H5 Für die Schlusskorrektur:** Uhrzeiten „07:30 UTC“ neben „zwischen 7 und 17 Uhr“ (4.4, 6.2); Maßstab „1:100 000“ (Leerzeichen als Tausendertrenner) gegen Buchregel prüfen; „Ġordan“ in 4.2 gegen „Ta' Ġurdan“.

## Grenzen

Nur Manuskripttext geprüft; Kopf, Ziel, Kurzbeschreibung und Kapitel-README waren Teil des Strukturlektorats. Alle Abschnitte haben `approvals.writing: true`; die Änderungen sind sprachlich, Inhalt unverändert. Kein Abschnitt ist abgeschlossen (`section: false` überall). Prüfung: `python3 scripts/validate_project.py .` grün.
