# Rundumprüfung (Struktur mit Ausführlichkeit, Sprache, Schlusskorrektur): Provence und Golfe du Lion, Band 6: Von La Ciotat bis Cap Sicié

Stand 24.12.2026 · Buchbranch `buch/revier-provence-und-golfe-du-lion-von-la-ciotat-bis-cap-sicie` (Ausgang 0a31d59, Korrekturen in diesem PR) · Vollbehandlung Q4.3 · Stufe gering
Grundlage: `docs/LEKTORAT.md`. Gelesen: alle 6 Abschnitte (Teil „Manuskript“), die drei Kapitel-READMEs, NACHARBEIT #1704, INITIAL #1417, `ghostwriter.yml`. Quellenabgleich für die Ausführlichkeit und die Feuer: Bandauszug (Pub. 131, 19. Aufl. 2025, Abschn. 9.30 bis 9.35; List of Lights Pub. 113, Stand November 2025), alle 26 Feuer des Auszugs gegen den Text gelegt. Hafendaten stammen aus Hafenführern und sind im Text so gekennzeichnet; eine eigene Faktenprüfung dazu gehört in INITIAL #1417.
Umfang: 6 Abschnitte, zusammen etwa 2 560 Wörter im Manuskriptteil (309 bis 771 je Abschnitt).

## Ergebnis kurz

- Der Band ist nach Q4.2 inhaltlich dicht und durchgehend gekennzeichnet („nicht belegt, Stand 12/2026“). Fachlich gegen Pub. 131 und List of Lights stimmen alle Angaben zu Lage, Höhen, Entfernungen, Ankerplätzen und Feuern überein.
- Ausführlichkeit: 1 ausreichend (1.2), 2 knapp bei ausgeschöpften Quellen (2.1, 2.2), 3 strecken (1.1, 3.1, 3.2; 3.1 und 3.2 nur klein: je ein bis zwei fehlende Feuer).
- Neun kleine Sprach- und Sachkorrekturen sind im PR umgesetzt (Tabelle unten), kein neuer Sachinhalt über Pub. 131 und List of Lights hinaus.
- 10 Hinweise offen (siehe `lektorat-rundumpruefung-2026-12-24.yml`).
- Ergebnis: Struktur **bestanden mit Hinweisen**, Sprache **bestanden mit Hinweisen**, Schlusskorrektur **bestanden** (Fassung nach den Korrekturen). Haken im NACHARBEIT-Issue #1704 nur bei der Schlusskorrektur; Struktur und Sprache bleiben offen, solange gestreckt und umgesetzt wird (Q4.4). Der Haken „Bandbeschreibung“ bleibt offen (b-009). Keine Abschlüsse, keine Freigabe.

## Strukturbefunde (offen)

| Nr | Abschnitt | Befund | Richtung |
|---|---|---|---|
| b-001 | 2.1, 3.1, 3.2 | Hafenblöcke „Stand 12/2026“ stehen als `####` unter fremden `###`-Orten (2.1 unter Baie de la Moutte, 3.1 nach Minengebiet unter La Coudoulière, 3.2 unter Cap Sicié). | Je Hafenort eigener Ort mit Eintrag im Ortsregister (Q4.4). |
| b-004 | 1.2 | Pflichtzonen des Nationalparks doppelt (Absatz „Beschränkungen“ und Block „Regeln für große Fahrzeuge“); Überschrift „Rade de Ceyreste“ steht für die ganze Bucht. | Doppelung streichen, Überschrift ändern, Ortsregister mitführen. |
| b-005 | 2.2 | Ort „Baie de Bandol“ nur ein Satz, Quelle gibt nicht mehr her; Sektoren des Feuers 6744 fehlen (unsicher). | Sektoren im Original prüfen. |
| b-010 | 1.2 | „Redaktionsstand“ und „Positionsangaben“ sind bandweit, stehen nur in 1.2. | Im Bandvorspann bündeln. |

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt (Quelle: Pub. 131, List of Lights) |
|---|---|---|
| 1.1 Bec de l'Aigle und La Ciotat | strecken | Werfthafen (Kai 1.610 m, Tiefen 1,3 bis 7,6 m, Schiffe bis 380 m, Werftlotsen; 9.31), Feuer 6724 und 6704 (b-003). |
| 1.2 Reede von La Ciotat | ausreichend | Alle Quellensätze des Auszugs sind verwendet. |
| 2.1 Les Lecques und Baie de la Moutte | knapp, Quellen ausgeschöpft | Alle Quellensätze und alle Feuer des Auszugs verwendet; Beaumelles ohne Hafendaten, nicht belegt. |
| 2.2 Bandol und Bendor | knapp, Quellen ausgeschöpft | Baie de Bandol nur ein Satz (b-005); Bendor und Gastplätze nicht belegt. |
| 3.1 Sanary und La Coudoulière | strecken (klein) | Feuer 6766 Sanary, Gegenmole (b-006). |
| 3.2 Le Brusc, Embiez, Rouveau und Cap Sicié | strecken (klein) | Feuer 6776.5 und 6778 Le Brusc (b-008). |

## Fachhinweise (offen, gehören in INITIAL #1417)

- b-002 (1.1): UKW-Kanal 8 im Text, „alle Capitainerien Kanal 9“ im Hafenblock, Lotsenposition 5°38,6′E gegen 5°38,5′E in Pub. 131 (2025).
- b-007 (3.1): Reservierungsweg und Höchstaufenthalt der Gäste in Sanary weichen von der Stadtseite ab.
- b-009 (Buch): Bandbeschreibung ohne Hafendaten und ohne Regeln für große Fahrzeuge.

## Umgesetzte Korrekturen (im PR)

| Abschnitt | Korrektur | Beleg |
|---|---|---|
| 1.1 | Lotsenpflicht: „für Gefahrgut“ ersetzt durch „für Fahrzeuge mit Kohlenwasserstoffen oder gefährlicher Ladung“ | Pub. 131 (2025) 9.31, S. 179 |
| 1.1 | Feuer Mole, Kopf: Takt 4 s ergänzt (Fl(2)R 4 s) | List of Lights Nr. 6716 |
| 1.1 | Komma in der Feuerzeile Môle Bérouard | Schlusskorrektur |
| 2.1 | Fehlender Artikel: „Der Port des Lecques …“ | Schlusskorrektur |
| 2.2 | Komma „Port Bandol, Q.R, …“ | Schlusskorrektur |
| 3.1 | „mit Mitte 1 sm südsüdwestlich“ ersetzt durch „mit dem Mittelpunkt“ | Sprachlektorat |
| 3.1 | „abhängig von den Abfahrten der Kreuzfahrer“ ersetzt durch „je nachdem, wie viele Dauerlieger gerade auf Fahrt sind“ (Kreuzfahrer = Kreuzritter; im Hafenverzeichnis steht „selon les départs en croisière“) | Figaro Nautisme, Port Sanary-sur-Mer, Abruf 24.12.2026 |
| 3.2 | „Der Hafen hat 835 Liegeplätze“ unter Cap Sicié: Bezug ergänzt („Der Hafen Le Brusc …“) | Sprachlektorat |
| alle | Feuerkennungen in die bandweite Zielform gebracht (Beispiele: `Iso.G 4 s`, `Fl.R 4 s`, `Fl(2)R 6 s`, `Oc(2)W 6 s`, `Q.R`); Abschnitte sind nicht freigegeben | `templates/qa/feuerkennungen.yml` (#1102) |
| README Kap. 1 bis 3 | Abschnittstitel an die Abschnittsdateien angeglichen (1.1, 1.2, 2.1, 3.2) | Schlusskorrektur |

## Sprachlektorat

Der Ton ist sachlich und einheitlich: kurze, belegte Sätze, Hafendaten nach Quellen gekennzeichnet, kein Pathos, keine Zusammenfassungsformeln. Auffällig war nur die Verwechslung „Kreuzfahrer“ (korrigiert) und die Wendung „mit Mitte“ (korrigiert). Das wiederkehrende Muster „Feuer (alle Stand 2025): …“ in langen Aufzählungen bleibt lesbar; eine Tabelle wäre die Alternative für Q4.4.

## Schlusskorrektur

Rechtschreibung, Zeichensetzung, Zahlenformate (Komma, Leerzeichen vor Einheit, Gradzeichen) und Verweise sind nach den Korrekturen stimmig. Der Querverweis in 1.2 auf den Band „Marseille und die Calanques“, Abschnitt 3.2, trifft den Abschnitt „Calanques: Nutzungszonen“ dort. Keine Prüfung von Seitenumbrüchen oder Drucklayout (keine gerenderte Ausgabe).

## Bearbeitungsreihenfolge (Q4.4)

1. b-003, b-006, b-008: fehlende Angaben ergänzen (1.1 mit Werfthafen, Feuer). 2. b-001, b-004, b-010: Gliederung und Doppelungen. 3. b-009: Bandbeschreibung. 4. Danach die betroffenen Abschnitte erneut prüfen (Struktur, Sprache, Schlusskorrektur).
