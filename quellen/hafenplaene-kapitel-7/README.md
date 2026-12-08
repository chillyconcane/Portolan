# Hafenpläne und Übersicht Kapitel 7 (Vektorfassung)

SVG-Quellen der Übersichtskarte Dubrovnik und Montenegro und der Hafenpläne Cavtat, Budva und Bar. Die Buchfassung (PNG) liegt als Illustration beim jeweiligen Abschnitt unter `chapters/07-dubrovnik-montenegro/images/`.

Ein Plan für Kotor wurde verworfen, weil die OSM-Küstenlinie dort keine saubere Landfläche ergab.

Kartendaten © OpenStreetMap-Mitwirkende (ODbL), Seezeichen nach OpenSeaMap, abgerufen 27.11.2026. Liegeplätze nach Recherche 27.11.2026. Nicht zur Navigation.

## Ortsskizzen-Stil (08.12.2026)

Für Queue #265 (Band 7) umgestellt bzw. neu gezeichnet. Die alten SVGs hier bleiben als Herkunft erhalten.

- **Umgestellt mit unveränderter Geometrie** (`restyle_lageplan.py`, Verschiebungen in `ortsskizzen-config/`): Übersicht (`kapitel7-uebersicht.svg`), Cavtat, Budva, Bar.
- **Neu aus OpenStreetMap** (OSM-API, abgerufen 08.12.2026; Kennungen nach OpenSeaMap; Generator `gen_osm.py`, Ausschnitt und Beschriftungen in `ortsskizzen-config/`): Zufahrt nach Dubrovnik (1.2), Einfahrt Boka Kotorska und Topaljski zaliv (3.2), Tivatski zaliv (4.2), Innere Boka (5.1). Die Küstenlinie der inneren Boka ergab diesmal eine saubere Landfläche.
- **Küstenansicht Budva** (6.4): aus dem Höhenmodell Mapzen Terrain Tiles (SRTM, EU-DEM © Copernicus, Zoom 12) vom Standort 3 sm in 169° von der Altstadt, Augenhöhe 3 m, Erdkrümmung und Refraktion k = 0,13; Höhen 3-fach überhöht. Vorbild NGA Pub. 132, PDF-S. 154 (Rohgrafik in `research/graphics/dubrovnik-montenegro/`).
