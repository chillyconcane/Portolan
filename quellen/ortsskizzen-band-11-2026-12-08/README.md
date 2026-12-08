# Ortsskizzen Band 11 – Vom Gargano bis zum Po-Delta (08.12.2026)

Grundlage der acht Bilder `img-11-…` (Queue #265, Bandkommentar Band 11, Befund b-012).

- **Bandübersicht** `img-11-01-gargano-po-delta-uebersicht`: `gen_overview11.py ../gebietsskizze-revier-20261204/kuestenlinien.geojson ziel.svg`. Vereinfachte OSM-Landpolygone (osmdata.openstreetmap.de, Stand 02.12.2026). Pianosa fehlt in diesem Datensatz und ist als Lagepunkt nach `story/places.yml` eingetragen.
- **Ortsskizzen** (Vieste, Tremiti, Termoli, Pescara, Ancona, Rimini, Porto Corsini): `python3 gen_osm.py ziel.svg <bild-id>.json osm-<ort>.json`, im Ordner aufrufen. Daten aus der OSM-API 0.6, abgerufen 08.12.2026, auf Küste, Molen, Wasserflächen und Seezeichen gefiltert. Pescara: Wasserfläche aus der Relation 13095454 („Porto Canale“); Porto Corsini: südlicher Außenwellenbrecher aus dem unbenannten Weg 578780723.
- Beschriftete Kennungen nach dem jeweiligen Abschnittstext (Pub. 113, November 2025). Sterne ohne Beschriftung zeigen weitere Feuer nach OpenSeaMap, ungeprüft. Pescara: in OSM ohne Feuer, deshalb keines eingezeichnet.
- PNG-Vorschau mit Chromium (Playwright), 4-fache Auflösung des SVG-Masters.

© OpenStreetMap-Mitwirkende, ODbL 1.0 (https://www.openstreetmap.org/copyright). Skizzen, nicht zur Navigation.
