# OSM-Positionsabgleich – Istrien

Datum: 07.12.2026. Auftrag: die 64 fehlenden Positionen des Adria-Bands 2 mit OSM abgleichen. Ausgangsfassung: 193dc109707d77128e435e837fca4e7c496336dd.

## Ergebnis

**Eine Positionslücke aus einem vorhandenen OSM-Export geschlossen; 63 Live-Abgleiche bleiben unvollständig.** Kein negatives Suchergebnis für diese 63 Orte behauptet. Insgesamt jetzt 27 von 90 Buch-Orten mit Position.

Marina Nautica in Novigrad ist im gespeicherten Kartenausschnitt vom 06.12.2026 eindeutig als OSM-Way 733182286 mit `name=Marina Nautica`, `leisure=marina` und passenden Hafen-/Marina-Tags enthalten. Name, Objekttyp und Lage passen zum Buch-Ort `pl-marina-nautica`. Kein Gleichsetzen mit Darsena Nautec in Monfalcone.

Übernommen ist der berechnete Mittelpunkt des Begrenzungsrechtecks der gespeicherten Objektgeometrie: 45.3204155 N, 13.562522 E. Er dient ausschließlich als Marina-Übersichtspunkt. Keine Einfahrt, kein Ankerplatz, keine zugesicherte schiffbare Position; Genauigkeit unbekannt. Im nativen Modell deshalb `source: estimate`, keine Autorenbestätigung. Keine numerische Genauigkeit erfunden. OSM-Objekt, Geometrie, Herleitung, Herkunft, Abruf-/Prüftag, Zweck, Lizenz und Prüfstatus sind maschinenlesbar gespeichert.

Die vorher vorhandenen 26 Positionen bleiben unverändert. Kein Manuskript geändert, keine Quellen-/Tiefen-/Betriebsangaben des Marina-Objekts als neu bestätigt übernommen. Quellenverzeichnis um die tatsächlich verwendete OSM-Quelle und Attribution ergänzt (nun 17 Quellen). ODbL 1.0, © OpenStreetMap-Mitwirkende, Lizenzhinweis: https://www.openstreetmap.org/copyright .

## Zugriff und tatsächlicher Prüfweg

- Overpass API (`overpass-api.de`) meldete HTTP502, ausdrücklich ausgelastete Worker und volle Warteschlange. Kein Nachweis einer Domainblockade; nicht im engen Takt weiter angefragt.
- Erster QL-Syntaxfehler bei einem nicht zitierten Schlüssel mit Doppelpunkt korrigiert. Danach weiterhin kein verwertbarer Live-Datensatz über den Kumi-Dienst.
- `overpass.private.coffee` lieferte HTTP200 mit OSM3S-Laufzeitfehler (fehlender Datenbank-Unix-Socket), keine Kartendaten.
- Direkte Versuche bei `nominatim.openstreetmap.org`, `api.openstreetmap.org`, alternativ `overpass.nchc.org.tw` und dem OSM-basierten Geocoder `photon.komoot.io`: jeweils Tunnel403. Ohne Richtlinienabgleich keine abschließende Aussage zur Ursache.
- Deshalb auf den tatsächlich vorhandenen OSM-Kartenausschnitt zurückgegriffen. Kein Google-Dienst, kein Schlüssel und keine Browserrecherche verwendet.

## Nachweise und Prüfung

`research/osm-koordinaten-2026-12-07/zuordnungen.yml` erfasst alle 64 Zielfälle: einen zugeordneten Cachetreffer und 63 unvollständige Fälle. Der relevante Geometrieauszug und die Prüfsumme des ursprünglichen Exports liegen daneben; `abruf-status.yml` trennt Betriebs-/Antwortfehler und Tunnel403. Suchabfragen sind zur Wiederholung gespeichert. Native Abschnittsverknüpfungen bleiben erhalten; Positionslückenliste und Buchkontext nachgezogen.

Projektvalidierung, Erhalt der Altpositionen, Geometrie-/Punktberechnung, konsistente 64er-Zielliste und Positionslückenliste geprüft. Der Quellenabgleich ist unvollständig; die sonstigen fachlichen Abschlusshemmnisse des Initialisierungsberichts bleiben bestehen.

Keine Codeänderungen, neuen Autorenfreigaben, Übernahme oder Veröffentlichung.
