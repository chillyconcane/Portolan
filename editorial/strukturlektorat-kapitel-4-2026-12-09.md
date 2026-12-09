# Strukturlektorat – Band 2 Golf von Triest, Slowenien und Westistrien, Kapitel 4 „Piran und Portorož“

**Prüfart:** Strukturlektorat (nur Diagnose, keine Textänderung) · **Datum:** 09.12.2026
**Fassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `6c846cf`
**Umfang:** 4.1 Piranski zaliv, 4.2 Piran, 4.3 Portorož (vollständig gelesen, je Abschnitt Kopf, Recherche-Block, Manuskript)
**Referenzen gelesen:** `docs/LEKTORAT.md`, `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (main), Stimme aus `assistant.yml`, Kapitel-README, `ghostwriter.yml` (Gliederung), Befund b-005 (`editorial/restpunkte-umgebung-2026-12-07.yml`), zum Anschluss 3.3 Izola, 3.4 Anlaufen Sloweniens, 5.1 Rt Savudrija, Ortseinträge Kapitel 4 in `story/places.yml`.
**Nicht Teil dieser Prüfung:** Faktenabgleich (gehört in INITIAL #1305, dort offen: b-005), Sprache, Schlusskorrektur.

## Ergebnis

**Nicht bestanden** für alle drei Abschnitte. Fünf wesentliche Befunde, drei Hinweise; offen: 8.

Die Reihenfolge Bucht → Piran → Portorož trägt und schließt gut an Kapitel 3 (von Osten über Izola) und Kapitel 5 (Südseite der Bucht, Rt Savudrija) an. Das sollte bleiben. Das Problem liegt darin, was in welchem Abschnitt steht: Der Stadthafen Piran und das Ankern in der Bucht sind in 4.3 gerutscht, und keinem der drei Abschnitte geben Ansteuerung, Seezeichen und Wind/Schutz ein Gerüst.

## Befunde (nach Priorität)

### S-01 · wesentlich · 4.2 / 4.3 – Stadthafen Piran steht im falschen Abschnitt
- **Fundstelle:** 4.3 „### Stadthafen Piran – etwa 30 Plätze, 3 m, ohne Reservierung, UKW 16“; 4.2 „kleiner, von zwei Molen geschützter Hafen mit 1,5 bis 5,5 m Tiefe“.
- **Problem:** 4.2 beschreibt den Hafen Piran, sagt aber nichts zum Liegen; die Liegeangaben stehen unter Portorož. Dieselbe Hafenanlage hat zwei Tiefenangaben (1,5–5,5 m und 3 m) in zwei Abschnitten ohne Bezug zueinander. Auch die Kapitel-README und das Abschnittsziel von 4.3 („Marina und Stadthafen Piran“) schreiben die Fehlzuordnung fort.
- **Richtung:** Stadthafen Piran mit Liegen, Funk und Vorbehalt nach 4.2 verschieben (als `####` unter dem Ort Piran); Tiefen als eine Angabe zusammenführen oder den Unterschied (Einfahrt/Liegeplätze) benennen. Ziel von 4.3 und README anpassen.

### S-02 · wesentlich · 4.1 / 4.3 – Ankern in der Bucht steht unter Portorož, Sečovlje fehlt in der Einführung
- **Fundstelle:** 4.3, erster Absatz („Größere Schiffe ankern im äußeren Teil der Bucht etwa 1,3 sm SW von Rt Madona … Im inneren Teil der Bucht ist Ankern verboten“) und „### Piranski zaliv – Ankern“; dort „die Schutzgebiete bei Sečovlje“.
- **Problem:** Ankerlage, Ankerverbot und Schutzgebiete betreffen die ganze Bucht, nicht den Ort Portorož. 4.1 als Buchtabschnitt enthält nur die Grenzfrage. Sečovlje wird in 4.3 vorausgesetzt, aber nirgends im Kapitel eingeführt (Lage, Art des Schutzgebiets).
- **Richtung:** Ankern, Ankerverbotsgebiet und Schutzgebiete der Bucht in 4.1 zusammenfassen (Sečovlje dort einführen); in 4.2 und 4.3 nur ortsbezogene Hinweise mit Verweis auf 4.1. Hängt fachlich an b-005.

### S-03 · wesentlich · Kapitel – Ansteuerung, Seezeichen und Wind/Schutz fehlen
- **Fundstelle:** alle drei Abschnitte; 4.1 „Beide Kaps tragen ein Leuchtfeuer und einen Turm“.
- **Problem:** Nach der Kurzregel („Fakten je Ort“) braucht jeder Ort Ansteuerung, Seezeichen mit Stand sowie Wetter und See. Kapitel 4 hat dazu nichts: keine Ansteuerung von Piran oder der Marina Portorož, keine Kennungen, keine Aussage zur Lage der Bucht gegenüber Bora, Jugo oder Schwell aus SW. 4.3 sagt nur, es gebe keinen bei allen Winden geschützten Ankerplatz. Für Skipper, die selbst planen (Zielgruppe), fehlt damit das Gerüst des Kapitels.
- **Richtung:** je Ort eine kurze Ansteuerung und Seezeichen mit Stand, Wind/Schutz in 4.1 für die Bucht. Nur aus Quellen ergänzen (Pub. 131 Abschn. 20.18, Pub. 113, slowenische amtliche Karten 02 Piranski zaliv); was fehlt, als Lücke im Text ausweisen. Ist ein eigener Schreibauftrag mit Recherche.

### S-04 · wesentlich · 4.1 / 4.3 – Redaktionsvermerke und gestapelte Vorbehalte im Lesetext
- **Fundstellen:**
  - 4.1: „Die unterschiedlichen Rechtspositionen dürfen nicht als einvernehmlich anerkannte Grenze dargestellt werden.“ (Anweisung an den Autor, nicht an den Leser)
  - 4.1: „Eine aus dem Schiedsspruch abgeleitete Passage ist keine Zusicherung …“ („Passage“ meint den Buchtext)
  - 4.3: „Diese am 7. Dezember 2026 gelesenen Angaben sind keine individuelle Zusage …“
  - 4.3, Schlussabsatz: „Die genannten Portorož-Kenndaten sind Betreiberangaben … Für den Stadthafen Piran sind Kapazität, Tiefe und Platzvergabe weiterhin nicht aktuell bestätigt.“ („weiterhin“ erzählt den Arbeitsstand)
- **Problem:** Die Kurzregel verbietet Bearbeitungsgeschichte, Assistentenkommentare und belehrende Schlussabsätze. 4.3 hat drei Vorbehalte, davon zwei als Sammelabsatz am Ende.
- **Richtung:** Vorbehalt jeweils einmal an die Angabe, mit Stand („Betreiberangabe, Dezember 2026“); Autorenanweisung in 4.1 streichen und den Inhalt als Leseraussage fassen (etwa: Kroatien erkennt den Verlauf nicht an; beide Staaten können kontrollieren). Schlussabsatz 4.3 auflösen.

### S-05 · wesentlich · 4.1 / 4.3 – Praktische Folge der Grenzlage fehlt, Verweis auf 3.4 fehlt
- **Fundstelle:** 4.1, zweiter Absatz; 4.3 „die aktuelle Zulässigkeit einer Grenzabfertigung ist gesondert zu klären“.
- **Problem:** Der Leser erfährt die Rechtslage, aber nicht, was sie für eine Yacht bedeutet, die von Portorož oder Piran nach Umag (Kapitel 5) fährt oder in der Bucht ankert. Der Satz in 4.3 bleibt ohne Bezug; die Einreise- und Registrierungsfragen stehen in 3.4 „Anlaufen Sloweniens“, ohne Verweis.
- **Richtung:** In 4.1 einen Absatz „Was das für Yachten heißt“ (Stand, zuständige Stellen); in 4.3 Verweis auf 3.4 statt eigenem Vorbehalt. Inhalt hängt an b-005 (INITIAL #1305); bis dahin Lücke offen benennen.

### S-06 · Hinweis · Kapitel – Gliederung uneinheitlich
- 4.1 und 4.2 haben keine `###`-Ortsüberschrift, 4.3 hat vier `###`. Nach der Kurzregel: Orte `###`, Themen am Ort `####`. „Marina Portorož“ und „Stadthafen Piran“ sind Orte; „Piranski zaliv – Ankern“ ist ein Thema (gehört nach S-02 in 4.1). Unter drei `###` in 4.3 steht jeweils eine Liste mit nur einem Punkt.
- **Richtung:** nach dem Verschieben (S-01, S-02) einheitlich gliedern; Einpunktlisten als Absatz.

### S-07 · Hinweis · 4.3 – Bezug und Zielgruppe im ersten Absatz
- „liegt an der Nordostseite der Bucht“ nennt die Bucht nicht; „Größere Schiffe ankern …“ richtet sich an die Berufsschifffahrt, ohne zu sagen, ob und wo Yachten ankern dürfen.
- **Richtung:** Bucht benennen; Ankern für Yachten getrennt darstellen (siehe S-02).

### S-08 · Hinweis · Kapitel – keine Skizze
- Kapitel 3 und 5 haben Lagepläne; Kapitel 4 hat keinen, obwohl Stadthafen, Marina, Ankerverbotsgebiet, Schutzgebiete Rt Madona und Sečovlje und die Grenzlinie räumlich zusammenhängen.
- **Richtung:** Lageplan Piranski zaliv als Bildauftrag in #265 prüfen (keine Dublette anlegen).

## Empfohlene Reihenfolge

1. b-005 im INITIAL-Issue #1305 klären (Grenzhandhabung, Ankerverbot, Schutzgebiete); S-02 und S-05 hängen daran.
2. Ein Schreibauftrag für das ganze Kapitel: S-01 und S-02 verschieben, S-04 Vorbehalte bereinigen, S-06 gliedern, S-07.
3. S-03 Ansteuerung, Seezeichen, Wind aus den Quellen ergänzen (gleicher Auftrag oder direkt danach).
4. S-08 Bildauftrag prüfen.
5. Danach Strukturlektorat wiederholen.

Alle drei Abschnitte sind abgeschlossen (`approvals.section: true`); für die Überarbeitung müssen sie geöffnet werden.

## Für spätere Prüfarten (nicht Teil dieses Ergebnisses)

- Stimme: `assistant.yml` nennt „dritte Person, Imperfekt“, die Portolan-Kurzregel „sachliches Präsens“. Der Text steht im Präsens. Vor dem Sprachlektorat klären, welche Vorgabe für die Revierbände gilt.
- Ziel und Kurzbeschreibung sind in allen drei Abschnitten wortgleich.

## Korrekturen

Keine beauftragt, keine ausgeführt. Kein Status, keine Freigabe geändert.

---

## Wiederholung nach Überarbeitung (09.12.2026)

**Fassung:** Arbeitsbranch `claude/project-thread-qzekhd` nach der Überarbeitung (Abschnitte mit Peters Freigabe geöffnet). Gelesen: 4.1 bis 4.3 vollständig, Kapitel-README.

| Befund | Stand |
|---|---|
| S-01 Stadthafen Piran | erledigt: in 4.2 unter `#### Stadthafen`, eine Tiefenangabe für das Becken, Gastplatzangaben mit Stand 2011 |
| S-02 Ankern, Sečovlje | erledigt: Ankern, Sperr- und Schutzgebiete in 4.1; Salinen und Muschelzucht Sečovlje dort eingeführt; 4.2 und 4.3 verweisen |
| S-03 Ansteuerung, Seezeichen, Wind | erledigt im Aufbau: Ansteuerung und Feuer je Ort (Pub. 113, Nov. 2025), Seekarte 02/ENC SI5PI002, Wind als eigene Einheit; örtlicher Windschutz als Lücke offen im Text, fachlich unter b-005 (INITIAL #1305) |
| S-04 Redaktionsvermerke | erledigt: Autorenanweisung und Sammelvorbehalt entfernt, Vorbehalte an der Angabe |
| S-05 Grenzlage für Yachten | erledigt: Absatz zu Hoheitsanspruch, Fischereiaufsicht, Schengen; Verweise auf 3.4 |
| S-06 Gliederung | erledigt: je Abschnitt Ort als `###`, Themen als `####` |
| S-07 Bezug | erledigt |
| S-08 Skizze | an Bildqueue übergeben ([#265](https://github.com/chillyconcane/Portolan/issues/265#issuecomment-7548494987)) |

Kein neuer Strukturbefund. Kleinere Wiederholung: Der Hinweis auf die Grenzabfertigung (3.4) steht in 4.2 und 4.3 je einmal am Ort; das ist gewollt, weil beide Häfen einzeln angelaufen werden.

**Ergebnis Wiederholung: bestanden** (Strukturlektorat, 4.1 bis 4.3). Fachliche Restpunkte bleiben unter b-005 im INITIAL-Issue #1305; sie sind kein Strukturbefund. Sprachlektorat und Schlusskorrektur stehen aus.
