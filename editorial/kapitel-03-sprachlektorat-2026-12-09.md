# Sprachlektorat Kapitel 3 – Koper und Izola (09.12.2026)

## 1. Umfang

- **Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `ef5efd6` (nach PR #1798)
- **Prüfart:** Sprachlektorat nach `docs/LEKTORAT.md`, dazu eine unabhängige Kurzprüfung der Struktur, weil die Strukturnachprüfung vom selben Thread kam, der den Text überarbeitet hatte
- **Umfang:** Kapitel 3 vollständig (3.1 bis 3.4, Manuskript), Kapitel-README, Bildunterschrift und Bild der Skizze `img-02-03-koper-lageplan`
- **Gelesene Referenzen:** Buchprofil `ghostwriter.yml` (`style`), Stimme in `assistant.yml`, `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Hauptbranch, Stand 08.12.2026), `templates/qa/ki-muster.yml`, Strukturberichte `kapitel-03-strukturlektorat-2026-12-09.md` und `-nachpruefung.md`, Strukturlektorat Kapitel 5 (b-012), INITIAL-Issue #1305
- **Auftrag:** Peter hat das Umsetzen der Hinweise und das Öffnen der Abschnitte freigegeben (über den Koordinator, 09.12.2026); Abschnitte erst nach Bestehen schließen.

## 2. Stimme

`assistant.yml` nennt als Standardstimme der Bibliothek Imperfekt in der dritten Person. Das Buchprofil dieses Bandes (`style.tense: Präsens`, „knapp und nüchtern, wie ein Hafenhandbuch“) und die Portolan-Kurzregel („Sachliches Präsens“) legen für diesen Band Präsens fest, und alle Kapitel des Bandes sind im Präsens geschrieben. Das Buchprofil ist die spezifischere Vorgabe; geprüft wurde gegen Präsens. Kapitel 3 hält das Präsens durchgehend. Keine Rückfrage nötig.

## 3. Unabhängige Kurzprüfung der Struktur

| Punkt | Ergebnis |
|---|---|
| Marinas bei ihren Orten | stimmt: Marina Koper in 3.2, Marina Izola in 3.3, Skizze der Marina Koper beim Text |
| 3.4 nur Slowenien-Spezifisches | **teilweise:** Unter „Personen und Schiff“ standen noch drei allgemeine Sätze (Staatsangehörigkeit, Flagge und Zollstatus, Marinaplatz), dazu die Floskel „Angaben ohne Gewähr“ (b-010, b-011) |
| keine Recherchevermerke im Lesetext | **nicht erfüllt:** „Angaben aus früherer Recherche, nicht aktuell beim Betreiber bestätigt“ (3.2, 3.3), „ist nicht aktuell bestätigt“ (3.3), „amtliche Angaben, abgerufen Dezember 2026“ und „sind … beschrieben“ (3.4) (b-006, b-009, b-012, b-013) |
| Themen am Ort als `####` | bandweit offen, wie schon in Kapitel 5 (b-016) |

Die Strukturnachprüfung hat damit zu viel bestätigt. Die Abweichungen waren klein und sprachlich behebbar; sie sind in diesem Lauf mit erledigt.

## 4. Gesamteinschätzung

Knapper, sachlicher Hafenhandbuch-Ton, sicheres Präsens, keine KI-typischen Muster (Musterliste ohne Treffer, vor und nach der Überarbeitung). Erhalten bleiben sollten die kurzen Warnsätze (Fischnetze, unzuverlässiges Molenfeuer) und die klare Trennung von Berufsschifffahrt und Yachten. Schwächen waren Bezüge in 3.1, Bearbeitungsvermerke im Lesetext und Listen mit nur einem Punkt.

## 5. Befunde

| Nr. | Abschnitt | Schwere | Befund | Stand |
|---|---|---|---|---|
| b-001 | 3.1 | mittel | „zwischen Rt Ronco und Rt Debeli, 5 sm NO“: Bezug unklar | umgesetzt |
| b-002 | 3.1 | gering | „Sie bezeichnet ein … Westkardinalzeichen“: Objekt vor Subjekt | umgesetzt |
| b-003 | 3.1 | gering | „0,5 km“ statt Seemeilen (Profil) → „0,3 sm“ | umgesetzt |
| b-004 | 3.1 | gering | „Monte Sermino“ → „Srmin (Monte Sermino)“ (Landesschreibweise) | umgesetzt |
| b-005 | 3.2 | gering | Wiederholung „an der Westseite der Stadt“ | umgesetzt |
| b-006 | 3.2 | mittel | Bearbeitungsvermerk an der Marina Koper → Stand und Handlungshinweis | umgesetzt |
| b-007 | 3.2–3.4 | gering | Listen mit nur einem Punkt → Absätze | umgesetzt |
| b-008 | 3.2 | gering | Stand uneinheitlich „(2025)“ → „(Stand 2025)“ | umgesetzt |
| b-009 | 3.3 | mittel | „nicht aktuell bestätigt“, „aus früherer Recherche“ → ungeklärt mit Handlungshinweis, Stand | umgesetzt |
| b-010 | 3.4 | mittel | Floskel „Angaben ohne Gewähr.“ gestrichen | umgesetzt |
| b-011 | 3.4 | mittel | allgemeine Einreisesätze auf einen Satz verdichtet, Inhalt erhalten | umgesetzt |
| b-012 | 3.4 | mittel | „(amtliche Angaben, abgerufen Dezember 2026)“ → „(Stand Dezember 2026)“ | umgesetzt |
| b-013 | 3.4 | mittel | „sind … beschrieben“ → direkte Aussage mit Stand | umgesetzt |
| b-014 | 3.4 | gering | „darunter fällt“ → „darunterfällt“ | umgesetzt |
| b-015 | Band | mittel | „Koperski zaliv“ (3.1, Titel, Ortsregister, Skizze) gegen „Koprski zaliv“ (3.4, amtliche Karte); slowenisch ist Koprski zaliv | entschieden: Koprski zaliv; Text, Titel, Register, Bildunterschrift umgestellt, Skizzen #1801 |
| b-016 | Band | gering | Themen am Ort als `###` statt `####` (wie Kapitel 5, b-012) | entschieden: Gliederung bleibt bandweit („Ort – Thema“ als `###`) |

**Bandentscheidungen (Koordinator, 09.12.2026):** b-015 „Koprski zaliv“ im Text; Titel an drei Stellen, `story/places.yml` (alte Form als Alias), Bildunterschrift und Index umgestellt, Kennung `sec-03-01-koperski-zaliv` bleibt. Die Beschriftung der drei Skizzen (3.1, 3.2, 1.1) folgt über #1801. b-016: Gliederung bleibt bandweit, kein Umbau.

## 6. Ausgeführte Korrekturen

Alle Befunde b-001 bis b-014 sind in diesem Lauf umgesetzt (Auftrag: Hinweise umsetzen). Danach wurden alle vier Abschnitte vollständig neu gelesen; Inhalt, Zahlen und Kennungen sind unverändert bis auf die Umrechnung 0,5 km → 0,3 sm. Keine neuen Befunde.

## 7. Grenzen

- Faktenpunkte für 3.2 (Feuerkennungen Koper, Skizze gegen Pub. 113) und 3.4 (Grenzübergänge, Registrierung, b-004) sind im INITIAL-Issue #1305 noch offen. Wird dort Text geändert, die geänderten Sätze sprachlich kurz nachprüfen.
- Kein Faktenabgleich, keine Schlusskorrektur.

## 8. Ergebnis

| Abschnitt | Ergebnis |
|---|---|
| 3.1 Koprski zaliv | bestanden (Skizzenbeschriftung über #1801) |
| 3.2 Koper | bestanden |
| 3.3 Izola | bestanden |
| 3.4 Anlaufen Sloweniens | bestanden |
| **Kapitel 3** | **bestanden**, 0 offene Hinweise (Skizzen über #1801) |

Das Ergebnis gilt nur für das Sprachlektorat dieser Fassung. Schlusskorrektur folgt getrennt.

Die Abschnitte 3.1 bis 3.4 sind für diesen Lauf geöffnet und bleiben offen, bis Peter sie wieder schließt (`freigabe.py <band> schliessen 3.1 3.2 3.3 3.4`).
