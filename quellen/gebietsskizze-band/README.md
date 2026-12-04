# Gebietsskizze: Ionisches Meer

Zugeordneter Band: `buch/ionisches-meer`; Arbeitsstand: `ghostwriter/buch/ionisches-meer`.
Gebiet nach Titel, Beschreibung und Kapitelgliederung dieses Bands; Kartenrahmen (West, Süd, Ost, Nord): (19.1, 36.1, 23.35, 40.0).
Der Rahmen umfasst das Revier und Umgebung zur Orientierung, er ist keine exakte Reviergrenze.

## Inhalt und Herkunft

Fünf nummerierte OSM-Orte: Kerkyra, Preveza, Argostoli, Kalamata, Korinth.
Die Zahlen im Bild entsprechen den Ortsnamen in der Legende; keine sich überlagernden Ortsbeschriftungen.
Ortspositionen stammen aus dem OSM-Werkzeug des Repositorys (`research/werkzeuge/openseamap/README.md`), über die Overpass API. Wegen Überlastung des Hauptservers wurde ein unabhängiger Endpunkt verwendet. Die Küstengeometrie stammt aus dem offiziellen OSM-Coastline-Datendienst: https://osmdata.openstreetmap.de/download/simplified-land-polygons-complete-3857.zip (zugehörige Dokumentation: https://osmdata.openstreetmap.de/data/land-polygons.html). Datenstand laut Paket-README; Projektion der Eingabe EPSG:3857, für die Skizze nach geografischen Koordinaten umgerechnet.
Abrufdatum: 03.12.2026. Küstendatenstand: 2026-12-02T23:00:00Z. Ortsdatenstand: 2026-12-03T12:31:48Z.
Endpunkt: https://maps.mail.ru/osm/tools/overpass/api/interpreter (GET, User-Agent Portolan-Gebietsskizzen/1.0).

Abfragen (vor Auswahl des bandspezifischen Ausschnitts):

```overpassql
[out:json][timeout:90];node["place"~"^(city|town)$"](29,-7,47,37);out body;
// Kleinere Orte zusätzlich gezielt: node[place](around:5000,BREITE,LAENGE);out body;
```

`kuestenlinien.geojson` enthält die vereinfachten OSM-Landpolygone im Kartenrahmen, zugeschnitten und mit der Datensatz-Nummer des Ursprungspakets; `orte.json` die ausgewählten OSM-Originalobjekte samt IDs, Namen und Koordinaten. Ortsmarkierungen verwenden ausschließlich diese abgefragten Koordinaten.
`gebietsskizze.svg` ist die Vektorquelle, `gebietsskizze.png` die Buchzuordnung als projektweites Bild (Rolle `book_image`, Zustand `approved`). Keine automatische Bildfreigabe und kein Manuskripteinbau.

## Lizenz und Grenzen

Kartendaten © OpenStreetMap-Mitwirkende, https://www.openstreetmap.org/copyright, ODbL 1.0 (https://opendatacommons.org/licenses/odbl/1-0/). Die abgeleiteten Geodaten werden unter derselben Lizenz bereitgestellt. Gestaltung der Skizze: Peter Löffler, auf Basis dieser Daten.
Gemeinschaftsdaten, nicht amtlich, möglicherweise unvollständig. Keine Tiefen, Fahrwasser, sicheren Routen oder vollständigen Seezeichen; nicht zur Navigation. Es handelt sich um eine schematische Küstenübersicht, nicht um eine Seekarte. Maßstab gilt am Mittelbreitengrad.

Zusätzliche kleinere Orte: Datenstand 2026-12-03T12:34:51Z; vollständige Abfrage in `kleinere-orte.overpassql`. Grundabfrage in `orte.overpassql`.

Bildzuordnung: `reference-images/ref-img-gebietsskizze-ionisches-meer.yml`, Bilddatei `reference-images/ref-img-gebietsskizze-ionisches-meer.png`; Projektzuordnung `buch/ionisches-meer`. SHA-256 der PNG-Datei: `ac49b03a418a9b2ff913fcf7aa27ae5ebe67a5b44e51bcd81c03749abd871e0b`.

## Persönliche Bildfreigabe

Die unveränderte Gebietsskizze wurde ausdrücklich freigegeben. Konto, Zeitpunkt, Bildprüfsumme, geprüfter Buchstand und persönlich verifizierter Bevollmächtigungsnachweis sind in `bildfreigabe.json` dokumentiert. Dies ist keine Manuskriptplatzierung und kein persönlicher Inhaltsnachweis für eine veröffentlichbare Auflage.
