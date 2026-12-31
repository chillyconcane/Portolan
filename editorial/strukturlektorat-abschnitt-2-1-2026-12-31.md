# Strukturlektorat Abschnitt 2.1 – Sistiana bis Barcola

**Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
**Buchbranch:** `buch/test-golf-von-triest-slowenien-und-westistrien`
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit (Revierübersichten, Abschnitt 8)
**Datum:** 31.12.2026
**Geprüfte Fassung:** Commit `4af6b74` (Stand des Buchbranches am 31.12.2026)
**Umfang:** Abschnitt 2.1 vollständig (Manuskript, Ziel, Kurzbeschreibung, Rechercheblock) sowie der Nachbarabschnitt 2.2, der Ort „Duino – Leitung nach Triest“ in 1.6, der Kapitel-README und die Metadaten des Lageplans zur Einordnung.
**Gelesene Referenzen:** `ghostwriter.yml` (Stil, Gliederung, Projektbeschreibung), `chapters/02-triest/README.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8, „Ausführlichkeit je Abschnitt“; aktuelle Fassung von `main`), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Buchtext, Fakten je Ort), `templates/qa/ki-muster.yml`, Berichte `editorial/kapitel-02-kapitellektorat-2026-12-09.md` (Befunde b-001 bis b-009), `editorial/bandweit-schreibweisen-2026-12-11.md`, `editorial/lektorat-a4-2026-12-25.md`, Prüfprotokoll `editorial/checks.yml`, Bildmetadaten `chapters/02-triest/images/sec-02-01-sistiana-bis-barcola/img-02-02-triest-lageplan.yml`.
**Nicht geprüft:** Fakten, Zahlen, Positionen und Quellen (Faktenabgleich gehört in INITIAL #1305), Rechtschreibung und Zeichensetzung als eigene Prüfart, die Bilddatei selbst (nur Metadaten und Verknüpfung).

## Anlass

Das Prüfprotokoll führt für 2.1 als neuesten Strukturtag den bandweiten Schreibweisen-Lauf pr-174 vom 11.12.2026 (Umfang `book`); das letzte eigentliche Strukturlektorat des Kapitels war das Kapitellektorat pr-147 vom 09.12.2026. Seit dem 11.12.2026 wurde der Text dreimal geändert: am 22.12.2026 durch die Faktenprüfung Q3a zu INITIAL #1305 (Commit b338ff6: Satz zu den Gastliegeplätzen im Vorspann, Satz zum 500-BRZ-Verbot in den Schutzgebieten), am 23.12.2026 durch die geringen Befunde (Commit b26821fd: „Unterwasserleitung“ → „Wasserleitung“ in Ziel und Kurzbeschreibung, Recherchevermerke nachgezogen) und am 25.12.2026 durch das Lektorat A.4 (Commit 4b506a1). Seit dem 25.12.2026 ist der Text unverändert; die Schlusskorrektur pr-207 trifft die heutige Fassung.

Die Abschnitte des Bandes sind geschlossen (`status: approved`, `approvals.section: true`). Diese Prüfung ist eine Nachprüfung der Struktur auf der heutigen Fassung, keine Freigabe und keine Textänderung. Fünf weitere Abschnitte des Bandes tragen aus demselben Grund einen veralteten Lektoratsstand (2.3, 7.2, 9.2, 9.3, 10.2); sie sind nicht Gegenstand dieses Laufs.

## Gesamteinschätzung

Der Abschnitt leistet, was Ziel und Kurzbeschreibung ankündigen: Er ordnet die Nordostküste von Sistiana über Miramare bis Barcola für die Ansteuerung von Triest ein, mit den kleinen Häfen, den Landmarken der Steilküste, dem Wrack vor Sistiana, der Wasserleitung Duino–Triest, den Wasserungsgebieten und den Meeresschutzgebieten. Die Orte folgen der Küste von Nordwesten nach Südosten, ohne Rücksprung; der Lageplan steht vor dem ersten Ort und deckt nach seiner Bildunterschrift Sistiana bis Punta Sottile, also das ganze Kapitel. Ton und Zeitform bleiben durchgehend sachlich und präsentisch, die Querverweise („siehe 1.6“, in 2.2 „siehe 2.1 und 1.6“) zeigen auf vorhandene Stellen.

Schwach sind die beiden Stellen, die seit dem 22.12.2026 dazugekommen sind, und zwei Lücken, die der Abschnitt als Ansteuerungsteil offenlässt: Die Wasserleitung steht nahezu wörtlich auch in 1.6 (b-001); der Schutzgebietsabsatz stellt den Prüfvorbehalt vor die Tatsache, die er danach selbst nennt (b-002); die beiden Wasserungskoordinaten stehen ohne Zuordnung und ohne Folge für den Leser (b-003); Feuer und Seezeichen fehlen ganz (b-004), ebenso jede Aussage zu Wind und Wetterschutz (b-005). Dazu eine Dreifachwiederholung von „vor allem für Sportboote“ (b-006). Keiner dieser Punkte ist blockierend oder wesentlich.

## Ausführlichkeit (Vorprüfung)

`site/werkzeug/initialisierung/ausfuehrlichkeit.py` auf diesem Buchstand (38 Abschnitte, Bandmedian 274 Wörter):

- **2.1: 333 Wörter, 121 Prozent des Bandmedians.** Keine Meldung: kein Abschnitt unter 50 Prozent, kein Ort unter 25 Wörtern, kein Ort überwiegend Aufzählung.
- **Orte:** Sistiana 78 Wörter, Küste bis Miramare 60, Valle Grignano 28, Barcola 35, Wasserleitung/Wasserungs-/Schutzgebiete 107.
- **Inhaltlich vorhanden:** Küstenverlauf, Landmarken, Gefahren mit Positionen, drei kleine Häfen mit Tiefen und Ausstattung, Pipeline, Wasserungsgebiete, Schutzgebiete mit Regel für Schiffe ab 500 BRZ.
- **Es fehlen:** Feuer und Seezeichen der kleinen Häfen und des Wracks (b-004) sowie örtlicher Wind, Strom und der Wetterschutz der Häfen (b-005). Beides ist für einen Ansteuerungsabschnitt der Kurzregel „Fakten je Ort“ nach üblich und nach den Quellen belegbar.
- **Ergebnis: strecken.** Zu ergänzen sind die Feuer nach Pub. 113 (November 2025) und Wind, Strom und Wetterschutz nach Pub. 131 Abschn. 20.7 sowie Betreiber- und Behördenangaben. Das Ergänzen ist ein eigener Schreibauftrag mit Faktenprüfung; nichts davon ist Fülltext, und wo die Quelle nichts hergibt, bleibt der Abschnitt knapp.

## Befunde

### Hinweise

**b-001 · 2.1, „Wasserleitung, Wasserungs- und Schutzgebiete“, Absatz 1 („Vor dieser Küste verläuft …“)**
Der Satz zur Wasserleitung steht nahezu wörtlich auch in 1.6, Ort „Duino – Leitung nach Triest“ („Zwischen Duino und Triest verläuft am Meeresgrund eine Wasserleitung, die 2 m aufragt und ein dauerhaftes Hindernis bildet; in ihrer Nähe sind Ankern und Fischen verboten, westlich davon liegt ein Fischereiverbotsgebiet.“). Beide Stellen nennen dasselbe Verbot mit fast denselben Wörtern; 2.1 verweist zusätzlich auf 1.6, 2.2 auf beide. Damit steht die Gefahr an drei Stellen, an einer davon doppelt.
*Richtung:* die Gefahr an einer Stelle vollständig führen und an den anderen nur kurz darauf verweisen.
*Frage:* Soll 1.6 die vollständige Beschreibung behalten (dort ist die Leitung der Gegenstand des Ortes) und 2.1 nur die ansteuerungsrelevante Warnung mit Verweis nennen, oder umgekehrt?

**b-002 · 2.1, „Wasserleitung, Wasserungs- und Schutzgebiete“, Absatz 3 („Zwischen Sistiana und Barcola bestehen Meeresschutzgebiete …“)**
Der Absatz stellt den Vorbehalt voran: „Ihre Grenzen und die örtlichen Regeln für Einfahren und Ankern sind vor der Fahrt gesondert zu prüfen; Küstenbeschreibung und Lageplan ersetzen das nicht.“ Der folgende Satz nennt dann selbst eine dieser Regeln (Fahren, Ankern und Halten für Schiffe ab 500 BRZ verboten) und den negativen Befund für Yachten. Der Leser erfährt zuerst, dass er die Regeln anderswo holen muss, und danach einen Teil davon.
*Richtung:* die belegte Regel und den negativen Befund für Yachten zuerst nennen, den Vorbehalt zu den Grenzen und zur fehlenden Verbindlichkeit für Yachten danach.

**b-003 · 2.1, „Wasserleitung, Wasserungs- und Schutzgebiete“, Absatz 2 („Bei 45°44,8'N, 13°37,6'E und 45°42,5'N, 13°40,9'E …“)**
Der Absatz besteht aus einem Satz mit zwei Koordinatenpaaren. Welche Fläche zu welchem Küstenabschnitt gehört, bleibt offen; ebenso, was die Ausweisung für eine Yacht bedeutet (etwa: den Bereich meiden, solange Löschflugzeuge im Einsatz sind). Die beiden übrigen Absätze desselben Unterabschnitts nennen dagegen die Folge für den Leser.
*Richtung:* die beiden Gebiete über den nächstgelegenen Ort zuordnen und die praktische Folge nennen, soweit Pub. 131 Abschn. 20.7 sie trägt. Gibt die Quelle nichts weiter her, den Satz als reine Ortsangabe stehen lassen und das im Befund vermerken.

**b-004 · 2.1, „Sistiana“, Absatz 1**
Der Abschnitt nennt an keiner Stelle ein Feuer oder eine befeuerte Tonne, obwohl er die Ansteuerung einordnet: Sistiana hat nach dem Text zwei Wellenbrecher, Valle Grignano Wellenbrecher und Mole, Barcola Winkelwellenbrecher und Mole, das Wrack vor Sistiana liegt auf 9 m. Die Nachbarabschnitte 2.2 („Feuer der Einfahrten“) und 2.3 führen Kennungen mit Höhe und Tragweite, die übrigen Hafenabschnitte des Bandes haben eigene Feuerlisten.
*Richtung:* in Pub. 113 (November 2025) prüfen, ob Sistiana, Valle Grignano, Barcola oder das Wrack ein Feuer beziehungsweise eine befeuerte Tonne führen, und die Angaben in der Bandform („Fl.R 3 s, 7 m, 5 sm“) ergänzen. Das ist ein Faktenpunkt (INITIAL #1305); eine Textänderung erst danach, mit Öffnen des Abschnitts.

**b-005 · 2.1, „Barcola“, Absatz 1**
Der Abschnitt sagt nichts zu Wind, Strom und Wetterschutz. Die drei Häfen gelten als „geschützt“ (zwei Wellenbrecher, Wellenbrecher und Mole, Winkelwellenbrecher), aber gegen welche Winde, bleibt offen; die Bora und die Fallwinde an der Steilküste kommen nur in 2.2 vor, und eine Aussage zum örtlichen Strom fehlt ganz. Die Kurzregel verlangt unter „Fakten je Ort“ Wetter und See und schließt eine Schutzgarantie aus der Hafenform aus.
*Richtung:* je Ort die geschützten Windrichtungen und die Grenzen des Schutzes nennen, dazu die örtliche Windsituation; Belege in Pub. 131 Abschn. 20.7 (Wind, Strom) und bei Betreibern beziehungsweise Hafenbehörde. Auch hier gilt: ergänzen ist ein Schreibauftrag nach der Faktenprüfung.

**b-006 · 2.1, Vorspann („An der Nordostküste des Golfs …“)**
„Vor allem für Sportboote“ steht dreimal (Vorspann, Valle Grignano, Barcola), „kleiner Hafen“ ebenfalls dreimal. Der Vorspann sagt es für die ganze Strecke bereits.
*Richtung:* die Wendung im Vorspann belassen und an den Orten nur führen, wo sie unterscheidet.
*Frage:* Sollen die Orte für sich lesbar bleiben (sie sind als Buch-Orte verknüpft)? Dann ist die Wiederholung berechtigt und der Befund entfällt.

### Geprüft ohne Befund

- **Reihenfolge:** Sistiana, Küste bis Miramare, Valle Grignano, Barcola, dann die übergreifenden Sachpunkte – der Küste folgend, ohne Rücksprung.
- **Lageplan:** steht vor dem ersten Ort, die Bildunterschrift nennt „Sistiana bis Punta Sottile“ und damit die Kapitelgrenze; das deckt den Satz im Ziel („Der Lageplan gibt die Übersicht über das ganze Kapitel“).
- **Ziel und Kurzbeschreibung:** jeder angekündigte Punkt (kleine Häfen, Landmarken, Wrack, Wasserleitung, Wasserungs- und Schutzgebiete) hat seine Stelle im Manuskript.
- **Querverweise:** „(siehe 1.6)“ trifft den Ort „Duino – Leitung nach Triest“; die Rückverweise in 2.2 („siehe 2.1 und 1.6“) treffen zu.
- **Kurze Einzelorte:** Valle Grignano (28 Wörter) und Barcola (35 Wörter) stehen als je ein Satz, aber über der Schwelle von 25 Wörtern und ohne leere Untergliederung; die Kurzregel verbietet künstliche Unterabschnitte, nicht kurze Orte.
- **KI-typische Muster:** Musterprüfung gegen `templates/qa/ki-muster.yml` ohne Treffer, auch im Schlusssatz.

## Bewertung (feste Skala, #339)

| Kriterium | Wert | Begründung |
|---|---|---|
| Erzählstimme | 4 | Durchgehend sachliches Präsens, nautische Fachsprache, gleichmäßiger Ton über alle fünf Orte und den Sachabschnitt. |
| Kontinuität/Buchgedächtnis | 3 | Die Wasserleitung steht nahezu wörtlich wie in 1.6 (b-001); die Verweise selbst stimmen. |
| Figurenwissen | 4 | Sachbuch; ersatzweise geprüft, keine Perspektiv- oder Wissensprobleme. |
| Tempo/Spannung | 3 | Der Schutzgebietsabsatz bringt den Vorbehalt vor der Tatsache, der Wasserungsabsatz bleibt eine Ortsangabe ohne Folge (b-002, b-003); die Ortsfolge trägt. |
| Sprache | 3 | Sauber, keine KI-Muster; die Dreifachwiederholung „vor allem für Sportboote“ stört (b-006). |

Alle Kriterien mindestens 3; keine Überarbeitungsrunde nötig. Die Ausführlichkeit ist nach Abschnitt 8 gesondert beurteilt und mit „strecken“ bewertet (b-004, b-005).

## Ergebnis

**bestanden mit Hinweisen.** Sechs offene Hinweise geringen Gewichts (b-001 bis b-006), alle Autorenentscheidungen; kein blockierender oder wesentlicher Befund. Die Ausführlichkeit ist zu strecken: Feuer sowie Wind, Strom und Wetterschutz fehlen (b-004, b-005). Der Abschnitt erfüllt Ziel und Kurzbeschreibung.

## Grenzen

- Keine Fakten-, Zahlen- oder Positionsprüfung; sie gehört in INITIAL #1305. Ob die Quelle für die kleinen Häfen Feuer führt (b-004) und was sie zu Wind und Strom sagt (b-005), ist damit offen und hier nur als Vollständigkeitsbefund geführt.
- Keine Schlusskorrektur und keine sprachliche Einzelprüfung; die Bewertung „Sprache“ stützt sich auf das Lesen und die Musterprüfung.
- Die Bilddatei des Lageplans wurde nicht neu angesehen, nur ihre Metadaten und die Verknüpfung im Abschnitt.
- Geprüft ist allein Abschnitt 2.1. Der veraltete Lektoratsstand der übrigen fünf Abschnitte (2.3, 7.2, 9.2, 9.3, 10.2) bleibt offen.

## Korrekturen und Freigaben

Keine Korrekturen beauftragt oder ausgeführt; kein Manuskripttext, keine Position, keine Quelle, keine Freigabe geändert. Der Abschnitt bleibt geschlossen. Das Umsetzen der Hinweise wäre ein eigener Schreibauftrag mit ausdrücklichem Wiederöffnen, bei b-001 gemeinsam mit 1.6.
