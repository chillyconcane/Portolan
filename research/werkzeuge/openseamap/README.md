# OpenSeaMap über die Overpass API

OpenSeaMap hat keine eigene Daten-Schnittstelle. Seezeichen, Häfen, Marinas, Ankerplätze und Leuchtfeuer sind OpenStreetMap-Objekte mit `seamark:*`-Tags. Abgefragt werden sie über die Overpass API mit `[out:json]`, kostenlos und ohne Schlüssel.

## Abfragen

Die Vorlagen liegen unter [`abfragen/`](abfragen/). Platzhalter vor dem Aufruf ersetzen:

- `{{bbox}}`: Süd,West,Nord,Ost in Grad dezimal, z. B. `42.60,18.00,42.70,18.15`
- `{{lat}}`, `{{lon}}`: Mittelpunkt, z. B. eines Hafens
- `{{name}}`: Name oder Namensteil (Groß- und Kleinschreibung egal)

| Datei | Liefert |
|---|---|
| [`haefen.overpassql`](abfragen/haefen.overpassql) | Häfen und Marinas |
| [`leuchtfeuer.overpassql`](abfragen/leuchtfeuer.overpassql) | alles mit Feuerkennung, auch befeuerte Tonnen, Baken und Sektorfeuer (`seamark:light:1:character`) |
| [`ankerplaetze.overpassql`](abfragen/ankerplaetze.overpassql) | Ankerplätze, Bojenfelder und Liegeplätze (`anchorage`, `mooring`, `berth`) |
| [`gefahren.overpassql`](abfragen/gefahren.overpassql) | Felsen, Wracks, Hindernisse |
| [`umkreis.overpassql`](abfragen/umkreis.overpassql) | alle Seezeichen im Umkreis von 2 km |
| [`hafen-nach-name.overpassql`](abfragen/hafen-nach-name.overpassql) | Hafen nach Namen |
| [`versorgung.overpassql`](abfragen/versorgung.overpassql) | Versorgung an Land im Umkreis von 1,5 km: Tankstelle, Wasser, Duschen, Apotheke, Arzt, Supermarkt, Bootszubehör, Slipanlage (OpenStreetMap-Tags ohne `seamark:*`) |

Ausprobieren: Vorlage in [overpass-turbo.eu](https://overpass-turbo.eu) einfügen; dort kann `{{bbox}}` stehen bleiben, es wird durch den Kartenausschnitt ersetzt.

Aufruf per Kommandozeile: Platzhalter ersetzen und Fehler sichtbar machen (`-f` bricht bei HTTP 429/504 ab, statt eine Fehlerseite als JSON zu speichern):

```
sed 's/{{bbox}}/42.60,18.00,42.70,18.15/' haefen.overpassql > anfrage.overpassql
curl -sf --max-time 120 -A "Portolan-Hafenhandbuch/0.1" \
  --data-urlencode "data@anfrage.overpassql" \
  https://overpass-api.de/api/interpreter > haefen.json
```

Antwort: `{"elements":[{"type":"node","id":…,"lat":…,"lon":…,"tags":{…}}, …]}`. Bei Wegen und Flächen steht der Mittelpunkt unter `center`.

## OpenStreetMap über dieselbe Schnittstelle

OpenSeaMap-Daten sind OpenStreetMap-Daten. Über denselben Endpunkt lassen sich deshalb auch gewöhnliche OSM-Objekte abfragen, etwa was ein Hafen an Land bietet (`amenity`, `shop`, `leisure=slipway`). Ein eigenes Werkzeug für OpenStreetMap ist dafür nicht nötig; Lizenz und Bedingungen unten gelten gleich. Die Küstenlinien der Hafenpläne im Adria-Buch stammen ebenfalls aus OpenStreetMap.

## Wichtige Tags

| Zweck | `seamark:type` | weitere Tags |
|---|---|---|
| Hafen, Marina | `harbour` | `seamark:harbour:category` (marina, fishing, ferry …), `name`, oft `leisure=marina` |
| Liegeplatz, Boje | `mooring`, `berth` | `seamark:mooring:category` |
| Ankerplatz | `anchorage` | `seamark:anchorage:category` |
| Leuchtfeuer | `light_major`, `light_minor`, `light_vessel`, `light_float`, Tonnen und Baken mit `seamark:light:*` | `seamark:light:character` (Fl, Oc, Iso …), `:colour`, `:period`, `:range`, `:height`, `:sequence`; Sektoren als `seamark:light:1:*`; `seamark:light:reference` = Nummer der List of Lights (selten gepflegt) |
| Gefahren | `rock`, `wreck`, `obstruction` | `seamark:rock:water_level` |

Tag-Schema: [Seamark Tagging Schema](https://wiki.openstreetmap.org/wiki/Seamarks/Seamark_Tagging_Schema), [seamark:type](https://wiki.openstreetmap.org/wiki/Key:seamark:type), [Lights Data Model](https://wiki.openstreetmap.org/wiki/OpenSeaMap/Lights_Data_Model).

## Bedingungen

- **Lizenz:** Daten unter ODbL 1.0. Im Buch die Nennung „© OpenStreetMap-Mitwirkende“ mit Verweis auf openstreetmap.org/copyright aufnehmen. Ein Buchtext, der Fakten daraus nennt, braucht die Nennung, aber keine ODbL-Lizenz. Wer abgefragte Daten mit eigenen zu einer Datenbank zusammenführt und diese veröffentlicht, muss diese Datenbank unter ODbL stellen.
- **Kartenbilder** von map.openseamap.org stehen unter CC BY-SA 2.0.
- **Server:** öffentlicher Dienst. Richtwert unter 10.000 Abfragen und 1 GB am Tag; bei Überlast HTTP 429 oder 504. Eng begrenzte Abfragen, Ergebnis speichern statt wiederholen, eigenen User-Agent senden, `timeout` setzen. Stand des Servers: https://overpass-api.de/api/status
- **Verlässlichkeit:** Gemeinschaftsdaten, unvollständig und nicht amtlich, nicht zur Navigation. Für das Hafenhandbuch zum Ergänzen und Abgleichen; bei Widerspruch gelten PUB 131/132 und die List of Lights.

Stand: 29.11.2026. Die Vorlagen sind noch nicht gegen den Server getestet.
