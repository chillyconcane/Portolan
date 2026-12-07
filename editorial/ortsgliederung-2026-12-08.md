# Norddalmatien – Ortsgliederung umgesetzt

8. Dezember 2026. Ausgangscommit `2d30e04ac9a950edccbe0cdd0708a31081eeb45c`. Ausdrücklicher Nutzerauftrag: „ortsgliederung für alle kapitel umsetzen, öffnen erlaubt, schreiben erlaubt“.

Alle zehn Kapitel durchgegangen; 30 Abschnitte neu gegliedert, zehn kurze Einzelorts-/Übersichtsabschnitte ohne künstliche zusätzliche Unterteilung belassen. 86 Orts-/ortsbezogene Zwischenüberschriften; bestehende Abschnitts-IDs und Kapitelstruktur erhalten. Yachtangaben aus Sammelabschnitten zu den passenden Orten verschoben.

Ortsregister: 135 Objekte, alle 23 ursprünglichen IDs erhalten. 150 genaue Zuordnungen zu Dateipfad, Abschnitt und tatsächlich vorhandener Überschrift. Das ist eine Begleitdatei zum nativen Abschnittsmodell, keine behauptete native Unterabschnitts-ID-Funktion.

Positionen: 13 vorhandene Angaben unverändert erhalten; 33 weitere explizit dem jeweiligen Objekt zugeordnete Buchtextpositionen als WGS84-Dezimalgrad übernommen. Insgesamt 46 Textpositionen, keine neue amtliche oder Autorbestätigung. Übersichtspunkte sind keine Einfahrts- oder Ankerwegpunkte. 89 objektspezifische Positionslücken bleiben mit ID und Begründung offen. Keine Ersatzpositionen und kein OSM-Lauf.

## Umfang je Kapitel

| Kapitel | Bearbeitete Abschnitte | Ortsbezogene Zwischenüberschriften |
|---|---:|---:|
| Pag | 4 | 11 |
| Südlicher Velebitkanal und Novigradsko more | 4 | 9 |
| Olib, Silba, Premuda und Molat | 4 | 14 |
| Zadar | 3 | 11 |
| Ugljan und Pašman | 2 | 5 |
| Dugi otok und Telašćica | 2 | 8 |
| Kornaten | 1 | 3 |
| Murter und Vodice | 3 | 7 |
| Šibenik und Krka | 3 | 7 |
| Primošten und Rogoznica | 4 | 11 |

## Belege und Grenzen

`story/places.yml`: native Orte, vorhandene IDs und Positionen erhalten. `research/ortsunterabschnitte.yml`: genaue Überschriftenzuordnung, Verschiebungen, übernommene Positionswortlaute mit Quellcommit sowie sämtliche Positionslücken. `research/ortsplan-2026-12-07.yml`: historischer Plan und Fortschreibung.

52 der 72 ursprünglichen Objekt-/Abschnittskandidaten besitzen jetzt konkrete Zuordnungen; 20 sind bisher nur erwähnt oder als Prüfplatzhalter vorhanden und werden ausdrücklich nicht mit leeren Ortsunterabschnitten aufgebläht. Stadt, Hafen, Insel und Marina bleiben getrennt. Lucina auf Molat und Lučina bei Brbinj bleiben getrennte Objekte.

Geprüft: alle 150 Überschriften-/Datei-/ID-Verknüpfungen, Eindeutigkeit der IDs, Erhalt bisheriger Abschnittsbezüge und Positionen. Sämtliche nautischen Zahlen, Quellenmarker und Bildreferenzen sind gegenüber dem Ausgangstext als Multimenge unverändert erhalten. Nach dem Aufteilen Satzanschlüsse und Bildzuordnung gezielt kontrolliert.

Neue Freigabeprotokolle für betroffene abgeschlossene Abschnitte: wieder geöffnet, Schreibfreigabe erneuert. Kein neuer Abschnittsabschluss. Diese Umgliederung ist kein erneuter nautischer Faktenabgleich. Offene Brücken-, Hafen-, Park-, Grenz- und Gebührenfragen bleiben offen. Keine Satz-/Druckkontrolle.

## Weiterer Ablauf

Für weitere unberührte Bände: kurze Bestands- und Identitätssichtung → Ortsgliederung und stabile Zuordnung → fachlicher Abgleich je Ort → Konsistenz- und Schlussprüfung. So müssen Belegzuordnungen und Verweise nach einer vollständigen Prüfung nicht erneut aufgeteilt werden. Dieser Hinweis dokumentiert die Arbeitsentscheidung, erteilt keine Freigabe für andere Bände.

## Weitere Fortschreibung: Betreiberpositionen

[Positionsrecherche](positionsrecherche-2026-12-08.md):4direkte Zuordnungen und4Marinas mit gesonderten Ansteuerungsbezügen;81notwendige Positionszuordnungen weiterhin offen. Historische89er-Liste entsprechend fortgeschrieben. Drei Betreiberwidersprüche bleiben offen.
