# Portolan – Regeln für Initialisierungs-PRs regionaler Revierbände

Stand: 7. Dezember 2026. Gemeinsame redaktionelle Vorgabe für regionale Revierbände und ihre Initialisierungs-PRs, abgeleitet aus den [Regeln für Revierübersichten](PORTOLAN-REVIERUEBERSICHTEN.md). Maßgeblich ist diese zentrale Fassung auf dem Bibliotheks-Standard-Branch; Auswahl und Anwendung: [Redaktionsregeln](PORTOLAN-REDAKTIONSREGELN.md). Bestehende Buchprofile und historische Regelkopien werden dadurch nicht automatisch geändert.

## 1. Zweck und Geltung

Ein Initialisierungs-PR macht einen regionalen Revierband erstmals zu einem eigenständig ausgearbeiteten und nachvollziehbar geprüften Buch. Er beseitigt Versuchskennzeichnungen, überholte Querverweise und ungeprüfte Übernahmen im vorgesehenen Umfang. Seine Kennzeichnung ist keine Veröffentlichungsfreigabe.

Die gemeinsamen Vorgaben zu Herausgeberstimme, nautischen Konventionen, Recherche, Quellen und getrennten Freigaben gelten weiter. Regionale Bände ergänzen den Überblicksband durch konkrete Küstenabschnitte, Ansteuerungsbedingungen, Häfen, Ankerplätze und örtliche Verfahren. Geographischer Umfang und Detailtiefe stehen im Buchprofil. Eine Auswahl wird nicht als vollständiger Hafenatlas ausgegeben.

Die folgenden Vorgaben zur Ortsgliederung und zum Ortsregister gelten dauerhaft für neue regionale Revierbände und für die Überarbeitung vorhandener Bände, auch außerhalb eines Initialisierungs-PRs.

## Verbindliche Arbeitsfolge

Für alle Serien gilt die [zentrale Initialisierungsfolge](PORTOLAN-REDAKTIONSREGELN.md#verbindliche-reihenfolge-beim-initialisieren-aller-serien): kurze Bestands- und Identitätssichtung, dann Ortsgliederung mit stabilen Orts-/Unterabschnittszuordnungen und ausgewiesenen Positionslücken, danach ausführlicher fachlicher Abgleich und Ausarbeitung, abschließend Konsistenz- und Schlussprüfung. Die nachfolgenden Abschnitte beschreiben Anforderungen, keine davon abweichende zeitliche Reihenfolge.

## 2. Ausgangsstand aufnehmen

- Serie, Bandnummer, Titel und Reviergrenzen anhand der aktuellen Bibliothek bestimmen; Nachbarbände und Überblicksband zuordnen.
- Aktuellen Buchstand beziehungsweise zugehörigen offenen Arbeits-PR mit Commit festhalten. Laufende Änderungen bewahren.
- Sämtliche registrierten Abschnitte einschließlich Vor-/Nachspann, Tabellen, Bilder, Beschreibungen und Quellenlisten lesen; große Bände abschnittsweise bearbeiten und den Umfang dokumentieren.
- Übernommene Materialien, frühere Bearbeitungsstände, vorhandene Freigaben und Beleglücken erfassen. Eine Extraktion ist noch keine fachlich bestätigte Neufassung.
- Bestehende Schreibgenehmigungen beachten; abgeschlossene Teile im autorisierten Umfang wieder öffnen. Eine geänderte Fassung darf nicht unter dem Fingerabdruck eines alten Abschlusses als freigegeben weitergeführt werden.

## 3. Eigenständige Ausarbeitung

- Das Revier unmittelbar beschreiben. Keine fortlaufenden Quellenreferate wie „die Vorlage beschreibt“, „laut Handbuch“ oder „die Quellen sagen“.
- Fremde Dokumente liefern Wissen und Belege; ihre Formulierungen werden nicht übernommen. Historische Aussagen werden durch Umschreiben nicht aktuell.
- Sachliches Präsens und korrekte nautische Fachsprache verwenden; keine Werbung, persönlichen Anekdoten, künstliche Dramatisierung oder belehrenden Schlussabsätze.
- Fachbegriffe erhalten. BRZ beim ersten Auftreten als „BRZ (Bruttoraumzahl)“ auflösen.
- Feingliederung aktivieren und nach eigenständigen Sachfragen einsetzen. Wiederholungen mit dem Überblicksband durch gezielte Verweise begrenzen; örtlich notwendige Warnungen bleiben am betroffenen Ort.
- Kapitel-/Abschnittsbeschreibungen, Ziele, Nummerierung und Querverweise nachziehen. Bearbeitungsgeschichte und Assistentenkommentare gehören nicht ins Manuskript.

### Ortsbezogene Untergliederung und Ortsregister

Für Punktzweck, getrennte Ansteuerungsbezüge, ausreichende praktische Positionsabdeckung und den verbindlichen Vorworthinweis gelten zusätzlich die [zentralen Positionsregeln](PORTOLAN-REDAKTIONSREGELN.md#positionsangaben-punktzweck-und-verbindlicher-hinweis-im-vorwort).


- Längere Abschnitte mit mehreren behandelten Häfen, Buchten, Marinas oder Ankerplätzen nach deren Namen in eigene Unterabschnitte gliedern. Feingliederung tatsächlich verwenden, nicht nur aktivieren. Einzelorte ohne eigenständige weitere Inhalte nicht künstlich unterteilen.
- Eigenständig behandelte Locations als Buch-Orte mit stabiler ID, eindeutigem Namen, gegebenenfalls Aliasnamen und Ortstyp erfassen. Stadt, Marina, Hafenbecken und Ankerplatz nicht allein wegen ähnlicher Namen gleichsetzen. Bloße beiläufige Ortsnennungen erfordern keinen eigenen Unterabschnitt.
- Buch-Orte mit den zugehörigen Abschnitten und den konkreten Unterabschnitten nachvollziehbar verknüpfen. Soweit das native Datenmodell nur Abschnitts-IDs unterstützt, die genauere Zuordnung ergänzend maschinenlesbar mit Orts-ID, Abschnitts-ID, Dateipfad und eindeutig auffindbarer Überschrift festhalten. Diese Begleitdatei nicht als native Unterabschnittsfunktion ausgeben.
- Vorhandene Orts-IDs und gültige Verknüpfungen erhalten; Dubletten vermeiden. Ortsregister und Unterabschnittszuordnung bei Umbenennungen, Verschiebungen oder Zusammenlegungen gemeinsam nachziehen.
- Koordinaten strukturiert als WGS84-Dezimalgrad in den vorgesehenen Positionsfeldern speichern, mit Herkunft, Fundstelle, Genauigkeit und Prüfstatus. Im Lesetext gelten weiterhin Grad und Minuten. Übernommene, abgeleitete, geschätzte und bestätigte Positionen unterscheiden; Bestätigung nur nach dem vorgesehenen Prüf- und Freigabeweg.
- Jeder Position muss der konkrete Ort eindeutig zugeordnet sein. Keine Stadt-, Zufahrts- oder Nachbarposition als Ersatz für die eigene Marina- oder Ankerplatzposition verwenden. Übersichtspunkt, Einfahrt und Navigationswegpunkt ausdrücklich unterscheiden.
- Fehlende oder mehrdeutige Positionen maschinenlesbar als offene Punkte mit Orts-ID und Begründung dokumentieren. Automatische Treffer erst nach Identitäts- und Lageabgleich übernehmen; Koordinaten nicht erfinden.
- Die ergänzende OSM-Methode zur Koordinatenzuordnung erst in einem Korrekturlauf einsetzen, nicht während der Initialisierung. Bei der Initialisierung belegte Positionen aus den Ausgangsdaten übernehmen und verbleibende Lücken mit Orts-ID und Begründung erfassen.
- Im Korrekturlauf die dokumentierten Positionslücken gezielt mit OSM/Overpass beziehungsweise OSM-basierten Geocodern abgleichen. Nur nach eindeutiger Prüfung von Name, Objekttyp und Lage übernehmen; OSM-Objektkennung, Herkunft, Abruf-/Prüfdatum, Punktzweck, Herleitung, Genauigkeit und Prüfstatus maschinenlesbar festhalten. Übersichtspunkte sind keine Einfahrts- oder Ankerpositionen; Attribution und ODbL beachten.
- Nicht durchführbare OSM-Abgleiche wegen Zugriffs- oder Betriebsfehlern als unvollständig führen, nicht als erfolglose Ortssuche. Bestehende geprüfte Positionen bleiben erhalten; die Initialisierung setzt keinen abgeschlossenen ergänzenden OSM-Lauf voraus.
- Nach der Bearbeitung Orts-IDs, Abschnittsbezüge, konkrete Überschriftenzuordnungen, Positionsbelege und verbleibende Lücken prüfen und im Ergebnisbericht ausweisen. Reine Neugliederung oder Registerpflege ist kein erneuter nautischer Faktenabgleich.

## 4. Örtliche Revierinhalte

Für jeden behandelten Hafen, Ankerplatz oder Küstenabschnitt die einschlägigen Punkte abgleichen. Fehlendes nicht erfinden und kein Schema mit Fülltext vervollständigen.

| Gegenstand | Erforderliche Prüfung |
|---|---|
| Identität und Lage | Eindeutiger Ortsname, Staat und Küstenabschnitt; Koordinaten, Bezug und Zweck. Übersichtspunkte sind keine geprüften Navigationswegpunkte. |
| Ansteuerung | Küstenform, Gefahren, Fahrwasser, maßgebliche Betonnungsrichtung, geeignete Karten und wetterbedingte Grenzen. Konkrete Kurse, Passagen und Wegpunkte benötigen passende belastbare Belege. |
| Tiefen und Höhen | Karten-/Messstand, Bezugsniveau, Veränderlichkeit und Reserve. Kartentiefe, Wasserstand und verfügbare Tiefe trennen; Feuerhöhe nicht mit Bauwerkshöhe verwechseln. |
| Wetter und See | Exposition, Fallböen, Winddrehungen, Dünung, Brandung und Querströmung. Keine Schutzgarantie allein aus Hafenform, Landnähe oder üblicher Windrichtung. |
| Seezeichen | Identifikationsnummer, Position, Kennung, Periode, Sektoren, gegebenenfalls Feuerhöhe/Tragweite; Ausfälle und Berichtigungsstand. Keine Betriebszusage aus älteren Verzeichnissen. |
| Liegen und Ankern | Raum, Tiefgang/Längengrenzen, Ankergrund, Kette, Schwojkreis, Leitungen, Naturschutz und örtliche Verbote. Sand oder andere ankernde Boote begründen keine Erlaubnis. |
| Zugang und Betrieb | Yacht-Nutzbarkeit, Meldeverfahren, Funkkanal/Hörzeiten, Reservierung, Saison und Betreiberzuständigkeit. Handelsterminal oder Reede nicht automatisch als Yacht-Ausweichplatz behandeln. |
| Versorgung | Tatsächlich belegte Leistungen mit Stand; aus der Bezeichnung Marina nicht Wasser, Treibstoff, Entsorgung oder Reparatur ableiten. |
| Preise und Kontakte | Gebühren, Steuerbestandteile, Telefonnummern, E-Mail-Adressen, Links und Öffnungszeiten mit Stand und Anwendungsbereich. Unbestätigtes nicht als verlässliche praktische Anleitung ausgeben. |
| Einschränkungen | Militär, Berufsschifffahrt, Fischerei, Badezonen, Schutzgebiete und zeitweilige Sperren nach Zuständigkeit/Zweck trennen. Keine aktuellen Grenzen aus historischen Mittelpunktabständen ableiten. |

Eine konkrete Ansteuerung mit ungeklärten wesentlichen Voraussetzungen darf nicht als zuverlässig ausführbare Anleitung erscheinen.

## 5. Recherche und Quellen

- Für Hafenanordnungen, Grenz-/Zollverfahren, Schutzgebietsregeln und sicherheitsrelevante Daten aktuelle zuständige Primärquellen bevorzugen. Seglerberichte, OSM/OpenSeaMap und andere Gemeinschaftsdaten nach ihrer Verlässlichkeit einordnen.
- Nur tatsächlich konsultierte Quellen aufnehmen. Originalausgabe, Berichtigungsstand, Abrufdatum und fachlichen Leseumfang unterscheiden. Neue Ausgaben nicht nur beschaffen, sondern betroffene Aussagen daran abgleichen.
- Bibliotheksquellen zentral zuordnen; buchbezogenen Abgleich und Ausnahmen intern dokumentieren. Eine Quelle aus einem Nachbarband bestätigt nicht automatisch örtliche Gültigkeit.
- Zuverlässige PDF-Textebenen elektronisch auswerten. Tabellen, Karten, Sektoren und layoutabhängige Angaben bei Bedarf optisch am Original kontrollieren; OCR von Scans zusätzlich prüfen. Den tatsächlich verwendeten Weg nennen, keine vollständige optische Prüfung vortäuschen.
- Aussagen, Quellen und Fundstellen intern nachvollziehbar verbinden. Bei Zusammenlegungen oder Streichungen muss erkennbar bleiben, welche Aussage noch gilt und welcher Beleg sie trägt.
- Genau ein Quellenverzeichnis mit tatsächlich verwendeten Recherchequellen am Buchende; keine sichtbaren Einzelzitate, Zitierfußnoten oder zusätzlichen Listen je Hafen, Abschnitt oder Kapitel.
- Notwendige Unsicherheiten und Sachstände stehen weiterhin im Lesetext. „Angaben ohne Gewähr“ erledigt keine Beleglücke.

### Laufende redaktionelle Quellenbeobachtung

- Bereits bei der Initialrecherche interessante Foren-, Unterforen- und Themenbereiche sowie andere laufend aktualisierte Quellen in der zentralen Beobachtungsqueue [#1083](https://github.com/chillyconcane/Portolan/issues/1083) vormerken, auch ohne einen konkret ins Buch eingehenden Beitrag. Bereichslink, Suchauftrag/-begriffe, Revier-/Buchbezug, Prüfintervall, letzten geprüften Stand, nächste Fälligkeit und Bewertungs-/Gegenprüfanweisungen festhalten. Unbekannte Prüfstände und noch nicht terminierte Erstprüfungen ausdrücklich kennzeichnen.
- Ein einziges dauerhaft offenes Sammelissue verwenden, keine einzelnen Issues pro Beobachtungsauftrag. Tatsächliche Prüfläufe, Funde, Nullbefunde und Zugriffslücken nach den dortigen Arbeitsanweisungen als Kommentare protokollieren; aktuellen Eintragsstand nachführen, Historie erhalten.
- Konkrete Beiträge mit Direktlink, Threadtitel, öffentlichem Benutzernamen, Beitrags-/Abrufdatum, relevanter Aussage, Buchstelle und geprüftem Buchstand sowie Prüfstatus und Ergebnis festhalten. Fachlich mit zuständigen aktuellen Quellen gegenprüfen und nachvollziehbare Änderungsvorschläge vorbereiten; Übernahme ins Buch nur als eigener Freigabeschritt. Die bloße Vormerkung eines Forumsbereichs ist keine verwendete Beitragsquelle im Buchverzeichnis.
- Zeitsteuerung wird später gesondert eingerichtet. Die Queue selbst startet keine Recherche; derzeit kein zeitgesteuerter Rechercheauftrag. Dafür zunächst keine Änderungen am GhostWriter-Code.

### Quellbilder beim elektronischen Ausgangsdatenabgleich

- Bei jedem Abgleich mit den Ausgangsdaten elektronisch prüfen, ob zu den behandelten Orten oder Inhalten Fotos, Skizzen, Hafenpläne oder andere relevante Abbildungen enthalten sind. Bei PDFs Bildobjekte, Abbildungsbeschriftungen und Seitenzuordnung untersuchen; eine reine Textsuche genügt nicht. Nicht als Bildobjekt erkannte Vektorgrafiken oder zusammengesetzte Abbildungen als mögliche Prüflücke beachten. Prüfweg, Quelle, Ausgabe und untersuchte Seiten dokumentieren; notwendige optische Nachprüfung gesondert kennzeichnen.
- Gefundene relevante Ausgangsbilder unverändert sichern, bei eingebetteten Bildobjekten möglichst byte-gleich extrahieren. Original und spätere Bearbeitung getrennt erhalten. Quelle, Ausgabe, PDF- und gegebenenfalls Druckseite, Objektkennung, SHA-256 und Rechte-/Lizenzangaben in einer maschinenlesbaren Fundstellenliste dokumentieren. Einen ersatzweise gerenderten Seitenausschnitt ausdrücklich als solchen kennzeichnen, nicht als byte-gleiches Original.
- Das Ausgangsbild bereits am Dateinamen dem Band und dem Kapitel/Abschnitt/Unterabschnitt zuordenbar machen: Bildtyp (`FOTO` oder `SKIZZE` gemäß Queue), Motiv-/Ortsname, Abschnitts-ID, Unterabschnittsname soweit vorhanden, Quellkennung und PDF-Seite aufnehmen. Eindeutigen Bandordner verwenden; Abschnitts-ID enthält die Kapitelzuordnung. Beispiel: `research/graphics/<band>/FOTO-<motiv>-sec-05-04-novigrad-<unterabschnitt>-pub131-pdf477.jpeg` (Namensmuster, kein behaupteter Bildfund). Originalendung erhalten; Kollisionen durch Objektkennung oder laufende Nummer auflösen.
- Zusätzlich die stabile Orts-ID, Kapitel-/Abschnitts-ID, Unterabschnittsüberschrift und den Pfad maschinenlesbar zuordnen. Eine bloße Seiten-Nachbarschaft belegt keine Ortsidentität: Zuordnung anhand Motiv, Beschriftung und Inhalt prüfen; mehrdeutige Zuordnungen ausdrücklich offenlassen.
- Für jeden neuen relevanten Bildfund einen offenen Eintrag in [Queue #265](https://github.com/chillyconcane/Portolan/issues/265) nach deren jeweils aktuellen Anweisungen erzeugen. Vorher Queue einschließlich Kommentaren auf vorhandene Aufträge prüfen; bestehende Einträge ergänzen oder verknüpfen statt Dubletten anzulegen. Bandbranch, Kapitel/Abschnitt/Unterabschnitt, Bildtyp, Motiv, zuordenbaren Originaldateinamen mit Link, Quelle/Ausgabe, Seiten, Prüfsumme, Bearbeitungsbedarf und etwaige Zuordnungsunsicherheit angeben; Änderungspaket verlinken.
- Die Quellgrafik-Anweisungen in #265 und den dort verwiesenen Portolan-Stil beachten. Für Fotos gilt nach dem derzeitigen Queue-Stand: freies Foto suchen, sonst NGA-Foto, sonst eigene Zeichnung. Fund und Queue-Eintrag sind keine Bildfreigabe. Bearbeitung, fachliche/visuelle Prüfung, Rechteprüfung, Bildfreigabe und Übernahme bleiben getrennt; Queue erst nach geprüfter Übernahme abhaken.
- Auch einen negativen Bildbefund mit tatsächlich geprüfter Quelle und Seiten dokumentieren. Fehlende oder technisch unvollständige Bildprüfung nicht als „kein Bild vorhanden“ ausgeben. Sammelbilder nicht ohne Nachweis einem einzelnen Unterabschnitt zuschlagen; Mehrfachverwendungen über denselben Originalbeleg und dieselbe Prüfsumme verknüpfen.

## Redaktionsstand in der Buchausgabe

- Vorne im Buch einen knappen Vermerk „Redaktionsstand: [Monat Jahr]“ im Impressum oder bei den Nutzungshinweisen aufnehmen. Dafür kein eigenes Vor- oder Nachwort anlegen.
- Das Datum muss durch einen dokumentierten fachlichen Abgleich im ausgewiesenen Umfang belegt sein. Quellenausgabe, Abrufdatum, letzte Textbearbeitung, Strukturprüfung oder Exportdatum allein begründen keinen aktuellen fachlichen Redaktionsstand.
- Intern das genaue Prüfdatum (Tag, Monat, Jahr; gegebenenfalls Uhrzeit), Umfang, Prüfart, Ergebnis, geprüfte Fassung und Bericht im Prüfprotokoll festhalten. Der gedruckte Vermerk nennt Monat und Jahr; interne Prüfberichte werden nicht ins Buch übernommen.
- Ein einheitlicher Redaktionsstand darf keine flächendeckende Faktenprüfung vortäuschen. Abweichende Prüfstände einzelner Revierangaben ausdrücklich am betroffenen Inhalt ausweisen; wesentliche ungeklärte Angaben bleiben als solche kenntlich. Ist kein belastbarer fachlicher Stand belegt, kein Datum erfinden und die fehlende beziehungsweise begrenzte Prüfung offen benennen.
- Muster bei belegtem Stand und tatsächlich ausgewiesenen Abweichungen: „Redaktionsstand: [Monat Jahr]. Abweichende Prüfstände einzelner Revierangaben sind gesondert ausgewiesen.“
- Das einzige gemeinsame Quellenverzeichnis bleibt am Buchende unter „Für die Recherche verwendete Quellen“.

## 6. Personen, Schiff und Verfahren

- Staatsangehörigkeit, Aufenthaltsrecht und Reisedokumente je Crewmitglied von Flagge, Registrierung, Eigentum/Nutzung, Ansässigkeit und Zollstatus des Schiffs trennen.
- Schengen-Raum, EU-Mitgliedschaft und Zollgebiet nicht gleichsetzen. Ein Landgrenzverfahren nicht ungeprüft auf Seeankünfte übertragen.
- Sportboot, Privatnutzung, Charter und Berufsschifffahrt nach dem jeweiligen Anwendungsbereich unterscheiden. Weder allgemeine Yachtbefreiungen noch zusätzliche Pflichten aus Handelsschiffsregeln erfinden.
- Liegeplatzzusage, Voranmeldung, Eingangsnachweis, Einlaufanweisung und erledigte Grenzabfertigung auseinanderhalten.
- Im Formalitätenbereich „Angaben ohne Gewähr“ knapp vorsehen. Zuständige Stelle, Frist, Hafen und Anwendungsfall bleiben belegpflichtig.

## 7. Zugriffsprobleme und Queue

- Fehlenden exakten Host, Quelle, Abschnitt und benötigten Nachweis dokumentieren. Vor einem neuen Queue-Eintrag gegen vorhandene Einträge und aktuelle Netzwerkrichtlinie abgleichen.
- Fehlende Domainfreigaben von Zielserver-403,404,503, leerem Inhalt, Anmeldung und veraltetem Fachtext unterscheiden. HTTP200 oder eine erreichbare Übersichtsseite bestätigt noch keinen Fachinhalt.
- Neue fehlende Freigaben im vorgesehenen technischen Sammelissue und im buchbezogenen Recherchebericht ergänzen; fachliche Lücken in der Redaktionsqueue verknüpfen.
- Nach Veröffentlichung einer Konfiguration wirksame Richtlinie und betroffenen Abruf erneut prüfen. Technische Zugriffshürde und fachliche Beleglücke getrennt schließen.
- Keine Anmeldung, Reservierung, Zahlung oder Nachricht an Behörden aus einem Rechercheauftrag ableiten.

## 8. Prüfung und Dokumentation

1. Jeden Abschnitt vollständig auf Struktur, Sprache, Fakten, nautische Begriffe und Aussagegrenzen prüfen.
2. Fehler im autorisierten Umfang beheben und betroffene Nachbarstellen erneut prüfen.
3. Kapitelzusammenhang und buchweite Konsistenz abgleichen: Namen, Maße, Zeitzonen, Höhenbezüge, Seezeichen, Gebietsgrenzen, Verfahren und Querverweise.
4. Regelwerksprüfung anhand aller einschlägigen Punkte dokumentieren. Eine Sprach-/Quellenüberarbeitung nicht als vollständige Regelwerksprüfung ausgeben.
5. Prüfberichte, maschinenlesbare Befunde, Prüfprotokolle, Beschreibungen und Kontextzusammenfassungen auf die geprüfte Fassung nachziehen. Historische Ergebnisse erhalten.
6. Offene Punkte nach Schwere und Bedeutung erfassen. Gemeinsame Hinweise in mehreren Abschnitten nicht mehrfach zählen; Abschnittszahl und Befundgruppenzahl trennen.
7. Projekt-, Quellen- und Befundschemata sowie den Schutz abgeschlossener Texte validieren. Lesefassung erzeugen; Quellenverzeichnis, Quellenmarker, Zitierfußnoten, Tabellen und Bilder im ausgewiesenen Umfang prüfen. Export und endgültige Drucklayoutprüfung trennen.

Automatische Analysen sind Hilfsmittel. Kostenpflichtige KI, LanguageTool, optische PDF-Prüfung, OSM-Abfragen und unabhängige Fachprüfung nur nennen, wenn tatsächlich eingesetzt. Ein grüner technischer Lauf bestätigt keine fachliche Richtigkeit.

## 9. Ergebnisstufen

| Stand | Bedeutung |
|---|---|
| Initialisierung in Arbeit | Bestand, Ausarbeitung oder Prüfung noch unvollständig; ausstehende Arbeit benennen. |
| Redaktionell ausgearbeitet | Vereinbarter Textumfang eigenständig ausgearbeitet und redaktionell geprüft; fachliche Lücken dürfen noch bestehen und müssen genannt sein. |
| Zur fachlichen/Autorenprüfung vorbereitet | Prüffassung mit nachvollziehbaren Belegen und klar ausgewiesenen Restpunkten liegt vor; keine formale Autorenfreigabe. |
| Abschlussfertig | Keine offenen zwingenden redaktionellen oder wesentlichen fachlichen Punkte im vereinbarten Umfang; erforderliche technische Prüfungen abgeschlossen. Formale Freigaben bleiben getrennt. |
| Freigegeben / übernommen / veröffentlicht | Nur nach der tatsächlich erteilten Freigabe und erfolgreich ausgeführten gesonderten Aktion melden. |

Ein Initialisierungs-PR kann mit offenem Prüfbedarf vorliegen. Seine Kennzeichnung bedeutet keine Abschluss- oder Veröffentlichungsfertigkeit. Ein positives Prüfergebnis erlaubt keine automatische Übernahme.

## 10. Das Änderungspaket

- Ein Arbeitsbranch und ein zusammenhängender offener PR je Buch; Basis ist der betreffende Buchbranch, niemals der Bibliotheks-Standardbranch.
- Alle Änderungen eines Benutzerauftrags gemeinsam prüfen und in einem Commit speichern. Keine Programmdateien im Buch ändern.
- Titel: „GhostWriter: Initialisierungs-PR – <Serie>, Band <Nummer>: <Bandtitel>“. Kennzeichnung `initialisierungs-pr`; bei offener fachlicher/Autorenprüfung Entwurfsstatus beibehalten.
- Beschreibung nennt Revier/Zweck, tatsächlichen Umfang, wesentliche Korrekturen, Quellenstände, ausgeführte Prüfungen und verbleibende Abschlusshemmnisse mit Berichtlinks.
- Zugehörige Recherche-/Domainissues verknüpfen. Nach wesentlichen Nachprüfungen den Ergebnisstand am jeweiligen PR nachführen; neue Befunde und Erledigungen unterscheiden.
- Schreiben, Wiederöffnen, Abschließen, Übernehmen und Veröffentlichen bleiben getrennte Entscheidungen. Bereits erteilte Autorisierungen gelten weiter; keine unnötigen erneuten Rückfragen.

## Vorlage für die PR-Beschreibung

```markdown
<Serie>, Band <N> – <Titel>: <Reviergrenzen und Zweck>.

Ausgearbeitet: <Kapitel/Abschnitte, Inhalte und wesentliche Korrekturen>.
Regelwerksprüfung: <vollständig oder konkret begrenzter Umfang>.
Quellen: <maßgebliche Ausgaben/Stände>, interne Belegzuordnung,
ein Quellenverzeichnis am Ende.

Geprüft: <Struktur, Sprache, Schlusskorrektur, Faktenumfang,
technische Validierung, Export und tatsächlich geprüfte Darstellung>.

Offen: <Zahl und Bedeutung der Befundgruppen, betroffene Stellen,
fehlende Nachweise und konkrete nächste Schritte>.
Berichte/Queue: <Links oder Pfade>.

Gesamtstand: <zutreffende Ergebnisstufe>.
Freigabe/Übernahme/Veröffentlichung: <tatsächlicher Stand>.
```
