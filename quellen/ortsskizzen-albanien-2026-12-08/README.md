# Ortsskizzen Albanien (Band 8) – 08.12.2026

Grundlage der sieben Ortsskizzen im Portolan-Ortsskizzen-Stil (`site/PORTOLAN-STYLE.md`), Queue #265, Bandkommentar „Adria Band 8 – Albanien: Bildabgleich und Zuordnung 08.12.2026“.

- `apifetch.py`: Abruf über die OSM-API 0.6 (`/map`, kachelweise) am 08.12.2026, gefiltert auf Küste, Molen, Seezeichen, Orte und Grenzen (`osm-*.json`). Overpass war aus der Arbeitsumgebung nicht erreichbar.
- `nationalpark-karaburun-sazan-relation-7712363.json`: Grenze des Meeresnationalparks aus OSM-Relation 7712363 (in OSM mit Einrichtung 2010; die Neufassung nach Beschluss Nr. 59/2022 ist damit nicht geprüft).
- `butrint-see-relation-6784668.json`: Butrint-See aus dem OSM-Multipolygon 6784668. Die Nationalparkgrenze Butrint stammt aus OSM-Weg 360970478 (in `cfg-ksamil.json`).
- `gen_osm.py` und `ortsskizze.py`: Generator aus Band 6 (PR #1300), ergänzt um Küsten aus einem einzigen Weg und um Binnengewässer. Aufruf: `python3 gen_osm.py ziel.svg cfg-<ort>.json osm-<ort>.json`, danach PNG mit Playwright/Chromium (vierfach).

Kartendaten © OpenStreetMap-Mitwirkende, ODbL 1.0. Seezeichen nach OpenSeaMap; wo vermerkt, Kennungen nach NGA Pub. 113 (November 2025). Skizzen, nicht zur Navigation.
