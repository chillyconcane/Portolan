# Strukturlektorat Abschnitt 1.1 – Bora an beiden Küsten

**Buch:** Das Revier im Überblick (Serie Adria, Band 1)
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit je Abschnitt (`site/PORTOLAN-REVIERUEBERSICHTEN.md`, Abschnitt 8)
**Datum:** 28.12.2026 · **Stufe:** gering (ein Abschnitt, ein Durchgang)
**Abschnitt:** 1.1 Bora an beiden Küsten, ID `sec-02-01-bora` (in der Auftragsqueue als 2.1 geführt)
**Geprüfte Fassung:** Buchbranch `buch/das-revier-im-ueberblick`, Commit `299ee88`, Manuskript 721 Wörter in 14 Absätzen
**Umfang:** der vollständige Abschnitt von der Überschrift bis zum letzten Satz
**Gelesene Referenzen:** Kapitel-README (`chapters/02-wind-und-wetter/README.md`), die Nachbarabschnitte 1.2 Scirocco (Jugo), 1.3 Maestral und 1.4 Gewitter, der Zielabschnitt des Querverweises (3.2 Wetter- und Verkehrsdienste), die Kapitel 4.1 (Gefahren und Warnungen) auf Doppelungen, das Buchprofil (`ghostwriter.yml`), die Beleglage `research/abschnitt-1-1-faktencheck-2026-12-10.md` und `research/bora-quellenabgleich-2026-12-06.md`
**Nicht geprüft:** Fakten und Quellen im Einzelnen (INITIAL #1304), Sprache, Schlusskorrektur, Satz und Layout

**Anlass:** Der Strukturtag des Abschnitts stand im Prüfprotokoll auf „seit Prüfung geändert“ (`pr-206`, Prüfung 23.12.2026, Text danach am 23.12.2026 sprachlich korrigiert). Dieses Lektorat prüft den heutigen Text vollständig neu; es übernimmt kein früheres Ergebnis.

## Ergebnis

**bestanden mit Hinweisen.** Aufbau, Argumentationsgang und Ausführlichkeit tragen den Abschnitt; kein blockierender und kein wesentlicher Befund. Vier Hinweise bleiben offen (b-001 bis b-004), davon einer als Autorenentscheidung.

## Ausführlichkeit je Abschnitt

**ausreichend.** Mit 721 Wörtern liegt der Abschnitt bei 135 Prozent des Bandmedians (536 Wörter); die Vorprüfung `ausfuehrlichkeit.py` meldet für ihn nichts. Der Abschnitt deckt das Grundgerüst eines Sachthemas ab: Entstehung und Druckgefälle, Böen und Borapforten, belegte Böenspitzen, Anlaufweg und Seegang, die Unterscheidung weißer und schwarzer Bora, den Übergang vom Jugo, Vorzeichen und Grenzen der Vorhersage, Ausweichhafen und Warnangebot. Die räumliche Verteilung der Bora nach Revierteilen fehlt; sie ist als Frage an den Autor vermerkt (b-004), nicht als Mangel gewertet, weil die im Abschnitt ausgewerteten Stellen sie nicht tragen.

## Bewertungsschleife

| Kriterium | Bewertung | Belegstelle und Begründung |
|---|---|---|
| Erzählstimme | 4 | „Die Bora ist ein kalter, trockener Wind, der in großen Teilen der Adria aus Nord bis Nordost weht.“ Sachlich, Präsens, unpersönlich, ohne Werbung und ohne Pathos; über alle vier Unterabschnitte gleich gehalten. |
| Kontinuität/Buchgedächtnis | 4 | „Anlaufweg“ (*Fetch*) wird genau einmal eingeführt und in 1.2 und 1.3 ohne Neudefinition verwendet. Der Querverweis „Abschnitt 3.2“ trifft zu: dort stehen Küstenfunkstellen, Sendezeiten und Warnangebote (geprüft in `chapters/04-navigation-und-information/sections/02-wetterdienste-und-vts.md`). Kein Widerspruch zu den Nachbarabschnitten. |
| Figurenwissen | 4 | Für ein Sachbuch ohne handelnde Figuren nicht anwendbar. Ersatzweise geprüft: Der Abschnitt setzt kein Vorwissen voraus, das nicht eingeführt würde (Bora, Borapforte, Anlaufweg, weiße und schwarze Bora, Jugo sind erklärt oder verlinkt). |
| Tempo/Spannung | 3 | Der Abschnitt trägt durch, zwei Stellen halten den Gang aber auf: der Planungsabsatz mitten in der Wirkungsbeschreibung („Die Bora ist an beiden Seiten der Adria zu spüren …“, b-002) und der harte Übergang zur Entstehung („Hinter der Bora steht ein Druckgefälle …“, b-001). |
| Sprache | 4 | „Böen können Stärke 8 Beaufort und mehr erreichen; die Flaute tritt jedoch nicht bei jeder Wetterlage auf.“ Keine ankündigenden Schlusssätze, keine zusammenfassenden Formeln, keine Dreierreihen, keine Moral am Absatzende. Die sprachliche Prüfung im Einzelnen ist nicht Teil dieses Auftrags; die uneinheitliche Zwischenüberschriftenform („Weiße und schwarze Bora: die Wetterlage“ mit Doppelpunkt, die übrigen ohne) bleibt der Schlusskorrektur überlassen. |

Überarbeitungsrunden: keine (kein Kriterium unter 3).

## Befunde

### b-001 · gering · aufbau · Übergang von der Wirkung zur Entstehung fehlt
- **Fundstelle:** Ende von „Der Wind und seine Wirkung“: „Auch an der italienischen Küste können kräftige Bora und Seegang die Ansteuerung erschweren.“ — danach unmittelbar „### Weiße und schwarze Bora: die Wetterlage“ mit „Hinter der Bora steht ein Druckgefälle zwischen dem Hinterland und dem Mittelmeerraum.“
- **Problem:** Der zweite Unterabschnitt setzt mit der Ursache ein, nachdem der erste mit Messwerten, Querung und Anlaufweg bei der Wirkung geendet hat. Der Leser springt ohne Brücke zurück zur Entstehung.
- **Richtung:** Ein verbindender Satz am Ende des ersten oder zu Beginn des zweiten Unterabschnitts, der von der Wirkung zur Wetterlage führt. Reine Verknüpfung, kein neuer Sachverhalt.
- **Status:** offen

### b-002 · gering · aufbau · Planungsabsatz in der Wirkungsbeschreibung
- **Fundstelle:** „Die Bora ist an beiden Seiten der Adria zu spüren. Wind und Seegang können sich örtlich deutlich unterscheiden: Bei der Planung einer Querung und der Ansteuerung einer Küste sind deshalb die Bedingungen auf der gesamten Strecke und an der geplanten Einfahrt zu berücksichtigen.“ (Absatz 4)
- **Problem:** Der Absatz bringt keine ortsspezifische Angabe und nimmt die Planungshinweise vorweg, die im letzten Unterabschnitt „Vorzeichen und Törnplanung“ ausgeführt werden. Er steht zwischen den gemessenen Böenspitzen und der Erklärung des Anlaufwegs und unterbricht damit beide Gedanken.
- **Richtung:** Auf einen Satz kürzen oder in „Vorzeichen und Törnplanung“ verschieben; die Aussage „Bora an beiden Küsten“ gehört in die Einleitung des Unterabschnitts.
- **Status:** offen

### b-003 · gering · wiederholung · Windschutz ist kein Schutz vor Böen
- **Fundstelle:** 1.1: „Ein Hafen oder Ankerplatz muss auch bei der zu erwartenden Wind- und Seegangslage erreichbar und geeignet sein. Eine windgeschützte Wasserfläche allein schließt heftige Böen nicht aus.“ — 1.4 (`sec-02-04-gewitter`): „Auch eine vertraute Ankerbucht ist nur dann ein geeigneter Schutz, wenn sie bei den möglichen Windrichtungen ausreichend Deckung und Raum nach Lee bietet.“
- **Problem:** Beide Abschnitte sagen, dass ein geschützt wirkender Liegeplatz die Gefahr nicht aufhebt. Für sich richtig, nebeneinander aber eine Doppelung derselben Warnung im selben Kapitel.
- **Richtung:** Die Warnung an einer Stelle ausführen, an der anderen mit Verweis darauf verweisen. Welche Stelle trägt, entscheidet der Autor; 1.4 behandelt Anker- und Liegeplatzwahl ausführlicher.
- **Status:** offen

### b-004 · gering · fakt · räumliche Verteilung der Bora
- **Fundstelle:** „Die Bora ist an beiden Seiten der Adria zu spüren.“ (Absatz 4); eine Angabe, wo sie im Revier schwerpunktmäßig und wo sie selten auftritt, fehlt.
- **Problem:** Für die Törnplanung ist neben der Jahreszeit auch die räumliche Verteilung wesentlich. Der Abschnitt nennt Triest, Velebit, Split-Marjan und die Maslenica-Brücke als Einzelorte, aber keine Verteilung über das Revier.
- **Richtung:** Eine belegte Angabe zur Verteilung ergänzen, wenn eine tragende Fundstelle vorliegt.
- **Frage:** Soll die räumliche Verteilung aufgenommen werden? Die hier ausgewerteten Stellen (`research/bora-quellenabgleich-2026-12-06.md`, `research/abschnitt-1-1-faktencheck-2026-12-10.md`: Pub. 132 Abschn. 9.1 zu Richtung, jahreszeitlicher Häufigkeit und beiden Küsten) tragen eine Verteilung nach Revierteilen nicht erkennbar; dafür wäre eine gezielte Nachrecherche nötig.
- **Status:** offen

## Beobachtet, kein Befund

- Der Abschnitt endet mit dem Querverweis „Wetterdienste, Küstenfunkstellen und ihre Sendezeiten beschreibt Abschnitt 3.2.“ Das ist ein Verweis auf ein anderes Kapitel und kein ankündigender Schlusssatz im Sinne der KI-Muster; er bleibt.
- Der Übergang vom Jugo zur Bora steht als eigener Unterabschnitt zwischen Wetterlage und Vorzeichen. Reihenfolge und Zuschnitt tragen die Argumentation (Ursache, Ablauf, Vorzeichen, Planung); 1.2 verweist für den Wechsel hierher und wiederholt ihn nicht.
- Die Vorprüfung `ausfuehrlichkeit.py` meldet für den Band nur 1.3 Maestral (175 Wörter, 33 Prozent des Medians). Der Abschnitt liegt außerhalb dieses Auftrags; der Hinweis gehört in die Planung der Nacharbeit, nicht in diesen Bericht.

## Empfohlene Bearbeitungsreihenfolge

1. b-002 und b-001 in einem Schreibauftrag am Abschnitt: Planungsabsatz straffen oder verschieben, dann die Brücke zur Wetterlage setzen. Beides verschiebt nur vorhandenen Text oder verknüpft ihn.
2. b-003 zusammen mit dem Autor entscheiden; die Änderung berührt 1.1 und 1.4 und ist deshalb erst nach der Entscheidung zu schreiben.
3. b-004 erst nach der Autorenentscheidung; eine Ergänzung braucht eine neue, geprüfte Fundstelle und ist ein eigener Recherche- und Schreibauftrag.
4. Nach jeder Textänderung Struktur, Sprache und Schlusskorrektur für den geänderten Abschnitt erneut prüfen. Der Abschnitt ist freigegeben (`approvals.yml`, Abschnitt 1.1, 23.12.2026); Schreiben setzt das ausdrückliche Wiederöffnen voraus.

## Folgen für die anderen Prüfarten

- Änderungen in diesem Lauf: keine am Manuskript. Der Lauf trägt nur Bericht und Prüfprotokoll ein.
- Sprachlektorat und Schlusskorrektur der heutigen Fassung liegen vom 23.12.2026 vor (`editorial/abschnitt-1-1-sprachnachpruefung-2026-12-23.md`). Sie bleiben gültig, solange der Text unverändert bleibt; nach einer Änderung nach b-001 bis b-003 sind beide zu wiederholen.

## Grenzen

Ein Durchgang, ein Abschnitt, Stufe gering. Figurenwissen ist für ein Sachbuch nicht anwendbar und ersatzweise bewertet. Die fachliche Prüfung der Aussagen und die Vollständigkeit der Belege sind nicht Gegenstand dieses Lektorats; dafür gilt der Stand des INITIAL-Issues #1304. Das Ergebnis gilt nur für die Prüfart Struktur und für die Fassung `299ee88`. Es ist keine Abschnittsfreigabe und keine Veröffentlichung.
