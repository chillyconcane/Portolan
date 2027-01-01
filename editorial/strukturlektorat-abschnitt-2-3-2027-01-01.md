# Strukturlektorat Abschnitt 2.3 – Baia di Muggia

**Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
**Buchbranch:** `buch/test-golf-von-triest-slowenien-und-westistrien`
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit (Revierübersichten, Abschnitt 8)
**Datum:** 01.01.2027
**Geprüfte Fassung:** Commit `83de3e2` (Stand des Buchbranches am 01.01.2027)
**Umfang:** Abschnitt 2.3 vollständig (Manuskript, Ziel, Kurzbeschreibung, Rechercheblock) sowie der Nachbarabschnitt 2.2, der Kapitel-README und die Positionseinträge `pl-baia-di-muggia`, `pl-muggia` und `pl-porto-san-rocco` in `story/places.yml` zur Einordnung.
**Gelesene Referenzen:** `ghostwriter.yml` (Stil, Gliederung, Projektbeschreibung), `chapters/02-triest/README.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8, „Ausführlichkeit je Abschnitt“; aktuelle Fassung von `main`), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Buchtext, Fakten je Ort), `templates/qa/ki-muster.yml`, Prüfprotokoll `editorial/checks.yml`, Berichte `editorial/strukturlektorat-abschnitt-2-1-2026-12-31.md` und `editorial/strukturlektorat-abschnitt-1-3-2026-12-30.md` (Form und Vergleichsmaßstab), Abschnitt 2.2 und für den Bandvergleich die Manuskriptteile aller 38 Abschnitte.
**Nicht geprüft:** Fakten, Zahlen, Positionen und Quellen (Faktenabgleich gehört in INITIAL #1305), Rechtschreibung und Zeichensetzung als eigene Prüfart. Der Bandauszug und NGA Pub. 131 liegen im Projektordner und wurden nicht neu gelesen; Aussagen darüber, was die Quellen hergeben, sind hier Vollständigkeitsbefunde, keine Quellenprüfung.

## Anlass

Das Prüfprotokoll führt für 2.3 als neuesten Strukturtag den bandweiten Schreibweisen-Lauf pr-174 vom 11.12.2026 (Umfang `book`); das letzte eigentliche Strukturlektorat des Kapitels war das Kapitellektorat pr-147 vom 09.12.2026. Seit dem 11.12.2026 wurde der Text geändert: am 22.12.2026 durch die Faktenprüfung Q3a zu INITIAL #1305 (Recherchevermerk zum Nachlauf, Diga Luigi Rizzo, Tonne 11752, Muggia 11792/11796) und am 23.12.2026 durch die geringen Befunde (Wasserungsgebiet mit Stand, Recherchevermerk als überholt gekennzeichnet). Der Fingerabdruck des Manuskripts weicht deshalb von dem der letzten Strukturprüfung ab.

Die Abschnitte des Bandes sind geschlossen (`status: approved`, `approvals.section: true`). Diese Prüfung ist eine Nachprüfung der Struktur auf der heutigen Fassung, keine Freigabe und keine Textänderung. Fünf weitere Abschnitte des Bandes tragen aus demselben Grund einen veralteten Lektoratsstand (7.2, 9.2, 9.3, 10.2; 2.1 ist am 31.12.2026 nachgezogen); sie sind nicht Gegenstand dieses Laufs.

## Gesamteinschätzung

Der Abschnitt ordnet die Bucht von Muggia so, wie Ziel und Kurzbeschreibung es ankündigen: die Bucht als Ganzes mit dem Ölterminal und dem Tankerverkehr, das Tankerankergebiet mit seiner Begrenzungstonne, die Feuer der Diga und des Ortshafens, das Wasserungsgebiet sowie die beiden Liegemöglichkeiten am Südufer. Die Reihenfolge ist sachlich begründet: erst die Bucht und ihre Verkehrsregel, dann die beiden Häfen. Alle Feuerkennungen stehen in der Bandform mit Höhe und Tragweite, alle Ortsangaben des Textes stimmen mit den Einträgen in `story/places.yml` überein (Muggia 45°36,5'N, 13°46,0'E), und der Vorbehalt zu den Feuerangaben des Porto San Rocco ist ausdrücklich im Text.

Schwach sind vier Stellen und eine Lücke: Der Porto San Rocco, zweitwichtigster Liegeplatz des Abschnitts, besteht allein aus einem Aufzählungspunkt ohne Fließtext (b-001); sein Vorbehalt steht als eigener Schlussabsatz außerhalb des Ortes und in derselben Formel wie in 2.2 (b-002); die Einfahrtsregel des Canale Sud steht doppelt in 2.2 und 2.3, mit zwei Bezeichnungen für dasselbe Gewässer (b-003); ein Positionspunkt vor der Einfahrt von Muggia nennt keinen Zweck (b-004); und der ganze Abschnitt sagt nichts zu Wind, Strom und Wetterschutz (b-005). Dazu kommt die Ortsfolge: Muggia steht vor dem Porto San Rocco, obwohl von See her der Porto San Rocco zuerst kommt (b-006). Keiner dieser Punkte ist blockierend oder wesentlich.

## Ausführlichkeit (Vorprüfung)

`site/werkzeug/initialisierung/ausfuehrlichkeit.py` liegt im Buchbranch nicht vor; herangezogen ist das Werkzeug aus dem Bibliotheksstand `main` (Stand des Arbeitsordners 4c10389) auf diesem Buchstand (38 Abschnitte, Bandmedian 274 Wörter):

- **2.3: 277 Wörter, 101 Prozent des Bandmedians.** Keine Meldung: kein Abschnitt unter 50 Prozent, kein Ort unter 25 Wörtern, kein Ort überwiegend Aufzählung (Porto San Rocco 67 Wörter, davon 44 in der Aufzählung, also 66 Prozent — unter der Schwelle von 70 Prozent).
- **Orte:** Baia di Muggia 140 Wörter, Muggia 70, Porto San Rocco 67.
- **Inhaltlich vorhanden:** Lage der Bucht, Ölterminal mit zwei Anlegern, Einfahrtsregel des Canale Sud, Tankerankergebiet mit Grenztonne und Feuer, Feuer der Diga, Wasserungsgebiet, Ortshafen Muggia mit Einfahrtsfeuern und ausdrücklicher Lücke bei den Gastliegeplätzen, Porto San Rocco mit Platzzahl, Tiefen, Funk und Einfahrtsbefeuerung.
- **Es fehlen:** Wind, Strom und Wetterschutz für die Bucht und beide Liegeplätze (b-005); eine Ansteuerung der Bucht und der beiden Häfen für eine Yacht (aus welcher Richtung, welche Zeichen, welche Gefahren); Versorgung und Zuständigkeit am Ort; und beim Porto San Rocco eine Ortsbeschreibung jenseits der Datenzeile (b-001).
- **Ergebnis: strecken.** Zu ergänzen sind Wind, Strom und Wetterschutz sowie die Ansteuerung, soweit die Quellen tragen: NGA Pub. 131 (2025) Abschn. 20.20–20.21 für Bucht und Zufahrt, für Wind und Strom zusätzlich Abschn. 20.7 (Golf von Triest), die Feuer des Porto San Rocco in der italienischen Feuerliste, die Betreiberangaben des Porto San Rocco und für die Einfahrtsregel die Capitaneria di porto Trieste. Das Ergänzen ist ein eigener Schreibauftrag mit Faktenprüfung; gibt eine Quelle nichts her, bleibt der Abschnitt knapp.

## Befunde

### Hinweise

**b-001 · 2.3, „Porto San Rocco“, Absatz 1 („- Porto San Rocco bei Muggia …“)**
Der Ort besteht aus genau einem Aufzählungspunkt. Darin stehen Platzzahl, größte Länge, Tiefen, Funkkanal, Telefonnummer und die Befeuerung der Einfahrt, getrennt durch Semikolon. Eine Ortsbeschreibung im Fließtext fehlt: keine Lage im Verhältnis zur Bucht und zum Ortshafen jenseits der 0,5 sm, keine Ansteuerung, kein Wetterschutz. In den übrigen 37 Abschnitten des Bandes beginnt jeder Ort mit einem Fließtext-Absatz; Aufzählungen tragen dort nur Zusatzangaben (Funk, Lotsen, Feuer, Einzelheiten). Abschnitt 8 der Revierübersichten nennt genau diesen Fall: „Ein Ort, der nur aus einer Zeile mit Platzzahl und Tiefe besteht, ist nicht ausgearbeitet, wenn die Quellen mehr hergeben.“
*Richtung:* einen Fließtext-Absatz zum Ort stellen (Lage und Ansteuerung, Wetterschutz, Betrieb), die Datenzeile als Aufzählung dahinter belassen und die Feuerangabe dort führen, wo die übrigen Feuer des Abschnitts stehen. Das ist ein Schreibauftrag nach der Faktenprüfung.
*Frage:* Soll der Porto San Rocco im Abschnitt dieselbe Form bekommen wie die übrigen Orte, oder ist die Datenzeile hier bewusst gesetzt, weil Platzzahl, Tiefen und Funkkanal nicht beim Betreiber belegt sind?

**b-002 · 2.3, Schlussabsatz („Platzzahl, größte Länge, Tiefen und Funkkanal sind nicht beim Betreiber bestätigt. …“)**
Der Vorbehalt steht als eigener Absatz nach dem Ort „Porto San Rocco“ und außerhalb von ihm; damit endet der Abschnitt mit einer Feststellung, die nur einen der drei Orte betrifft. Zugleich ist es fast derselbe Satz wie am Ende von 2.2 („Platzzahlen, größte Längen, Tiefen und Funkkanäle von Marina San Giusto und Bacino Sacchetta sind beim Betreiber nicht belegt (Stand 12/2026). Vor einer Ankunft sind Eignung des Liegeplatzes und geltende Verkehrsanweisungen zu klären.“) — dort steht er innerhalb des Ortes „Bacino Sacchetta“.
*Richtung:* den Vorbehalt in den Ort „Porto San Rocco“ ziehen und ihn dort eigenständig formulieren, statt die Formel aus 2.2 zu wiederholen; den Stand nach Bandform ergänzen.
*Frage:* Soll der Vorbehalt als eigener Absatz am Abschnittsende bleiben (dann als Aussage über den ganzen Abschnitt formulieren), oder gehört er zum Porto San Rocco?

**b-003 · 2.3, „Baia di Muggia“, Absatz 1 („… im Canale Sud darf jeweils nur ein Schiff fahren …“)**
Dieselbe Einfahrtsregel steht auch am Ende von 2.2: „Im Südkanal zur Baia di Muggia fährt jeweils nur ein Schiff; ausfahrende haben Vorrang.“ Beide Stellen meinen dasselbe Gewässer, nennen es aber verschieden („Südkanal“ in 2.2, „Canale Sud“ in 2.3) und setzen den Vorrang unterschiedlich an („ausfahrende“ gegenüber „auslaufende Schiffe“). Nur 2.3 nennt einen Stand.
*Richtung:* die Regel an einer Stelle vollständig führen und an der anderen kurz darauf verweisen; die Bezeichnung des Gewässers und die Richtungsangabe bandweit gleich halten.
*Frage:* Soll die Regel in 2.2 bei der Verkehrsregelung des Hafens stehen und 2.3 nur darauf verweisen, oder umgekehrt bei der Bucht, in die sie hineinführt?

**b-004 · 2.3, „Muggia“, Absatz 1 („Ein Punkt vor der Einfahrt liegt etwa auf 45°36,5'N, 13°46,0'E.“)**
Der Satz nennt eine Position ohne Zweck: Es ist weder ein Wegpunkt noch ein Feuer, eine Tonne oder ein Kap, und es folgt keine Handlung daraus. Nach `story/places.yml` (Eintrag `pl-muggia`) ist es der geschätzte Punkt vor der Einfahrt zwischen und nördlich der Einfahrtsfeuer; diese Erläuterung steht nicht im Text. Die beiden Nachbarorte nennen Positionen dagegen nur dort, wo sie einen Zweck tragen (Grenztonne des Ankergebiets, Feuer mit Kennung).
*Richtung:* den Punkt als das benennen, was er ist, und den Zweck nennen (etwa: erster Anlaufpunkt vor der Einfahrt, zwischen den Molenfeuern), oder ihn streichen, wenn er keine Handlung trägt.
*Frage:* Soll der Punkt im Text bleiben? Dann braucht er Punktzweck und Herkunft; sonst entfällt der Satz.

**b-005 · 2.3, „Baia di Muggia“ und „Muggia“**
Der Abschnitt sagt an keiner Stelle etwas zu Wind, Strom oder Wetterschutz. Die Bucht wird als „von bebauten Hügeln umgeben“ beschrieben, Muggia als „kleiner Ortshafen“, ohne zu sagen, gegen welche Winde die Bucht und die beiden Häfen schützen und wo der Schutz endet. Die Bora ist für den Golf von Triest in 2.2 behandelt, ihre Wirkung in der Baia di Muggia fehlt; eine Aussage zum örtlichen Strom fehlt ganz. Die Kurzregel verlangt unter „Fakten je Ort“ Wetter und See und schließt eine Schutzgarantie aus der Hafenform aus; Abschnitt 8 nennt für „Ankerplatz und Bucht“ den „Schutz nach Windrichtung“.
*Richtung:* für die Bucht und beide Liegeplätze die geschützten Windrichtungen und die Grenzen des Schutzes nennen, dazu die örtliche Windsituation und den Strom; Belege in Pub. 131 (2025) Abschn. 20.20–20.21 und 20.7 sowie bei den Betreibern. Ergänzen ist ein Schreibauftrag nach der Faktenprüfung.

**b-006 · 2.3, Ortsfolge „Muggia“ vor „Porto San Rocco“**
Die Orte folgen von Osten nach Westen: erst der Ortshafen Muggia, dann der Porto San Rocco, der nach dem Text 0,5 sm westlich des Ortshafens liegt. Wer über den Canale Sud in die Bucht einläuft, kommt aus westlicher Richtung und erreicht den Porto San Rocco zuerst. Die übrigen Küstenabschnitte des Bandes folgen der Küste ohne Rücksprung; 2.1 hält das ausdrücklich ein.
*Richtung:* die Orte in der Richtung anordnen, in der sie von der Zufahrt her liegen (Porto San Rocco, dann Muggia), oder die gewählte Folge im ersten Satz begründen.
*Frage:* Soll die Folge gedreht werden, oder bleiben Muggia als wichtigster Ort und der Porto San Rocco als Nachtrag?

### Geprüft ohne Befund

- **Ziel und Kurzbeschreibung:** jeder angekündigte Punkt (Bucht, Ölterminal, Canale Sud, Tankerankergebiet, Wasserungsgebiet bei Punta Sottile, Ortshafen Muggia, Porto San Rocco) hat seine Stelle im Manuskript.
- **Feuerform:** Diga Nordkopf `Iso.G 2 s, 6 m, 5 sm`, Südkopf `Fl(3)R 10 s, 9 m, 5 sm`, Grenztonne `Fl.W 2 s`, Muggia `F.R`/`F.G, 7 m, 3 sm` — alle in der Zielform der Prüfliste, mit Quelle und Stand.
- **Vorbehalte:** die Befeuerung des Porto San Rocco ist ausdrücklich als Angabe aus Tourismusquellen gekennzeichnet, die Gastliegeplätze in Muggia ausdrücklich als nicht bekannt. Beides ist keine Lücke, sondern offene Angabe.
- **Positionen im Text:** 45°36,5'N, 13°46,0'E entspricht dem Eintrag `pl-muggia` in `story/places.yml`; keine widersprechende Angabe, keine Verwechslung von Feuer- und Hafenposition.
- **Überschrift auf zwei Ebenen:** „2.3 Baia di Muggia“ mit darunter „### Baia di Muggia“ ist Bandkonvention (ebenso 4.3, 5.5, 6.2, 10.2, 10.3, 10.4) und kein Befund.
- **Kurze Orte:** Porto San Rocco liegt mit 67 Wörtern über der Schwelle von 25 Wörtern; die Kurzregel verbietet künstliche Unterabschnitte, nicht kurze Orte.
- **KI-typische Muster:** Musterprüfung gegen `templates/qa/ki-muster.yml` ohne Treffer, auch im Schlusssatz.

## Bewertung (feste Skala, #339)

| Kriterium | Wert | Begründung |
|---|---|---|
| Erzählstimme | 4 | Durchgehend sachliches Präsens, nautische Fachsprache, gleichmäßiger Ton; die Form des Porto San Rocco weicht ab, nicht die Stimme (b-001). |
| Kontinuität/Buchgedächtnis | 3 | Einfahrtsregel des Canale Sud doppelt und mit zwei Bezeichnungen (b-003), Satzformel am Abschnittsende wie in 2.2 (b-002); die Positionen stimmen. |
| Figurenwissen | 4 | Sachbuch; ersatzweise geprüft, keine Perspektiv- oder Wissensprobleme. |
| Tempo/Spannung | 3 | Ortsfolge gegen die Anlaufrichtung (b-006), Positionspunkt ohne Zweck (b-004), ein Ort allein als Datenzeile (b-001). |
| Sprache | 3 | Sauber, keine KI-Muster; die wiederholte Schlussformel und zwei Bezeichnungen für dasselbe Gewässer stören (b-002, b-003). |

Alle Kriterien mindestens 3; keine Überarbeitungsrunde nötig. Die Ausführlichkeit ist nach Abschnitt 8 gesondert beurteilt und mit „strecken“ bewertet (b-001, b-005).

## Ergebnis

**bestanden mit Hinweisen.** Sechs offene Hinweise geringen Gewichts (b-001 bis b-006), alle Autorenentscheidungen; kein blockierender oder wesentlicher Befund. Die Ausführlichkeit ist zu strecken: beim Porto San Rocco fehlt die Ortsbeschreibung, im ganzen Abschnitt fehlen Wind, Strom und Wetterschutz (b-001, b-005). Der Abschnitt erfüllt Ziel und Kurzbeschreibung.

## Grenzen

- Keine Fakten-, Zahlen- oder Positionsprüfung; sie gehört in INITIAL #1305. Ob der Bandauszug oder Pub. 131 für Wind und Strom in der Bucht etwas hergibt (b-005) und ob der Porto San Rocco mehr Text trägt als die Betreiberdaten (b-001), ist hier nicht geprüft, sondern als Vollständigkeitsbefund geführt.
- Keine Schlusskorrektur und keine sprachliche Einzelprüfung; die Bewertung „Sprache“ stützt sich auf das Lesen und die Musterprüfung.
- Geprüft ist allein Abschnitt 2.3. Der veraltete Lektoratsstand der übrigen vier Abschnitte (7.2, 9.2, 9.3, 10.2) bleibt offen.

## Korrekturen und Freigaben

Keine Korrekturen beauftragt oder ausgeführt; kein Manuskripttext, keine Position, keine Quelle, keine Freigabe geändert. Der Abschnitt bleibt geschlossen. Das Umsetzen der Hinweise wäre ein eigener Schreibauftrag mit ausdrücklichem Wiederöffnen; b-002 und b-003 wären gemeinsam mit 2.2 zu ändern.
