# Golf von Triest, Slowenien und Westistrien – Kapitellektorat Kapitel 2 (Triest)

## 1. Auftrag, Fassung, Umfang

- **Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2), Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`
- **Geprüfte Fassung:** Commit `ea3d004ee0324e512821ec2dbf03135b44647b58` (09.12.2026), nach Struktur-, Sprachlektorat und Schlusskorrektur; alle drei Abschnitte abgeschlossen
- **Prüfart:** Lektorat auf Kapitelebene: das ganze Kapitel als Einheit, nicht je Abschnitt. Nur Diagnose, keine Textänderung.
- **Umfang:** Kapitel-README (Kurzbeschreibung, Ziel, Abschnittstabelle), `context/ch-02-triest.md`, Ziel, Kurzbeschreibung, Recherche-Block und Manuskript von 2.1, 2.2 und 2.3, Lageplan `img-02-02-triest-lageplan` (Metadaten), Einträge von Kapitel 2 in `story/places.yml`
- **Gelesene Referenzen:** `docs/LEKTORAT.md`, frühere Berichte zu Kapitel 2 (`kapitel-02-strukturlektorat-2026-12-09`, `sprachlektorat-kapitel-02-2026-12-09`, `schlusskorrektur-kapitel-02-2026-12-09`, `buchgedaechtnis-band-2-2026-12-09`), Nachbartexte 1.6 (Leitung Duino–Triest) und 3.1 (Koprski zaliv), Feuer- und Funkangaben der Kapitel 1, 3, 4, 5 und 7 zum Vergleich der Schreibweisen, INITIAL-Issue #1305

### Vorgehen

`docs/LEKTORAT.md` beschreibt keine eigene Kapitelebene. Angewandt wurden die Kriterien von Struktur- und Sprachlektorat, aber auf das Kapitel als Ganzes statt auf den einzelnen Abschnitt:

1. Reihenfolge der Abschnitte und Orte entlang der Küste
2. Doppelungen und Widersprüche zwischen den Abschnitten (Zahlen, Lagen, Entfernungen; Entfernungen gegen die Punkte im Ortsregister nachgerechnet)
3. Querverweise innerhalb des Kapitels und zu den Nachbarkapiteln
4. Roter Faden und Übergänge an den Abschnitts- und Kapitelgrenzen
5. Einheitliche Terminologie und Schreibweisen (Namen, Feuerkennungen, Funkkanäle, Stand-Angaben, Richtungen, Tiefen)
6. Vollständigkeit gegen das Kapitelprofil (README-Kurzbeschreibung und Ziel, `context/ch-02-triest.md`)
7. Metadaten, die das Kapitel als Einheit beschreiben (Abschnittstabelle, Ortsregister, Recherche-Vermerke)

Befunde früherer Berichte mit `status: erledigt` oder `entschieden` wurden nicht erneut gemeldet. Die automatische Sprachanalyse (`analyze.py`, Wortwiederholung) meldete nur Eigennamen und Ortsüberschriften; daraus entstand kein Befund, der Lauf wurde nicht gespeichert.

## 2. Gesamteinschätzung

Als Einheit trägt das Kapitel: Es folgt der Küste von Sistiana über den Hafen Triest bis Porto San Rocco, ohne Rücksprung. Jeder Ort steht einmal, die Warnungen stehen am Ort, die Querverweise 2.1 ↔ 2.2 ↔ 1.6 stimmen. Zwischen den Abschnitten gibt es keinen sachlichen Widerspruch; die Entfernungen (Sistiana–Miramare, Miramare–Barcola, Muggia–Porto San Rocco) passen im Rahmen der Rundung zu den Punkten im Ortsregister. Das Kapitelprofil ist vollständig abgedeckt: jeder Punkt der README-Kurzbeschreibung und des Kapitelziels hat seine Stelle im Text.

Offen sind zwei Dinge, die erst beim Lesen des ganzen Kapitels auffallen: Das Kapitel ist das einzige im Band ohne eine einzige Feuerkennung, und es endet bei Porto San Rocco, ohne die Kapitelgrenze Punta Sottile und die Küste bis zur slowenischen Grenze zu nennen. Dazu kommen einige kleinere Bezugs-, Begriffs- und Metadatenpunkte.

## 3. Befunde

### Thema 1: Feuer und Seezeichen

**b-001 · 2.1, 2.2, 2.3 · mittel · Einheitlichkeit/Vollständigkeit.** Im ganzen Kapitel steht keine Feuerkennung. Der Faro della Vittoria „trägt ein Leuchtfeuer“, die Einfahrt von Muggia ist „mit einem roten und einem grünen Feuer bezeichnet“, Porto San Rocco ist „rot und grün befeuert“; die Feuer von Valle Grignano, Barcola und der Hafeneinfahrten von Triest erwähnt der Text nicht, obwohl das Ortsregister sie als Bezugspunkte führt. Die Kapitel 1, 3, 4, 5 und 7 geben die Kennungen wichtiger Feuer an, meist mit „Stand November 2025“ nach Pub. 113 (etwa 3.1: „Q(9) 15s, 8 m, 8 sm (Stand November 2025)“). Der Recherche-Vermerk in 2.2 („vorhanden ist nur die Ausgabe 2011, aktuelle Kennungen sind offen“) ist überholt: Kapitel 3 arbeitet schon mit Pub. 113, Ausgabe November 2025. *Richtung:* Mindestens den Faro della Vittoria und die Einfahrtsfeuer von Triest (Porto Doganale, Sacchetta), Muggia und Porto San Rocco nach Pub. 113 (2025) nachschlagen und in der Bandform ergänzen. Das ist ein Faktenpunkt (INITIAL #1305); Textänderung in 2.2 und 2.3 erst danach, mit Öffnen der Abschnitte.

### Thema 2: Kapitelgrenze und Übergang zu Kapitel 3

**b-002 · 2.3 · mittel · Übergang/Vollständigkeit.** README, Kurzbeschreibung 2.1 und Bildunterschrift setzen die Kapitelgrenze bei der Punta Sottile. Im Lesetext erscheint die Punta Sottile nur einmal als Bezugspunkt („1 sm westlich der Punta Sottile“), ohne Lage oder Beschreibung, und sie fehlt im Ortsregister. Das Kapitel endet mit der Datenzeile Porto San Rocco. 3.1 beginnt mit dem Koprski zaliv zwischen Rt Ronco und Rt Debeli. Die Küste von der Punta Sottile bis Rt Debeli mit der Grenze zwischen Italien und Slowenien beschreibt kein Abschnitt. *Frage:* Soll 2.3 mit einem kurzen Schlussort „Punta Sottile“ enden (Lage, Bedeutung als Kapitelgrenze, Grenze zu Slowenien, Verweis auf 3.1 und 3.4), oder genügt der Lageplan von 3.1, der die Punta Sottile zeigt? *Richtung (empfohlen):* kurzer Schlussort in 2.3 nach Pub. 131 und Ortsregister-Eintrag `pl-punta-sottile`. Faktenpunkt (#1305), danach Schreibauftrag mit Öffnen von 2.3.

### Thema 3: Bezüge und Begriffe

**b-003 · 2.3 · gering · Bezug.** „Westlich der Diga Luigi Rizzo liegt ein Ankergebiet für Tanker“: Die Diga Luigi Rizzo ist im Kapitel nicht eingeführt. 2.2 spricht nur von „vorgelagerten Wellenbrechern“ und dem „nördlichen Wellenbrecher“. *Richtung:* in 2.2 bei der Hafengliederung die Wellenbrecher kurz benennen (welcher die Diga Luigi Rizzo ist, nach Pub. 131 prüfen) oder in 2.3 die Lage angeben („der südliche Wellenbrecher vor dem Porto Franco Nuovo“, falls bestätigt).

**b-004 · 2.1, 2.3 · gering · Einheitlichkeit.** Die Wasserungsgebiete für Löschflugzeuge tragen in 2.1 „(Stand 2025)“, das dritte Gebiet in 2.3 („1 sm westlich der Punta Sottile“) nicht, obwohl es aus derselben Quelle stammt. *Richtung:* in 2.3 „(Stand 2025)“ ergänzen.

**b-005 · Kapitel 2 · gering · Terminologie.** Für die Leitung Duino–Triest stehen drei Bezeichnungen: „Unterwasserleitung“ (README, Ziel und Kurzbeschreibung 2.1, `context/ch-02-triest.md`), „Wasserleitung am Grund“ (Lesetext 2.1 und 2.2, Überschrift 2.1) und „Leitung“ (1.6, Überschrift und Kurzbeschreibung). *Richtung:* Der Lesetext bleibt bei „Wasserleitung“; README, Ziel und Kurzbeschreibung 2.1 und `context/ch-02-triest.md` auf „Wasserleitung Duino–Triest“ angleichen. 1.6 bleibt unberührt (dort ist der Begriff im Text eingeführt).

### Thema 4: Metadaten des Kapitels

**b-006 · Kapitel-README · mittel · Konsistenz.** Die Abschnittstabelle zeigt 2.1 bis 2.3 als `revision`; seit dem Abschluss vom 09.12.2026 (Commit a26765e) stehen die Abschnitte auf `approved` mit `approvals.section: true`. Dieselbe Abweichung, nur umgekehrt, hatte die Schlusskorrektur (b-003) schon einmal gemeldet; der Abschluss hat die Tabelle nicht nachgezogen. Vermutlich betrifft das auch die Kapitel 4, 5, 6 und 10, die im selben Commit abgeschlossen wurden. *Richtung:* Tabelle auf `approved` setzen; das braucht kein Öffnen der Abschnitte. Bandweit beim nächsten Abschluss mitprüfen.

**b-007 · story/places.yml · gering · Konsistenz.** `pl-porto-san-rocco` sagt „Im Band als Marina im Abschnitt 2.2 behandelt“, steht aber in 2.3 (so auch `sections`). `pl-baia-di-muggia` nennt 2.2, die Bucht hat ihre Ortsüberschrift in 2.3. *Richtung:* beide Kurztexte auf 2.3 ändern; ohne Öffnen der Abschnitte möglich.

**b-008 · 2.1, 2.2, 2.3 · gering · Recherche-Vermerke.** Die Quellenabgleich-Vermerke vom 05.12.2026 sind nach den Lektoraten überholt: alle drei sagen „Der Text nennt den Stand 2011 der Vorlage“, der Lesetext nennt inzwischen „Stand 2025“; der Vermerk in 2.3 listet „5 bis 17 m, 2 bis 14 m“, die mit Marina San Giusto und Bacino Sacchetta nach 2.2 gewandert sind; zu 2.2 siehe b-001 (Pub. 113). Die Vermerke erscheinen nicht im Lesetext, führen aber bei der nächsten Nachprüfung in die Irre. *Richtung:* Vermerke beim nächsten Öffnen der Abschnitte mit einem Datumssatz nachziehen.

### Bandweiter Hinweis (nicht nur Kapitel 2)

**b-009 · Band · gering · Schreibweise.** Funkkanäle stehen im Band in zwei Formen: im Fließtext von 2.2 „UKW-Kanal 14“, „Kanal 16“, „UKW-Kanal 11“ (ebenso 1.3), in den Datenzeilen von 2.2 und 2.3 und im Fließtext von 1.6, 3.2 und 3.3 „UKW 77“, „UKW 17“. Innerhalb von Kapitel 2 folgt die Form der Textsorte, ist also nachvollziehbar. *Richtung:* bandweit eine Form festlegen (Vorschlag: „UKW 14“ wie in den meisten Kapiteln) und bei einer bandweiten Schlusskorrektur angleichen. Für Kapitel 2 allein keine Änderung nötig.

### Geprüft ohne Befund

- **Reihenfolge:** 2.1 Nordostküste → 2.2 Hafen Triest mit Liegeplätzen und Behörde → 2.3 Bucht von Muggia; Orte innerhalb der Abschnitte in Küstenfolge.
- **Doppelungen:** Die Wasserleitung steht in 2.1 als Warnung und in 2.2 nur als Verweis (so im Strukturlektorat entschieden). Canale Sud in 2.2 (Wer fährt wo) und 2.3 (Einbahnregel, Vorrang) ergänzen sich. Die Betreiberhinweise in 2.2 und 2.3 gelten verschiedenen Marinas.
- **Widersprüche:** keine. Wracktiefen, Tiefen und Entfernungen stimmen untereinander und mit dem Ortsregister überein; „Stand 2025“ einheitlich.
- **Querverweise:** „(siehe 1.6)“ in 2.1 und „(siehe 2.1 und 1.6)“ in 2.2 zeigen auf vorhandene Stellen.
- **Übergang 2.1 → 2.2 → 2.3:** Barcola „in der nordwestlichen Zufahrt nach Triest“ führt zum Hafen; „Die Baia di Muggia schließt südlich an den Hafen an“ führt in die Bucht.
- **Richtungen und Positionen:** deutsche Abkürzungen (SO, NO, OSO, WNW) durchgehend; Übersichtspunkte in ganzen Minuten, genaue Punkte mit Zehntelminuten, wie im Band.
- **Kapitelprofil:** Alle Punkte der README-Kurzbeschreibung und des Kapitelziels kommen im Text vor.

## 4. Empfohlene Reihenfolge und offene Entscheidungen

1. **Ohne Öffnen der Abschnitte:** b-006 (README-Tabelle), b-007 (Ortsregister), b-005 nur für README und `context/` (Metadaten).
2. **Faktenpunkte in #1305:** b-001 (Feuerkennungen nach Pub. 113, 2025), b-002 (Punta Sottile und Küste bis zur Grenze), b-003 (Lage der Diga Luigi Rizzo).
3. **Danach ein Schreibauftrag mit Öffnen von 2.1 bis 2.3:** b-001 bis b-005 und b-008 in einem Durchgang, anschließend Schlusskorrektur des Kapitels und wieder abschließen.
4. **Bandweit:** b-009 bei der nächsten bandweiten Schlusskorrektur.

Offene Entscheidung für Peter: b-002 (Schlussort Punta Sottile ja oder nein), dazu die Freigabe, die Abschnitte für die Textänderungen zu öffnen. Die Abschnitte bleiben bis dahin abgeschlossen.

Ausgeführte Korrekturen: keine.

## 5. Ergebnis

**Bestanden mit Hinweisen** für Kapitel 2 als Einheit (Lektorat auf Kapitelebene, eingetragen als Strukturprüfung). Kein blockierender und kein wesentlicher Befund; drei mittlere (b-001, b-002, b-006) und sechs geringe. Offene Hinweise: 9.

Das Ergebnis gilt nur für diese Fassung und diese Prüfart. Es ersetzt keinen Faktenabgleich: die Feuerkennungen (b-001) und die Küste an der Punta Sottile (b-002) sind gegen die Quellen zu prüfen, bevor etwas im Text steht.

## 6. Umsetzung ohne Öffnen der Abschnitte (09.12.2026)

Entscheidung im Projekt: jetzt nur Metadaten beheben, ohne Buchtext und ohne Öffnen der Abschnitte; alles, was den Lesetext betrifft, gebündelt nach dem Faktennachlauf.

| Befund | Umsetzung |
|---|---|
| b-006 | Abschnittstabelle in `chapters/02-triest/README.md`: 2.1 bis 2.3 auf `approved` |
| b-007 | `story/places.yml`: Kurztexte von pl-baia-di-muggia und pl-porto-san-rocco auf Abschnitt 2.3 |
| b-005 (Teil) | README-Kurzbeschreibung: „Unterwasserleitung“ → „Wasserleitung Duino–Triest“. Ziel und Kurzbeschreibung von 2.1 (im abgeschlossenen Abschnitt) und `context/ch-02-triest.md` (abgeleitete Datei) bleiben bis zum Schreibauftrag. |

Weiter offen: b-001 bis b-005 (Rest), b-008 (nach dem Faktennachlauf, mit Öffnen von 2.1 bis 2.3) und b-009 (bandweit). Offene Hinweise danach: 7.
