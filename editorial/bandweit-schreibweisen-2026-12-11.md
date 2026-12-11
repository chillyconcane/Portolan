# Bandweite Schreibweisen angeglichen (11.12.2026)

## 1. Anlass

Drei Entscheidungen von Peter Löffler am 11. Dezember:

1. Kennungen bandweit auf eine Form angleichen – ja.
2. Lotsenpflicht „über“ und „ab“ – gleichbedeutend, eine Form genügt.
3. Die `####`-Ebenen in 2.2 Triest heben – ja.

## 2. Umgesetzte Änderungen

### Kennungen

Zielform ist `Fl.W 4 s`: Punkt zwischen Kennungsgruppe und Farbe, Leerzeichen vor der Sekunde. Umgestellt sind die Abschnitte, die auf `revision` stehen:

| Abschnitt | vorher | jetzt |
|---|---|---|
| 3.1 | `Q(9) 15s` | `Q(9) 15 s` |
| 4.1 | `Fl(3)W 15s`, `Iso W 4s`, `Fl Y 4s` | `Fl(3)W 15 s`, `Iso.W 4 s`, `Fl.Y 4 s` |
| 4.2 | `Fl R 3s`, `Fl G 3s` | `Fl.R 3 s`, `Fl.G 3 s` |
| 9.2 | `Fl R 3s`, `Fl G 3s` | `Fl.R 3 s`, `Fl.G 3 s` |
| 9.3 | `Fl R 2s`, `Fl G 2s`, `Fl R 5s`, `Fl W 5s` | `Fl.R 2 s`, `Fl.G 2 s`, `Fl.R 5 s`, `Fl.W 5 s` |

Feste Feuer (`F.R`, `F.G`), Kardinalzeichen (`Q.W`, `Q(9)`) und die Mischkennungen (`Fl.WRG`, `Fl.WR`, `Fl(2)WR`) waren schon in der Zielform. Recherchenotizen außerhalb des Manuskripts sind nicht angefasst.

### Lotsenpflicht

Einheitlich „ab“: 7.2 „Schiffe ab 500 BRZ und Yachten ab 1000 BRZ“, 3.4 „ab 500 BRZ gilt Lotsenpflicht“. 9.3 führte die Form schon. Damit sind die offenen Punkte aus der Schlusskorrektur Kapitel 7 (b-002) und aus dem Kapitel-9-Bericht (b-004) geschlossen.

## 3. Warum fünf Abschnitte noch warten

2.2, 3.2, 3.3, 4.3 und 10.2 sind freigegeben. Sobald ihr Text sich ändert, meldet `validate_project.py` eine Abweichung vom Fingerabdruck in `approvals.yml`; die App verlangt „Geänderten Text neu abschließen“. Eine Freigabe kann nur Peter erteilen, deshalb bleiben diese fünf Abschnitte vorerst in der alten Schreibweise:

| Abschnitt | Stelle |
|---|---|
| 2.2 | vier `####`-Ebenen unter `### Triest` |
| 3.2 | `Fl(2)R 10s`, `Fl G 5s`, `Fl R 5s`, `Fl(2)G 5s` |
| 3.3 | `Fl R 3s`, `Fl(2)R 10s` |
| 4.3 | `Fl R 5s`, `Fl G 2s` |
| 10.2 | `Iso WRG 6 s` |

Der Schritt ist vorbereitet: Nach der Neu-Freigabe sind es dieselben fünf Ersetzungen wie oben, dazu in 2.2 die Hebung auf `### Triest – Überblick` und `### Triest – …`.

## 4. Prüfung

Geändert sind Manuskriptzeilen in fünf Abschnitten (3.1, 4.1, 4.2, 9.2, 9.3) sowie je eine Zeile in 3.4 und 7.2, ausschließlich Schreibweise. Zahlen, Positionen, Kennungsfolgen und Nennweiten sind unverändert; alle Stellen wurden gegen die vorherige Fassung gelesen. `validate_project.py` ✓.

## 5. Offen

- **3.3:** „Rt Petelin trägt `Fl 5 s`, 7 m, 6 sm.“ nennt keine Farbe. Alle übrigen Kennungen im Band tragen eine. Frage: `Fl.W 5 s` setzen oder so lassen?
