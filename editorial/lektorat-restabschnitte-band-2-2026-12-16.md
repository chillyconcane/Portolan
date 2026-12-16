# Lektorat der letzten offenen Abschnitte (16.12.2026)

## 1. Umfang

- **Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Ausgangsstand `4037b50`, geprüft in der Fassung dieses Pull Requests
- **Prüfarten:** Strukturlektorat mit Ausführlichkeit, Sprachlektorat und Schlusskorrektur nach `docs/LEKTORAT.md` und `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8), in dieser Reihenfolge
- **Abschnitte:** 1.3 Grado, 7.1 Limski kanal, 8.2 Fažanski kanal, 9.4 Ankern und Sperrgebiete, je vollständig (Manuskript und Recherchevermerke)
- **Vorlauf:** Kapitelprüfungen vom 11.12.2026 (`kapitel-07-pruefung`, `kapitel-08-pruefung`, `kapitel-09-pruefung`, `kapitel-01-schlusskorrektur`). Sie haben Sprache und Schlusskorrektur abgedeckt, die Ausführlichkeit aber nicht geprüft. 1.3 hat sich am 16.12.2026 durch den Faktencheck (#2538) geändert.
- **Gelesene Quellen:** Pub. 131 (19. Aufl. 2025), Abschn. 20.4, 20.10, 20.12, 20.14/20.15 (Projektextrakt); Vorprüfung `ausfuehrlichkeit.py`; Betreiberseiten Porto San Vito, Darsena San Marco, Marina di Aquileia, Marina Veruda (alle am 16.12.2026 direkt abgerufen).
- **Nicht geprüft:** Seitenumbruch und Satzspiegel; die blockierenden Faktenpunkte b-006, b-007, b-008 aus der Initialisierung (bleiben in #1305).
- **Auftrag:** Peter, 16.12.2026: Lektorate jetzt durchführen, Abschnitte bei Bedarf öffnen, nicht wieder schließen. Alle vier Abschnitte waren schon offen (`revision`).

## 2. Ausführlichkeit je Abschnitt

| Abschnitt | Vorprüfung | Ergebnis | Begründung |
|---|---|---|---|
| 1.3 Grado | drei Orte unter 25 Wörtern, ein Ort nur Aufzählung | **gestreckt, jetzt ausreichend** | Betreiberangaben für Porto San Vito, Darsena San Marco, Marina di Aquileia eingearbeitet; Sperrgebiet SW von Grado aus Pub. 131 ergänzt. Lega Navale an den Stegen: keine Betreiberangabe, ältere Angabe gekennzeichnet. |
| 7.1 Limski kanal | ohne Hinweis | **knapp, Quellen ausgeschöpft** | Pub. 131 Abschn. 20.15 ist vollständig übernommen; Natura Histrica und NN 125/2020 nennen keine Befahrens- oder Ankerregel. Mehr hängt am Faktenpunkt b-006. |
| 8.2 Fažanski kanal | Kozada unter 25 Wörtern | **ausreichend**; Kozada knapp, Quellen ausgeschöpft | Pub. 131 Abschn. 20.12 vollständig übernommen; Durchfahrtsverbot und VTS-Sektor aus Abschn. 20.12/20.10 ergänzt. Zu Kozada gibt die Quelle nur Höhe, Riff und Steg her. |
| 9.4 Ankern und Sperrgebiete | Marina Veruda nur Aufzählung | **gestreckt, jetzt ausreichend** | Marina Veruda als Fließtext mit Betreiberangaben (Stege, Bootsgrößen, Landplätze, Kräne, UKW). Uvala Kanalić bleibt knapp; keine weitere Quelle. |

## 3. Befunde

| Nr. | Abschnitt | Schwere | Art | Befund | Stand |
|---|---|---|---|---|---|
| b-001 | 1.3 | mittel | Aufbau (Ausführlichkeit) | Vier Anlagen als Einzeiler unter eigenen Überschriften; Zahlen teils überholt (San Marco „bis 20 m, 2 bis 4,5 m“ gegen Betreiber 4 bis 18 m, 3 bis 6 m; Aquileia „bis 18 m“ gegen 50 Fuß) | umgesetzt |
| b-002 | 1.3 | mittel | Aufbau (Ausführlichkeit) | Sperrgebiet mit Blindgängern etwa 2 sm SW von Grado (Pub. 131, Abschn. 20.4) fehlt im Kapitel | umgesetzt |
| b-003 | 1.3 | gering | Sprache | „die älteren Kanalangaben sind innerhalb der fachlichen Grundlage widersprüchlich“ – unklar; Pub. 131 nennt Kanal 4 und 16 (Hafen), 16 (Hafenbehörde) | umgesetzt |
| b-004 | 1.3 | gering | Satzbau | Zwei Semikola und Kommaverbindung im Satz zu den Gastplätzen | umgesetzt |
| b-005 | 1.3 | gering | Wiederholung | Tiefe am ersten Dalben und fehlende amtliche Mindesttiefe dreifach; „Tiefe … Tiefe“, „Orientierungswerte … Orientierungswerte“ | umgesetzt |
| b-006 | 8.2 | gering | Sprache | Übungsbetrieb ohne Quelle (b-005 vom 11.12.2026); Pub. 131 Abschn. 20.12: U-Boote in der Nordeinfahrt | umgesetzt |
| b-007 | 8.2 | gering | Aufbau (Ausführlichkeit) | Durchfahrtsverbot ohne Erlaubnis nach Pub. 131 und Zugehörigkeit zum VTS-Sektor Pula fehlen | umgesetzt |
| b-008 | 9.4 | mittel | Aufbau (Ausführlichkeit) | Marina Veruda nur als Aufzählungszeile ohne Betreiberbestätigung | umgesetzt |
| b-009 | 9.4 | gering | Sprache | „östlich davon“ nach neuer Überschrift ohne Bezug | umgesetzt |

**Hinweise (Faktenabgleich, nicht Lektorat; stehen in #1305):**
- 1.3: amtliche Mindesttiefe des Fahrwassers nicht veröffentlicht; Lage Porto Mandracchio gegen OSM; Regolamento der Lega Navale im Nachlauf.
- 7.1: b-006 Anker- und Schutzregeln Limski kanal (blockierend).
- 8.2: b-007 verbindliche Durchfahrtsregel und heutige Parkgrenzen (blockierend); Pub. 131 nennt für Rt Barbariga „NE“, nach den Positionen liegt es NNW, die Strecke ergibt rechnerisch etwa 7,5 sm statt 6,4 sm.
- 9.4: b-008 Ankerzuständigkeit Pula (blockierend); Zahl der Wasserliegeplätze und Tiefen der Marina Veruda.

## 4. Ausgeführte Korrekturen

- **1.3:** Neuer Unterabschnitt „Marinas an der Lagunenzufahrt“ als Fließtext mit Betreiberangaben und Abrufdatum; Sperrgebiet SW von Grado im Absatz „Ansteuerung und Fahrwasser“; Funkkanäle nach Pub. 131; Satz zu den Gastplätzen geteilt; Doppelungen zur Tiefe entfernt; Schlussabsatz angepasst. Recherchevermerk ergänzt.
- **8.2:** Satz zum Übungsbetrieb mit Quelle; Durchfahrtsverbot und VTS-Sektor ergänzt; der Vorbehalt zur Geltung der Parkordnung steht jetzt direkt bei der Parkordnung. Recherchevermerk ergänzt.
- **9.4:** Marina Veruda als Fließtext mit Betreiberangaben, ältere Zahlen gekennzeichnet; Bezug bei Uvala Kanalić. Recherchevermerk ergänzt.
- **7.1:** keine Änderung.

Danach alle vier Abschnitte vollständig neu gelesen (Struktur, Sprache, Zeichensetzung, Zahlen, Verweise). Keine neuen Befunde.

## 5. Ergebnis

| Abschnitt | Strukturlektorat (mit Ausführlichkeit) | Sprachlektorat | Schlusskorrektur |
|---|---|---|---|
| 1.3 Grado | bestanden | bestanden | bestanden |
| 7.1 Limski kanal | bestanden (knapp, Quellen ausgeschöpft) | bestanden (pr-161, Text unverändert) | bestanden (pr-162, Text unverändert) |
| 8.2 Fažanski kanal | bestanden mit Hinweisen | bestanden | bestanden |
| 9.4 Ankern und Sperrgebiete | bestanden mit Hinweisen | bestanden | bestanden |

Offene Hinweise: nur die Faktenpunkte oben, alle in #1305. Gilt je Prüfart für diese Fassung. Keine Freigabe, kein Statuswechsel: Die vier Abschnitte bleiben offen (`revision`); schließen kann nur Peter.
