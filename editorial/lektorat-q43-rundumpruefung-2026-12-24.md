# Lektorat Q4.3 – Provence und Golfe du Lion Band 1 (Reviergrundlagen), 24.12.2026

Buchbranch `buch/revier-provence-und-golfe-du-lion-grundlagen` (geprüft auf 6202e1c, nach Q4.2 #3497) · NACHARBEIT #1699 · INITIAL #1408 · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `templates/qa/ki-muster.yml`, `templates/qa/feuerkennungen.yml`, die Berichte vom 23.12.2026, `style` aus `ghostwriter.yml`. Gelesen: Teil „Manuskript“ aller 27 Abschnitte mit offenen Lektoratsläufen (14 offene, 13 geschlossene Abschnitte) und die Bandbeschreibung. Zusatzprüfungen: gerade Apostrophe, Doppelleerzeichen, Abschnittsverweise (alle 8 stimmen), Rechenprobe der VNF-Preise (60,60 / 79,00 / 141,20 / 343,70 Euro stimmen) und der km/h-kn-Umrechnungen (stimmen). Keine gerenderte Ausgabe, daher keine Prüfung von Umbruch und Layout.

## Ergebnis kurz
- **Struktur mit Ausführlichkeit:** 16 von 18 Abschnitten bestanden (16× ausreichend bzw. „knapp, Quellen ausgeschöpft“ bei 1.4 und 1.6). Nicht bestanden: **4.3** (Ausführlichkeit „strecken“: Gültigkeit der Kartennummern 2026, Karten Étang de Thau) und **5.1** (Titel „Was die Vorlage regelt“ ist ein interner Begriff).
- **Sprachlektorat:** 26 von 27 bestanden (mit Hinweisen). Nicht bestanden: **6.7** (Bezug „Zone bei Le Brusc“ ohne Vorlauf).
- **Schlusskorrektur:** 26 von 27 bestanden (mit Hinweisen). Nicht bestanden: **6.7** (gleicher Textrest).
- 13 Korrekturen (K1 bis K13) sofort behoben (Tabelle unten), nur in den 14 offenen Abschnitten. Geschlossene Abschnitte blieben unberührt (Änderung am Manuskript bräche den Fingerabdruck der Freigabe); ihre Befunde stehen als Hinweise (Wiederöffnen in Q4.4).
- Ziel und Kurzbeschreibung (keine Manuskripttexte) waren in allen 14 offenen Abschnitten Platzhalter („Der Abschnitt erklärt …“, Kapitelbeschreibung als Kurzbeschreibung); ausformuliert.
- Bandbeschreibung (`ghostwriter.yml`) geprüft: ausformuliert, rund 1000 Zeichen, ohne interne Hinweise, Aussagen stimmen mit den Abschnitten überein. Nach Q4.4 erneut ansehen, falls sich Titel oder Inhalte ändern.
- Keine KI-typischen Muster gefunden (keine ankündigenden Schlusssätze, keine Floskeln, keine Dreierreihen, keine Moral am Absatzende).

## Korrekturen (behoben)
| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| K1 | 4.2 | Feuerkennungen nicht in Zielform (`Fl W 4s`, `Fl(3) W 15s`, `Oc(2) W 6s`), 11 Zeilen | `Fl.W 4 s`, `Fl(3)W 15 s`, `Oc(2)W 6 s`, `Fl.R 5 s` nach `templates/qa/feuerkennungen.yml` |
| K2 | 2.3 | Zwei Klammern hintereinander „(81 kn) (Figaro Nautisme, März 2026)“ | Quelle als „Nach Figaro Nautisme (März 2026)“ an den Satzanfang, wie in 2.2 |
| K3 | 2.3 | „so wenige wie in keinem Jahr seit 1981“ umständlich | „der niedrigste Wert seit 1981“ |
| K4 | 3.4 | Messwerte nicht in zeitlicher Reihenfolge, „(4. Januar)“ in Klammern | Satz geteilt, Werte der Boje Sète chronologisch (Feb. 2007, 21. Nov. 2007, 4. Jan. 2008, Okt. 2009) |
| K5 | 4.3 | „Die Karten ab 6843“ unklar, die Liste ist nicht nach Nummern geordnet | „Die übrigen Karten“ |
| K6 | 4.4 | „Die MMSI lautet …“ ohne Bezug | „Die MMSI des CROSS Méditerranée lautet …“ |
| K7 | 4.5 | „Das CROSS kündigt … an. Das CROSS Méditerranée …“ doppelt | Zu einem Satz zusammengezogen |
| K8 | 4.5 | „ab Windstärke 7“ und „bei Wind über Stärke 7 (Avis de grand frais)“ widersprachen sich (H-c vom 23.12.) | Beide „ab Stärke 7“. Belege: Météo-France-Schwellen laut mehreren Fachseiten (BMS côte ab Stärke 7, Avis de grand frais = Stärke 7); die DIRM-Seite schreibt „supérieur à Force 7“ (gemeint: ab 7). Bei Zweifel Karte der DIRM nachsehen. |
| K9 | 5.1 | Zwei Sätze beginnen mit „An Bord“ (Sprachdurchsicht nach T4) | „Auf Booten unter fremder Flagge bleiben nach dem Zoll …“ |
| K10 | 6.1 | Gerade Apostrophe „l'Abeille“, „l'Aigle“ | Typografische ’ wie im übrigen Band |
| K11 | 6.1 | Satz mit rund 70 Wörtern zur Reserve Cerbère–Banyuls | In drei Sätze geteilt |
| K12 | 6.4 | „Bucht von Peyrefite“ neben „Anse de Peyrefite“ (6.1) | „Anse de Peyrefite“ (Kartenschreibweise nach 1.4) |
| K13 | 2.3, 2.4, 3.1, 3.4, 4.1–4.5, 5.1, 6.1, 6.4, 6.6, 6.7 | Ziel „Der Abschnitt erklärt …“ und Kurzbeschreibung des Kapitels als Platzhalter (Struktur H4 vom 23.12.) | Je Abschnitt eigenes Ziel und eigene Kurzbeschreibung (kein Manuskripttext) |

## Befunde und Hinweise (offen)
Zusätzlich gelten die offenen Hinweise vom 23.12. weiter (H-a 2.4 Golfe de Fos, H-b 4.1 Lagunenküste, H6 4.4 Brückenzeiten, H2 6.4 Fischen in der Reserve). Maschinenlesbar in `editorial/lektorat-q43-rundumpruefung-2026-12-24.yml`.

| Nr | Abschnitt | Art | Befund | Richtung |
|---|---|---|---|---|
| b-001 | 4.3 | Ausführlichkeit (strecken) | Kartenliste von 2021; Gültigkeit der Nummern 2026 und eigene Karten für Étang de Thau und Canal du Rhône à Sète „nicht ermittelt“; Abschnitt ist nur eine Liste. | SHOM-Katalog (diffusion.shom.fr) nachsehen; belegbare Ergänzungen (Berichtigung der Karten, ENC-Zellen) einarbeiten oder „knapp, Quellen ausgeschöpft“ vermerken. Q4.4. |
| b-002 | 5.1 | Aufbau | Titel „Was die Vorlage regelt“ ist ein interner Begriff (H1 vom 23.12.). | Titel „Einreise, Zoll und Papiere“ (Titel in `ghostwriter.yml`, Kapitel-README, Kopf der Datei, Issues). Q4.4. |
| b-003 | 5.1 | Aufbau | Neun Absätze ohne Gliederung. | Zwischenüberschriften: Einreise, Papiere und Zoll, Versicherung und Führerschein, Gebühren und Kanalvignette. Q4.4. |
| b-004 | 6.7 | Sprache | „der heutige Stand der Zone bei Le Brusc“: Die Zone ist im Abschnitt nirgends genannt (Textrest nach S14 vom 23.12.). | Zone aus Pub. 131 / Instructions nautiques benennen oder Satzteil streichen. Q4.4, danach 6.7 erneut. |
| b-005 | 1.5 (geschlossen) | Zeichensetzung | Beispiel `Fl(3) W 15s` nicht in Zielform. | `Fl(3)W 15 s`; Angleichung mit 4.2 beim Wiederöffnen (Hinweis, blockiert nicht). |
| b-006 | 1.5 (geschlossen) | Aufbau | „kn“ und Windstärken (Beaufort) werden nirgends erklärt, „sm“ schon. | Zeile zu Knoten und Beaufort ergänzen. |
| b-007 | 1.4 (geschlossen) | Kontinuität | Beispiel „Golfe du Lion (Löwengolf)“: Im Band steht der Name nie mit Klammer. | Beispiel ändern oder Klammer einführen. |
| b-008 | Buch | Buchweit | „Arrêté“ / „Anordnung“ / „Erlass“ wechseln (4.1, 6.1, 6.3, 6.4, 6.5, 6.7); „Sémaphore“ (6.1) neben „Semaphor“ (6.3). | Eine Form festlegen; geschlossene Abschnitte 6.3, 6.5 mit öffnen. |
| b-009 | 4.1 | Fakt | „Ausgenommen sind nur eigens ausgewiesene Kanäle für Wasserski“; 4.4 nimmt zusätzlich die Hafenzufahrten (Pub. 140) aus. | Arrêté 019/2018 und Pub. 140 abgleichen, „nur“ streichen oder belegen. |
| b-010 | 6.1, 6.3 | Fakt | Voranmeldung beim Sémaphore du Bec de l’Aigle: 6.1 nennt Fahrzeuge unter 24 m, 6.3 Schiffe ab 45 m. | Mit Arrêté 099/2021 und Parkseite abgleichen. |
| b-011 | 5.1 | Fakt | „ein internationaler Führerschein für die Sportschifffahrt existiert nicht“ (der ICC der UNECE existiert); Verhältnis zu „ab 4,5 kW Führerscheinpflicht“ unklar. | Nach Seite des Meeresministeriums formulieren („Frankreich kennt keinen eigenen …“) und Quelle nennen. |
| b-012 | 6.6 | Fakt | Riffarbeiten vor Marseille „2007 gemeldet“ (Stand 2007). | Aktuellen Stand der Riffe nachsehen. |
| b-013 | 3.2 (geschlossen) | Sprache | „nur bis 1 bis 2 sm vor der Einfahrt“ (zweimal „bis“). | „nur 1 bis 2 sm vor der Einfahrt“. |
| b-014 | 2.2 (geschlossen) | Wiederholung | „Über See reicht er über den Golfe du Lion bis Korsika.“ | „Auf See reicht er …“. |
| b-015 | 6.5 (geschlossen) | Satzbau | „Es richtet sich an die Berufsschifffahrt“: Bezug (das Planungshandbuch) liegt einen Absatz weit zurück; der dritte Absatz mit sechs Kürzeln ist lang. | Bezug nennen, Kürzel als Liste. |

## Ergebnis je Abschnitt
Struktur mit Ausführlichkeit (S), Sprache (L), Schlusskorrektur (K). „b.“ = bestanden, „b.H.“ = bestanden mit Hinweisen, „–“ = nicht angefordert (bereits am 23.12. bestanden).

| Abschnitt | S | Ausführlichkeit | L | K |
|---|---|---|---|---|
| 1.1 Überblick | b. | ausreichend | b. | b. |
| 1.2 Grundlage | b. | ausreichend | b. | b. |
| 1.3 Stand der Angaben | b. | ausreichend | b. | b. |
| 1.4 Ortsnamen | b.H. (b-007) | knapp, Quellen ausgeschöpft | b. | b. |
| 1.5 Zahlen und Richtungen | b.H. (b-006) | ausreichend | b.H. (b-005) | b.H. (b-005) |
| 1.6 Was das Buch nicht leistet | b. | knapp, Quellen ausgeschöpft | b. | b. |
| 2.2 Mistral | b. | ausreichend | b.H. (b-014) | b. |
| 2.3 Tramontane | – | – | b. (nach K2, K3) | b. |
| 2.4 Ost- und Südostwind | – | – | b.H. (H-a) | b. |
| 2.6 Étang de Berre | b. | ausreichend | b. | b. |
| 3.1 Küstenstrom | – | – | b. | b. |
| 3.2 Strom vor Häfen und Kanälen | b. | ausreichend | b.H. (b-013) | b. |
| 3.4 Seegang | – | – | b. (nach K4) | b. |
| 4.1 Betonnung | – | – | b.H. (b-009) | b. |
| 4.2 Große Leuchtfeuer | b. | ausreichend | b. | b. (nach K1) |
| 4.3 Seekarten | **nicht bestanden** (b-001) | strecken | b. (nach K5) | b. |
| 4.4 Verkehrsdienste und Funk | b.H. (H6) | ausreichend | b. (nach K6) | b. |
| 4.5 Wetterberichte | – | – | b. (nach K7) | b. (nach K8) |
| 5.1 Was die Vorlage regelt | **nicht bestanden** (b-002, b-003) | ausreichend | b.H. (b-011) | b. (nach K9) |
| 6.1 Überblick | – | – | b.H. (b-010) | b. (nach K10, K11) |
| 6.3 Nationalpark der Calanques | b.H. (b-008) | ausreichend | b.H. (b-008) | b. |
| 6.4 Meeresnaturpark und Reserve | – | – | b. (nach K12) | b. |
| 6.5 Ankern über Seegraswiesen | b.H. (b-015) | ausreichend | b.H. (b-015) | b. |
| 6.6 Künstliche Riffe und Fischgründe | b.H. (b-012) | ausreichend | b. | b. |
| 6.7 Militärische Gebiete | – | – | **nicht bestanden** (b-004) | **nicht bestanden** (b-004) |
| 6.8 Verbotszonen über Kabeln und an Wracks | b. | ausreichend | b. | b. |
| 6.9 Wasserflugzeuge | b. | ausreichend | b. | b. |

## Grenzen
- Das Ergebnis gilt für die Fassung 6202e1c. Ändert Q4.4 den Text (4.3, 5.1, 6.7 und die geschlossenen Abschnitte mit Hinweisen), gehören die betroffenen Haken erneut geprüft.
- Faktenpunkte (b-009 bis b-012) sind Fragen, keine Feststellungen; K8 stützt sich auf Fachseiten, nicht auf den Volltext der Météo-France-Verordnung.
- Nichts geschlossen, keine Freigabe geändert (Abschlüsse in Q4.5).
