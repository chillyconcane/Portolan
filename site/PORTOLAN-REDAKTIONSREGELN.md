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


## Verbindliche Reihenfolge beim Initialisieren aller Serien

1. **Kurz sichten:** Reviergrenzen, Buchtyp, aktuellen Stand, vorhandene Freigaben, Quellen, Dubletten und Ortsidentitäten klären. Diese Bestandsaufnahme ist noch keine vollständige Faktenprüfung.
2. **Zuerst gliedern und zuordnen:** Regionale Bände vor der ausführlichen Fachprüfung nach tatsächlich behandelten Orten untergliedern; stabile Orts-IDs, Abschnitts-/Unterabschnittsbezüge und interne Belegziele anlegen. Vorhandene Positionen und Quellen erhalten, eindeutig zugeordnete Ausgangspositionen mit Herkunft und Prüfstatus übernehmen und Positionslücken ausdrücklich erfassen. Bloße Ortsnennungen und kurze Einzelorte nicht mit leeren oder künstlichen Unterabschnitten ausbauen. Überblicks- und Grundlagenbände behalten ihre Sachgliederung; dort zunächst eindeutige Sachabschnitte und Belegziele herstellen.
3. **Danach fachlich prüfen und ausarbeiten:** Aussagen an den nun stabil zugeordneten Orten beziehungsweise Sachabschnitten mit Ausgangsquellen, zuständigen aktuellen Primärquellen und ergänzenden Quellen abgleichen. Fehlende Positionsbelege dabei gezielt beschaffen. Die Gliederung und Übernahme alter Textpositionen gelten nicht als neue Fach- oder Positionsbestätigung. Gemeinsame Landes-/Themenbelege vor der örtlichen Detailprüfung wiederverwenden und ihre Anwendbarkeit prüfen.
4. **Zum Schluss zusammenhängend prüfen:** Abschnitt, Kapitel und Buch auf Konsistenz, Querverweise, Orts-/Positionszuordnung, Quellen, Bilder und Sprache prüfen; notwendige technische Prüfungen abschließen. Satz-/Druckkontrolle bleibt eine gesonderte Aufgabe.

Diese Reihenfolge gilt für die Initialisierung sämtlicher Serien. Eine vollständige Faktenprüfung vor dem Aufteilen ist kein obligatorischer Vorlauf. Wird bereits bei der Sichtung ein wesentlicher Fehler erkannt, ihn sofort dokumentieren und keine ungesicherte Handlungsanweisung daraus übernehmen. Vorhandene Freigaben und ausdrückliche Schreib-/Wiederöffnungsfreigaben gelten unabhängig von dieser Arbeitsfolge weiter. Nachträgliche Strukturänderungen nur im nötigen Umfang vornehmen und ihre Zuordnungen nachführen; bereits nachgewiesene Prüfungen unveränderter Aussagen nicht pauschal wiederholen.


## Positionsangaben: Punktzweck und verbindlicher Hinweis im Vorwort

- In jedem Revierbuch im Vorwort knapp erläutern, dass Positionsangaben unterschiedliche Bezugspunkte bezeichnen können: Hafen-/Marinastandort, Einfahrtsfeuer, Ansteuerungstonne, Kap oder anderer benannter Punkt. Die Zahl der Nachkommastellen belegt keine entsprechende tatsächliche Genauigkeit. Quellenstand, geodätischer Bezug und Punktzweck bleiben zu prüfen; veröffentlichte Koordinaten sind keine automatisch sicheren Passierpunkte und keine vollständige Ansteuerungsanweisung. Auf aktuelle Seekarten, nautische Berichtigungen und örtliche Verhältnisse verweisen.
- Dieser Hinweis ist verbindlich, ersetzt aber keine konkrete Quellenprüfung, korrekte Ortszuordnung oder erkennbare Kennzeichnung des jeweiligen Punktzwecks. Vorwort und dessen Freigaben nach dem regulären Buchverfahren führen.
- Fehlt die Marina-Mittelpunktkoordinate, kann eine geeignete, eindeutig zugeordnete und belegte Ansteuerungsangabe den praktischen Positionsbedarf ausreichend abdecken. Den Mittelpunkt dann als optional führen, nicht pauschal als zwingende offene Lücke zählen. Der konkrete Bezug muss die beabsichtigte Verwendung tragen; nicht jede beiläufig genannte Landmarke genügt.
- Standortposition und Ansteuerungsbezug strukturiert getrennt erhalten. Koordinaten eines Feuers, einer Tonne oder eines Kaps nicht als Marina-Mittelpunkt speichern; ein festes Hindernis ist kein zu überfahrender Zielpunkt. Ursprungsangabe, Quelle, Abruf-/Ausgabestand, Umrechnung, Genauigkeitsgrenzen und fehlendes Datumssystem dokumentieren. Ungeklärte widersprechende Angaben nicht mitteln oder ungeprüft auswählen.

Bestätigter Ausgangstext für das Vorwort:

> Positionsangaben dienen der räumlichen Zuordnung. Sie können einen Hafenstandort, ein Feuer, eine Tonne oder ein Kap bezeichnen. Viele Nachkommastellen belegen keine entsprechende Genauigkeit. Die Angaben sind keine vollständige Ansteuerungsanweisung und keine automatisch sicheren Passierpunkte; maßgeblich bleiben aktuelle Seekarten, nautische Berichtigungen und die Verhältnisse vor Ort.

## Wesentliche gemeinsame Vorgaben

- Eigenständige Herausgebersprache und genau ein gemeinsames Quellenverzeichnis am Buchende; Aussagen/Fundstellen intern nachvollziehbar belegen.
- Redaktionsstand vorne im Impressum oder bei den Nutzungshinweisen, nur im tatsächlich belegten fachlichen Umfang. Eine Textbearbeitung oder neue Quellenausgabe allein belegt keine heutige Gültigkeit.
- Regionale Bände nach behandelten Locations untergliedern und diese als Buch-Orte verknüpfen; Position, Punktzweck, Herkunft, Genauigkeit und Prüfstatus auseinanderhalten. Bei der Initialisierung belegte Positionen aus den Ausgangsdaten übernehmen und Lücken erfassen. Ergänzenden OSM-Koordinatenabgleich erst im Korrekturlauf einsetzen.
- Ausgangsdaten elektronisch auf relevante Quellbilder prüfen; Originale und Herkunft erhalten, Dateinamen und Metadaten eindeutig zuordnen und bestehende Bildaufträge abgleichen.
- Interessante Forenbereiche bereits während der Initialrecherche vormerken, auch ohne einen verwendeten Einzelbeitrag. Konkrete Funde dokumentieren, am Buchstand vergleichen und fachlich gegenprüfen; Buchübernahme bleibt ein eigener Freigabeschritt.

## Ermittlungsstand dauerhaft speichern

Bei jeder Recherche, Quellenprüfung und fachlichen Nachprüfung den erreichten Ermittlungsstand im Repository sichern und beim nächsten Abgleich fortschreiben. Der Chat und seine Sicherung sind kein Ersatz für diese Ablage; das Schließen oder Entfernen einer Chat-Sicherung darf den fachlichen Stand nicht verlieren lassen.

- **Ablage je Buch:** Prüfberichte und aktuelle Befundlisten unter `editorial/`, Fundstellen, Aussagezuordnungen und Abrufnachweise unter `research/`, bibliografische Quellen im Register `sources/sources.yml`. Bestehende passende Dateien fortführen; keine konkurrierenden aktuellen Befundlisten anlegen. Serienübergreifend verwendbare Quellen zusätzlich im zentralen Quellenregister auf `main` erfassen und dem Buch zuordnen.
- **Inhalt des Berichts:** Prüfdatum, geprüften Ausgangscommit, betroffene Abschnitte, tatsächlich geprüften Umfang, Ergebnisse, verbleibende Fragen und Grenzen festhalten. Auch erfolglose Nachforschungen, widersprüchliche Angaben und nicht auswertbare Abrufe dokumentieren; Erreichbarkeit, Abrufdatum und fachlichen Gültigkeitsstand unterscheiden.
- **Aktuelle Befunde:** Je offenem Punkt stabile Kennung, Buch-/Abschnittsbezug, präzise Restfrage, Status, vorhandene Teilbelege und nächsten erforderlichen Nachweis festhalten. Neue Teilbelege grenzen einen Sammelbefund ein; sie erledigen ihn erst, wenn die verbleibende Frage im ausgewiesenen Buchumfang belegt ist. Den aktuellen Bericht eindeutig verlinken; ältere Berichte als historische Nachweise erhalten.
- **Nachvollziehbare Belege:** Quelle, URL beziehungsweise Originalherkunft, Ausgabe/Rechtsstand, Abrufdatum, genaue Fundstelle und die damit belegte Aussage verknüpfen. Bei gesicherten Originaldateien nach Möglichkeit eine Prüfsumme erfassen. Vorhandene Originale wiederverwenden und ihre Herkunft nennen; eine Prüfsumme ersetzt weder die Datei noch ihre fachliche Auswertung. Nur rechtmäßig und ohne private Daten oder Secrets ablegbare Inhalte in das öffentliche Repository aufnehmen.
- **Gemeinsam speichern:** Manuskriptänderungen, Bericht, Befundstand, Quellen und betroffene Kontextzusammenfassungen im selben Aufgaben-Commit auf `ghostwriter/buch/<slug>` sichern. Buchbezogene fachliche Recherche auch ohne Manuskriptänderung dort speichern. Reine bandübergreifende Prüfvormerkungen werden ausschließlich im zentralen Register geführt; dafür kein Buchpaket und keine zusätzliche lokale Kopie anlegen. Bestehende offene Buchpakete fortführen; nach bestätigter Übernahme liegt der Stand dauerhaft in `buch/<slug>`. Buchinhalte niemals in `main` übernehmen.
- **Abschlussmeldung:** Den Speicherort beziehungsweise das Buchpaket verlinken und klar sagen, welche Fragen erledigt oder weiterhin offen sind und ob die Änderungen nur gespeichert oder bereits übernommen wurden. Eine gespeicherte Recherche ist keine fachliche Gesamtfreigabe, kein Abschnittsabschluss und keine Veröffentlichung.

## Bandübergreifenden Nachprüfbedarf auslösen

Sobald ein neuer Beleg, eine Korrektur oder eine erkannte Lücke mindestens zwei Bände betrifft oder begründet betreffen könnte, den Nachprüfbedarf ohne weiteren Einzelauftrag dokumentieren. Das gilt auch serienübergreifend und für bereits bearbeitete oder veröffentlichte Bände. Eine Quellenablage allein genügt nicht.

1. **Betroffene Bände ermitteln:** Die aktuelle `library.json`, Serienzuordnungen und vorhandene Quellen-/Befundzuordnungen abgleichen. Nach sachlichem und räumlichem Anwendungsbereich unterscheiden, welche Bände sicher betroffen sind und bei welchen die Betroffenheit noch zu prüfen ist. Nicht allein aus ähnlichen Titeln schließen und keinen Band als bereits geprüft ausgeben.
2. **Zentral vormerken:** Den gemeinsamen Befund mit stabiler Kennung unter `research/nachpruefungen.yml` auf `main` erfassen; beim ersten tatsächlichen Befund die Datei anlegen. Auslöser, Datum, Herkunftsband, Quelle/Fundstelle, betroffene Aussage und Geltungsbereich sowie je Band Buchbranch, gegebenenfalls Abschnitt, Betroffenheitsgrad, Prüfstatus und verbleibende Frage festhalten. Bestehende Einträge fortschreiben und Doppelaufträge vermeiden. Der zentrale Eintrag enthält redaktionelle Metadaten und Verweise, keine Manuskripttexte.
3. **Je Band sichtbar machen:** Das zentrale Register ist für gemeinsame Prüfaufträge verbindlich und zeigt den Status je Buchbranch. Reine Vormerkungen benötigen weder einen lokalen Befundeintrag noch ein eigenes Buchpaket. Beim Wiedereinstieg in ein Buch dessen zentrale Aufträge zwingend laden; bei der tatsächlichen fachlichen Buchbearbeitung notwendige lokale Befunde mit zentraler Kennung ergänzen und mit den übrigen Buchänderungen gemeinsam speichern. Bereits vorhandene lokale Verweise erhalten und ihre fachliche Erledigung nicht aus einer administrativen Übernahme ableiten. Bei noch unbearbeiteten Bänden den Auftrag als Voraussetzung der Erstprüfung kennzeichnen; eine nachträgliche Prüfung bereits geprüfter Aussagen davon unterscheiden.
4. **Getrennt abarbeiten:** Gesicherte Originale wiederverwenden, ihre Anwendbarkeit aber am tatsächlichen Stand jedes Bandes prüfen. Je Band Ergebnis, geprüften Commit, Datum, Fundstellen und gegebenenfalls Änderungspaket verknüpfen. Erst der tatsächliche Abgleich erledigt den Prüfauftrag dieses Bandes; ein zentraler Quellenfund oder eine Übernahme in einem anderen Band erledigt ihn nicht. „Geprüft – keine Änderung nötig“, „Änderung gespeichert“ und „Änderung übernommen“ getrennt dokumentieren; verbleibende Fachlücken bleiben offen.
5. **Status mitteilen:** In der Abschlussmeldung nennen, dass weitere Bände betroffen sind, wo ihre Prüfaufträge stehen und welche noch nicht abgearbeitet wurden. Diese Regel verpflichtet zur dokumentierten Vormerkung und Nachverfolgung; sie richtet keinen zeitgesteuerten Hintergrundlauf ein und erteilt keine Übernahme- oder Veröffentlichungsfreigabe.

## Ablauf für unbearbeitete Serien und spätere Änderungen

- Zuerst Bestand, Quellen und tatsächlichen Bearbeitungsstand der Serie erfassen. Allgemeine Prüfaufträge sind bei unbearbeiteten Bänden Voraussetzungen ihrer Erstprüfung, keine bereits bestätigten Fehler.
- Gemeinsame Belege nach Rechtsraum, Land und Thema auswerten, bevor dieselbe Recherche in mehreren Bänden wiederholt wird. Aussage, Geltungsbereich, Quellenfassung und Fundstelle zentral verbinden; nationale und örtliche Ausnahmen erhalten. Die Anwendung am jeweiligen Buch bleibt erforderlich.
- Zuerst den Grundlagenband bearbeiten, danach einen repräsentativen Regionalband als Pilot. Dessen Ergebnisse in den Ablauf einarbeiten und die übrigen Regionalbände in Wellen von drei bis fünf Bänden bearbeiten. Allgemeine Aussagen durch gezielte Grundlagenverweise begrenzen; notwendige örtliche Warnungen und Verfahren bleiben am Ort.
- Die erste vollständige Prüfung bleibt erforderlich. Spätere Änderungen gezielt an den betroffenen Aussagen, Abschnitten und notwendigen Nachbarstellen prüfen; unveränderte Ergebnisse nur mit nachweisbarem Fassungsgleichstand weiterverwenden. Eine umfangreiche Änderung kann einen größeren Prüfumfang erfordern.
- Fehlgeschlagene Recherchewege mit Frage, Zugriffsgrenze und nächstem sinnvollen Auslöser dokumentieren. Eine neue Quelle, Behördenantwort, neue Fassung oder geänderte Zugriffsmöglichkeit begründet den erneuten Versuch.
- Fachstatus und Bearbeitungsstatus getrennt führen. „Übernommen“ belegt einen Speichervorgang und erledigt keine noch offene Fachfrage. Statusanzeigen aus aktuellen Nachweisen ableiten; verzögerte Bibliotheksmetadaten nicht als alleinigen Abschlussnachweis verwenden.

## E-Mail-Versand für Portolan

- Für sämtliche ausgehenden E-Mails zu Portolan immer `loepew+portolan@gmail.com` als Absender verwenden, auch für Antworten und Weiterleitungen.
- Vor dem Versand prüfen, dass genau diese Adresse als verbundenes Konto oder bestätigte Absenderadresse verfügbar ist, und sie ausdrücklich als Absender setzen. Fehlt sie, nicht mit einer anderen Adresse senden; die fehlende Verbindung melden.
- Diese Absenderregel ersetzt keinen erforderlichen ausdrücklichen Versandauftrag.

## Gemeinsame EU-Rechtsquellen

Bei EU-bezogenen Formalitäten die zentralen Quellen in `research/quellen/quellen.yml` und deren Serienzuordnung in `research/quellen/eu-serien.yml` laden. Bereits gesicherte Originale und Fundstellen serienübergreifend wiederverwenden; Rechtsstand sowie sachlichen und räumlichen Anwendungsbereich prüfen. EU-Mitgliedschaft, Schengen-Raum, Zollgebiet und Steuergebiet unterscheiden. Nationale und örtliche Verfahren benötigen weiterhin ihre eigenen Nachweise. Die bloße Zuordnung ist keine neue Prüfung oder Freigabe eines Bandes.

## Aktuelle bandübergreifende Nachprüfungen

Bei jeder Buchaufgabe die [Nachprüfübersicht](../research/nachpruefungen.md) und die Einträge für den jeweiligen Buchbranch im [Nachprüfregister](../research/nachpruefungen.yml) mitladen. Der Status je Band unterscheidet bestätigte Abgleiche, offene Prüfungen und noch ausstehende lokale Vormerkungen.

## Zentrale Queues

| Aufgabe | Dauerhafter Einstieg |
|---|---|
| Bilder, Grafiken und Cover | [#265](https://github.com/chillyconcane/Portolan/issues/265) |
| Redaktionelle Restpunkte | [#556](https://github.com/chillyconcane/Portolan/issues/556) |
| Domain-/Abrufhürden | [#1076](https://github.com/chillyconcane/Portolan/issues/1076) |
| Foren und laufend aktualisierte Quellen | [#1083](https://github.com/chillyconcane/Portolan/issues/1083) |

Jeweils die aktuellen Arbeitsanweisungen im Queue-Issue und jüngste Kommentare lesen. Keine Einzelissues je Forum-Beobachtungsauftrag anlegen. Die Forum-Queue ist eingerichtet; Zeitsteuerung folgt später auf gesonderten Auftrag. Das Issue allein startet keine Recherche.
