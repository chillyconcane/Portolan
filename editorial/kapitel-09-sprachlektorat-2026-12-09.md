# Sprachlektorat Kapitel 9 – Pula

- **Buch:** Golf von Triest, Slowenien und Westistrien (Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `01f2de2` (nach Strukturlektorat, PR #1814)
- **Prüfart:** Sprachlektorat nach `docs/LEKTORAT.md` (Sachbuch, Revierführer), mit unabhängiger Nachprüfung der Struktur
- **Umfang:** Manuskript der Abschnitte 9.1 bis 9.3 vollständig; Kapitel-README und Recherche-Blöcke für den Zusammenhang. 9.4 ist im INITIAL-Issue #1305 blockiert (b-008) und nicht lektoriert, nur als Nachbartext gelesen.
- **Referenzen:** Buchprofil `ghostwriter.yml` (`style`), `assistant.yml` (`voice`), `templates/qa/ki-muster.yml`, `story/places.yml` (Luka Pula, ACI Marina Pula, Marina Polesana), Strukturberichte `editorial/kapitel-09-strukturlektorat-2026-12-09.md` und `…-nachpruefung.md`, sprachliche Vorbilder aus Kapitel 3 (Izola) und 4 (Piran, Portorož)
- **Nicht geprüft:** Faktenrichtigkeit (INITIAL-Issue #1305), Schlusskorrektur (eigener Lauf)
- **Datum:** 9. Dezember 2026

## Stimme

Geprüft gegen sachliches Präsens ohne Leseransprache (Buchprofil und Revierregeln; wie in Kapitel 1 bis 5). Kapitel 9 hält das durch; kein Befund.

## Nachprüfung der Struktur

Unabhängig vom Thread, der das Strukturlektorat geschrieben und überarbeitet hat, gegengeprüft:

- **Marinas in 9.3:** ACI Marina Pula und Marina Polesana stehen in 9.3, Marina Veruda als eigener Ort in 9.4. Stimmt. Abweichung: Beide Marinas standen als Liste mit nur einem Punkt unter eigener Überschrift, mit Bearbeitungsvermerk statt Stand. Im Sprachlektorat als Sätze gefasst (b-011, b-012).
- **Einfahrt und Wellenbrecherwarnung in 9.2:** stehen einmal in 9.2 „Luka Pula – Einfahrt“; 9.4 enthält die Warnung nicht mehr. Stimmt.
- **Feuer je Ort:** 9.2 Ansteuerung (Rt Kristo, Wellenbrecherkopf, Rt Verudica), 9.3 Hafen (Sveta Katarina, Sveti Andrija, Uljanik, Gat Rijeka), je mit Stand November 2025; 9.4 verweist für Veruda auf 9.2. Stimmt.
- **9.1 Überblick:** Lage, Einfahrt mit Bezugspunkt, Gliederung des Kapitels mit Verweisen auf 9.2 bis 9.4 und Kapitel 8. Stimmt.
- **Redaktionsvermerke:** In 9.3 standen noch drei Reste: „ist UKW-Kanal 9 verzeichnet“ (Quellenreferat), „gesondert zu klären“ (Arbeitsstand) und „Angaben aus früherer Recherche, nicht aktuell beim Betreiber bestätigt“. Gering, im Sprachlektorat behoben (b-009 bis b-011).
- **Außerhalb des Auftrags (9.4, blockiert):** Marina Veruda trägt denselben Bearbeitungsvermerk; der erste Absatz nennt Ankerplätze und Festmachertonnen „im äußeren und inneren Hafen“, die Liste darunter ein Ankerverbot im äußeren Teil. Beides beim Faktenpunkt b-008 in #1305 mit klären, nicht hier geändert.
- **Überschriften `###` gegen `####`:** bandweit offen (Strukturbericht b-010), nicht im Kapitel gelöst.

Ergebnis: Das Strukturergebnis **bestanden** hält; die Abweichungen waren Sprach- und Darstellungsreste, keine Gliederungsfehler.

## Gesamteinschätzung

Knapper Hafenhandbuch-Ton, Präsens durchgehend, Feuerlisten einheitlich. Schwächen lagen in zwei unklaren Bezügen (Entfernung zu Rt Kumpar, „eine Marina“), einer schiefen Begründung in der Wellenbrecherwarnung und in 9.3 bei Quellenreferaten und Bearbeitungsvermerken. 9.1 ist sprachlich in Ordnung.

## Befunde

| ID | Abschnitt | Schweregrad | Art | Befund | Umsetzung |
|---|---|---|---|---|---|
| b-001 | 9.2 | wesentlich | satzbau | „von Rt Kamenjak bis Rt Kumpar, 8 sm NW“: unklar, wovon NW | „bis zum 8 sm NW davon gelegenen Rt Kumpar“ |
| b-002 | 9.2 | gering | sprache | „führt der Fažanski kanal … heran“ ohne Ziel | „… auf Pula zu“ |
| b-003 | 9.2 | gering | sprache | „ist nicht hoch“, „Bei der Einfahrt“, „Vorsprung“ | „ist niedrig“, „Vor der Einfahrt“, „eine steile, 81 m hohe Landspitze“ |
| b-004 | 9.2 | gering | satzbau | „…, 0,7 sm SSO von Rt Kumpar eine Signalstation auf einem Fort“: Ellipse | „; auf einem Fort 0,7 sm SSO von Rt Kumpar steht eine Signalstation“ |
| b-005 | 9.2 | wesentlich | satzbau | „beschädigt: Die Einfahrt führt um das Feuer am Kopf, die Lücken sind keine Passage“: Doppelpunkt stellt eine falsche Begründung her, die Warnung steht zuletzt | „beschädigt. Die Lücken sind keine Passage; die Einfahrt führt um den befeuerten Kopf.“ |
| b-006 | 9.3 | gering | satzbau | „und … und“ in der Aufzählung der Hafenteiler | „sowie die flache Landzunge“ |
| b-007 | 9.3 | wesentlich | sprache | „dort liegen eine Marina“: welche, bleibt offen, obwohl 9.3 zwei Marinas nennt (vorgemerkt aus dem Strukturlektorat). Im inneren Hafen liegt ACI Marina Pula an der Riva (`story/places.yml`, pl-aci-marina-pula); Polesana liegt in Valelunga an der Nordseite. | „dort liegen ACI Marina Pula, …“ |
| b-008 | 9.3 | gering | sprache | „3 bis 6,1 m Tiefe“ | „Wassertiefe“ |
| b-009 | 9.3 | wesentlich | sprache | „Für die Hafenmeisterei Pula ist UKW-Kanal 9 verzeichnet“: Quellenreferat; „Hafenmeisterei“ gegen Überschrift und 9.4 („Hafenbehörde“); „(2025)“ ohne „Stand“ | „Die Hafenbehörde Pula hört UKW-Kanal 9 ab, die Lotsenstation Kanal 8 (Stand 2025).“ |
| b-010 | 9.3 | wesentlich | sprache | „Eine erforderliche Grenzabfertigung und der dafür zugelassene Anlaufpunkt sind gesondert zu klären.“: Arbeitsstand, für den Leser ohne Handlung (vorgemerkt aus dem Strukturlektorat) | Handlungshinweis wie in Piran (4.2): „Yachten, die von außerhalb des Schengen-Raums kommen, klären vor dem Anlaufen mit der Hafenbehörde, ob und wo in Pula die Grenzabfertigung möglich ist.“ Keine neue Tatsachenbehauptung; ob Pula Grenzübergang für Yachten ist, bleibt Faktenpunkt (siehe unten). |
| b-011 | 9.3 | wesentlich | sprache | ACI Marina Pula als Liste mit einem Punkt; „Angaben aus früherer Recherche, nicht aktuell beim Betreiber bestätigt“ ist Bearbeitungsvermerk | Satz mit Lage im inneren Hafen; „(Stand vor 2026; vor dem Anlaufen beim Betreiber erfragen)“ wie Izola (3.3) |
| b-012 | 9.3 | gering | sprache | Marina Polesana als Liste mit einem Punkt; „(Vallelunga)“ italienisch, `places.yml` „Valelunga“; „abgerufen“, „nennt der Betreiber nicht“ referieren die Quelle | „liegt in der Bucht Valelunga …“, „(Stand Dezember 2026)“, „Größte Bootslänge und Wassertiefe gibt er nicht an; beides vor dem Anlaufen erfragen.“ |
| b-013 | 9.3 | gering | sprache | „In der Mitte des inneren Hafens nimmt die Tiefe von 27 auf 9 m ab.“: Richtung fehlt | offen: Richtung aus der Quelle (Pub. 131, 20.10) ergänzen; ohne Beleg keine Ergänzung |

## Ausgeführte Korrekturen

Peter hat das Umsetzen der Hinweise und das Öffnen der Abschnitte freigegeben (09.12.2026, über den Koordinator). b-001 bis b-012 sind umgesetzt, b-013 bleibt offen. Zahlen, Kennungen und Inhalt sind unverändert. Einzige inhaltliche Präzisierung ist b-007: Die Marina im inneren Hafen ist benannt, gestützt auf die Lage aus `story/places.yml` (ACI Marina Pula im inneren Hafen, Polesana in Valelunga) und 9.1 („ACI Marina Pula an der Riva“). In den Recherche-Blöcken von 9.2 und 9.3 steht je ein Überarbeitungsvermerk.

## Faktenpunkte für #1305 (nicht Teil dieses Lektorats)

1. 9.3: Ist Pula ein Grenzübergang für Yachten (Einklarierungshafen), wie es 7.3 für Rovinj sagt? Wenn belegt, den Hinweis aus b-010 konkret fassen.
2. 9.3: Richtung der Tiefenabnahme im inneren Hafen (b-013).

## Zweite Prüfung

9.1 bis 9.3 nach den Korrekturen vollständig neu gelesen. Bezüge eindeutig, keine Quellenreferate oder Arbeitsstände im Lesetext, Präsens durchgehend, keine KI-Muster nach `templates/qa/ki-muster.yml` (keine Schlussmoral, keine Dreierreihen, keine Ankündigungen). Die zweite Prüfung stammt vom selben Thread, der korrigiert hat; sie ist nicht unabhängig.

## Ergebnis

**Bestanden mit Hinweisen** für 9.1 bis 9.3 (Sprachlektorat dieser Fassung). Offen: 1 Hinweis (b-013, an den Faktenabgleich). Schlusskorrektur steht aus. Kein Ergebnis zur Faktenlage; keine Freigabe durch diesen Bericht.

## Abschluss der Abschnitte

9.1 bis 9.3 bleiben geöffnet (`status: revision`), bis die Schlusskorrektur bestanden ist; schließen nur Peter.
