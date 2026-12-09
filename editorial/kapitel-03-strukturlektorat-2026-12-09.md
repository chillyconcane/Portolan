# Strukturlektorat Kapitel 3 – Koper und Izola (09.12.2026)

## 1. Umfang

- **Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `6c846cf`
- **Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md` (nur Diagnose, keine Textänderung)
- **Umfang:** Kapitel 3 vollständig: 3.1 Koperski zaliv, 3.2 Koper, 3.3 Izola, 3.4 Anlaufen Sloweniens, dazu Kapitel-README und die beiden Skizzen (Bildunterschriften und Alternativtexte)
- **Voraussetzung:** Alle vier Abschnitte sind im INITIAL-Issue #1305 erledigt; `chapter_revision.py` meldet „verfügbar“.
- **Gelesene Referenzen:** Portolan-Kurzregel (`site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md`), Revierübersichten Abschnitt 7 und 8, Stimme aus `assistant.yml`, Buchprofil `ghostwriter.yml` (Zielgruppe), zum Vergleich der Gliederung 1.1, 2.3, Kapitel 4 und 5.1; offene Befunde in `editorial/restpunkte-umgebung-2026-12-07.yml`.
- **Nicht Gegenstand:** Faktenabgleich (gehört in den INITIAL-Issue), Sprachlektorat, Schlusskorrektur. Die frühere Strukturprüfung vom 07.12. (`pr-003`) betraf nur die ortsbezogene Untergliederung.

## 2. Gesamteinschätzung

Das Kapitel folgt der Küste sinnvoll: erst die Bucht, dann Koper, dann Izola, zuletzt das Anlaufen des Landes. Die Lageskizze der Bucht steht richtig am Kapitelanfang. Erhalten bleiben sollten die knappe Buchtbeschreibung in 3.1 und die klare Trennung von Personen- und Schiffsformalitäten in 3.4.

Die Struktur trägt aber die Hauptaufgabe des Kapitels noch nicht: Wer Koper oder Izola mit einer Yacht anlaufen will, findet am Ort selbst weder Ansteuerung noch Liegeplatz. Die Marinas beider Orte stehen in 3.4 unter den Landesformalitäten, 3.2 handelt fast nur von der Berufsschifffahrt, und 3.3 beschreibt einen „kleinen Hafen“, während 3.4 die „größte Marina Sloweniens“ in Izola nennt, ohne dass klar wird, wie beides zusammenhängt. Dazu kommen in 3.2 und 3.4 Sätze, die Schlüsse verneinen, die der Leser nie gezogen hat, und ein Bezug auf einen Recherchefall, den der Leser nicht kennt.

## 3. Befunde

| Nr. | Abschnitt | Schweregrad | Befund | Richtung |
|---|---|---|---|---|
| b-001 | 3.4 | wesentlich | Marina Koper und Marina Izola stehen als `###` im Formalitätenabschnitt statt an ihren Orten. Die Skizze der Marina Koper steht in 3.2, ihr Text in 3.4. Kapitel 4 hält Marina Portorož am Ort (4.3), Kapitel 2 die Marinas in 2.3. | `### Marina Koper` nach 3.2, `### Marina Izola` nach 3.3 verschieben; den Vorbehalt zu Kapazitäten jeweils als Stand an die Angabe hängen. |
| b-002 | 3.3 | wesentlich | Izola beschreibt nur einen kleinen Hafen an der Westseite, „Yachten, Fischern und Passagierschiffen vorbehalten“. Die Marina Izola (rund 700 Plätze) erscheint erst in 3.4. Ob Stadthafen und Marina dieselbe Anlage sind und wie sie zueinander liegen, bleibt offen. | In 3.3 Stadthafen und Marina als getrennte Orte mit ihrer Lage zueinander führen. **Frage:** Wo liegt die Marina Izola im Verhältnis zum Hafen an der Westseite? |
| b-003 | 3.2 | wesentlich | Koper hat keine Ansteuerung und keine Seezeichen für Yachten. Die Skizze zeigt die Einfahrtsfeuer von Marina und Stadthafen, der Text nennt keines. Der Abschnitt beantwortet nicht, wie eine Yacht Koper anläuft und wo sie liegt. | Ansteuerung, Einfahrten und Feuer ergänzen (Kennungen aus dem Feuerabgleich des Bandes). Das ist Recherche- und Schreibarbeit, kein Umstellen. |
| b-004 | 3.4 | wesentlich | Reihenfolge: Der Abschnitt beginnt mit Verfahren der Handelsschifffahrt (Voranmeldung, Lotsenpflicht über 500 BRZ). Das für die Zielgruppe Wesentliche (Personen, Schiff, Registrierung) steht dazwischen, VTS für Schiffe ab 300 BRZ bzw. Sportboote ab 45 m danach. Wo eine Yacht einklarieren kann, fehlt ganz (schon offen als b-004 in `restpunkte-umgebung-2026-12-07.yml`). | Für Yachten ordnen: Personen (Schengen) → Schiff (Zoll, Registrierung, Einklarierungshafen) → Funk und VTS → Karten. Handelsschiffsverfahren knapp ans Ende oder auf einen Satz kürzen. |
| b-005 | buchweit | mittel | 3.4 ist der einzige Länderabschnitt zu Formalitäten im Band. Für Italien (Kapitel 1 und 2) und Kroatien (Kapitel 5, Umag als erster kroatischer Hafen) gibt es keinen; 1.1 verweist Einreise an den Überblicksband. | **Frage:** a) 3.4 auf slowenische Besonderheiten (VTS, Karten, Einklarierungshafen) kürzen und für Allgemeines auf den Überblicksband verweisen (empfohlen); b) gleichartige Abschnitte für Italien und Kroatien anlegen; c) so lassen. |
| b-006 | 3.2 | wesentlich | Verneinende Schlussfolgerung im Lesetext: „daraus folgt keine allgemeine Lotsenpflicht für Sportboote“. Der Text widerlegt einen Schluss, den der Leser nicht gezogen hat (Kurzregel: keine Prüfvermerke im Manuskript). | Sagen, was gilt, oder offen benennen, was nicht geklärt ist. |
| b-007 | 3.4 | wesentlich | „aus einer einzelnen Zurückweisung lässt sich keine allgemeine Transitregel ableiten“ bezieht sich auf einen Fall, der im Buch nicht vorkommt: ein Rest der Recherche im Lesetext. Ebenso „Eine pauschale Pflicht … ist nicht belegt“ und „Daraus folgt keine pauschale VTS-Teilnahmepflicht jeder kleinen Yacht“. | Recherchebezug streichen; positiv formulieren, was vor der Reise zu klären ist. |
| b-008 | 3.4 | wesentlich | Der Schlussabsatz („Orientierungsangaben aus früheren Recherchen …“) ist ein belehrender Schlussabsatz mit Bearbeitungsgeschichte und steht weit weg von den Angaben, die er einschränkt. | Auflösen: Stand und Vorbehalt direkt an die Marina-Angaben (siehe b-001). |
| b-009 | buchweit | mittel | Das Muster aus b-006 bis b-008 (verneinende Schlüsse, nachgestellte Vorbehaltsabsätze) steht auch außerhalb von Kapitel 3, z. B. am Ende von 2.3 und 4.3. | Beim Sprachlektorat der übrigen Kapitel gezielt prüfen; einheitliche Form für Stand und Vorbehalt festlegen. |
| b-010 | 3.2 | mittel | Die Warnung vor Fischnetzen „im Golf von Triest … bis zu 3 sm vor der Küste“ gilt für den ganzen Golf, steht aber nur bei Koper. | In den Überblick 1.1 oder in 3.1 verschieben; bei Koper höchstens verweisen. |
| b-011 | 3.4 | gering | Die erste Zwischenüberschrift „Anlaufen Sloweniens“ wiederholt den Abschnittstitel; die Vorsilbe „Slowenien –“ in den übrigen Zwischenüberschriften ist im Abschnitt überflüssig. | Erste Zwischenüberschrift weglassen, Vorsilben kürzen. |
| b-012 | 3.1 | gering | Die Bucht hat keine Angaben zu Tiefen und Ansteuerung; die befeuerte Bake vor Rt Debeli steht ohne Kennung. Für einen Buchtüberblick vertretbar, wenn 3.2 und 3.3 die Ansteuerung tragen. | Nach b-003 prüfen, ob 3.1 einen Satz zur Ansteuerung braucht. |
| b-013 | Kapitel | gering | „Ziel des Abschnitts“ und „Kurzbeschreibung“ sind in allen vier Abschnitten und im README wortgleich. Die Recherche-Blöcke nennen „Stand 2011 der Vorlage“, der Lesetext schon 2025. Kein Lesetext, aber irreführend für spätere Bearbeitung. | Ziel als Funktion für den Leser formulieren; Recherche-Vermerke auf den Stand bringen. |

## 4. Empfohlene Reihenfolge und offene Entscheidungen

1. Entscheidung zu b-005 (Rolle von 3.4 im Band); empfohlen ist Variante a.
2. Umstellen nach b-001 und b-004 (ein Schreibauftrag für 3.2 bis 3.4, weil Text zwischen den Abschnitten wandert).
3. Inhalt nach b-002 und b-003 (braucht Recherche: Lage Marina Izola, Ansteuerung und Feuer Koper).
4. b-006 bis b-008 und b-010 bis b-013 im selben Schreibauftrag mit erledigen.
5. Danach Strukturlektorat Kapitel 3 wiederholen, erst dann Sprachlektorat.

Offene Autorentscheidungen: b-005 (Variante), b-002 (Lagefrage). Alle vier Abschnitte sind abgeschlossen; jede Änderung braucht vorher eine Öffnung durch Peter.

Beauftragte und ausgeführte Korrekturen: keine.

## 5. Ergebnis

| Abschnitt | Ergebnis |
|---|---|
| 3.1 Koperski zaliv | bestanden mit Hinweisen (b-010, b-012) |
| 3.2 Koper | nicht bestanden (b-003, b-006) |
| 3.3 Izola | nicht bestanden (b-002) |
| 3.4 Anlaufen Sloweniens | nicht bestanden (b-001, b-004, b-007, b-008) |
| **Kapitel 3** | **nicht bestanden**, 13 offene Hinweise |

Das Ergebnis gilt nur für das Strukturlektorat dieser Fassung. Es ist keine Freigabe und ändert keinen Status.
