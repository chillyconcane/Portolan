# Hafenpläne und Übersicht Kapitel 6 (Vektorfassung)

SVG-Quellen der Übersichtskarte Süddalmatien und der Hafenpläne Korčula, Polače (Mljet) und Luka Velji Lago mit Ubli (Lastovo). Die Buchfassung (PNG) liegt als Illustration beim jeweiligen Abschnitt unter `chapters/06-sueddalmatien/images/`.

Kartendaten © OpenStreetMap-Mitwirkende (ODbL), Seezeichen nach OpenSeaMap, abgerufen 27.11.2026. Liegeplätze nach Recherche 27.11.2026. Nicht zur Navigation.

## Ortsskizzen-Stil (08.12.2026)

Alle vier Bilder auf den Ortsskizzen-Stil nach `site/PORTOLAN-STYLE.md` umgestellt (Queue #265, Band 6):

- `img-06-01-sueddalmatien-uebersicht`: Geometrie unverändert aus `kapitel6-uebersicht.svg`, umgestellt mit `restyle_lageplan.py`; Einstellungen in `ortsskizzen-config/`.
- `img-06-02-korcula-hafenplan`, `img-06-05-luka-velji-lago-hafenplan`, `img-06-06-polace-hafenplan`: neu aus der OSM-API 0.6 gezeichnet (abgerufen 08.12.2026) mit `ortsskizzen-2026-12-08/gen_osm.py`. Dort liegen die gefilterten Rohdaten (Küste, Molen, Feuer), die Einstellungen je Bild und die Nationalparkgrenze Mljet (OSM-Relation 10206060). Aufruf: `gen_osm.py ziel.svg <bild>.json osm-<ort>.json` (braucht `ortsskizze.py` im Suchpfad).

Kartendaten © OpenStreetMap-Mitwirkende (ODbL), Seezeichen nach OpenSeaMap. Kennungen nicht gegen Pub. 113 (2025) geprüft. Nicht zur Navigation.
