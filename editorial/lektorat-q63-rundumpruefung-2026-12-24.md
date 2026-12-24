# Lektorat Q6.3 – Rund um Athen Band 3 (Argolischer Golf), 24.12.2026

Buchbranch `buch/revier-rund-um-athen-argolischer-golf` (geprüft auf 8d0c95a, nach Q6.2 #3559) · NACHARBEIT #1707 · INITIAL #1425 · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `templates/qa/feuerkennungen.yml`, `templates/qa/ki-muster.yml`, Bandauszüge (Projektordner `bandauszuege/athen-argolis/`), Berichte vom 15.12.2026, `style` aus `ghostwriter.yml`. Gelesen: Teil „Manuskript“ aller 10 Abschnitte (4 543 Wörter samt Kopfteilen), Ziel und Kurzbeschreibung, Bandbeschreibung. Zusatzprüfungen: gerade Apostrophe und Doppelleerzeichen (keine), Feuerwerte gegen die Feuerzeilen der Bandauszüge (Stichprobe 2.1, 4.1, 4.2, 5.1, 5.2: stimmen), Abschnittstitel in Dateikopf, Kapitel-README und `ghostwriter.yml` (stimmen nach Q6.2). Keine gerenderte Ausgabe, daher keine Prüfung von Umbruch und Layout. Faktenabgleich war Q6.2 und gehört nicht hierher.

## Ergebnis kurz
- **Struktur mit Ausführlichkeit:** 9 von 10 Abschnitten bestanden (mit Hinweisen). Nicht bestanden: **2.1** (Ausführlichkeit „strecken“: Nafplio, der Hauptort des Golfkopfs, hat nur Zufahrt, Kais und Landmarken, keine Angaben zu Liegeplätzen für Yachten, Wetterschutz, Versorgung und Formalitäten).
- **Sprachlektorat:** 10 von 10 bestanden (mit Hinweisen).
- **Schlusskorrektur:** 10 von 10 bestanden (mit Hinweisen).
- 6 Korrekturen (K1 bis K6) sofort behoben, in 8 Dateien. Alle Abschnitte stehen auf `revision`, kein Fingerabdruck einer Freigabe wurde berührt.
- Bandbeschreibung (`ghostwriter.yml`) geprüft: ausformuliert, rund 560 Zeichen, ohne interne Hinweise, die Aussagen stimmen mit den Abschnitten überein (Westseite von Kyparissi bis Nafplio, Ostseite mit Tolo, Drepano, Koilada, Porto Cheli, Spetses, Ermioni). Nach Q6.4 erneut ansehen, falls sich Titel oder Inhalte ändern.
- Keine KI-typischen Muster gefunden (keine ankündigenden Schlusssätze, Floskeln, Dreierreihen oder Moral am Absatzende). Wiederkehrendes „(Stand 2025)“ nach jeder Feuerangabe ist Absicht und einheitlich.
- Ziel und Kurzbeschreibung aller 10 Abschnitte sind eigene Texte, keine Platzhalter.

## Korrekturen (behoben)
| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| K1 | alle 10 | Feuerkennungen nicht in Zielform (`Fl R 1,5s`, `LFl W 7,5s`, `Fl(2) W 9s`, `Fl WR 5s`, `F R`, `2 F G`, `Q R`), rund 30 Stellen | `Fl.R 1,5 s`, `LFl.W 7,5 s`, `Fl(2)W 9 s`, `Fl.WR 5 s`, `F.R`, `2 F.G`, `Q.R` nach `templates/qa/feuerkennungen.yml`; Werte unverändert |
| K2 | 2.1 | „der Kanal ist hier noch nicht beschrieben“: Textrest aus der Entwurfsfassung | „der UKW-Kanal ist nicht belegt (Stand 12/2026)“ wie im übrigen Band (E11) |
| K3 | 3.2 | „Die Ankertiefen von 6 bis 10 m bestätigen Revierführer.“ wiederholt die Tiefe des folgenden Satzes | Zu einem Satz verbunden: „… mit gutem Halt; Revierführer bestätigen diese Tiefen.“ |
| K4 | 5.1 | „es zeigt Fl W 1,5s“: Bezug unklar (Ermioni oder Kap Kastri) | „das Kap zeigt Fl.W 1,5 s …“ |
| K5 | 4.1 | „Hafen Dapia mit bis 6 m“ (Tiefe ohne Bezugswort), auch in der Kurzbeschreibung | „mit Tiefen bis 6 m“ |
| K6 | 1.1 | „die Kais mit bis 6 m“ | „die Kais mit Tiefen bis 6 m“ |

## Befunde und Hinweise (offen)
Maschinenlesbar in `editorial/lektorat-q63-rundumpruefung-2026-12-24.yml`.

| Nr | Abschnitt | Art | Befund | Richtung |
|---|---|---|---|---|
| b-001 | 2.1 | Ausführlichkeit (strecken) | Nafplio ist der Hauptort am Golfkopf, der Abschnitt hat 225 Wörter (Bandmedian 310) und nennt weder Liegeplätze für Yachten noch Wetterschutz im Hafen, Versorgung oder Formalitäten. Quellen: Hafenamt und Gemeinde, Betreiberseiten, Revierführer; in Q6.2 war Nafplio nicht Teil der „nicht belegt“-Liste. | Q6.4: belegbare Angaben ergänzen (Liegeplätze und Tiefen am Stadtkai, Schutz vor See- und Landwind aus 1.2, Strom und Wasser, Hafenamt-Anmeldung), sonst „nicht belegt (Stand 12/2026)“. Danach 2.1 erneut. |
| b-002 | 5.1, 5.2 | Aufbau | Der Hafen Ermioni steht in zwei Abschnitten: Kai, Piers und Hafenamt in 5.1, Baustelle, Marina und Liegeplätze in 5.2. Wer 5.1 liest, erfährt von der Baustelle nichts. | Verweis „Stand der Hafenarbeiten siehe 5.2“ in 5.1 oder beide Absätze unter „Ermioni“ zusammenführen. |
| b-003 | 1.2 | Aufbau | Das Golfbild mit Seewind und Landwind steht erst in 1.2, nach den Kaps und Häfen aus 1.1, gilt aber für den ganzen Band. | Hinweis auf 1.2 am Anfang von 1.1 oder Kapitel mit 1.2 beginnen (Autorenentscheidung, Reihenfolge der Abschnitte). |
| b-004 | 3.1 | Sprache | „am Südostende des Tolo-Gebiets“ (Feuer Akra Skala): „Gebiet“ ist unklar. | Insel Tolo oder Bucht Tolo? Mit Feuerliste 2011 Nr. 15144 abgleichen, dann benennen. |
| b-005 | 5.2 | Aufbau | Zwei Quellenschlüssel in Backticks im Fließtext (`src-web-…`); sonst steht kein Schlüssel im Band. | Schlüssel streichen und im Quellenverzeichnis führen (steht in `sources/sources.yml`) oder so lassen. |
| b-006 | 1.1 | Aufbau | Der Titel nennt Leonidio zuerst, der Text beginnt mit Kyparissi; Leonidio kommt nur als „Plaka (Skala Leonidiou)“ vor. | Titel „Kyparissi und Leonidio“ (Titel in `ghostwriter.yml`, Kapitel-README, Dateikopf, Issues) oder Zwischenüberschrift „Plaka und Leonidio“. |

## Ergebnis je Abschnitt
Struktur mit Ausführlichkeit (S), Sprache (L), Schlusskorrektur (K). „b.H.“ = bestanden mit Hinweisen, „n.b.“ = nicht bestanden.

| Abschnitt | S | Ausführlichkeit | L | K |
|---|---|---|---|---|
| 1.1 Leonidio und Kyparissi | b.H. (b-006) | ausreichend | b.H. | b.H. |
| 1.2 Küstenbuchten und sommerlicher Wind | b.H. (b-003) | ausreichend | b.H. | b.H. |
| 2.1 Nafplio: geschützter Hafen am Golfkopf | **n.b.** (b-001) | strecken | b.H. | b.H. |
| 2.2 Reede und Golfkopf | b.H. | ausreichend | b.H. | b.H. |
| 3.1 Tolo und Romvi | b.H. | knapp, Quellen ausgeschöpft (Liegeplätze Tolo: nicht belegt) | b.H. (b-004) | b.H. |
| 3.2 Porto Cheli und Koilada | b.H. | ausreichend (Liegeplätze Porto Cheli: nicht belegt) | b.H. | b.H. |
| 4.1 Spetses und sein Küstenraum | b.H. | ausreichend (Liegeplätze Dapia: nicht belegt) | b.H. | b.H. |
| 4.2 Straße von Spetses | b.H. | knapp, Quellen ausgeschöpft (114 Wörter; der Auszug enthält nur diese drei Absätze) | b.H. | b.H. |
| 5.1 Ermioni und Kapari | b.H. (b-002) | knapp, Quellen ausgeschöpft (Dokos-Passagen stehen im Band Hydra) | b.H. | b.H. |
| 5.2 Ermioni bis Kap Metochi | b.H. (b-002) | knapp, Quellen ausgeschöpft | b.H. (b-005) | b.H. |

## Nicht getan
Abschlüsse und Freigaben (Q6.5), Ergänzungen und Umbau (Q6.4, Opus), Faktenabgleich (Q6.2 erledigt).
