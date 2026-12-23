# Grafikqueue #265: Skizzen außerhalb Nord-/Mitteldalmatien

Rechercheabruf: 10.12.2026. Nur Inventar, keine Repoänderung, keine Manuskripte, keine Grafikfreigabe. Arbeitsbasis: `/tmp/grafik-offen.json`. Keine Suchtrefferbilder visuell geprüft oder als Ersatzbild ausgegeben.

## Lokale Werkzeuge und Material

- `grafikauftraege/STAND.md`: dokumentiert abgebrochene Arbeit vom 05.12.; kein Bild fertig/freigegeben. Umag/Rt Zub Entwurfs-PR #903 ausdrücklich mit offener Bildfreigabe. Pfade im Text sind teilweise historisch: reale Dateien liegen unter `pakete/`.
- `pakete/grafikauftraege/werkzeuge/restyle_lageplan.py`, `render.js`: Matplotlib-SVG zu Ortsskizze, PNG-Vorschau. Dokumentierter Fehler bei Landpolygonlöchern/Hafenbecken: `clip-rule="evenodd"` nötig; nicht ungeprüft stapelweise übernehmen.
- `pakete/grafikauftraege/entwurf-kvarner-dubrovnik/ortsskizze.py`: zweiter Umsteller mit Prüfbericht, Hafenbecken laut STAND korrekt; Namenskonflikte bleiben. Keine automatische Abnahme.
- `pakete/quellenabgleich-adria/werkzeuge/gen_lageplan.py`: Rovinj-Stilvorlage, nicht universeller Geodatenlieferant.
- `pakete/grafikauftraege/mitteldalmatien/werkzeug/osmfetch.py`, `gen_osm.py`: wiederverwendbare OSM-Abfrage und Konstruktion aus Küstenlinien, Molen, Feuern. Eingabe: JSON `nodes`/`ways`; tatsächliche Land/Wasser-Topologie und Labels weiterhin prüfen.
- `initialisierung/werkzeuge/feuerabgleich.py`: Feuerabgleichwerkzeug, keine Geometriequelle.
- `List of Lights - PUB113 November 2025.pdf` vorhanden (16.135.044 Bytes); `nordaegaeis/feuer-2025/ANLEITUNG.md` nennt Informationsstand 15.11.2025. Auszug `pub113-2025-auszug-16300-20100.json` deckt nur Nummern 16300–20100 ab. `quellen-extrakt/pub113.json` nicht ohne Herkunftsnachweis als 2025 verwenden! Für Italien/Albanien/Antirrio vollständige PDF anhand exakter Feuernummer prüfen.
- `test-skizzen-20261204/books/*/quellen/gebietsskizze-revier-20261204/kuestenlinien.geojson`: vorhandene Reviergeometrie u.a. Albanien, Apulien, Tarent. Für Hafen-/Objektdetails zu grob, Aktualität und Herkunft pro Begleitdatei prüfen. Gebietsskizze ist kein bereits fertiger Ersatz für NGA-Silhouette/VTS-Schema.
- Aktuelles Arbeitskopie-Verzeichnis enthält keine `library.json` auf oberster Ebene; vorhandene Kopien u.a. `work/portolan-marineatelier/library.json`, `ansichten/test/library.json`. Bandentscheidungen daher mit kanonischer Bibliothek im angebundenen Repo validieren, keine Slugs erfinden.

## Aufgaben und richtige Bearbeitungsart

| Motiv | Queue-Band/Abschnitt | Befund/offene Prüfung |
|---|---|---|
| Capo Trionto | test-golf-von-tarent / 01-02 | Objektansicht statt Lageplan. OSM für Standort, freie Fotoansicht als Bauwerksreferenz nötig; NGA nicht abpausen. |
| Ginosa disused light | test-golf-von-tarent / 01-04 | Außer Betrieb bezeichnetes historisches Feuer: aktueller Bauwerksbestand offen; kein aktives Feuer aus Titel folgern. |
| Passagio Piccolo rear range light | test-golf-von-tarent / 01-05 | Oberfeuer einzeln identifizieren, nicht mit Unterfeuer vertauschen; 2025-Feuerliste für Kennung/Position. |
| Passagio Piccolo front range light | test-golf-von-tarent / 01-05 | Unterfeuer separat identifizieren; Sichtlinie und Bauwerksbild noch offen. |
| Akra Antirrio Light | revier-ionisches-meer-golf-von-patras / 03-01 | Rio–Antirrio geografisch plausibel, Abschnitt nennt Feuer laut Queue nicht explizit; Bildzweck gegen Abschnitt prüfen. |
| Islets off SW Ibiza from S | revier-balearen-ibiza / 02-02 | Es Vedrà/Westinseln plausibel; genaue Inseln/Südblick mit OSM und freiem Foto abgleichen. Queue meldet Abschnittsschätzung 1.2 vs Repo 2.2, nicht automatisch verschieben. |
| Punta Beppe Tuccio Light | revier-sizilien-und-malta-pantelleria-und-die-pelagischen-inseln / 03-01 | Linosa; neue Objektansicht braucht freie Sichtreferenz, Feuerliste 2025. |
| Pelagische Inseln Zonierung | gleicher Band / 03-01 | Amtliche AMP-Zonierung, kein NGA-Bild. Original `SKIZZE-pelagische-inseln-zonierung-sec-03-01-ueberblick-amp-2026.pdf` aus Commit 454c1c1; heutige Verordnung/Legende und Nutzungsrechte offen, Linien nicht aus alter PDF als aktuell ausgeben. |
| Brindisi VTS | test-apulien / 03-03 | Amtliche Koordinaten unten; operative Aktualität ausdrücklich offen. |
| Bari VTS | test-apulien / 05-05 | Amtliche Koordinaten unten; neue Radioservice-Mitteilung 2026 prüfen. |
| Durrës from SSW | test-albanien / 04-02 | Silhouette des bestehenden Stadthafens, nicht Porto Romano-Neubau. Aktuelle Objektidentität aller Landmarken offen. |
| Ormos Ierakos bearing 204° | Queue: revier-rund-um-athen-argolischer-golf / 01-01 | Zuordnung falsch: Gerakas/Ierakas ist Lakonien. Vor Produktion Nachbarband und Abschnitt aus library bestimmen. 204° ist Blickpeilung der Vorlage, kein eigener Kursvorschlag. |

## Ormos Ierakos: belastbare Objektidentität

[GTP Ports](https://gtp.gr/PortPage.asp?id=9623), geöffnet 10.12.2026: Z.18 Gerakas, Port, Laconia; Z.24 Alias Ierakas; Z.32–34 23°04′58.14″E / 36°47′21.82″N; Z.40 Monemvassia als Hafenbehörde. Kein Bezug zu einer Bucht in Argolis. [Regionale Tourismusseite](https://www.visitpeloponnese.com/en/prdct/port-gerakas) Suchindex beschreibt Ostküste Lakoniens und Alias Port of Ierakas; Vollseitenabruf scheiterte. Nicht als Karten-/Höhenquelle verwenden. OSM-Neuabfrage an diesen Standort ansetzen; Datum/Objekt-ID anschließend im Provenienzblatt festhalten. Keine Höhe aus GTP übernehmen.

## VTS: amtliche Grundgeometrie und heutige Lücken

Rechtsgrundlage ist jeweils Decreto 10 maggio 2011, G.U. 118 vom 23.05.2011, Art.2, WGS84. Amtliche Ausgabe: [Gazzetta PDF](https://www.gazzettaufficiale.it/eli/gu/2011/05/23/118/sg/pdf), Brindisi um PDF-S.54, Bari um PDF-S.58. Geöffnete HTML-Spiegel erlauben Textkontrolle, sind nicht selbst amtliche aktuelle Konsolidierung.

[Brindisi Text](https://www.gazzettaufficiale.biz/atti/2011/20110118/11A06730.htm), Z.19–27: A 40°45.5′N 17°42.2′E; B 40°52.8′N 17°51.7′E; C 40°53.6′N 18°05.4′E; D 40°47.0′N 18°16.7′E; E 40°36.6′N 18°19.4′E; F 40°27.7′N 18°12.7′E. Erstkontaktgebiet seeseitig angrenzend 3 sm. Nicht Minuten als Sekunden zeichnen.

[Bari Text](https://www.gazzettaufficiale.biz/atti/2011/20110118/11A06733.htm), Z.26–32: A 41°09.5′N 16°46.0′E; B 41°24.5′N 16°59.0′E; C 41°19.0′N 17°30.0′E; D 41°00.0′N 17°14.0′E. Erstkontaktgebiet 3 sm. [Amtliche NfS 15/2011](https://www.marina.difesa.it/noi-siamo-la-marina/pilastro-logistico/scientifici/idrografico/Documents/idrografico/avvisi/2011/15_11.pdf), PDF-S.22, bestätigt Grundgeometrie.

**Stand 10.12.2026 nicht abschließend bestätigt:** Kein Nachweis gefunden, dass die Grundpolygone geändert wurden; das ist kein Nachweis unveränderter Geltung. Aktuelle lokale VTS-Handbücher/Verordnungen und amtliche NfS bis Abrufdatum fehlen. Küstenbasis neu aus OSM/OpenSeaMap, VTS-Grenzen aus Rechtskoordinaten, keine NGA-Pixelvorlage.

Aktualitätswarnzeichen: [NAVTEX-Spiegel Brindisi](https://meteopro.it/mare/navtex/626140e1fbebe956b3a0fc94), Coastal Warning 585/26 vom 27.11.2026, meldet VTS ab 19 Uhr nicht betriebsfähig; [zweiter Spiegel](https://navtex.online/text-only?before=2026-11-28T04%3A00%3A50.000Z) nennt 27.–28.11.2026. Zeitliche Geltung und Aufhebung amtlich nachprüfen, keine heutige Stilllegung behaupten. [Admiralty NM 50/2026](https://msi.admiralty.co.uk/NoticesToMariners/DownloadFile?batchId=c0f69c85-70bc-4ae9-bf73-e12d8d319176&fileName=50wknm26.pdf&frequency=Weekly&mimeType=application%2Fpdf), Suchfund um PDF-S.103, nennt VTS Bari und Italian Notice 21/38/26; Inhalt/Koordinatenänderung noch nicht vollständig geprüft.

## Durrës: bestehendes Objekt vs Projekt

[APD Hafenbehörde](https://durresport.al/en/information-on-the-commercial-port-project-porto-romano-durres/), geöffnet 10.12.2026, erklärt Verlagerungsprojekt vom bestehenden Hafen nach Spitalla–Porto Romano. [Projektplaner Haskoning](https://www.haskoning.com/en/projects/new-port-design-and-strategy-in-albania/an-overview), Suchfund mit Status August 2026, nennt alternative Vergabewege und Stillstand; Volltext hier nicht geprüft. Die 2020er NGA-Silhouette muss mit existierendem Stadthafen/aktuellen OSM-Küstenobjekten abgeglichen werden. Porto-Romano-Projektgrafik wäre Motivwechsel, keine Aktualisierung derselben Ansicht. Keine neue Topografie, Hafentiefe oder Bauwerkshöhe aus Projekttext ableiten.

## Quellenverfahren für die Produktion

OSM: https://www.openstreetmap.org/ ; OpenSeaMap: https://map.openseamap.org/ . Im vorliegenden Inventar keine neuen Overpass-Geodaten heruntergeladen: konkrete Objekt-IDs, Extraktzeit, Lizenz und Bounds fehlen noch. OSM für Küste/Molen/Ortslage, OpenSeaMap als zusätzlicher Standorthinweis; Feuerdaten ausschließlich gegen vollständige Pub113 November 2025 mit Nummer und Seite prüfen. Geländeprofile/Silhouetten benötigen belegte Sichtbilder oder belastbare Höhendaten; keine Tiefen/Höhen erfinden. NGA bleibt Provenienz/Objektbenennung, keine Abpausvorlage. Jede neue Ausgabe zunächst Vorschau und Bildfreigabe; keine dieser zwölf Aufgaben als fertig markieren.
