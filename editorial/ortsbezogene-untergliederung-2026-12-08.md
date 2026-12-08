# Mitteldalmatien – ortsbezogene Untergliederung

8. Dezember 2026. Ausgangscommit `fb90acac9772f388534e40b3adb6645779c92995` (`buch/test-mitteldalmatien`). Auftrag (Peter, Projekt-Thread 08.12.2026): Band in Unterabschnitte aufteilen und veröffentlichungsfertig machen. Angewandt: `site/PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md`, Abschnitt „Ortsbezogene Untergliederung und Ortsregister“, und die zentrale Initialisierungsfolge in `site/PORTOLAN-REDAKTIONSREGELN.md` (Schritt 2: zuerst gliedern und zuordnen).

## Ergebnis

- 25 von 36 Abschnitten mit Ortsüberschriften der dritten Ebene gegliedert, in 2.2 zusätzlich Themen der vierten Ebene (Landmarken, Ankern, Hindernisse und Verbote, Lotsen und Einklarieren). Kurze Einzelorte und reine Kanal- oder Inselbeschreibungen (1.5, 3.2, 3.3, 4.1, 4.6, 5.2, 6.1, 6.3, 7.2, 8.1, 9.3) bleiben ohne Unterteilung.
- **Yachtangaben an den Ort verschoben.** Bei der Extraktion aus dem Quellband standen die Blöcke „Für Yachten“ jeweils im letzten Abschnitt eines Kapitels. Verschoben: Trogir-Brücke, ACI/SCT Marina Trogir und Marina Baotić von 1.5 nach 1.4; Einklarieren Split, ACI Marina Split, Stadtkai/Zenta/Spinut/Poljud und der Prüfmarker Sportbootregeln von 2.3 nach 2.2; Milna-Marinas von 4.6 nach 4.5, Bol nach 4.2, Prüfmarker Supetar/Pučišća nach 4.4; ACI Marina Palmižana und Prüfmarker Bojenfelder von 6.4 nach 6.2; Stari Grad nach 7.1; Vrboska, Jelsa und der Bora-Hinweis in den neuen Abschnitt 7.3; Vis-Stadt nach 8.3, Komiža nach 8.2. In 5.3 und 5.4 Absätze innerhalb des Abschnitts nach Orten geordnet.
- **Neuer Abschnitt 7.3 „Vrboska und Jelsa“** (`sec-07-03-vrboska-und-jelsa`), angelegt mit `scripts/sections.py add`. Der bisherige Abschnitt Sućuraj ist jetzt 7.4; ID und Dateiname (`sec-07-03-sucuraj`, `03-sucuraj.md`) bleiben stabil.
- Zwei Querverweise berichtigt: Brački kanal „siehe 5.5“ → „siehe 5.2“ (Uvala Vrulja); Makarska-Riviera „siehe 1.4“ verwies auf den Strömungsabschnitt des alten Quellbands und lautet vorläufig „siehe Grundlagenband, Strömung“ (genauer Verweis bei der Überarbeitung).
- Die sieben Quellenlisten am Kapitelende bleiben vorerst stehen; sie werden bei der Überarbeitung durch ein gemeinsames Verzeichnis am Buchende ersetzt.

## Ortsregister

`story/places.yml` neu aufgebaut: 89 Buch-Orte (vorher 15; alle bisherigen IDs erhalten), 33 mit Position, 96 Verknüpfungen zu Abschnitten und Überschriften in `research/ortsverknuepfungen-2026-12-08.yml`, dort auch 57 ausdrücklich geführte Positionslücken. Positionen nur aus dem Manuskript- beziehungsweise Quelltext (Minutenangaben, Übersichtspunkte, ±1 sm) oder ausdrücklich hergeleitet; kein OSM-Abgleich in diesem Schritt (erst im Korrekturlauf).

Bei der Zuordnung aufgefallen:

- **Otočić Stipanska:** Die bisher gespeicherte Position war die von Rt Ražanj (gleiche Koordinate in der Vorlage, Prüfmarker in 3.1). Entfernt und als Lücke geführt.
- **Dugi Rat:** Position im Manuskript nur aus „2,3 sm W von Omiš“ berechnet; als `derived` mit Herleitung geführt, Quellbeleg offen.
- **Zwei Orte Drvenik:** Luka Drvenik auf Veli Drvenik (1.2) und der Festlandhafen Drvenik an der Makarska-Riviera (5.4, bloße Nennung) sind verschiedene Orte.
- **Hvar:** Insel (`pl-hvar-insel`) und Stadt/Hafen (`pl-luka-hvar`) getrennt; ebenso Vis (Insel) und Vis (Stadt).

## Prüfung

Alle 36 Abschnitte gelesen. Wortbestand aller Manuskripte maschinell gegen den Ausgangscommit verglichen (ohne Überschriftenzeilen und die Zwischenlabels „Für Yachten“, „Landmarken“, „Ankern“, „Hindernisse und Verbote“): identisch bis auf die zwei Querverweise. Keine Sachangabe umgeschrieben, entfernt oder hinzugefügt; Quellenmarker, Prüfmarker und Bildverweise erhalten. `scripts/validate_project.py` bestanden.

Alle 35 bisher abgeschlossenen Abschnitte für den Auftrag wieder geöffnet und Schreiben erlaubt (`approvals.yml`); keine neue Abschlussfreigabe. Dies ist kein Faktenabgleich, kein Sprachlektorat und keine Veröffentlichungsprüfung.
