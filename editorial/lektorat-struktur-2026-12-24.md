# Strukturlektorat mit Ausführlichkeit: Band 4 Westalgerien (24.12.2026)

Prüfart: Strukturlektorat nach `docs/LEKTORAT.md`, mit Ausführlichkeit. Umfang: alle 8 Abschnitte (1.1 bis 4.2), vollständig gelesen, Fassung nach Q5.2 (`a6e3d7c`). Stufe gering. Sachbuch (Revierführer): geprüft wurden Aufbau, Zuordnung der Angaben zu Orten, Doppelungen und Ausführlichkeit; ein Faktencheck gehört nicht dazu (Faktenabgleich liegt im INITIAL-Issue #1379).

**Ergebnis: bestanden mit Hinweisen.** 12 offene Hinweise, 5 davon mittel (b-001, b-003, b-007, b-008, b-010), keine wesentlich oder blockierend. Die Gliederung nach Orten mit je einem Feuerblock trägt; die Küstenfolge der Kapitel springt jedoch zweimal zurück.

## Ausführlichkeit je Abschnitt

Manuskriptwörter (ohne Kopfblöcke), zum Vergleich Serienmedian 86 Wörter je Abschnitt (Vorprüfung 09.12.2026).

| Abschnitt | Wörter | Ergebnis |
|---|---|---|
| 1.1 Oued Kiss, Kelah und Ghazaouet | 795 | ausreichend; Gastliegeplätze und Versorgung nicht belegt (Q5.2), Quellen ausgeschöpft |
| 1.2 Habibas, Île Plane und Cap Falcon | 576 | ausreichend |
| 2.1 Beni Saf und Küste bis Cap Oulassa | 284 | ausreichend; Cap Oulassa selbst fehlt (b-005) |
| 2.2 Von Cap Tarsa bis Rachgoun | 419 | ausreichend; Honaïne knapp, Quellen ausgeschöpft (Pub. 131: ein Absatz) |
| 3.1 Golfe d'Oran und Mers el-Kébir | 527 | ausreichend |
| 3.2 Oran und Küste bis Cap Carbon | 639 | ausreichend |
| 4.1 Golfe d'Arzew, Arzew und Bethioua | 859 | ausreichend; Reede Arzew knapp (b-009) |
| 4.2 Mostaganem und Oued Cheliff | 319 | strecken (b-010): Hafenanlagen von Mostaganem fehlen |

## Befunde

Die maschinenlesbare Fassung steht in `lektorat-struktur-2026-12-24.yml`.

- **b-001 (1.2, 2.1, 2.2, mittel):** Die Küstenfolge springt. 1.2 (Cap Figalo bis Cap Falcon) liegt östlich von Beni Saf, 2.1 führt zurück nach Beni Saf, 2.2 (Cap Tarsa bis Rachgoun) liegt wieder westlich davon zwischen Ghazaouet und Beni Saf, Kapitel 3 geht ostwärts weiter. Ein Leser, der die Küste entlangsegelt, liest nicht in Fahrtrichtung.
- **b-002 (1.1, gering):** Der Block „Sportboote und Gastliegeplätze im Band“ gilt für alle Häfen, steht aber nur am Ende von 1.1. In 2.1, 3.2, 4.1 und 4.2 fehlt der Hinweis. Ein Ort für Bandhinweise (Vorspann) oder je Hafenabschnitt ein Satz.
- **b-003 (1.1, mittel):** „Gäste melden sich vor dem Einlaufen bei Hafenmeister und Küstenwache an“ hat keinen Beleg im Abschnitt; Q5.2 fand keine Betreiber- oder Behördenseite. Beleg nennen oder als nicht belegt kennzeichnen.
- **b-004 (1.2, gering):** Die beiden Schlussabsätze „Redaktionsstand“ und „Positionsangaben“ sind Bandhinweise am Ende von 1.2.
- **b-005 (2.1, gering):** Der Titel verspricht die Küste „bis Cap Oulassa“; das Kap selbst wird nicht beschrieben, nur zwei Berge „7 und 11 sm nordöstlich von Cap Oulassa“. Bezugspunkt der Entfernung klären.
- **b-006 (3.2, gering):** „außerhalb des Sperrgebiets“ in der Reede: Welches Sperrgebiet gemeint ist, steht im Abschnitt nicht (vermutlich Mers el-Kébir, 3.1).
- **b-007 (4.1, mittel):** Bethioua, Feuer: „Westwellenbrecher“ erscheint zweimal mit verschiedener Kennung (Fl.G 2 s und Fl(2)G 6 s); „Feuerhöhe und Tragweite nicht angegeben“ ist keinem Feuer zugeordnet.
- **b-008 (4.1, mittel):** „Strom setzt meist westwärts entlang dem Ufer und verlässt den Golf bei Arzew nach Osten“ wirkt widersprüchlich. Gegen Pub. 131 Abschn. 6.13 prüfen.
- **b-009 (4.1, gering):** Reede Arzew mit einem Satz, ohne Tiefe und Grund. Nur ergänzen, wenn Pub. 131 Abschn. 6.14 es hergibt, sonst „knapp, Quellen ausgeschöpft“.
- **b-010 (4.2, mittel):** Ausführlichkeit strecken. Mostaganem hat keine Angaben zu Becken, Kais und Tiefen; „Becken Nr. 2“ wird im Lotsenabsatz ohne Einführung genannt, und der Feuerblock nennt Nordmole, Môle de la Libération, Traverse Südwest und Jetée Nord, die im Text nicht vorkommen.
- **b-011 (buchweit, gering):** Quellenstand uneinheitlich. Die Recherchezeile nennt Pub. 131 „19. Auflage 2025“, die Befundnotizen in 1.1 und 3.2 „Pub. 131 (2026)“. Klären, ob eine neuere Ausgabe vorliegt, und Recherchezeile und „Stand 2025“ angleichen.

## Bandbeschreibung

`project.description` (515 Zeichen) und `description_short` sind ausformuliert, ohne Platzhalter und ohne interne Hinweise. Die Fakten stimmen mit dem Buch überein (Orte, Inseln, Lotsen- und Meldepflichten, Feuerstand 2025). Einziger Hinweis (in b-012 geführt): Der Band reicht bis zur Mündung des Oued Cheliff; die Beschreibung endet bei Mostaganem. Gering.

## Empfohlene Bearbeitungsreihenfolge und offene Entscheidungen

Zuerst b-001 (Bandaufbau, Autorentscheidung), dann b-007, b-008, b-010 (Quellenarbeit Pub. 131/113), danach b-002 bis b-006, b-009, b-011, b-012. Offene Autorentscheidungen: b-001, b-003, b-005, b-006, b-007, b-008. Umsetzung in Q5.4.

## Nicht geprüft

Keine Seitenumbrüche oder Layout. Keine Faktenprüfung gegen Seekarten oder Pub. 131/113 (nur als Fragen markiert).
