# Portolan – gemeinsame Redaktionsregeln

Stand: 7. Dezember 2026. Diese Portolan-Vorgaben betreffen die Buchredaktion. Sie ändern keinen GhostWriter-Code und sind keine technischen Einstellungen der Anwendung.

## Vor einer Buchaufgabe laden

Die aktuelle Fassung vom Bibliotheks-Standard-Branch `main` lesen, auch wenn am Buch in `buch/*` oder einem offenen Arbeits-PR gearbeitet wird. Das Buch anhand der aktuellen Bibliothek bestimmen; anschließend die passende Vorgabe vollständig laden:

| Buch/Aufgabe | Regelwerk |
|---|---|
| Überblicks- und Grundlagenband | [Revierübersichten](PORTOLAN-REVIERUEBERSICHTEN.md) |
| Regionaler Küsten-/Revierband, Initialisierung oder Überarbeitung | [Regionale Revierbände und Initialisierungs-PRs](PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md) |
| Quellen-/Faktenabgleich | Zusätzlich [Rechercheanweisung](RECHERCHEANWEISUNG.md) und die aktuelle [bibliotheksweite Quellenliste](../research/quellen/quellen.yml) |
| Bilder/Karten/Cover | Zusätzlich [Portolan-Stil](PORTOLAN-STYLE.md), für Umschläge [Coverregeln](COVERREGELWERK.md) |

Historische Kopien in einzelnen Buchbranches ersetzen die aktuelle zentrale Fassung nicht. Projekt- und revierbezogene Vorgaben ergänzen sie; Abweichungen ausdrücklich dokumentieren. Explizite Nutzeraufträge und bereits erteilte Autorisierungen bleiben maßgeblich. Eine redaktionelle Regel ist keine Autorenfreigabe, Übernahme oder Veröffentlichung.

## Wesentliche gemeinsame Vorgaben

- Eigenständige Herausgebersprache und genau ein gemeinsames Quellenverzeichnis am Buchende; Aussagen/Fundstellen intern nachvollziehbar belegen.
- Redaktionsstand vorne im Impressum oder bei den Nutzungshinweisen, nur im tatsächlich belegten fachlichen Umfang. Eine Textbearbeitung oder neue Quellenausgabe allein belegt keine heutige Gültigkeit.
- Regionale Bände nach behandelten Locations untergliedern und diese als Buch-Orte verknüpfen; Position, Punktzweck, Herkunft, Genauigkeit und Prüfstatus auseinanderhalten. Bei der Initialisierung belegte Positionen aus den Ausgangsdaten übernehmen und Lücken erfassen. Ergänzenden OSM-Koordinatenabgleich erst im Korrekturlauf einsetzen.
- Ausgangsdaten elektronisch auf relevante Quellbilder prüfen; Originale und Herkunft erhalten, Dateinamen und Metadaten eindeutig zuordnen und bestehende Bildaufträge abgleichen.
- Interessante Forenbereiche bereits während der Initialrecherche vormerken, auch ohne einen verwendeten Einzelbeitrag. Konkrete Funde dokumentieren, am Buchstand vergleichen und fachlich gegenprüfen; Buchübernahme bleibt ein eigener Freigabeschritt.

## E-Mail-Versand für Portolan

- Für sämtliche ausgehenden E-Mails zu Portolan immer `loepew+portolan@gmail.com` als Absender verwenden, auch für Antworten und Weiterleitungen.
- Vor dem Versand prüfen, dass genau diese Adresse als verbundenes Konto oder bestätigte Absenderadresse verfügbar ist, und sie ausdrücklich als Absender setzen. Fehlt sie, nicht mit einer anderen Adresse senden; die fehlende Verbindung melden.
- Diese Absenderregel ersetzt keinen erforderlichen ausdrücklichen Versandauftrag.

## Gemeinsame EU-Rechtsquellen

Bei EU-bezogenen Formalitäten die zentralen Quellen in `research/quellen/quellen.yml` und deren Serienzuordnung in `research/quellen/eu-serien.yml` laden. Bereits gesicherte Originale und Fundstellen serienübergreifend wiederverwenden; Rechtsstand sowie sachlichen und räumlichen Anwendungsbereich prüfen. EU-Mitgliedschaft, Schengen-Raum, Zollgebiet und Steuergebiet unterscheiden. Nationale und örtliche Verfahren benötigen weiterhin ihre eigenen Nachweise. Die bloße Zuordnung ist keine neue Prüfung oder Freigabe eines Bandes.

## Zentrale Queues

| Aufgabe | Dauerhafter Einstieg |
|---|---|
| Bilder, Grafiken und Cover | [#265](https://github.com/chillyconcane/Portolan/issues/265) |
| Redaktionelle Restpunkte | [#556](https://github.com/chillyconcane/Portolan/issues/556) |
| Domain-/Abrufhürden | [#1076](https://github.com/chillyconcane/Portolan/issues/1076) |
| Foren und laufend aktualisierte Quellen | [#1083](https://github.com/chillyconcane/Portolan/issues/1083) |

Jeweils die aktuellen Arbeitsanweisungen im Queue-Issue und jüngste Kommentare lesen. Keine Einzelissues je Forum-Beobachtungsauftrag anlegen. Die Forum-Queue ist eingerichtet; Zeitsteuerung folgt später auf gesonderten Auftrag. Das Issue allein startet keine Recherche.
