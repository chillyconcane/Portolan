# Norddalmatien – gezielte Positionsrecherche

8. Dezember 2026. Ausgangscommit `5a2e8de5b9b5933765a21cbb1e99d84f6aebfe33`. Auftrag: Betreiberseiten auf Koordinaten und Ansteuerungsangaben prüfen. Nutzervorgabe: Eine geeignete Ansteuerungsangabe kann die fehlende Marina-Mittelpunktkoordinate praktisch ersetzen.

## Ergebnis

Von89bisherigen Registerlücken sind4durch direkte Textzuordnung erledigt und4Marinas durch5gesonderte Ansteuerungsbezüge praktisch abgedeckt. Es bleiben81offene notwendige Positionszuordnungen.135native Orte;50haben eine eigene Textposition,85keine eigene, davon4ausreichend durch Ansteuerungsbezug abgedeckt.

| Ort | Art und Ergebnis |
|---|---|
| Rivanjski kanal | Bereits vorhandene Textposition ins Register übertragen. |
| Novsko ždrilo | Bereits vorhandene Textposition trotz Alias in Klammer erkannt und übertragen. |
| Marina Frapa Rogoznica | Betreiber-Standortkoordinate übernommen; kein Einfahrtswaypoint. |
| Marina Veli Rat | Detaillierten Standort-/Kontaktpunkt aus Location übernommen; kein Einfahrtswaypoint. |
| ACI Šimuni | Einfahrtsfeuer als eigener Ansteuerungsbezug. |
| ACI Jezera | Orientierungsfeuer Maslinjak; vom Marina-Wellenbrecherfeuer getrennt. |
| ACI Piškera | Südkaps Panitula Vela und Veseljuh als getrennte Landmarken. |
| ACI Žut | Nordkap Maslinjak vor der Žut-Bucht als Landmarke. |

## Offene und negative Ergebnisse

Borik, Dalmacija und Mandalina veröffentlichen jeweils zwei unterschiedliche Koordinaten auf derselben Betreiberseite. Drei eigene Befunde bleiben offen. Keine Position ausgewählt oder gemittelt.

Skradin: gelesene Ansteuerungsbeschreibung ohne exakte Textkoordinate. Kremik: gelesener Text ohne eindeutig bezeichnete nautische Koordinate; eingebetteten Kartenausschnitt nicht als Einfahrt interpretiert. Marina Zadar ohne lesbaren Inhalt. Betreiberbroschüre Kornati nicht vollständig gesichert; Suchtreffer gilt nicht als abgeschlossener Quellenabgleich. Kornati-FAQ nennt Tankstellenkoordinaten, die nicht als Marina-Mittelpunkt übernommen werden.

## Nachweis und Prüfung

15gezielte URLs im Belegindex;13Seiten mit auswertbarem elektronischem Inhalt konsultiert,1leer und1nicht vollständig gesichert. Vollständige Rohabrufe lokal außerhalb des Manuskripts, SHA-256 im internen Belegindex; Betreibertexte nicht vollständig ins öffentliche Repo kopiert. Gelesen wurden die relevanten Positions-/Ansteuerungsabschnitte.

`research/ansteuerungspositionen.yml`: Originalangaben, Punktzwecke, Umrechnung, Quellen und Widersprüche. `research/ortsunterabschnitte.yml`: verbleibende81Lücken und gesondert abgedeckte4Marinas. Keine alten Positionswerte überschrieben; keine Autorbestätigung neuer Positionen und kein OSM-Lauf. Quellen nennen kein Datumssystem; keine geodätische Vermessungsbestätigung. Keine aktuelle Betriebszusage für Feuer und keine vollständige Ansteuerungsanweisung.

Alle fünf betroffenen Manuskriptabschnitte waren bereits revision mit erlaubtem Schreiben. Keine neue Abschnittsfreigabe. Die übrigen Fachbefunde und der Initialisierungsabschluss bleiben offen.

## Vorwort

Nach eigener ausdrücklicher Chatfreigabe ein Vorwort mit dem bestätigten Hinweis zu Punktzweck, Genauigkeit und Navigationsgrenzen angelegt. Schreiben erlaubt, kein neuer Abschluss. Die pauschale Warnung ersetzt weder belegte Ortszuordnung noch einen konkreten Punktzweck.

## Fortschreibung 18.12.2026: Befund b-002 (Marina Dalmacija)

Gelesen wurde die Betreiberseite `https://www.d-marin.com/en/marinas/dalmacija/` am 18.12.2026. Sie führt eine Marinakoordinate und eine Karte mit zahlreichen Punkten.

- **Marinakoordinate:** 44,053891 N, 15,300288 E, also 44°03,23′N, 15°18,02′E. Der Registerwert 44°03,2′N, 15°18,0′E ist die Rundung dieser Angabe, kein Mittelwert der beiden früher gelesenen Werte.
- **Zweite Angabe (44°03,10′N, 15°18,04′E):** liegt rund 140 m SSO der Marinakoordinate, im Bereich der landseitigen Servicepunkte derselben Karte. Die nächstgelegenen Punkte sind die Ladestationen (44,052821 N, 15,301374 E, etwa 5 m nördlich und 20 m westlich der Angabe) und die Erste-Hilfe-Stelle (44,052579 N, 15,301398 E). Welcher der beiden Punkte die gerundete Angabe erzeugt hat, lässt sich aus dem Abruf vom 18.12.2026 nicht mehr sicher entscheiden.
- **Ergebnis:** Beide Bezugsstellen sind getrennt. Die zweite Angabe bezeichnet weder Liegeplatz noch Einfahrt. Der Registerwert bleibt der Marinastandort und kein Ansteuerungspunkt; er wurde nicht geändert. Befund b-002 in `positionsrecherche-2026-12-08.yml` ist damit erledigt.
- **Grenzen:** Der Abruf bestätigt nur die Zuordnung der Punkte auf der Betreiberseite, keine Betriebs-, Tiefgang- oder Aktualitätszusage. Borik (b-001) und Mandalina (b-003) wurden nicht erneut geprüft.
