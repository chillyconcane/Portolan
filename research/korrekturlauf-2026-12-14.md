# Korrekturlauf Band 2 · 14.12.2026

## Anlass und Verfahren

Zweiter Schritt nach dem Fachabgleich vom selben Tag (PR #2292): Koordinaten der Orte zuordnen, offene Positionen abbauen und dabei Ortsidentitäten gegenprüfen.

Verfahren: Abfrage bei Nominatim (OpenStreetMap) mit festem Suchfenster über das Revier, `viewbox=26.30,40.15,28.90,40.95` und `bounded=1`, eine Abfrage je Sekunde, eigener User-Agent. Ohne das Fenster liefert die Freitextsuche Orte gleichen Namens in ganz Anatolien; mit Fenster bleibt der Treffer im Revier. Jede gefundene Position steht in `story/places.yml` als `source: estimate` mit Genauigkeit und Herkunftshinweis; sie ist eine Zuordnungshilfe, keine Buchposition.

## Ergebnis

- 28 Orte im Register (vorher 29), 21 mit Position, 7 ohne.
- Alle 21 Positionen sind als Schätzung gekennzeichnet, Genauigkeit 500 bis 2000 Meter.
- Die sieben offenen Fälle stehen mit Begründung in `research/positionsluecken.yml`.

| Ort | Breite | Länge | Genauigkeit | OSM-Objekt |
|---|--:|--:|--:|---|
| Çardak | 40,375588 | 26,716611 | 1000 m | Dorf, Kreis Lapseki |
| Kemer | 40,417786 | 27,067106 | 1000 m | Dorf, Kreis Biga |
| Uzundere | 40,426332 | 27,080966 | 500 m | Flurname bei Kemer |
| Değirmencik | 40,434879 | 27,119688 | 1000 m | Dorf, Kreis Biga |
| Karabiga | 40,402376 | 27,303357 | 1000 m | Ortsmitte |
| Saraylar | 40,652259 | 27,658796 | 1000 m | Mahalle, Kreis Marmara |
| Çınarlı | 40,616985 | 27,536362 | 2000 m | Mahalle, Kreis Marmara |
| Topağaç | 40,604495 | 27,663924 | 1000 m | Mahalle, Kreis Marmara |
| Asmalı | 40,616874 | 27,706203 | 500 m | Mahalle, Kreis Marmara |
| Port Marmara | 40,586153 | 27,556779 | 1000 m | Ortslage Marmara |
| Yiğitler | 40,498801 | 27,522717 | 500 m | Mahalle, Kreis Marmara |
| Paşalimanı-Bucht | 40,485302 | 27,596759 | 500 m | Bucht Paşalimanı Koyu |
| Harmanlı | 40,478658 | 27,603991 | 500 m | Mahalle, Kreis Erdek |
| Balıklı | 40,462528 | 27,626068 | 500 m | Mahalle, Kreis Erdek |
| Ekinlik | 40,547443 | 27,485540 | 500 m | Mahalle auf der Insel |
| Erdek | 40,397435 | 27,790987 | 1000 m | Ortsmitte |
| Ormanlı | 40,508766 | 27,839018 | 500 m | Mahalle, Kreis Erdek |
| Tatlısu | 40,407315 | 27,918428 | 500 m | Mahalle, Kreis Erdek |
| Çakıl | 40,468605 | 28,025303 | 1000 m | Mahalle Çakıl, Kreis Erdek |
| Bandırma | 40,355471 | 27,969760 | 1000 m | Ortsmitte |
| Çayağzı | 40,489792 | 27,975828 | 500 m | Mahalle, Kreis Erdek |

## Befunde, die den Aufbau betreffen

### Güneyli gehört nicht zu diesem Band

Güneyli liegt nach OSM am europäischen Ufer der Dardanellen im Kreis Gelibolu (40,4944 N, 26,6857 O), nicht auf der asiatischen Seite. Der Ort ist deshalb aus Band 2 entfernt: Ort und Abschnitt 1.3 sind gestrichen, das Kapitel hat jetzt zwei Abschnitte. In welchen Band er gehört, entscheidet sich mit der Grenze zu Band 3 (Thrakische Küste), die laut Queue #2282 noch offen ist. Die Navily-Zuordnung hatte den Ort dem Südband zugeschlagen; das ist ein Beleg dafür, dass die Navily-Regionen keine Bandgrenzen sind.

### Çayağzı liegt auf der Kapıdağ-Seite

Der Mahalle Çayağzı gehört zum Kreis Erdek und liegt an der Nordseite der Bucht von Bandırma. Der Abschnitt 7.3 bleibt im Band, weil der Ort von See aus zu dieser Bucht gehört; die Verwaltungszugehörigkeit steht im Ortsregister.

### Çakıl ist nicht Çakılköy

Der gesuchte Ort ist der Mahalle Çakıl im Kreis Erdek (40,4686 N, 28,0253 O). Çakılköy im Kreis Bandırma (40,3405 N, 28,1282 O) ist ein anderer Ort. Das Register führt jetzt Çakıl mit dem Zusatz Çakılköy als Suchname.

### Fener Adası bleibt offen

OSM kennt eine Insel Fener Adası bei Avşa und Paşalimanı (40,5140 N, 27,4782 O), nicht in der Bucht von Bandırma. Die Insel im Abschnitt 7.3 ist damit nicht identifiziert; sie bleibt ohne Position.

### Çınarlı ist unsicher

Der Mahalle Çınarlı des Kreises Marmara liegt nach OSM am Westrand von Marmara Adası (40,6170 N, 27,5364 O). Die Ortslage ist mit 2000 Metern Genauigkeit eingetragen; vor dem Lesetext ist zu prüfen, ob der Ort an der West- oder an der Ostküste liegt.

## Was der Lauf nicht leistet

- **Keine Hafenobjekte.** Fischerhafen Kemer, Reede Karabiga und Klarya Koyu haben kein eigenes OSM-Objekt; sie bleiben ohne Position.
- **Keine Tiefen und Feuer.** Der Lauf liefert Lage, nicht Seetiefe, nicht Liegeplatz, nicht Leuchtfeuerkennung.
- **Keine Gewähr.** Alle Werte sind Schätzungen aus einem Gemeinschaftsprojekt; sie ersetzen weder Seekarte noch Handbuch und werden vor der Veröffentlichung gegen die amtliche Quelle geprüft.

## Nächster Schritt

Die sieben offenen Positionen brauchen die Seekarte oder eine Ortsbeschreibung; Kemer und Klarya lassen sich erst mit einer Ansteuerungsquelle sauber fassen. Danach folgt die Ausarbeitung der Abschnitte.
