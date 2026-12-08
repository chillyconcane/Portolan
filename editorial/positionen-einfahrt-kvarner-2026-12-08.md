# Positionen vor der Einfahrt – Kvarner

Datum: 08.12.2026. Auftrag (Peter): die 54 Orte ohne Position aus Band 3 (Kvarner) nachtragen, wie bei Band 2; Quelle OSM/OpenSeaMap, bei Marinas und Häfen liegt die Position vor der Einfahrt.

## Ergebnis

**36 Orte haben jetzt eine geschätzte Position. 18 Orte bleiben ohne Punktposition**: 15 sind Inseln, Kanäle, Durchfahrten oder Buchten als Gebiete, 3 sind unsicher (die drei Marinas in Mali Lošinj). Damit haben 83 von 101 Buch-Orten eine Position.

Sicherheit der neuen Punkte: 8 hoch, 24 mittel, 4 niedrig. Alle Werte sind `source: estimate`; keine Autorenbestätigung, keine Navigationsposition. Kein Manuskript geändert.

## Vorgehen und Quellen

- Hauptquelle OpenStreetMap mit OpenSeaMap-Seezeichen. Die Overpass-Abfrage lief über die Browsersitzung (Seezeichen, Hafenfeuer, Marinas, Häfen, Buchten, Kaps, Inseln, Meerengen und Brücken im Gebiet 44,45–45,40 N, 13,95–15,00 E; OSM-Stand 08.12.2026 17:58 UTC).
- Häfen und Marinas: Punkt vor der Einfahrt am OSM-Kartenbild mit OpenSeaMap-Seezeichenebene abgelesen (Zoom 16–17, 100-m-Gitter), als Versatz in Metern vom Einfahrtsfeuer oder Hafenobjekt umgerechnet. Liegt eine Marina in einem größeren Hafen (ACI Marina Rab), ist das vermerkt.
- Gegenprobe: Für jeden Punkt wurde am Kartenbild geprüft, dass er auf Wasser liegt (Raster 10 m um den Punkt). Ausnahme ist die Drehbrücke Privlaka, deren Punkt bewusst auf dem Brückenobjekt liegt.
- Kaps, Buchten, Felsen: OSM-Objektpunkt; bei Felsen mit Feuer die Feuerposition.
- Inseln, Kanäle, Durchfahrten und Buchten als Gebiete bekommen keine Punktposition.
- Google Maps wurde nicht verwendet.
- Lizenz: © OpenStreetMap-Mitwirkende, ODbL 1.0, https://www.openstreetmap.org/copyright . Quellenverzeichnis um den OSM/OpenSeaMap-Abgleich ergänzt.

Maschinenlesbar: `research/positionen-einfahrt-kvarner-2026-12-08/zuordnungen.yml` (alle 54 Orte mit Punktzweck, Herleitung, Sicherheit bzw. Grund).

## Tabelle

| Ort | Position | Punktzweck | Herleitung (OSM) | Sicherheit |
|---|---|---|---|---|
| Luka Vinjole | 44°55.18′N 14°01.64′E (44.91961, 14.02731) | Buchtpunkt Luka Vinjole (Ankerlage nicht gesondert bestimmt) | OSM natural=bay relation/10441080 Luka Vinjole (Mittelpunkt); Lage 1,3 sm NNE von Rt Seka passt zum Buch | mittel |
| Trget | 45°01.21′N 14°03.32′E (45.02018, 14.05531) | vor den Stegen des Hafens Trget, südlich der Anlegestellen | OSM-Marina node/482841052; Feuer Trget (grün) node/1377048140 45.0226 N 14.0530 E an Rt Trget; Stege am Kartenbild | mittel |
| Bršica | 45°01.60′N 14°03.15′E (45.0266, 14.0525) | Buchtende der Uvala Bršica vor dem Kai der Verladestelle (Terminal Bršica) | OSM natural=bay node/1549105556 Uvala Bršica und place node/13960467484 Bršic; Kailage aus dem Kartenbild geschätzt | niedrig |
| Uvala Vošćice | 44°57.90′N 14°08.15′E (44.96492, 14.13582) | Buchtpunkt Uvala Vošćice | OSM natural=bay node/2623873152 Uvala Vošćice | mittel |
| Uvala Koromačno | 44°58.05′N 14°07.12′E (44.96744, 14.11867) | Buchtpunkt Uvala Koromačno | OSM natural=bay node/2623873149; Feuer Koromacno node/1377048131 45 m östlich | mittel |
| Luka Rabac | 45°04.61′N 14°09.52′E (45.07687, 14.15865) | vor der Hafeneinfahrt Rabac, südlich des Molenkopffeuers (grün) | OSM natural=bay relation/10254385 Luka Rabac; Feuer (grün) node/1377048104 45.0777 N 14.1592 E | mittel |
| Plomin Luka | 45°08.02′N 14°10.58′E (45.13371, 14.1763) | in der Uvala Plomin vor dem Kai an der Nordseite (Punkt in der Bucht, nicht an der Buchtmündung) | OSM natural=bay relation/10155851 Uvala Plomin, place node/1560201027 Plomin Luka; Feuer node/9602931800 45.1340 N 14.1763 E | mittel |
| Uvala Tunarica | 44°58.23′N 14°05.83′E (44.97054, 14.09719) | Buchtpunkt Uvala Tunarica | OSM natural=bay node/6899840908; Feuer Uvala Tunarica node/1377048158 | mittel |
| Sebešnica | 44°58.99′N 14°05.15′E (44.98315, 14.08582) | Buchtpunkt Uvala Šebešnica | OSM natural=bay node/1549105622 Uvala Šebešnica | mittel |
| Teplica | 45°00.08′N 14°03.67′E (45.00139, 14.06111) | Buchtpunkt Uvala Teplica | OSM natural=bay node/1549105603; Feuer Uvala Teplica node/1377048144 | mittel |
| Rt Brestova | 45°08.30′N 14°13.47′E (45.13829, 14.22458) | Kap Rt Brestova (OSM-Objektpunkt) | OSM natural=cape node/1733823177; Feuer „C. Brestova“ node/1377047997 liegt 0,2 sm N (45.1415 N 14.2249 E) | mittel |
| Urinj | 45°17.08′N 14°31.48′E (45.28469, 14.52461) | Bucht Luka Urinj am Ölterminal (Objektpunkt, Anleger nicht gesondert bestimmt) | OSM natural=bay node/7316768411 Luka Urinj; Feuer Podurinj node/1377047953; Rt Škrkovac in OSM nicht gefunden | niedrig |
| ACI Marina Opatija | 45°19.00′N 14°17.53′E (45.31667, 14.29211) | vor der Einfahrt der ACI Marina Opatija im Nordosten, nordöstlich des Wellenbrecherkopfs (Einfahrt von NO laut Buch) | OSM-Marina way/109853684; Wellenbrecher am Kartenbild, keine Einfahrtsfeuer in OSM | mittel |
| Ičići | 45°18.68′N 14°17.23′E (45.31138, 14.28724) | vor der Einfahrt der Lučica Ičići, nordöstlich des Beckens | OSM-Hafen way/302775664 Lučica Ičići; Einfahrt am Kartenbild, keine Einfahrtsfeuer in OSM | mittel |
| Marina Admiral | 45°19.71′N 14°18.15′E (45.32842, 14.30247) | vor der Einfahrt der Marina Admiral, nordöstlich des Molenkopffeuers (Einfahrt von NO laut Buch) | OSM-Marina way/109869262 Admiral; Feuer Fl(2)R node/1377047988 45.3280 N 14.3020 E | hoch |
| Opatija | 45°20.25′N 14°18.70′E (45.33758, 14.31175) | vor dem alten Hafen Opatija, nordöstlich des Molenkopffeuers (rot) | OSM natural=bay node/6873451234 Luka Opatija; Feuer Opatija node/1377047989 45.3370 N 14.3112 E | mittel |
| Rt Zaglav | 45°12.17′N 14°32.24′E (45.20277, 14.53729) | Kap Rt Zaglav (Krk), südliches Einfahrtskap der Uvala Sapan | OSM natural=cape node/1085294877; Feuer Sapan node/1377047891 160 m östlich; weitere Kaps dieses Namens auf Cres verworfen | hoch |
| Uvala Sapan | 45°12.18′N 14°32.59′E (45.20294, 14.54323) | Buchtpunkt Uvala Sapan (in OSM „Uvala Sepen“, Alias im Buch) | OSM natural=bay node/2211345829 Uvala Sepen | mittel |
| Malinska | 45°07.52′N 14°31.54′E (45.12529, 14.52564) | vor der Hafeneinfahrt Malinska, westlich des Molenkopffeuers (rot) | OSM-Hafen node/702191952 Malinska; Feuer Malinska node/1377047893 45.1254 N 14.5265 E | mittel |
| Baška | 44°58.11′N 14°45.48′E (44.96848, 14.75807) | vor dem Hafen Baška, südwestlich des Molenkopffeuers (rot), zwischen Mole und Wellenbrecherkopf | OSM-Feuer Baška node/1377047903 44.9693 N 14.7590 E; Mole way/554572030; Wellenbrecher am Kartenbild | mittel |
| Kraljevica | 45°16.45′N 14°33.90′E (45.27416, 14.56503) | vor den Stadtkais in der Luka Kraljevica (Hafen liegt in der Bucht, keine eigene Einfahrt) | OSM-Marina way/435002638 Luka Kraljevica; Punkt 100 m südlich in der Bucht | mittel |
| Crikvenica | 45°10.28′N 14°41.22′E (45.17129, 14.68696) | vor der Einfahrt des Haupthafens, südwestlich des grünen Feuers am Wellenbrecherende | OSM-Hafen relation/7573832 Luka Crikvenica; Feuer (grün) node/6655870831 45.1717 N 14.6877 E | hoch |
| Selce | 45°09.43′N 14°43.03′E (45.15721, 14.71717) | vor der Lücke im westlichen Wellenbrecher des Hafens Selce | OSM-Hafen way/1192020878 Luka Selce; Feuer Selce node/1377047920 45.1574 N 14.7185 E; Einfahrt aus dem Kartenbild geschätzt | niedrig |
| Marina Novi Vinodolski | 45°07.54′N 14°47.13′E (45.12566, 14.78544) | vor der Einfahrt zwischen Nordwest-Wellenbrecher und Südmole (Feuer grün am Südmolenkopf) | OSM-Marina way/1353408401 „Marina Novi“; Feuer grün node/1377047918, rot node/1377047917 | mittel |
| ACI Marina Cres | 44°56.94′N 14°24.70′E (44.94893, 14.41164) | vor der Einfahrt der ACI Marina Cres, südwestlich der beiden Einfahrtsfeuer | OSM-Marina way/60501090; Feuer Fl(2)G node/1390489425 44.9492 N 14.4118 E, Fl(2)R node/1390489427 44.9496 N 14.4127 E | hoch |
| Hrid Zaglav | 44°55.27′N 14°17.31′E (44.92121, 14.28847) | Felsen mit Leuchtfeuer Hrid Zaglav | OSM seamark light_minor node/928383803 „Hrid Zaglav“; Felsen way/8838324 | hoch |
| Hrid Bik | 44°32.47′N 14°37.13′E (44.54122, 14.61889) | Felsen mit Leuchtfeuer Hrid Bik | OSM seamark light_minor node/1377047957 „Hrid Bik“; Felsen way/8838146 | hoch |
| Valun | 44°54.29′N 14°21.76′E (44.9049, 14.36262) | vor dem Kai von Valun südlich des kurzen Wellenbrechers | OSM-Hafen node/521365002 Valun | mittel |
| Martinšćica (Cres) | 44°49.09′N 14°20.96′E (44.81818, 14.3493) | Buchtpunkt Luka Martinšćica (Yachten ankern in der Bucht) | OSM natural=bay node/6932405367 Luka Martinšćica; gleichnamige Bucht bei Rijeka und Uvala Martinšćica auf Lošinj verworfen | mittel |
| Privlaka | 44°32.70′N 14°27.60′E (44.54506, 14.46008) | Drehbrücke Privlaka (Mitte des Brückenobjekts) | OSM bridge=movable way/26813532 Most Privlaka | hoch |
| Osor | 44°41.57′N 14°23.52′E (44.69291, 14.39208) | im Kanal an der Drehbrücke Osor (Osorski tjesnac) | OSM natural=strait way/329947404 Osorski tjesnac; Feuer Osor node/1377048033 44.6938 N 14.3913 E; Wasserlage am Kartenbild | mittel |
| ACI Marina Rab | 44°45.17′N 14°45.84′E (44.75288, 14.76401) | vor der Einfahrt der Luka Rab, südöstlich des Feuers Luka Rab (die ACI Marina liegt innen) | OSM-Marina way/293103061; Feuer Luka Rab (rot) node/1377047807 44.7533 N 14.7633 E | mittel |
| Rt Kalifront | 44°47.39′N 14°39.31′E (44.78981, 14.65518) | Westspitze Rt Kalifront mit Leuchtfeuer | OSM seamark light_minor node/1377047814 „Rt Kalifront“; OSM natural=cape node/6820911458 liegt 0,45 sm NNE; Feuerposition gewählt, weil das Buch die Westspitze mit Feuer beschreibt | mittel |
| ACI Marina Supetarska Draga | 44°48.19′N 14°43.35′E (44.80316, 14.72243) | vor der Einfahrt der ACI Marina, westlich der Lücke südlich des Wellenbrecherkopffeuers | OSM-Marina way/292552504; Feuer Supetarska (rot) node/1377047826 44.8035 N 14.7232 E; Einfahrt aus dem Kartenbild geschätzt | niedrig |
| Lopar | 44°50.10′N 14°43.45′E (44.83501, 14.7241) | vor dem kleinen Hafen Lopar, westlich der Molen | OSM-Hafen node/3618305310; Feuer Lopar node/1377047836 liegt 0,2 sm NW (Fähranleger) | mittel |
| Rt Glavina | 44°42.24′N 14°52.09′E (44.70404, 14.86824) | Kap Rt Glavina, Südostspitze von Rab | OSM natural=cape node/2189630002; Feuer Rt Glavina node/1377047881 40 m westlich; sechs weitere Kaps dieses Namens im Revier verworfen | hoch |

## Ohne Punktposition

| Ort | Grund |
|---|---|
| Omišaljski zaljev | Bucht/Gebiet, keine Punktposition (OSM relation/10152389) |
| Puntarska draga | Bucht/Gebiet, keine Punktposition (OSM relation/10105748); Marina Punat hat bereits eine Position |
| Košljun | Insel, keine Punktposition (OSM way/24010119) |
| Kanal Krušija | Kanal, keine Punktposition (OSM relation/11003666) |
| Senjska vrata | Durchfahrt, keine Punktposition (OSM relation/11095253) |
| Zaliv Soline | Bucht/Gebiet, keine Punktposition (OSM relation/10105637 Zaljev Soline) |
| Sveti Marko | Insel, keine Punktposition (OSM relation/10024604; Feuer Otocic Sv. Marko node/1377047946 vorhanden) |
| Luka Mali Lošinj | Hafenbucht/Gebiet, keine Punktposition (OSM relation/10141006) |
| Mali Lošinj Marina | unsicher: Zuordnung zu den OSM-Anlagen nicht eindeutig (siehe Hinweise) |
| Marina Lošinj | unsicher: Zuordnung zu den OSM-Anlagen nicht eindeutig (siehe Hinweise) |
| Yacht Club Marina | unsicher: Buch nennt den alten Hafen, OSM „Marina Yachting Club“ liegt an der Privlaka (siehe Hinweise) |
| Osorski tjesnac | Durchfahrt, keine Punktposition (OSM way/329947404); der Punkt an der Brücke steht bei Osor |
| Srakane | Inselgruppe, keine Punktposition (OSM relation/9859074, relation/9858768) |
| Rab (Insel) | Insel, keine Punktposition (OSM relation/6117329) |
| Dolin | Insel, keine Punktposition (OSM relation/10987035) |
| Barbatski kanal | Kanal, keine Punktposition (OSM way/732986840) |
| Supetarska draga | Bucht/Gebiet, keine Punktposition (OSM relation/10246090) |
| Rapski kanal | Kanal, keine Punktposition (OSM relation/11093746) |

## Hinweise zur Prüfung

- Mali Lošinj: Das Buch nennt drei Anlagen (Mali Lošinj Marina an der Ostseite, Marina Lošinj gegenüber, Yacht Club Marina im alten Hafen mit 110 Plätzen). OSM zeigt im Hafen „ACI - Marina Mali Losinj“ (node/573259121) und „Marina Yachting Club“ (node/3393495998), beide an der Privlaka, sowie „Marina Mali Lošinj“ (way/303383003) im alten Hafen. Die Namen passen nicht eindeutig zu den Buchangaben; deshalb keine Position. Bitte Zuordnung festlegen, dann lassen sich die Einfahrtspunkte nachtragen.
- Niedrige Sicherheit: Bršica (Kailage der Verladestelle geschätzt), Urinj (Anleger des Ölterminals nicht bestimmt, Rt Škrkovac fehlt in OSM), Selce und ACI Marina Supetarska Draga (Einfahrt nur aus dem Kartenbild).
- Plomin Luka: Der Punkt liegt in der Bucht vor dem Kai an der Nordseite, nicht an der rund 1 sm entfernten Buchtmündung.
- Rt Kalifront: In OSM liegen das Kap (node/6820911458) und das Feuer „Rt Kalifront“ 0,45 sm auseinander. Übernommen ist das Feuer, weil das Buch die Westspitze mit Leuchtfeuer beschreibt.
- Rt Brestova: Übernommen ist der OSM-Kappunkt; das Feuer „C. Brestova“ liegt 0,2 sm nördlich.
- Mehrdeutige Namen: Rt Zaglav (Krk, nicht Cres), Rt Glavina (Südostspitze Rab; sechs weitere gleichnamige Kaps im Revier), Martinšćica (Cres, nicht bei Rijeka oder auf Lošinj).
- Osor und Osorski tjesnac beschreiben dieselbe Brückenstelle; der Punkt steht bei Osor, die Durchfahrt bleibt ohne eigenen Punkt.
- Buchtpunkte (Luka Vinjole, Vošćice, Koromačno, Tunarica, Šebešnica, Teplica, Sapan, Martinšćica) sind OSM-Objektpunkte, keine Ankerlagen.

Keine Codeänderungen, keine Autorenfreigaben, keine Übernahme oder Veröffentlichung.
