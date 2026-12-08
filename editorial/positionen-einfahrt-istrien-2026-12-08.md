# Positionen vor der Einfahrt – Istrien

Datum: 08.12.2026. Auftrag (Peter): die offenen Orte aus dem OSM-Positionsabgleich vom 07.12.2026 bearbeiten; bei Marinas und Häfen liegt die Position vor der Einfahrt.

## Ergebnis

**47 Orte haben jetzt eine geschätzte Position (46 neu, Marina Nautica vom Übersichtspunkt auf einen Punkt vor der Einfahrt umgestellt). 17 Orte bleiben ohne Punktposition**: 14 sind Inseln, Buchten/Gebiete oder Hafenteile, 3 sind unsicher. Damit haben 73 von 90 Buch-Orten eine Position.

Sicherheit der neuen Punkte: 17 hoch, 26 mittel, 4 niedrig. Alle Werte sind `source: estimate`; keine Autorenbestätigung, keine Navigationsposition. Kein Manuskript geändert.

## Vorgehen und Quellen

- Hauptquelle OpenSeaMap/OpenStreetMap. Overpass war aus der Cloud-Umgebung nicht erreichbar; die Abfrage lief deshalb über die Browsersitzung (Seezeichen, Hafenfeuer, Marinas, Buchten und Kaps im Revier, OSM-Stand 08.12.2026 15:27 UTC). Ergänzend Nominatim-Namenssuche.
- Häfen und Marinas: Punkt vor der Einfahrt auf der Seekarte map.openseamap.org abgelesen (Molenköpfe, Einfahrtsfeuer, Tonnen), Pixel über die Kartenprojektion in Koordinaten umgerechnet. Liegt eine Marina in einem größeren Hafen (ACI Umag, Marina Poreč, ACI Pula, San Giusto), ist das vermerkt.
- Kaps, Buchten, Untiefen, Felsen und Orte: OSM-Objektpunkt.
- Google Maps nur zur Gegenprobe oder Zuordnung, nie allein als Beleg: Plićina Albanež (Google 44°44,00′N 13°54,00′E, gerundet, ca. 270 m neben dem OSM-Feuer), Darsena Nautec (Adresse Via Consiglio d’Europa 36 wie Marina Lepanto), Uvala Busoja und Uvala Sv. Nikola (siehe unten).
- Inseln, Buchten als Gebiete und Hafenteile bekommen keine Punktposition.
- Lizenz: © OpenStreetMap-Mitwirkende, ODbL 1.0, https://www.openstreetmap.org/copyright . Quellenverzeichnis um den OSM/OpenSeaMap-Abgleich ergänzt.

Maschinenlesbar: `research/positionen-einfahrt-2026-12-08/zuordnungen.yml` (alle 64 Zielfälle mit Punktzweck, Herleitung, Sicherheit).

## Tabelle

| Ort | Position | Punktzweck | Herleitung (OSM) | Sicherheit |
|---|---|---|---|---|
| Porto Nogaro | 45°48.80′N 13°13.38′E (45.81329, 13.22294) | Flusshafen: Punkt im Fiume Corno vor dem Hafenbecken (keine Seeeinfahrt; Zufahrt über Porto Buso und Laguna di Marano) | OSM-Ort node/1019720282, Lage am Kartenbild abgelesen | mittel |
| Porto San Vito | 45°40.99′N 13°22.54′E (45.6832, 13.3757) | vor der Einfahrt des Beckens Porto San Vito (Grado), am Zufahrtskanal | OSM-Marina way/296076906; Einfahrt am Kartenbild mit Molen und Feuern abgelesen | mittel |
| Lega Navale Italiana (Grado) | 45°41.01′N 13°23.00′E (45.68353, 13.38337) | vor der Einfahrt des Porto Mandracchio (Gastplätze der LNI an der Riva Camperio im Mandracchio) | OSM node/10060920088 (Lega Navale Italiana) und Marina way/296076904; Einfahrtsfeuer F.R am Kartenbild | mittel |
| Darsena San Marco | 45°41.06′N 13°23.10′E (45.6844, 13.38499) | vor der Einfahrt der Darsena San Marco am Kanal nördlich der Altstadt | OSM node/5691650880 (Darsena San Marco – Marina e Cantiere Nautico); Einfahrt aus dem Kartenbild geschätzt | niedrig |
| Porto Mandracchio | 45°41.01′N 13°23.00′E (45.68353, 13.38337) | vor der Einfahrt des Porto Mandracchio (Feuer F.R an der Einfahrt) | OSM-Marina way/296076904; Einfahrtsfeuer am Kartenbild | mittel |
| Marina di Aquileia | 45°45.45′N 13°21.35′E (45.75749, 13.3558) | in der Natissa vor der Einfahrt des Marinabeckens (Zufahrt über die Lagune von Grado) | OSM-Marina node/930502737; Beckenöffnung am Kartenbild | mittel |
| Duino | 45°46.40′N 13°35.86′E (45.77332, 13.59769) | vor der Einfahrt des Porticciolo di Duino, westlich des Molenkopffeuers (grün) | OSM-Hafen Porticciolo di Duino, Feuer „Duino“ 45.7732 N 13.5981 E | hoch |
| Marina Hannibal | 45°47.11′N 13°32.37′E (45.78519, 13.53952) | vor der Einfahrt der Marina Monfalcone (im Buch Marina Hannibal) | OSM-Marina way/1295716259 „Marina Monfalcone“; Zuordnung über Alias im Buch; Einfahrt aus dem Kartenbild geschätzt | niedrig |
| Marina Lepanto | 45°47.66′N 13°34.55′E (45.79436, 13.57582) | vor der Einfahrt der Darsena am Canale Valentinis (Monfalcone) | OSM way/708822084 und way/36697546 „Marina Lepanto“; Einfahrt des Beckens aus dem Kartenbild geschätzt | niedrig |
| Darsena Nautec | 45°47.66′N 13°34.55′E (45.79436, 13.57582) | vor der Einfahrt derselben Darsena wie Marina Lepanto | Nautec Mare liegt laut Google Maps an der Via Consiglio d’Europa 36, derselben Straße wie Marina Lepanto in OSM; Punkt aus OSM übernommen, Google nur zur Zuordnung | niedrig |
| Miramare | 45°42.15′N 13°42.75′E (45.70253, 13.71245) | Küstenpunkt Castello di Miramare (Mitte des Objekts) | OSM way/361092895 Castello di Miramare | hoch |
| Valle Grignano | 45°42.46′N 13°42.73′E (45.70759, 13.71216) | vor der Einfahrt des Porticciolo di Grignano, nördlich des Molenkopffeuers „Valle Grignano“ | OSM-Feuer Valle Grignano 45.7072 N 13.7119 E | hoch |
| Barcola | 45°40.96′N 13°44.99′E (45.68265, 13.74986) | vor der Einfahrt des Porticciolo di Barcola, nordwestlich des Molenkopffeuers | OSM-Feuer Barcola 45.6824 N 13.7498 E | hoch |
| Muggia | 45°36.45′N 13°46.00′E (45.60752, 13.76668) | vor der Einfahrt des Porticciolo di Muggia, zwischen und nördlich der Einfahrtsfeuer | OSM-Feuer Muggia (rot) 45.6072 N 13.7662 E und grün 45.6067 N 13.7666 E | hoch |
| Marina San Giusto | 45°38.97′N 13°45.48′E (45.64949, 13.75798) | vor den Stegen der Marina San Giusto in der Sacchetta, hinter der Einfahrt der Sacchetta | OSM-Hafen Marina San Giusto 45.6485 N 13.7602 E; Feuer 45.6498 N 13.7594 E | mittel |
| Bacino Sacchetta | 45°39.00′N 13°45.34′E (45.65007, 13.75574) | vor der Einfahrt der Sacchetta zwischen den Molen | OSM-Marina way/65667281 Bacino Sacchetta; Molenfeuer am Kartenbild | mittel |
| Porto San Rocco | 45°36.65′N 13°45.14′E (45.61083, 13.75228) | vor der Einfahrt von Porto San Rocco, nördlich der Einfahrtsfeuer | OSM-Marina way/42327231; Feuer rot 45.6101 N 13.7519 E, grün 45.6105 N 13.7525 E | hoch |
| Marina Koper | 45°33.07′N 13°43.55′E (45.55111, 13.72589) | vor der Einfahrt der Marina Koper, nördlich der Einfahrtsfeuer | OSM-Marina way/205988640; Feuer rot 45.5505 N 13.7257 E, grün 45.5505 N 13.7264 E | hoch |
| Marina Izola | 45°32.21′N 13°39.13′E (45.53683, 13.65213) | vor der Einfahrt der Marina Izola im betonnten Zufahrtsweg | OSM-Marina way/536531514; Feuer und Tonnen am Kartenbild | mittel |
| Stadthafen Piran | 45°31.55′N 13°33.99′E (45.52582, 13.56649) | vor der Einfahrt des Stadthafens Piran, südwestlich der Einfahrtsfeuer | OSM-Hafen Pristanišče Piran; Feuer rot 45.5262 N 13.5663 E, grün 45.5261 N 13.5668 E | hoch |
| Portorož | 45°30.72′N 13°35.38′E (45.51202, 13.58968) | vor dem Kopf des Anlegers Portorož (Feuer grün) | OSM-Hafen Pristanišče Portorož; Feuer 45.5125 N 13.5898 E | hoch |
| Marina Portorož | 45°30.33′N 13°35.59′E (45.50545, 13.59319) | vor der Einfahrt der Marina Portorož, zwischen Einfahrtsfeuern und äußeren Tonnen | OSM-Marina way/149474482; Feuer grün 45.5053 N 13.5945 E, rot 45.5055 N 13.5946 E | hoch |
| ACI Marina Umag | 45°26.16′N 13°30.63′E (45.43597, 13.51048) | vor der Hafeneinfahrt Luka Umag (die ACI Marina liegt innen) | OSM-Marina way/619785648; Hafeneinfahrt mit Bake und Feuer am Kartenbild | mittel |
| Luka Dajla | 45°21.48′N 13°33.09′E (45.35807, 13.55155) | Buchtpunkt Uvala Dajla (Ankerlage nicht gesondert bestimmt) | OSM natural=bay node/2102026314 Uvala Dajla | mittel |
| Marina Nautica | 45°19.13′N 13°33.60′E (45.3189, 13.56003) | vor der Einfahrt der Marina Nautica am Südende des Wellenbrechers | OSM-Marina way/733182286; Wellenbrecher und Feuer am Kartenbild (ersetzt den Übersichtspunkt vom 07.12.2026) | mittel |
| Marina Poreč | 45°13.72′N 13°35.20′E (45.2286, 13.58659) | vor der Hafeneinfahrt Poreč zwischen Otok Sv. Nikola und Altstadtspitze (Marina liegt innen) | OSM-Marina way/620061295; Feuer Otočić Sv. Nikola n1377048471 45.22803 N 13.58461 E | mittel |
| Marina Červar-Porat | 45°16.63′N 13°35.84′E (45.27721, 13.59726) | vor der Einfahrt der Marina Červar-Porat, östlich des Molenkopffeuers | OSM-Hafen Marina Červar Porat; Feuer grün 45.2770 N 13.5966 E | hoch |
| Marina Parentium | 45°12.36′N 13°35.34′E (45.20593, 13.589) | nordöstlich des Wellenbrecherkopfs der Marina Parentium (Zelena laguna) | OSM-Marina way/985144286; Wellenbrecher am Kartenbild, keine Einfahrtsfeuer in OSM | mittel |
| Zelena laguna | 45°12.06′N 13°35.19′E (45.20095, 13.58645) | Buchtpunkt Zelena laguna | OSM natural=bay node/2102210814 Zelena Laguna | mittel |
| Marina Funtana | 45°10.71′N 13°35.88′E (45.17856, 13.59792) | vor der Einfahrt der Marina Funtana zwischen Molenkopffeuer und Feuer Crlenazemja | OSM-Marina node/10280266203; Feuer Funtana Marina 45.1785 N 13.5971 E, Crlenazemja (rot) 45.1775 N 13.5982 E | hoch |
| Marina Vrsar | 45°08.99′N 13°35.84′E (45.1498, 13.5974) | vor der Einfahrt der Marina Vrsar, südlich des Molenkopffeuers (rot) | OSM-Marina way/169121888; Feuer rot 45.1502 N 13.5970 E | hoch |
| Vrsar | 45°08.97′N 13°35.91′E (45.14943, 13.59845) | Hafen Vrsar: vor dem Stadthafen nördlich des Feuers Vrsar | OSM-Feuer Vrsar 45.1488 N 13.5996 E | mittel |
| ACI Marina Rovinj | 45°04.63′N 13°37.99′E (45.07715, 13.63316) | vor der Einfahrt der ACI Marina Rovinj, nordwestlich der Einfahrtsbaken | OSM-Marina way/619829525; Baken grün 45.0764 N 13.6335 E, rot 45.0765 N 13.6343 E | mittel |
| Stadthafen Rovinj | 45°04.74′N 13°37.97′E (45.07894, 13.63289) | vor dem Südhafen (Južna luka), zwischen Otok Sv. Katarina und Feuer Južna luka | OSM-Hafen Rovinj – Južna luka way/437157887; Feuer Južna luka 45.0799 N 13.6336 E | mittel |
| Rt Barbariga | 44°59.15′N 13°44.12′E (44.98582, 13.73537) | Kap Rt Barbariga bei Peroj (südlich Rt Korente, passend zu Abschnitt 7.3 und 8.3) | OSM natural=cape node/2166764042; zweites gleichnamiges Kap 45.09989 N 13.62269 E nördlich Rovinj verworfen | mittel |
| Hafen von Veli Brijun | 44°55.14′N 13°46.25′E (44.919, 13.77083) | vor der Einfahrt des Hafens Veli Brijun, nahe Feuer Brioni | OSM-Feuer Brioni (Brijuni) n1377048340 44.91852 N 13.77026 E | mittel |
| Luka Fažana | 44°55.63′N 13°48.07′E (44.92711, 13.80121) | vor der Einfahrt des Hafens Fažana, südlich des Molenkopffeuers (rot) | OSM-Feuer Fažana 44.9275 N 13.8010 E | hoch |
| ACI Marina Pula | 44°52.43′N 13°50.68′E (44.87375, 13.84462) | vor der ACI Marina im inneren Hafen Pula (Zufahrt durch den äußeren Hafen) | OSM-Marina way/619774576; Feuer Gat Rijeka 44.8749 N 13.8463 E | mittel |
| Marina Polesana | 44°52.62′N 13°49.39′E (44.87697, 13.82321) | vor den Stegen der Marina Polesana in der Bucht Valelunga | OSM-Marina node/12409171546; Tonne am Kartenbild | mittel |
| Marina Veruda | 44°50.34′N 13°50.47′E (44.83905, 13.84121) | im Kanal Veruda vor der Marina Veruda | OSM-Hafen Marina Veruda – Pula n431088510 44.8400 N 13.8417 E | mittel |
| Bucht Veruda | 44°50.30′N 13°50.35′E (44.83841, 13.83915) | Buchtpunkt Luka Veruda | OSM natural=bay node/1614365479 Luka Veruda | mittel |
| Uvala Kanalić | 44°49.77′N 13°51.63′E (44.82953, 13.86052) | Buchtpunkt Uvala Kanalić (Ankerlage nicht gesondert bestimmt) | OSM natural=bay node/6899746030 Uvala Kanalić | mittel |
| Hrid Porer | 44°45.48′N 13°53.45′E (44.75797, 13.89079) | Felsen mit Leuchtturm Porer | OSM node/573352154 Porer | hoch |
| Plićina Albanež | 44°44.09′N 13°54.16′E (44.73482, 13.90265) | Feuer auf der Untiefe Plićina Albanež | OSM seamark light_minor node/1377048259 „Plicina Albanez“; Google Maps zeigt 44.73333 N 13.90000 E (gerundet, ca. 270 m Abweichung) | hoch |
| ACI Marina Pomer | 44°49.31′N 13°54.28′E (44.82179, 13.90464) | vor der offenen Ostseite der ACI Marina Pomer | OSM-Marina way/619831605; keine Einfahrtsfeuer in OSM | mittel |
| Marina Porto Volme | 44°49.19′N 13°52.22′E (44.8198, 13.87041) | vor den Stegen der Marina in der Uvala Volme | OSM-Hafen Volme 44.8191 N 13.8711 E; Zuordnung Porto Volme = Hafen Volme | mittel |
| Medulin | 44°49.31′N 13°56.20′E (44.82179, 13.93671) | Ortspunkt Medulin | OSM place=village node/274887648 Medulin | hoch |

## Ohne Punktposition

| Ort | Grund |
|---|---|
| Golf von Triest | Bucht/Gebiet, keine Punktposition |
| Golfo di Panzano | Bucht/Gebiet, keine Punktposition |
| Porto Franco Vecchio | Hafenteil (Gebiet), keine Punktposition |
| Porto Doganale | Hafenteil (Gebiet), keine Punktposition |
| Porto Franco Nuovo | Hafenteil (Gebiet), keine Punktposition |
| Baia di Muggia | Bucht/Gebiet, keine Punktposition |
| Uvala Busoja | unsicher: in OSM nicht gefunden; Google Maps kennt nur einen Nutzereintrag „Uvala Busuja“ bei Červar (45.26405 N 13.57828 E), nicht übernommen |
| Sveta Katarina | Insel, keine Punktposition |
| Banjole | Insel, keine Punktposition |
| Veli Brijun | Insel, keine Punktposition |
| Mali Brijun | Insel, keine Punktposition |
| Uvala Sv. Nikola | unsicher: weder in OSM noch in Google Maps gefunden |
| Sveti Jerolim | Insel und Anlegestelle; Insel ohne Punktposition, Anlegestelle in OSM nicht eindeutig (Feuer Otok Sveti Jerolim n1377048327 vorhanden) |
| Kozada | Insel und Anlegestelle; Insel ohne Punktposition, Anlegestelle in OSM nicht gefunden |
| Medulinski zaljev | Bucht/Gebiet, keine Punktposition (OSM relation/10433193 vorhanden) |
| Fenera | Insel, keine Punktposition |
| Ankerplatz bei Fenera | unsicher: überlieferte Ankerlage, in OSM nur Insel Fenera und Untiefe Pličina Fenera (44.77663 N 13.94150 E); keine Ankerposition ableitbar |

## Hinweise zur Prüfung

- Niedrige Sicherheit: Darsena San Marco, Marina Hannibal (= Marina Monfalcone laut Alias), Marina Lepanto und Darsena Nautec. Die Einfahrten in Monfalcone und am Kanal in Grado sind in OSM nicht eindeutig.
- Porto Nogaro ist ein Flusshafen; der Punkt liegt im Corno vor dem Hafenbecken, nicht an einer Seeeinfahrt.
- Rt Barbariga: In OSM gibt es zwei Kaps dieses Namens. Übernommen ist das Kap bei Peroj (44,986 N), weil Abschnitt 7.3 „Rt Korente bis Rt Barbariga“ und 8.3 „Fažana und Küste bis Rt Barbariga“ dorthin passen.
- Luka Dajla, Uvala Kanalić, Zelena laguna, Luka Veruda: Buchtpunkt aus OSM, keine Ankerlage.

Keine Codeänderungen, keine Autorenfreigaben, keine Übernahme oder Veröffentlichung.
