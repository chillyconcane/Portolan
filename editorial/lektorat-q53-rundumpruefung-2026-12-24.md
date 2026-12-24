# Lektorat Q5.3 – Marokko und Algerien Band 1 (Reviergrundlagen), 24.12.2026

Buchbranch `buch/revier-marokko-und-algerien-grundlagen` (geprüft auf 50fa11f, nach Q5.2 #3547) · NACHARBEIT #1682 · INITIAL #1373 · Stufe gering
Grundlage: `docs/LEKTORAT.md`, `templates/qa/ki-muster.yml`, die Berichte vom 23.12.2026, `style` aus `ghostwriter.yml`. Gelesen: Teil „Manuskript“ aller 16 Abschnitte mit offenen Lektoratsläufen (2.2, 2.4, 4.1 bis 4.5, 5.2 bis 5.6, 6.1, 6.2, 6.5, 6.6; davon 2.4, 4.2, 5.5, 6.6 nach Q5.2 erneut) und die Bandbeschreibung. Die 17 am 23.12. geprüften Abschnitte blieben unberührt. Zusatzprüfungen: Abschnittsverweise (alle 22 stimmen), gerade Apostrophe, Doppelleerzeichen, doppelte Wörter, Zeichensetzung, KI-Muster (Liste `templates/qa/ki-muster.yml`: keine Treffer), Platzhalter in Ziel und Kurzbeschreibung (keine). Keine gerenderte Ausgabe, daher keine Prüfung von Umbruch und Layout. Keine Feuerkennungen in den 16 Abschnitten.

## Ergebnis kurz
- **Struktur mit Ausführlichkeit:** 15 von 16 Abschnitten bestanden (13× ausreichend, 5.4 und 5.6 „knapp, Quellen ausgeschöpft“). Nicht bestanden: **6.6** (Ausführlichkeit „strecken“: Nationalpark El Kala steht nur in der Liste „nicht belegt“, ohne eigene Angabe; die Lage der Gebiete fehlt).
- **Sprachlektorat:** 16 von 16 bestanden (mit Hinweisen zu 4.4, 4.5, 5.2, 5.3).
- **Schlusskorrektur:** 16 von 16 bestanden (nach den 8 Korrekturen unten).
- Ziel und Kurzbeschreibung der 16 Abschnitte sind ausformuliert, keine Platzhalter.
- Keine KI-typischen Muster gefunden (keine ankündigenden Schlusssätze, keine Floskeln, keine Dreierreihen, keine Moral am Absatzende). Die vielen „nicht ermittelt“ und „nicht belegt (Stand 12/2026)“ sind Kennzeichnungen nach E11 und bleiben.
- Bandbeschreibung (`ghostwriter.yml`, 733 Zeichen) geprüft: ausformuliert, ohne interne Hinweise, alle Aussagen (Levante und Poniente, Scirocco, Einstrom und Gezeitenströme, Algerischer Strom, Seezeichen, Karten, Funk, Seenotrettung, Einklarieren, Verkehrstrennung, Thunfischnetze, Sperr- und Schutzgebiete) finden sich im Band. Nach Q5.4 erneut ansehen, falls sich Titel oder Inhalte ändern.

## Korrekturen (behoben, Inhalt unverändert)
| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| K1 | 2.4 | „Windstärke 6 bis 8 Bft“: Einheit doppelt, „Bft“ im Band nirgends erklärt | „Windstärke 6 bis 8“ |
| K2 | 2.4 | „im Mittel ein- bis dreimal und hält zwischen ein bis zwei Stunden und drei Tagen an“ (zwei Bereiche verschachtelt) | „… und dauert von ein bis zwei Stunden bis zu drei Tagen“ |
| K3 | 4.1 | „Pub. 113“ im zweiten Absatz nicht eingeführt | „Leuchtfeuerverzeichnis der NGA (Pub. 113)“ |
| K4 | 4.2 | „Als Übersegler“: Fachjargon, im Katalog „Cartes étrangères de complément“ | „Als ergänzende ausländische Karten“ |
| K5 | 5.3 | Zwischenüberschrift „Was an Bord Ärger macht“ umgangssprachlich, passt nicht zum Ton „wie ein Hafenhandbuch“ | „Einfuhr und Bargeld“ |
| K6 | 5.5 | Letzter Absatz mit rund 220 Wörtern, zwei Quellenlagen (Seglerberichte, Agentur) in einem Block | Absatz vor „Ein Agenturangebot …“ geteilt |
| K7 | 5.6 | „Wer … vorbeifährt, bleibt … außerhalb der 12-Seemeilen-Zone“ liest sich als Tatsache; 5.5 sagt „soll“ | „soll … außerhalb der 12-Seemeilen-Zone bleiben“ |
| K8 | 6.1 | „GIBREP“ im dritten Absatz ohne Einführung | „Im Meldesystem GIBREP meldepflichtig sind …“ |

## Befunde und Hinweise (offen)
Maschinenlesbar in `editorial/lektorat-q53-rundumpruefung-2026-12-24.yml` (19 Befunde).

| Nr | Abschnitt | Art | Befund | Richtung |
|---|---|---|---|---|
| b-001 | 6.6 | Ausführlichkeit (strecken) | Nationalpark El Kala nur in der Liste „nicht belegt“; Lage, Schutzstatus und Fläche der vier Gebiete (Al Hoceïma, Habibas, Banc des Kabyles, El Kala) fehlen. | Je Gebiet Lage und Status aus belegbarer Quelle (ANEF, RAC/SPA, UNEP/MAP) ergänzen oder „knapp, Quellen ausgeschöpft“ vermerken. Q5.4, danach 6.6 erneut. |
| b-002 | 2.4 | Aufbau | Der Absatz zu ONM und DGM (Wetterdienste) steht in einem Windabschnitt und doppelt zu 4.4 (DGM). Die Verschiebung nach 4.4 aus S3 vom 23.12. wurde mit Q5.2 teilweise rückgängig gemacht. | Absatz nach 4.4 verschieben, in 2.4 Verweis. Q5.4. |
| b-003 | 2.4 | Fakt | „im April und Mai im Mittel ein- bis dreimal“: Zeitbezug fehlt (je Monat?). | Pub. 140 Mittelmeer, Scirocco prüfen. |
| b-004 | 2.2 | Fakt | „Von Oktober bis Mai“ (West) und „Von Mai bis Oktober“ (Ost) überschneiden sich in zwei Monaten. | Quelle (Pub. 131 / 140) nachsehen, Zeiträume trennen. |
| b-005 | 2.2 | Sprache | „Poniente“ wird in 2.2 verwendet, ohne dass ein Absatz erklärt, dass es der Westwind der Meerenge ist (Levante schon). | Satz zu Poniente (Westwind) einfügen, Bezug zum Vendaval klären. |
| b-006 | 4.1 | Fakt | Ausgabe und Stand von Pub. 113 fehlen (1.2 nennt November 2025). | „Pub. 113, Ausgabe November 2025“ nach Quellenprüfung. |
| b-007 | 4.3 | Ausführlichkeit | Rufzeichen, MMSI und Telefon der beiden Zentralen fehlen. | Aus Pub. 140 oder SASEMAR ergänzen, falls belegbar. |
| b-008 | 4.4 | Sprache | „im aktuellen Verzeichnis der Sender“ ohne Titel; Spalte „Stand: in Betrieb“ ohne Datum und Quelle. | Verzeichnis benennen (ITU / Pub. 117), Stand je Zeile. |
| b-009 | 4.5 | Aufbau | Der Notruf (UKW-Kanal 16, DSC auf Kanal 70) steht erst im letzten Satz nach der Zeile „nicht ermittelt“. | Notrufsatz an den Anfang. Q5.4. |
| b-010 | 4.5 | Fakt | „MRCC Algier“ (Tabelle) und „CNOSS“ (Text): Verhältnis nicht erklärt. | Klären, ob dieselbe Stelle, und im Text benennen. |
| b-011 | 4.2 | Sprache | Der erste Satz („NGA … DNC … ENC“) steht ohne Bezug zum Thema; DNC und ENC sind nicht erklärt; der Katalogabsatz hat rund 190 Wörter. | Satz einbetten oder erklären, Absatz gliedern. |
| b-012 | 5.2 | Sprache | „Abfertigungshäfen“ in 5.2, „Einklarierungshafen“ in 5.3 und 5.5. | Eine Form festlegen (buchweit). |
| b-013 | 5.3 | Sprache | „dort dauert die Abfertigung zwei bis drei Stunden“: Bezug unklar (Tanger oder beide). | Ort nennen. |
| b-014 | 5.4 | Fakt | „Yachten halten Abstand“ (Peñones) ohne Beleg. | Quelle (Pub. 131 / MITECO) oder als Empfehlung kennzeichnen. |
| b-015 | 5.5 | Fakt | Visumfrist und Ausrüstungsverbote mit „(AA)“ ohne Stand; die Visaangabe hat keinen eigenen Beleg. | AA Algerien mit Stand nennen (2.12.2026 wie in 5.6 und 6.5). |
| b-016 | 6.1 | Aufbau | Absatz 3 ist ein Revisionsvermerk (Pub. 131, Juli 2025 gegen August 2026), kein Wissen für den Leser. | In die Quellenzeile verschieben, „nicht ermittelt“-Satz behalten. |
| b-017 | 6.2 | Fakt | Kennzeichnung der Netze ohne Quelle und Stand. | Quelle (Pub. 131 / spanische Hafenkapitanerie) nennen. |
| b-018 | 6.5 | Fakt | Sicherheitshinweis von 1999 ohne Quelle im Text. | „(Pub. 131, Abschn. 6.1)“ ergänzen (laut Notiz in 5.5 bestätigt). |
| b-019 | Buch | Buchweit | BRZ und Windstärke/Beaufort werden in Kapitel 1 nicht erklärt (BRZ in 6.1, Windstärken in 2.4); 1.3 (geschlossen). | Zeile in 1.3 beim Wiederöffnen. |

## Ergebnis je Abschnitt
Struktur mit Ausführlichkeit (S), Sprache (L), Schlusskorrektur (K). „b.“ = bestanden, „b.H.“ = bestanden mit Hinweisen, „n.b.“ = nicht bestanden.

| Abschnitt | S | Ausführlichkeit | L | K |
|---|---|---|---|---|
| 2.2 Straße von Gibraltar | b.H. (b-004) | ausreichend | b.H. (b-005) | b. |
| 2.4 Algerische Küste | b.H. (b-002, b-003) | ausreichend | b. (nach K1, K2) | b. |
| 4.1 Betonnung und Leuchtfeuer | b.H. (b-006) | ausreichend | b. (nach K3) | b. |
| 4.2 Seekarten und Vermessung | b. | ausreichend | b.H. (b-011) | b. (nach K4) |
| 4.3 Verkehrsüberwachung und UKW | b.H. (b-007) | ausreichend | b. | b. |
| 4.4 Wetterberichte und Küstenfunk | b. | ausreichend | b.H. (b-008) | b. |
| 4.5 Seenotrettung | b.H. (b-009, b-010) | ausreichend | b.H. (b-010) | b. |
| 5.2 Drei Staaten auf einer Küste | b. | ausreichend | b.H. (b-012) | b. |
| 5.3 Marokko | b. | ausreichend | b.H. (b-013) | b. (nach K5) |
| 5.4 Ceuta, Melilla und die spanischen Inseln | b.H. (b-014) | knapp, Quellen ausgeschöpft | b. | b. |
| 5.5 Algerien | b.H. (b-015) | ausreichend | b. (nach K6) | b. |
| 5.6 Grenzübergänge auf See | b. | knapp, Quellen ausgeschöpft | b. (nach K7) | b. |
| 6.1 Verkehrstrennungsgebiet | b.H. (b-016) | ausreichend | b. (nach K8) | b. |
| 6.2 Thunfischnetze | b.H. (b-017) | ausreichend | b. | b. |
| 6.5 Sicherheit | b.H. (b-018) | ausreichend | b. | b. |
| 6.6 Schutzgebiete | **n.b.** (b-001) | **strecken** | b. | b. |

Ergebnis: Struktur bestanden mit Hinweisen (15 von 16), Sprache bestanden mit Hinweisen, Schlusskorrektur bestanden mit Hinweisen. Das Schließen ist nicht Teil dieses Auftrags (Q5.5); 6.6 und die Abschnitte mit Faktenhinweisen (b-003, b-004, b-010, b-014, b-015, b-017, b-018) bleiben bis Q5.4 offen.
