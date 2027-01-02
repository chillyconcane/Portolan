# Strukturlektorat Abschnitt 7.2 – Luka Rovinj

**Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
**Buchbranch:** `buch/test-golf-von-triest-slowenien-und-westistrien`
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit (Revierübersichten, Abschnitt 8)
**Datum:** 02.01.2027
**Geprüfte Fassung:** Commit `ddfa1ce`, Manuskript `chapters/07-rovinj/sections/02-luka-rovinj.md` (Fingerabdruck `sha256:b35d82f43fd9a63b`)
**Umfang:** Abschnitt 7.2 vollständig (Manuskript, Ziel, Kurzbeschreibung, Rechercheblock) sowie zum Anschluss die Nachbarabschnitte 7.1 (Limski kanal) und 7.3 (Rt Korente bis Rt Barbariga), der Kapitel-README, die Bilddaten `img-02-07-rovinj-lageplan` und `img-02-07-rovinj-ansicht` und die Ortseinträge `pl-rovinj`, `pl-stadthafen-rovinj` und `pl-aci-marina-rovinj` in `story/places.yml`.
**Gelesene Referenzen:** `ghostwriter.yml` (Projektbeschreibung, Zielgruppe, Stil), `chapters/07-rovinj/README.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8, „Ausführlichkeit je Abschnitt“; aktuelle Fassung von `main`), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Buchtext, Fakten je Ort), `templates/qa/ki-muster.yml`, Prüfprotokoll `editorial/checks.yml`, Bericht `editorial/strukturlektorat-kapitel-07-2026-12-09.md` (frühere Befunde b-001 bis b-010), Berichte `editorial/strukturlektorat-abschnitt-2-3-2027-01-01.md`, `…-2-1-2026-12-31.md` und `…-1-3-2026-12-30.md` (Form und Vergleichsmaßstab), die Manuskriptteile aller 38 Abschnitte des Bandes für den Vergleich der Bandform, Sprachanalyse `analysis/language/run-002` (Musterprüfung, Wortwiederholungen).
**Nicht geprüft:** Faktenrichtung, Zahlen und Positionen (Faktenabgleich gehört in INITIAL #1305), Rechtschreibung und Zeichensetzung als eigene Prüfart. Pub. 131, Pub. 113 und die Hafenordnung Rovinj liegen im Projektordner und wurden nicht neu gelesen; Aussagen darüber, was die Quellen hergeben, sind hier Vollständigkeitsbefunde, keine Quellenprüfung.

## Anlass

Das Prüfprotokoll führt für 7.2 als neuesten Strukturtag `pr-182` vom 23.12.2026 (Umfang fünf Abschnitte, Ergebnis bestanden). Danach wurde der Text am 25.12.2026 im Lektorat A.4 geändert: „über 500 BRZ“ wurde zu „ab 500 BRZ“ nach Peters Regel vom 25.12.2026 (Bericht `editorial/lektorat-a4-2026-12-25.md`). Der Fingerabdruck weicht deshalb von dem der Strukturprüfung ab (`sha256:dfcf1ecb740373f2` gegen heute `sha256:b35d82f43fd9a63b`); die Sprachanalyse `run-002` bestätigt denselben Fingerabdruck wie die Schlusskorrektur `pr-207`.

Die Abschnitte des Bandes sind geschlossen (`status: approved`, `approvals.section: true`). Diese Prüfung ist eine Nachprüfung der Struktur auf der heutigen Fassung, keine Freigabe und keine Textänderung. Vier weitere Abschnitte des Bandes tragen aus demselben Grund einen veralteten Lektoratsstand (9.2, 9.3, 10.2 und 7.2 selbst; 1.1, 1.3, 2.1 und 2.3 sind zwischen 28.12.2026 und 01.01.2027 nachgezogen); 9.2, 9.3 und 10.2 sind nicht Gegenstand dieses Laufs.

## Gesamteinschätzung

Der Abschnitt führt den Leser in der Bandform durch den Ort: Rovinj als Ganzes, dann Inseln und Landmarken, Ansteuerung, Stadthafen, Marina, Ankern und zuletzt die Feuer. Die Folge trägt die Ankunft von See: erst die Marken der Zufahrt, dann die beiden Häfen, dann die Liege- und Ankermöglichkeiten. Ziel und Kurzbeschreibung werden eingelöst; jede angekündigte Angabe hat ihre Stelle. Mit 718 Wörtern ist 7.2 der längste Abschnitt des Kapitels und liegt bei 262 Prozent des Bandmedians.

Schwach sind fünf Stellen. Der Lotsenabsatz in der Ansteuerung trägt vier von fünf Sätzen als Quellenvergleich und endet mit einer Zusicherung, die im Abschnitt nicht belegt ist (b-001). Das Ankerverbot und die ausgewiesenen Ankerplätze stehen ohne Verhältnis zueinander (b-002). Zwei Behördenbezeichnungen mit überlappenden UKW-Kanälen bleiben unerklärt (b-003). Die Ansteuerung verweist für die Hafeneinfahrten auf Seekarte und „Hafenfeuer“, ohne die im selben Abschnitt verzeichneten Einfahrtsfeuer zu benennen (b-004). Für Bucht und Stadthafen fehlen Wind, Strom und Wetterschutz (b-005); Versorgung und Entgelte fehlen ganz (b-006). Dazu zwei kleine Kontinuitätspunkte: die doppelte Identifikation des Kirchturms (b-007) und der veraltete Ortsregistereintrag (b-008). Keiner dieser Punkte ist blockierend oder wesentlich.

## Ausführlichkeit (Vorprüfung)

`site/werkzeug/initialisierung/ausfuehrlichkeit.py` liegt im Buchbranch nicht vor; herangezogen ist das Werkzeug aus dem Bibliotheksstand `main` (Fassung 4c10389) auf diesem Buchstand:

- **Vorprüfung des Bandes:** 38 Abschnitte, Bandmedian 274 Wörter, 10 Abschnitte mit Hinweis (1.2, 1.4, 1.5, 3.2, 3.4, 4.2, 5.2, 9.1, 10.1, 10.4). Kapitel 7 ist nicht darunter.
- **7.2: 718 Wörter, 262 Prozent des Bandmedians 274,5.** Kein Ort unter 25 Wörtern, kein Ort oder Abschnitt überwiegend Aufzählung; die Feuerliste ist nach der Ausnahme der Prüfregel ohnehin ausgenommen.
- **Orte im Abschnitt:** Rovinj 84 Wörter, Rovinj – Inseln und Landmarken 99, Rovinj – Ansteuerung 209, Rovinj – Stadthafen 73, ACI Marina Rovinj 65, Rovinj – Ankern 116, Rovinj – Feuer 72. Alle über der Schwelle; keiner besteht nur aus einer Datenzeile.
- **Inhaltlich vorhanden:** Lage der Bucht mit ihren zwei Teilen, Inseln und Landmarken, äußere Marken der Ansteuerung und Tiefen im äußeren Buchtteil, Lotsenpflicht und Übernahmestelle, Stadthafen mit Tiefen, Funk und Anmeldung, Grenzübergangsstatus, Marina mit Platzzahl, Längen, Funk, Telefon und Schutzangabe, Ankerverbot mit Ankerplätzen und drei Flächen aus der Hafenordnung, vier Feuerkennungen mit Bauform, Höhe und Tragweite.
- **Es fehlen:** Wind, Strom und Wetterschutz für Bucht und Stadthafen (b-005); Versorgung (Wasser, Strom, Treibstoff, Werft oder Service) und Entgelte (b-006); die Benennung der Einfahrtsfeuer als Einfahrtszeichen (b-004).
- **Ergebnis: strecken.** Nicht wegen der Länge, sondern weil zwei Pflichtgruppen der Kurzregel fehlen („Wetter und See“, „Versorgung“). Zu ergänzen sind sie, soweit die Quellen tragen: NGA Pub. 131 (2025) Abschn. 20.14 und 20.7 für Wind und Strom, die Seiten der ACI Marina Rovinj (aci-marinas.com) und der Hafenverwaltung (port-rovinj.hr) für Wasser, Strom, Treibstoff und Entgelte; gibt eine Quelle nichts her, bleibt der Abschnitt an dieser Stelle knapp.

## Befunde

### Hinweise

**b-001 · 7.2, „Rovinj – Ansteuerung“, Absatz 2 („Lotsenpflichtig sind Schiffe ab 500 BRZ …“)**
Vier der fünf Sätze dieses Absatzes vergleichen Quellen statt den Ort zu beschreiben: Satz 1 stellt die Lotsenpflicht aus der Verordnung der Angabe in Pub. 131 gegenüber, Satz 3 erklärt, die Fristen für Pula und Poreč gälten für andere Häfen, Satz 4 nennt eine weitere Frist aus der Verordnung, Satz 5 stellt den Unterschied fest. Nur Satz 2 trägt eine Handlungsangabe (Lotsen aus Pula, Istra Pilot, UKW 8, Übernahmestelle mit Position). Der Schluss „und die Lotsenstation bestätigt sie auf Anfrage“ ist eine Zusicherung, die weder im Abschnitt noch im Rechercheblock einen Beleg hat; dort steht nur, dass Istra Pilot Pula die Lotsenstation ist. Die Kurzregel verlangt, das Revier direkt zu beschreiben und keine Quellenreferate zu führen; der Belegstand gehört in den Rechercheblock. Die frühere Prüfung hatte denselben Fehler als b-004 geführt; er ist am 22.12.2026 mit der Einarbeitung Q3c zurückgekehrt.
*Richtung:* die Handlung in drei Sätzen führen (wer lotsenpflichtig ist, welche Frist für Rovinj gilt, wo und auf welchem Kanal die Übernahme erfolgt) und den Quellenvergleich mit den Fristen für Pula und Poreč in den Rechercheblock verschieben; die Bestätigungsformel streichen oder belegen.
*alt:* Zwischen Verordnung und Pub. 131 bleibt für Rovinj ein Unterschied; für die Planung ist die längere Frist die sichere, und die Lotsenstation bestätigt sie auf Anfrage.
*frage:* Soll im Text nur die längere Frist (72 Stunden) stehen, oder sollen beide Fristen mit ihrer Herkunft genannt bleiben?

**b-002 · 7.2, „Rovinj – Ankern“, Absatz 1 („In der Bucht von Rovinj gilt ein Ankerverbot außer im Notfall.“)**
Der Absatz nennt zuerst ein Ankerverbot für die ganze Bucht, danach zwei Ankerplätze „für größere Schiffe“ und drei Ankerflächen aus der Hafenordnung. In welchem Verhältnis Verbot und Flächen stehen, sagt der Text nicht; der Leser muss aus „vor dem Ankern in der Seekarte und bei der Hafenbehörde bestätigen lassen“ schließen, dass er sie nicht ohne Weiteres benutzen darf. Im Band lösen vergleichbare Stellen das Verhältnis ausdrücklich auf (9.4: Ankern im Hafen Pula nur mit Genehmigung der Hafenverwaltung). Zusätzlich ist die empfohlene Stelle ungenau: Die drei Flächen stammen aus der Ordnung der Hafenverwaltung, die Bestätigung wird aber bei der Hafenbehörde gesucht. Der räumliche Geltungsbereich des Verbots ist im INITIAL-Issue #1305 als Punkt b-006 offen; die Struktur kann ihn nicht entscheiden.
*Richtung:* das Verhältnis einmal ausdrücklich benennen (Verbot außerhalb der ausgewiesenen Flächen und Reeden; Benutzung nur mit Erlaubnis) und die zuständige Stelle richtig zuordnen, sobald b-006 geklärt ist.
*alt:* In der Bucht von Rovinj gilt ein Ankerverbot außer im Notfall.
*frage:* Sollen die drei Flächen als Ausnahme vom Verbot erscheinen, oder als Plätze, die nur mit Erlaubnis der Hafenbehörde benutzt werden dürfen?

**b-003 · 7.2, „Rovinj – Stadthafen“, Absatz 1, Sätze 2 und 3**
Zwei verschiedene Stellen stehen unmittelbar hintereinander, ohne dass der Leser ihre Rolle unterscheiden kann: „Die Hafenbehörde Rovinj hört die UKW-Kanäle 10 und 16 ab (Stand 2025)“ und „Die Hafenverwaltung ruft sich ‚Rovinj Traffic‘ auf UKW 10“. Beide Angaben betreffen denselben Kanal 10, eine der beiden Behörden ist für die Anmeldung zuständig, die andere für die Ordnung, aus der die Ankerflächen stammen (b-002). Der Abschnitt verwendet danach weiter beide Bezeichnungen, ohne sie zu trennen. Die Formulierung „ruft sich … auf UKW 10“ ist zudem unklar; gemeint ist, unter welchem Namen sich die Stelle meldet.
*Richtung:* je einmal Rolle und Kanal nennen (Hafenverwaltung: Ordnung, Anmeldung als „Rovinj Traffic“ auf UKW 10; Hafenbehörde: Aufsicht, Anker- und Genehmigungsfragen) oder, wo dieselbe Stelle gemeint ist, nur eine Bezeichnung verwenden; die Formulierung berichtigen.
*alt:* Die Hafenbehörde Rovinj hört die UKW-Kanäle 10 und 16 ab (Stand 2025).
*frage:* Sind Hafenbehörde (lučka kapetanija) und Hafenverwaltung (lučka uprava) hier bewusst als zwei Stellen gemeint, mit den genannten Kanälen?

**b-004 · 7.2, „Rovinj – Ansteuerung“, Absatz 1, Schlusssatz**
Der Absatz endet mit „Die Einfahrt in die beiden Häfen nach aktueller Seekarte und den Hafenfeuern planen.“ Die Einfahrtsfeuer stehen im selben Abschnitt unter „Rovinj – Feuer“ (Južna luka: Wellenbrecherkopf Fl.R 3 s und Molenkopf Fl.G 3 s; Sjeverna luka: Kai Fl.G 3 s), werden aber nirgends als die Zeichen der Einfahrt benannt. Welches Feuer welche Zufahrt bezeichnet und in welcher Reihenfolge sie anzulaufen sind, bleibt offen; der Satz gibt dem Leser keine Handlung. In den übrigen Hafenbeschreibungen des Bandes nennt die Ansteuerung die Zeichen (5.2: „Einfahrt zwischen roter befeuerter und grüner unbefeuerter Tonne, Kurs etwa 060°“). Der Vorbehalt zur Seekarte ist berechtigt, steht aber an der Stelle der Angabe.
*Richtung:* die beiden Einfahrten mit ihren Feuerkennungen benennen (Zufahrt zum Stadthafen zwischen Wellenbrecherkopf und Molenkopf der Južna luka, Sjeverna luka am Kai) und den Seekartenvorbehalt dahinter belassen; belegen, welches Feuer welche Zufahrt markiert.
*alt:* Die Einfahrt in die beiden Häfen nach aktueller Seekarte und den Hafenfeuern planen.
*frage:* Trägt Pub. 131 (Abschn. 20.14) oder die Seekarte die Zuordnung der vier Feuer zu den beiden Einfahrten, sodass sie im Text genannt werden kann?

**b-005 · 7.2, „Rovinj“ und „Rovinj – Stadthafen“**
Wind, Strom und Wetterschutz fehlen für die Bucht und den Stadthafen. Der Stadthafen heißt „durch Wellenbrecher geschützt“, ohne zu sagen, gegen welche Winde dieser Schutz reicht und wo er endet — genau der Fall, vor dem die Kurzregel warnt („keine Schutzgarantie aus Hafenform“). Für die Bucht steht keine Angabe zur Windsituation und keine zum örtlichen Strom. Nur die Marina nennt eine Grenze („guten Schutz außer bei starkem SW-Wind“). Abschnitt 8 der Revierübersichten verlangt für „Hafen und Marina“ den Wetterschutz nach Windrichtung und für „Ankerplatz und Bucht“ den Schutz nach Windrichtung; die Kurzregel führt „Wetter und See“ unter „Fakten je Ort“.
*Richtung:* für Bucht, Stadthafen und Marina die geschützten Windrichtungen und die Grenzen des Schutzes nennen, dazu die örtliche Windsituation und den Strom; Belege in Pub. 131 (2025) Abschn. 20.14 und 20.7, bei der Hafenverwaltung und beim Betreiber. Ergänzen ist ein Schreibauftrag nach der Faktenprüfung.
*alt:* Der Stadthafen ist durch Wellenbrecher geschützt und hat Kais mit 2 bis 7 m Tiefe.
*frage:* Gibt die Quelle für die Bucht eine Aussage zu Wind und Strom her, oder bleibt es bei der Schutzangabe der Marina?

**b-006 · 7.2, „Rovinj – Stadthafen“ und „ACI Marina Rovinj“**
Versorgung und Entgelte fehlen. Weder beim Stadthafen noch bei der Marina stehen Wasser, Strom, Treibstoff, Werft oder Service, und keine der beiden Stellen nennt ein Entgelt oder den Hinweis, wo es erhoben wird (Hafenverwaltung, Marina, Gemeinde). Die Kurzregel zählt „Versorgung (nur Belegtes; ‚Marina‘ heißt nicht Wasser und Treibstoff)“ und „Preise und Kontakte mit Stand“ zu den Fakten je Ort; Abschnitt 8 nennt Versorgung, Zuständigkeit und Formalitäten als übliche Inhalte einer Hafenbeschreibung. Im Band führen andere Abschnitte diese Angaben mit Abrufdatum (1.3: Wasser und Strom an den Bojen der Lega Navale; 9.4: 19 Stege mit Strom und Wasser bei der Marina Veruda).
*Richtung:* Wasser, Strom, Treibstoff und Service nur mit Beleg ergänzen (aci-marinas.com für die Marina, port-rovinj.hr für den Stadthafen) und den Stand nennen; Entgelte und ihre Erhebung nur, wenn eine amtliche oder Betreiberquelle sie trägt. Ohne Beleg bleibt die Lücke offen und wird als solche gekennzeichnet.
*frage:* Sollen Versorgung und Entgelte in 7.2 ergänzt werden, oder bleibt der Abschnitt hier knapp, bis der Betreiber antwortet?

**b-007 · 7.2, „Rovinj – Ankern“, Absatz 1 („etwa 300 m NNW des spitzen Kirchturms nahe Rt Sveta Eufemija“)**
Der Kirchturm wird zweimal mit derselben vollständigen Ortsangabe eingeführt: in „Inseln und Landmarken“ („der spitze Kirchturm nahe Rt Sveta Eufemija“) und im Ankerabsatz. Beim zweiten Mal genügt der Kirchturm als Bezug; die Wiederholung der vollständigen Kennzeichnung macht den Satz länger, ohne etwas hinzuzufügen.
*Richtung:* beim zweiten Mal kurz auf den bereits eingeführten Kirchturm verweisen.
*alt:* etwa 300 m NNW des spitzen Kirchturms nahe Rt Sveta Eufemija
*frage:* Bleibt die vollständige Ortsangabe beim Ankerplatz bewusst stehen, weil sie die einzige Peilhilfe dort ist?

**b-008 · 7.2, Ortsregister `story/places.yml`, Eintrag `pl-rovinj`**
Der Eintrag nennt in `short` „Im Band als Ort und Hafen im Abschnitt 7.1 behandelt“, während der Ort in 7.2 (Luka Rovinj) behandelt wird; 7.1 ist der Limski kanal. Die Liste `sections` mit 7.1, 7.2 und 7.3 ist dagegen richtig, weil Rovinj in 7.1 und 7.3 nur genannt wird. Die Position (45,08333 / 13,63333, Punktzweck Übersichtspunkt, Genauigkeit 1 sm) passt zum Lagesatz im Manuskript.
*Richtung:* `short` auf 7.2 setzen und den Eintrag in einem Schreibauftrag mitziehen; die Positionsangabe bleibt unverändert.
*frage:* Bleibt die Position als gerundeter Übersichtspunkt ohne neuen externen Abgleich stehen?

### Befunde außerhalb des Prüfumfangs

- Zwei weitere Ortsregistereinträge zeigen dieselbe Art Abweichung zwischen `short` und `sections`: `pl-aci-marina-pula` und `pl-marina-polesana` nennen 9.4, ihre `sections` führen 9.3. Sie gehören zu Kapitel 9 und sind nicht Teil dieses Laufs; ein eigener Registerdurchgang kann sie mitnehmen.

### Geprüft ohne Befund

- **Ziel und Kurzbeschreibung:** jeder angekündigte Punkt (Lage der Bucht, Inseln und Landmarken, Ansteuerung mit Lotsenübernahme, Stadthafen, Marina, Ankern, Feuer) hat seine Stelle im Manuskript. Dass die Kurzbeschreibung „die Feuer der beiden Häfen“ nennt und die Feuerliste zusätzlich Rt Sveta Eufemija führt, ist keine Lücke: die Liste ist mit „Rovinj – Feuer“ überschrieben.
- **Ortsfolge und Anschluss:** Rovinj, dann die Küste südlich bis Rt Barbariga (7.3); die Querverweise 7.2 → 7.3 (Hrid Sveti Ivan na Pučini) und 7.3 → 7.2 (Rt Montauro) stimmen. Die Einführung von Rt Montauro in 7.2 und von Rt Korente in 7.3 folgt der Reihenfolge, die die frühere Prüfung b-006 am 09.12.2026 festgelegt hat.
- **Bildstellen:** Der Lageplan steht beim Ort (zeigt Rovinj und die Küste bis zum Limski kanal), die Küstenansicht am Ende der Ansteuerung, deren Peilung sie trägt. Beide Bilder sind im Bildordner von 7.2, ihre Metadaten nennen `section_id: sec-07-02-luka-rovinj`, Status `approved`, Herkunft und Lizenz. Keine Bildfreigabe berührt.
- **Feuerform:** `Fl.W 4 s, 19 m, 7 sm`, `Fl.R 3 s, 7 m, 3 sm`, `Fl.G 3 s, 7 m, 4 sm`, `Fl.G 3 s, 7 m, 3 sm` — alle in der Zielform der Prüfliste, mit Bauform und Stand („Kennungen nach Stand November 2025“).
- **Vorbehalte im Lesetext:** „Gastplätze vor dem Einlaufen bei der Marina erfragen“ und „vor dem Ankern in der Seekarte und bei der Hafenbehörde bestätigen lassen“ sind Leseraussagen, keine Bearbeitungsvermerke; der Rechercheblock trägt den Belegstand.
- **Positionen im Text:** 45°05'N, 13°38'E entspricht `pl-rovinj`; die Übernahmestelle 45°05,2'N, 13°37,5'E steht mit Herkunft (Hafenordnung Art. 95) und ist nicht als Hafenposition ausgegeben.
- **„ab 500 BRZ“:** Die Form ist seit dem 25.12.2026 Bandregel (Peters Regel, Lektorat A.4) und kein Befund. Der Rechercheblock führt dazu noch die ältere Begründung mit „über 500 BRZ“; er wird beim nächsten Faktenlauf nachgezogen.
- **KI-typische Muster:** Sprachanalyse `run-002` über Kapitel 7 ohne Treffer in `templates/qa/ki-muster.yml`, auch im Schlusssatz („Kennungen nach Stand November 2025.“). Die gemeldeten Wortwiederholungen betreffen Eigennamen (Sveta, Eufemija), Fachwörter der Feuerliste (Galerie, Säule) und Funktionswörter; „Stunden“ dreimal im Lotsenabsatz ist der in b-001 beschriebene Quellenvergleich.
- **Kurze und lange Orte:** kein Ort unter 25 Wörtern; der kürzeste (ACI Marina Rovinj, 65 Wörter) trägt einen Fließtext-Absatz mit Lage, Platzzahl, Längen, Funk, Telefon, Schutzangabe und Vorbehalt.

## Bewertung (feste Skala, #339)

| Kriterium | Wert | Begründung |
|---|---|---|
| Erzählstimme | 4 | Durchgehend sachliches Präsens und nautische Fachsprache; der Quellenvergleich in b-001 weicht vom Ton ab, nicht die Stimme. |
| Kontinuität/Buchgedächtnis | 3 | Zwei Behördenbezeichnungen ohne Rollentrennung (b-003), doppelte Identifikation des Kirchturms (b-007), veralteter Registereintrag (b-008); Lage- und Positionsangaben stimmen mit `story/places.yml` überein. |
| Figurenwissen | 4 | Sachbuch; ersatzweise geprüft, keine Perspektiv- oder Wissensprobleme. |
| Tempo/Spannung | 3 | Ansteuerung endet mit einem Planungshinweis ohne Handlung (b-004), der Lotsenabsatz trägt einen Quellenvergleich (b-001), Verbot und Ankerflächen bleiben unverbunden (b-002). |
| Sprache | 4 | Sauber, keine KI-Muster; die Formulierung „ruft sich … auf UKW 10“ ist in b-003 vermerkt. |

Alle Kriterien mindestens 3; keine Überarbeitungsrunde nötig. Die Ausführlichkeit ist nach Abschnitt 8 gesondert beurteilt und mit „strecken“ bewertet (b-005, b-006).

## Ergebnis

**bestanden mit Hinweisen.** Acht offene Hinweise geringen Gewichts (b-001 bis b-008), alle Autorenentscheidungen; kein blockierender oder wesentlicher Befund. Die Ausführlichkeit ist zu strecken: Wind, Strom und Wetterschutz für Bucht und Stadthafen sowie Versorgung und Entgelte fehlen (b-005, b-006). Der Abschnitt erfüllt Ziel und Kurzbeschreibung.

## Grenzen

- Keine Fakten-, Zahlen-, Positions- oder Quellenprüfung; sie gehört in INITIAL #1305, dort ist der Geltungsbereich des Ankerverbots als b-006 offen (siehe b-002).
- Keine Sprach- und Schlusskorrektur; die Bewertung „Sprache“ stützt sich auf das Lesen und die Musterprüfung `run-002`.
- Geprüft ist allein Abschnitt 7.2. Der veraltete Lektoratsstand der Abschnitte 9.2, 9.3 und 10.2 bleibt offen.
- Ob Pub. 131 für Wind und Strom in der Bucht etwas hergibt (b-005), ob die ACI Marina Rovinj Versorgung und Entgelte veröffentlicht (b-006) und ob die Quelle die Zuordnung der Einfahrtsfeuer trägt (b-004), ist hier nicht geprüft, sondern als Vollständigkeitsbefund geführt.

## Korrekturen und Freigaben

Keine Korrekturen beauftragt oder ausgeführt; kein Manuskripttext, keine Position, keine Quelle, keine Freigabe geändert. Der Abschnitt bleibt geschlossen. Das Umsetzen der Hinweise wäre ein eigener Schreibauftrag mit ausdrücklichem Wiederöffnen; b-001 bis b-004 hängen an Faktenfragen aus INITIAL #1305 (Lotsenfrist, Geltungsbereich des Ankerverbots, Zuständigkeit, Einfahrtsfeuer).
