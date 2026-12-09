# Golf von Triest, Slowenien und Westistrien – Strukturlektorat Kapitel 2 (Triest)

## 1. Auftrag, Fassung, Umfang

- **Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2), Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`
- **Geprüfte Fassung:** Commit `6c846cf1810c72549e8147aab7d695fd309b5c89` (09.12.2026)
- **Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md` (nur Diagnose, keine Textänderung)
- **Umfang:** Kapitel 2 vollständig: 2.1 Sistiana bis Barcola, 2.2 Porto di Trieste, 2.3 Baia di Muggia, dazu Kapitel-README, Abschnittsziele und Kurzbeschreibungen, Lageplan `img-02-02-triest-lageplan` (Metadaten)
- **Voraussetzung:** Alle drei Abschnitte sind im INITIAL-Issue #1305 erledigt (abgeschlossen mit #1255). Der offene Faktenbefund b-003 zu 2.2 (Kanalquerung, Schutzgebiete) bleibt dort; er ist kein Gegenstand dieses Lektorats.
- **Gelesene Referenzen:** Buchprofil (`ghostwriter.yml`, `style`), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitte 2, 3, 8), Nachbartexte 1.1 und 1.6 sowie 3.1 und 3.2, `story/places.yml` (Einträge Kapitel 2), `editorial/ortsbezogene-untergliederung-2026-12-07.md`, `editorial/initialisierung-istrien-2026-12-07.yml`.

## 2. Gesamteinschätzung

Das Kapitel folgt der Küste von Nordwest nach Südost und trennt Nordküste, Hafen Triest und Bucht von Muggia sinnvoll. Die Warnhinweise mit Zeitstand, die klare Trennung von Lotsen-, Operations- und VTS-Kanal und die Abgrenzung „Tankerankerplatz ist kein Yachtankerplatz“ tragen und sollten erhalten bleiben.

Die Leitfrage eines Skippers, wo eine Yacht in Triest liegen kann und wo die Hafenbehörde sitzt, beantwortet aber der falsche Abschnitt: Die Liegeplätze im Stadtzentrum und die Capitaneria stehen unter „Baia di Muggia“, während 2.2 den Porto Doganale nur als „von Sportbooten genutzt“ erwähnt. Dazu hängt der Lageplan für das ganze Kapitel am Ende von 2.1 unter einer Überschrift, die kein Ort ist, mit einem Schutzgebietsabsatz darunter, und die Unterwasserleitung Duino–Triest fehlt an der Küste, an der sie liegt.

## 3. Befunde

### Thema 1: Liegeplätze und Behörde Triest dem Hafenabschnitt zuordnen

**b-001 · 2.3 · wesentlich · Aufbau.** „Marina San Giusto zwischen den alten Molen im Stadtzentrum“ und „Bacino Sacchetta direkt westlich davon“ liegen im Porto Doganale, also im Gebiet von 2.2. In 2.3 unterbrechen sie die Küstenfolge (Baia di Muggia → zurück ins Stadtzentrum → Porto San Rocco bei Muggia). 2.2 nennt keinen einzigen Liegeplatz. *Richtung:* Beide als eigene Orte nach dem Hafenüberblick in 2.2 führen; 2.3 beginnt dann mit der Bucht und endet mit Porto San Rocco. Ziel, Kurzbeschreibung und die Abschnittsbezüge in `story/places.yml` (pl-marina-san-giusto, pl-bacino-sacchetta) nachziehen.

**b-002 · 2.3 · wesentlich · Aufbau.** „Triest – Hafenbehörde“ (Capitaneria di porto Trieste) steht in 2.3. Im Band steht die Hafenbehörde sonst am Hafenabschnitt (1.6 „Monfalcone – Hafenbehörde“). *Richtung:* mit b-001 nach 2.2 verschieben.

**b-005 · 2.2 · mittel · Aufbau.** Der Einleitungsabsatz hat keine Ortsüberschrift; die Themen Ansteuerung, Fahrwasser, Triest VTS, Wind und Wasserstand, Hindernisse stehen als `###`. Nach der Kurzregel stehen Orte als `###` und Themen am Ort als `####` (so in 1.6). Nach b-001 stünden die Marinas als `###` gleichrangig neben „Fahrwasser“. *Richtung:* `### Triest` (oder „Porto di Trieste“) voranstellen, die Themen auf `####` setzen, danach die Liegeplätze als eigene Orte.

**b-010 · Kapitel 2 · mittel · Aufbau.** Im Kapitel-README ist „Ziel des Kapitels“ wortgleich mit der Kurzbeschreibung, ebenso in allen drei Abschnitten. Die Ziele zählen Themen auf, sagen aber nicht, wofür das Kapitel beim Planen dient (z. B. Liegemöglichkeiten in Triest finden, Großschifffahrt und Kanalquerung einschätzen, Gefahren der Nordküste kennen). Die Kurzbeschreibung von 2.3 nennt San Giusto und Sacchetta (siehe b-001); die von 2.1 erwähnt Schutzgebiete und Lageplan nicht. *Richtung:* Ziele als Funktion formulieren, Kurzbeschreibungen nach dem Umbau an den Inhalt anpassen (Revierübersichten, Abschnitt 2).

### Thema 2: Lageplan, Schutz- und Sperrgebiete an der Nordküste

**b-003 · 2.1 · wesentlich · Aufbau.** Der Lageplan reicht laut Bildunterschrift von Sistiana bis Punta Sottile, deckt also das ganze Kapitel ab, steht aber am Ende von 2.1 unter der Überschrift „Triest – Lageplan“, die kein Ort ist. Der folgende Absatz über die Meeresschutzgebiete zwischen Sistiana und Barcola hängt dadurch inhaltlich unter der Bildüberschrift. In 1.1 und 3.1 steht die Übersicht direkt nach dem einleitenden Absatz. *Frage:* Wohin gehören Lageplan und Schutzgebietsabsatz? *Varianten:* (1) Lageplan an den Anfang von 2.1 nach einem kurzen Einleitungssatz, Schutzgebietsabsatz mit „Wasserungsgebiete“ zu einem Thema „Schutz- und Sperrgebiete“ am Ende von 2.1 zusammenführen; (2) Lageplan an den Anfang von 2.2, Schutzgebietsabsatz an den Ort Miramare anbinden; (3) Lageplan bleibt in 2.1, aber ohne eigene Überschrift, Schutzgebietsabsatz unter eigene Themenüberschrift.

**b-004 · 2.1 · wesentlich · Aufbau.** Die Wasserleitung am Grund zwischen Duino und Triest verläuft vor der in 2.1 beschriebenen Küste. Gewarnt wird nur in 1.6 und in 2.2 („Zwischen Triest und Duino liegt eine Wasserleitung am Grund (1.6)“). Die Kurzregel verlangt örtliche Warnungen am Ort. *Richtung:* In 2.1 einen knappen Warnsatz mit Verweis auf 1.6 aufnehmen; in 2.2 den Satz auf den Verweis beschränken oder streichen. Querverweise in der im Band üblichen Form schreiben (bloßes „(1.6)“ prüfen).

### Thema 3: Funk und Verkehr in 2.2

**b-006 · 2.2 · mittel · Aufbau/Wiederholung.** „Fahrwasser“ nennt Kanal 14 und 16, „Triest VTS“ nennt beide noch einmal und erklärt ihre Aufgaben. Die VTS-Teilnahmepflicht ab 300 BRZ oder 45 m betrifft Yachten selten, steht aber als gleichrangige Überschrift vor Wind und Hindernissen. *Richtung:* Fahrwasser, Funk und VTS in einem Thema bündeln: zuerst, was eine Yacht tun muss (Canale Nord queren, Lotsenstation), dann die VTS-Pflicht als Abgrenzung. Den Faktenstand der Querung klärt b-003 im INITIAL-Issue.

### Thema 4: Ortsauswahl und Informationsdichte

**b-008 · 2.1 · mittel · Aufbau (Frage).** An der Nordküste beschreibt der Text Sistiana, Valle Grignano und Barcola nur als kleine Häfen „vor allem für Sportboote“, ohne Angaben zu Gastplätzen; 2.3 führt die Marinas mit Plätzen, Tiefe und Funk. *Frage:* Ist die Nordküste bewusst nur als Küstenbeschreibung gedacht, oder sollen Liegemöglichkeiten (etwa in der Bucht von Sistiana) als Rechercheauftrag in den INITIAL-Issue? Das Lektorat behauptet keine Fakten; die Ergänzung wäre ein eigener Recherche- und Schreibauftrag.

**b-009 · 2.3 · gering · Aufbau.** Porto San Rocco wird als „0,5 sm westlich des Ortshafens“ verortet, der Ortshafen von Muggia selbst wird nicht beschrieben, obwohl `story/places.yml` ihn mit Einfahrtsposition führt (pl-muggia). *Richtung:* Ortshafen kurz als eigenen Ort aufnehmen oder den Bezug über einen beschriebenen Punkt herstellen.

### Einzelbefund

**b-007 · 2.3 · gering · Aufbau.** Jede Marina steht als einzelner Listenpunkt unter eigener Überschrift (eine Aufzählung mit nur einem Punkt). Das gleiche Muster hat 1.6; es stammt aus der ortsbezogenen Untergliederung vom 07.12.2026 und betrifft vermutlich den ganzen Band. *Richtung:* Bandweit einheitlich entscheiden: Fließtext unter der Ortsüberschrift oder bewusst als Datenzeile beibehalten.

## 4. Empfohlene Reihenfolge und offene Entscheidungen

1. Thema 1 (b-001, b-002, b-005, b-010): Umbau 2.2/2.3 in einem Schreibauftrag, weil Überschriften, Ziele und Ortsbezüge zusammenhängen.
2. Thema 2 (b-003, b-004): Entscheidung zum Lageplan, dann 2.1 umbauen.
3. Thema 3 (b-006): nach Klärung von INITIAL-Befund b-003 (Kanalquerung).
4. Thema 4 und b-007: Autorenentscheidung zu Ortsauswahl und bandweitem Marina-Format.

Offene Autorenentscheidungen: b-003 (Varianten), b-008 (Ortsauswahl Nordküste), b-007 (bandweites Format).

Alle drei Abschnitte sind abgeschlossen (`approvals.section: true`). Das Beheben braucht einen eigenen Schreibauftrag mit Öffnen der Abschnitte; danach das Strukturlektorat wiederholen.

Ausgeführte Korrekturen: keine.

## 5. Ergebnis

**Nicht bestanden** für Kapitel 2 und für jeden der drei Abschnitte 2.1, 2.2 und 2.3, weil in jedem mindestens ein wesentlicher Aufbaubefund offen ist (2.1: b-003, b-004; 2.2: b-001, b-002 betreffen den Inhalt von 2.2; 2.3: b-001, b-002). Offene Hinweise: 10.

Das Ergebnis gilt nur für das Strukturlektorat dieser Fassung. Es ist keine Sprachprüfung, keine Schlusskorrektur und kein Faktenabgleich.

### Beobachtungen für spätere Prüfarten (nicht gezählt)

- 2.3 Schlussabsatz: „nicht in diesem Lauf beim Betreiber bestätigt“ ist Bearbeitungsgeschichte im Lesetext (Kurzregel „Buchtext“). Für das Sprachlektorat.
- 2.2 Fahrwasser: „ist eine vorherige Abstimmung mit der Lotsenstation beschrieben“ referiert eine Quelle statt direkt zu formulieren. Für das Sprachlektorat.

## 6. Umsetzung und Wiederholung (09.12.2026)

Auftrag Peter vom 09.12.2026: Hinweise umsetzen, Abschnitte 2.1 bis 2.3 dafür öffnen, nach bestandener Wiederholung wieder schließen.

### Umgesetzt

| Befund | Umsetzung |
|---|---|
| b-001 | Marina San Giusto und Bacino Sacchetta von 2.3 nach 2.2; `story/places.yml` (Abschnittsbezug, Kurztext) nachgezogen |
| b-002 | „Triest – Hafenbehörde“ von 2.3 nach 2.2 |
| b-003 | Variante 1: Lageplan nach einem Einleitungssatz an den Anfang von 2.1; Schutzgebietsabsatz unter das Thema „Leitungen, Wasserungs- und Schutzgebiete“ am Ende von 2.1 |
| b-004 | Warnsatz zur Wasserleitung Duino–Triest in 2.1 mit „(siehe 1.6)“; in 2.2 auf einen Verweissatz gekürzt |
| b-005 | 2.2 mit `### Triest`, Themen als `####`, Liegeplätze und Behörde als eigene Orte |
| b-006 | „Fahrwasser“ und „Triest VTS“ zu „Fahrwasser, Funk und Verkehrsregelung“ gebündelt, Kanäle einmal genannt; BRZ beim ersten Auftreten aufgelöst |
| b-009 | Ortshafen Muggia als eigener Ort in 2.3 (Lage und Einfahrtsfeuer nach OpenSeaMap/OSM, Eintrag pl-muggia; Beleg im Recherche-Block) |
| b-010 | Ziele als Funktion formuliert, Kurzbeschreibungen in Kapitel-README, 2.1 bis 2.3 und `context/ch-02-triest.md` an den Inhalt angepasst |

### Entschieden (nach Portolan-Regeln, ohne Textänderung)

- b-007: Marina-Datenzeile bleibt, bandweit einheitlich wie in 1.6.
- b-008: Die Nordküste bleibt Küstenbeschreibung (Band beschreibt „ausgewählte Häfen“, 1.1). Liegemöglichkeiten der Nordküste als Rechercheauftrag in INITIAL #1305 vermerkt.

Inhalt und Fakten blieben erhalten; neu ist nur der Ort Muggia mit belegter Lage und Befeuerung. Nebenbei entfiel „in diesem Lauf“ (Bearbeitungsgeschichte) im Betreiberhinweis.

### Wiederholung Strukturlektorat

Kapitel 2 nach der Umsetzung vollständig neu gelesen (Ziele, Kurzbeschreibungen, Manuskript 2.1 bis 2.3, Nachbarbezüge 1.6 und 3.1). Die Küstenfolge läuft jetzt Nordostküste → Hafen Triest mit Liegeplätzen und Behörde → Baia di Muggia mit Muggia und Porto San Rocco; Lageplan am Kapitelanfang; Warnungen am Ort; Überschriftenebenen nach der Kurzregel. Kein neuer Strukturbefund.

**Ergebnis der Wiederholung: bestanden** für Kapitel 2 und die Abschnitte 2.1, 2.2, 2.3. Offene Hinweise: 0.

Für das Sprachlektorat bleibt vorgemerkt: 2.2 „ist eine vorherige Abstimmung mit der Lotsenstation beschrieben“ (Quellenreferat). Für den Faktenabgleich (INITIAL #1305, b-003): Lage von Marina San Giusto zur Sacchetta (Text „direkt westlich davon“, Ortsregister „in der Sacchetta“).
