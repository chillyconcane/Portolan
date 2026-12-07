# Ortsliste – Adria Band 2

Stand: 07.12.2026. Geprüfter Ausgangscommit: cafe8d987c42f5bfa01d387cd731914681f98ffe.
Auftrag: Ortsregister an die benannten Locations und die neue Untergliederung anpassen.

## Ergebnis

- 90 Orte in `story/places.yml`, davon 78 ergänzt. Vorhandene Orts-IDs erhalten.
- Alle Orte mit gültigen Abschnitts-IDs verknüpft; weitere Erwähnungen nach Namen und dokumentierten Aliasnamen erfasst.
- 102 Zuordnungen zu benannten Unterabschnittsüberschriften in `research/ortsverknuepfungen-2026-12-07.yml` gespeichert, mit Orts-ID, Abschnitts-ID, Dateipfad, Überschrift und laufender Überschriftennummer.
- Native Buch-Orte unterstützen Abschnittsbezüge. Die zusätzliche Unterabschnittszuordnung ist eine maschinenlesbare Begleitdatei; sie erzeugt keine neue native Bedienfunktion.
- 26 Orte mit strukturierten Dezimalgrad-Koordinaten in `position.lat` und `position.lon`: zehn vorhandene Positionen unverändert erhalten, 16 ausdrücklich dem benannten Ort zugeordnete Positionsangaben aus dem Manuskript ergänzt. Herkunft und Genauigkeit sind mitgespeichert (`source: text`, Übersichtspunkt mit Genauigkeitsangabe 1 sm).
- 64 Orte ohne eindeutig zugehörige eigene Koordinate im vorhandenen Material. Vollständige maschinenlesbare Liste unter `missing_positions` in der Begleitdatei. Keine Stadt-, Zufahrts- oder Nachbarposition als Marina- oder Ankerplatzposition übernommen.

## Prüfung und Grenzen

Projektvalidierung bestanden. Alle Orts- und Abschnitts-IDs, Überschriften samt laufender Nummer und die 16 wörtlichen Positionsbelege gegen ihre Dateien geprüft. Die zehn bestehenden Positionseinträge einschließlich Herkunft und Genauigkeit unverändert. Kein Manuskript geändert.

Diese Pflege umfasst keine neue externe Positionsbestätigung, keinen erneuten nautischen Faktenabgleich und keine Freigabe als Ansteuerungswegpunkte. Bestehende sachliche Prüfhinweise und Buchfreigaben bleiben bestehen. Keine Codeänderungen.
