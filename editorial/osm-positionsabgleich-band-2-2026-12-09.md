# OSM-Positionsabgleich – Band 2 Golf von Triest, Slowenien und Westistrien

Datum: 09.12.2026. Auftrag: den Abgleich vom 07.12.2026 (63 offene Hinweise, durch die Lektorate überholt) mit dem aktuellen Stand wiederholen. Buchtext unverändert.

## Ergebnis

**Bestanden mit Hinweisen.** Alle 73 Orte mit Position wurden mit OpenStreetMap verglichen. 66 stimmen mit einem OSM-Objekt gleichen Namens überein, davon 35 nur als Fläche oder Ortsknoten (Buchposition ist dort ein Punkt vor der Einfahrt oder eine gerundete NGA-Angabe). 1 Abweichung ist erklärt, 3 sind Hinweise, 3 Orte ließen sich in OSM nicht zuordnen. Die 17 Orte ohne Punktposition (Inseln, Gebiete, Hafenteile, Uvala Busoja, Uvala Sv. Nikola, Ankerplatz bei Fenera) sind nicht Teil des Abgleichs. Keine Position geändert, nichts als bestätigt gesetzt.

## Zugriff und tatsächlicher Prüfweg

- Overpass aus der Cloud nicht nutzbar: `overpass-api.de` und `overpass.private.coffee` ohne Verbindung, `overpass.kumi.systems` mit OSM3S-Laufzeitfehler (fehlender Datenbank-Socket), `overpass.osm.ch`, `overpass.nchc.org.tw`, `overpass.openstreetmap.fr`, `z.overpass-api.de`, Mail.ru ohne Verbindung. Das sind Zugriffsfehler, keine negativen Suchergebnisse.
- Nominatim (OSM-Namenssuche) war erreichbar. Je Ort eine Namenssuche im Gebiet 44,7–45,9 N, 13,0–14,1 E, höchstens eine Abfrage alle 1,3 s, generische Kennung. Für Auffälligkeiten Geometrie per Lookup.
- Nicht neu abgefragt: Seezeichen, Hafenfeuer, Untiefen. Für sie gilt weiter der gespeicherte Overpass-Stand vom 08.12.2026 15:27 UTC (`research/positionen-einfahrt-2026-12-08/`). Der Abgleich der Feuer- und Tonnenlagen bleibt Aufgabe des Nachlaufs im Browser.
- Abstandsmaß: Entfernung Buchposition zum nächsten gleichnamigen OSM-Objekt. Bei Punkten vor einer Einfahrt ist ein Abstand von einigen hundert Metern zum Becken oder Büroknoten zu erwarten, bei NGA-Positionen ein Rundungsfehler bis etwa 1 sm.

Maschinenlesbar: `research/osm-abgleich-2026-12-09/zuordnungen.yml` (alle 73 Orte mit Objekt, Klasse, Abstand, Status).

## Hinweise (offen)

1. **Marina Lepanto und Darsena Nautec (1.6):** Der Buchpunkt liegt 1,1 km östlich der OSM-Objekte „Marina Lepanto“ (Parkplatz und Gebäude an der Via Consiglio d’Europa). Laut OSM liegt er auf einem Pier derselben Straße. Für Darsena Nautec gibt es in OSM kein Objekt; der Punkt ist von Lepanto übernommen. Einfahrt der Darsena am Canale Valentinis am Kartenbild bestätigen, beide Orte trennen oder gemeinsam belegen.
2. **Porto Mandracchio und Lega Navale Italiana (1.3):** Beide teilen einen Punkt am Zufahrtsweg, 0,6 km nördlich des OSM-Beckens Porto Mandracchio. Lage der Einfahrt am Kartenbild bestätigen.
3. **Marina Porto Volme (10.x):** Kein OSM-Objekt dieses Namens; nächste Treffer Uvala Paltana (199 m) und der Weiler Volme (476 m). Zuordnung nicht bestätigt.
4. **Plićina Albanež (10.x):** Namenssuche ohne Treffer. Ohne Overpass kein Abgleich mit dem OSM-Feuer. Offen bis zum Nachlauf.

Erklärt, kein Hinweis: Marina Poreč liegt im Buch 0,8 km westlich des OSM-Beckens, weil der Punkt bewusst vor der Hafeneinfahrt zwischen Otok Sv. Nikola und der Altstadtspitze steht.

## Beobachtungen ohne Handlungsbedarf

- Namensabweichungen zwischen Buch und OSM: Rt Gornja Savudrija = OSM „Rt Savudrija“, Rt Korente = „Rt Kurent“ (je 0,4 und 0,5 km zur NGA-Position), Valle Grignano = „Porticciolo di Grignano“, Marina Červar-Porat = „Marina Červar“, Marina Hannibal = „Marina Monfalcone“. Die Namen im Buch bleiben, wie sie aus den Quellen stammen.
- Zu Marina Koper und Marina Portorož liefert die Namenssuche nur die Slipanlage; die Marinapolygone stammen aus dem Overpass-Stand vom 08.12.
- Luka Pula und Fažanski kanal haben im Buch dieselbe NGA-Position (44°53′N 13°48′E); sie liegt etwa 3,9 km vom OSM-Stadtmittelpunkt Pula. Schon im INITIAL-Issue als Frage zur Kanalmitte geführt.
- Koordinaten im Lesetext (44 Fundstellen) stimmen dort, wo sie einen Ort bezeichnen, mit `story/places.yml` überein; weitere sind Feuer-, Tonnen- und Wegpunktangaben anderer Objekte.

OSM-Daten: © OpenStreetMap-Mitwirkende, ODbL 1.0, https://www.openstreetmap.org/copyright . Keine Codeänderungen, keine Freigaben, kein Buchtext geändert.
