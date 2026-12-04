# Reproduzierbarer Coverentwurf

Band: `buch/revier-provence-und-golfe-du-lion-camargue-golfe-de-fos-und-cote-bleue`. Gespeicherter Gestaltungsentwurf mit ausdrücklicher Buchbildfreigabe durch den verifizierten Repository-Eigentümer chillyconcane. Keine Abschnitts- oder Druckfreigabe. Rückenbreite illustrativ.

## Herkunft der Geometrie und Punkte

Küstengeometrie: OpenStreetMap-Mitwirkende, ODbL1.0, aus dem lokal gespeicherten Landpolygon-Datensatz, Stand02.12.2026 23:00UTC. Nautische Ortspositionen: ausschließlich die belegten Manuskriptpunkte in `source/revier-provence-und-golfe-du-lion-camargue-golfe-de-fos-und-cote-bleue/orte.json`, mit individueller Quellenkennung und Locator. OSM liefert keine Ortskoordinaten. Bbox und Beschriftungen stehen in `map-spec.json`. Keine Live-Abfrage und keine Navigationskarte.

## Reproduktion

Mit Python3 und NumPy, Matplotlib, Pillow: `MPLCONFIGDIR=/tmp/portolan-cover-mpl python3 render.py 0 1`. Eingaben sind auf diesen Band reduziert; der Renderer schreibt `assets/revier-provence-und-golfe-du-lion-camargue-golfe-de-fos-und-cote-bleue`. DejaVu Sans und Serif müssen lokal verfügbar sein. Vektor-Master und Vorschau stehen im Buchordner `cover/`; die Quellenordner enthalten alle zur erneuten Berechnung erforderlichen gespeicherten Geometriedaten.
