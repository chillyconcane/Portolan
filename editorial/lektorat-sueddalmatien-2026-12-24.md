# Lektorat Süddalmatien (Band 6) – Struktur, Sprache, Schlusskorrektur

- **Buch:** Süddalmatien, Buchbranch `buch/test-sueddalmatien`
- **Datum:** 24.12.2026
- **Prüfarten:** Strukturlektorat (mit Ausführlichkeit), Sprachlektorat, Schlusskorrektur; dazu Schlusslektorat der Bandbeschreibung
- **Umfang:** alle 26 Abschnitte der Kapitel 1 bis 7, jeweils das vollständige Manuskript; Kapitelzusammenhang und Querverweise
- **Auftrag:** NACHARBEIT #1633, Lektorat je Abschnitt (Peter, 24.12.2026); Stufe gering, Vorgehen wie Norddalmatien (#1631)
- **Gelesene Referenzen:** `docs/LEKTORAT.md`, `templates/qa/ki-muster.yml`, `templates/qa/feuerkennungen.yml`, Stilvorgaben `ghostwriter.yml` (sachlich, Präsens, keine Ich-Perspektive, keine Werbeformeln, keine Anekdoten); Vorprüfung Ausführlichkeit (Projektordner); für die Ausführlichkeit gezielt NGA Pub. 132, 17. Aufl. 2026, Sektor 10 (Auszug im Projektordner `quellen-extrakt/pub132-2026.json`, Abschnitte 10.2 bis 10.15); Stand der Befunde aus `editorial/initialisierung-sueddalmatien-2026-12-08.yml`
- **Nicht geprüft:** Faktenabgleich über die Gegenprobe an Pub. 132 hinaus (gehört in INITIAL #1309), Betreiberdaten der Marinas, Drucklayout, Seitenumbrüche
- **Stufe:** gering (Sonnet)

## Gesamteinschätzung

Der Band ist sachlich, knapp und nach Orten gegliedert; die Stimme passt zur Vorgabe (Präsens, unpersönlich, knappe Imperative). Quellenreferate im Lesetext stehen nur dort, wo sie einen Widerspruch oder eine offene Rechtslage tragen („Das Seehandbuch verzeichnet … ein Fahrverbot; eine geltende kroatische Rechtsgrundlage ist hier nicht belegt“). Das ist gewollt und bleibt. Keine KI-Muster nach der Liste: kein ankündigender Schluss, keine Zusammenfassungsformel, keine Floskeln. Zwei Adjektiv-Dreierreihen (5.1, 5.4, 5.5) sind aufgelöst. Die Feuerkennungen stehen bis auf eine Stelle (7.4) ohne Kennung im Text und sind damit nicht uneinheitlich; 7.4 ist angeglichen.

Kein Abschnitt fällt bei der Ausführlichkeit durch. Die kurzen Abschnitte (1.2, 2.1, 2.3, 3.3, 4.3, 5.4, 7.2, 7.3) geben Pub. 132 vollständig wieder; mehr hergeben könnten nur Betreiberquellen der Marinas, und die stehen als b-001 offen im INITIAL-Issue. Eine Strukturlücke gab es in 6.2: Pomena wird in 6.1 als einer von zwei erlaubten Plätzen im Nationalpark genannt, war aber nirgends beschrieben; ergänzt nach dem Befund b-007 (np-mljet.hr, 24.12.2026).

## Ausgeführte Korrekturen

- 1.2: Position von Vela Luka (42°57,5'N, 17°08,5'E) und Hafenbehörde (UKW 10 und 16) ergänzt, beides aus Pub. 132 (2026), Abschn. 10.8.
- 1.3: „der Weg in der Mitte“ → „die mittlere Route“ (Bezug war unklar).
- 2.1: „die ebenfalls ein Leuchtfeuer trägt“ hatte keinen Bezug (das erste Feuer folgt erst im nächsten Absatz); Satz umgestellt, Rt Osičac trägt ein Leuchtfeuer (Pub. 113, Nr. 13828). Syntax „Zwei … Bergketten … bilden sie“ → „Sie besteht aus zwei … Bergketten“.
- 2.2: „BRZ“ bei der ersten Nennung im Band erklärt (Bruttoraumzahl).
- 4.2: „Badegebiet“ → „Erholungsgebiet“ (Pub. 132: „resort area“). Satz zu Polače klarer: Der Kai dient Neum, die Stadt liegt 0,5 sm landeinwärts; Quellenreferat „Nach dem Seehandbuch“ und die Wortdopplung „der der“ entfernt.
- 5.1: „felsig, steil und klippenreich“ → „felsig und steil, mit vielen Klippen“.
- 5.4: „breit, tief und frei von Gefahren“ → „breit und tief und frei von Gefahren“.
- 5.5: „teils bewaldet, klippig und steil“ → „klippig und steil und teils bewaldet“; „(Abgleich 15.12.2026)“ → „(Stand 15.12.2026)“, weil „Abgleich“ ein Arbeitsvermerk ist.
- 6.2: neuer Abschnitt „Pomena“ (zwei Sätze) vor Polače.
- 7.4: Feuerkennung `Fl R 5s` → `Fl.R 5 s`; Quellenangabe „Pub. 113, Nov. 2025, Nr. 14020 …“ aus dem Lesetext genommen (Beleg bleibt in `research/feuerabgleich-2026-12-08.yml`).
- Bandbeschreibung (`project.description`): ohne interne Begriffe („interner Belegführung“, „Prüfgrenzen“) und mit 525 Zeichen als ganze Sätze neu gefasst (vorher 295, unter der Mindestlänge).

## Hinweise (keine Blockade, Entscheidung beim Autor)

- **H-01 (1.4):** „am Westende des Pelješki kanal“ stimmt nicht zu Pub. 132 (Kanal zwischen Korčula und dem Westende von Pelješac, engste Stelle bei der Stadt); Lage gegen die Seekarte prüfen.
- **H-02 (3.3):** „5 kn an Schiffen, Anlagen und Orten“ ist unklar (in der Nähe von?). Die Rogotin-Brücke hat drei Höhenangaben (16 m, 14 m unter dem Bogen, 11 m an den Pfeilern); Zuordnung klarer fassen, Quelle prüfen. Pub. 132 nennt die Brücke nicht.
- **H-03 (3.2):** „Springtidenhub etwa 0,4 m“: Pub. 132 gibt MHWS 0,4 m über Kartennull; der Hub (MHWS minus MLWS) wäre 0,3 m.
- **H-04 (3.2 und 3.3):** 3.2 sagt, Meldungen für Sportboote seien „hier nicht belegt“; 3.3 nennt die Meldepflicht nach NN 52/2025, Art. 68, für die Neretva. Beide Aussagen betreffen verschiedene Gebiete, ein Verweis würde Missverständnis vermeiden.
- **H-05 (4.2):** „Nach Revierkenntnis des Autors“ (zweimal) ist in einem sachlichen Handbuch ungewöhnlich; Alternative: „Nach Auskunft vor Ort“ mit Stand, oder Streichen, wenn nicht nachprüfbar.
- **H-06 (5.2):** Pasadur wird ohne Lage eingeführt. „Haupthafen der Insel“ für Velji Lago ist in Pub. 132 nicht belegt (dort nur Ankerplatz für mittelgroße Schiffe); Lastovo-Ort fehlt im Band.
- **H-07 (5.5):** „Ein Hafen für Yachten ist auf Palagruža nicht beschrieben“ lässt offen, ob es keinen gibt oder keinen Beleg.
- **H-08 (7.4):** Lage der Orte prüfen: Šipanska Luka steht an der Nordwestseite, Suđurađ an der Südostseite, der Ankerplatz bei Mišnjak (dicht vor der Nordwestspitze) steht aber im Absatz zu Suđurađ. Die Zuordnung der Seiten wirkt vertauscht; gegen die Seekarte prüfen.
- **H-09 (2.3, 6.2, 7.1):** Rohrleitung und Seekabel im Mljetski kanal und zwischen den Elaphiten stehen dreimal fast wörtlich; ein Verweis statt Wiederholung genügt.
- **H-10 (4.1):** Verweis „siehe Grundlagenband, Gezeiten und Wasserstand“ läuft nach b-018 ins Leere.
- **H-11 (2.1):** Rt Osičac und Uvala Luka (Lovište) tragen Feuer, aber ohne Kennung im Text; Ergänzung nach Pub. 113 (Rt Osičac Nr. 13828 Fl.W 3 s, Uvala Luka Fl.R 3 s) ist möglich, aber nicht nötig.

Betreiberdaten (Lumbarda, Vela Luka, Orebić, Lovište, Trpanj, Lastovo, Mljet, Šipan) bleiben unter b-001 offen.

## Ergebnis je Abschnitt

S = Strukturlektorat mit Ausführlichkeit, L = Sprachlektorat, K = Schlusskorrektur. „bestanden“ gilt für die Fassung nach den Korrekturen oben. „Geschlossen“ heißt: alle drei Prüfarten bestanden und kein offener Befund im INITIAL-Issue #1309 für den Abschnitt und kein Hinweis, der eine Rückfrage an den Autor enthält (Regel vom 23.12.2026). Hinweise ohne Rückfrage (reine Stilvorschläge) halten einen Abschnitt nicht offen.

| Abschnitt | S | Ausführlichkeit | L | K | Abschnitt |
|---|---|---|---|---|---|
| 1.1 Überblick | bestanden | ausreichend | bestanden | bestanden | offen (b-011, b-013, b-018) |
| 1.2 Vela Luka | bestanden | knapp, Pub. 132 ausgeschöpft (10.8) | bestanden | bestanden | offen (b-001) |
| 1.3 Korčulanski kanal | bestanden | ausreichend (10.12 vollständig) | bestanden | bestanden | geschlossen |
| 1.4 Korčula-Stadt und Lumbarda | bestanden | ausreichend; Lumbarda knapp | bestanden mit Hinweis H-01 | bestanden | offen (b-001, b-012, b-015) |
| 2.1 Überblick, Lovište und Trpanj | bestanden | knapp, Pub. 132 ausgeschöpft (10.4) | bestanden | bestanden | offen (b-001) |
| 2.2 Pelješki kanal und Orebić | bestanden | ausreichend; Orebić knapp | bestanden | bestanden | offen (b-001) |
| 2.3 Südwestküste am Mljetski kanal | bestanden | knapp, Pub. 132 ausgeschöpft (10.5) | bestanden mit Hinweis H-09 | bestanden | bereits geschlossen, unverändert |
| 3.1 Neretvanski kanal | bestanden | ausreichend | bestanden | bestanden | bereits geschlossen, unverändert |
| 3.2 Ploče | bestanden | ausreichend (10.13) | bestanden mit Hinweisen H-03, H-04 | bestanden | offen (Hinweise H-03, H-04) |
| 3.3 Neretva | bestanden | knapp, Pub. 132 ausgeschöpft (10.13) | bestanden mit Hinweis H-02 | bestanden | offen (Hinweis H-02) |
| 4.1 Malo more und Kanal Malog Stona | bestanden | ausreichend | bestanden mit Hinweis H-10 | bestanden | offen (Verweis, b-018) |
| 4.2 Neum | bestanden | ausreichend (Aufzählung der Quellenwidersprüche zulässig) | bestanden mit Hinweis H-05 | bestanden | offen (b-005) |
| 4.3 Stonski kanal und Ston | bestanden | knapp, Pub. 132 ausgeschöpft (10.4) | bestanden | bestanden | offen (b-003) |
| 5.1 Überblick | bestanden | ausreichend für einen Überblick | bestanden | bestanden | geschlossen |
| 5.2 Skrivena Luka, Velji Lago und Zaklopatica | bestanden | knapp (Zaklopatica nur Revierportale) | bestanden mit Hinweis H-06 | bestanden | offen (b-001, H-06) |
| 5.3 Gefahren um Lastovo | bestanden | ausreichend (Gefahrenliste zulässig) | bestanden | bestanden | geschlossen |
| 5.4 Lastovski kanal | bestanden | knapp, Pub. 132 ausgeschöpft (10.7) | bestanden | bestanden | geschlossen |
| 5.5 Sušac und Palagruža | bestanden | ausreichend | bestanden mit Hinweis H-07 | bestanden | offen (Hinweis H-07) |
| 6.1 Überblick | bestanden | ausreichend | bestanden | bestanden | geschlossen |
| 6.2 Mljetski kanal und Häfen der Nordküste | bestanden (nach Ergänzung Pomena) | knapp (Okuklje) | bestanden mit Hinweis H-09 | bestanden | offen (b-001) |
| 7.1 Überblick | bestanden | ausreichend für einen Überblick | bestanden mit Hinweis H-09 | bestanden | bereits geschlossen, unverändert |
| 7.2 Koločep und Koločepska vrata | bestanden | knapp, Pub. 132 ausgeschöpft (10.2) | bestanden | bestanden | geschlossen |
| 7.3 Lopud | bestanden | knapp, Pub. 132 ausgeschöpft (10.2) | bestanden | bestanden | geschlossen |
| 7.4 Šipan | bestanden | ausreichend | bestanden mit Hinweis H-08 | bestanden | offen (b-004, b-001, H-08) |
| 7.5 Sveti Andrija, Jakljan und Olipa | bestanden | ausreichend (Liste zulässig) | bestanden | bestanden | bereits geschlossen, unverändert |
| 7.6 Koločepski kanal und Slano | bestanden | ausreichend | bestanden | bestanden | geschlossen |
| Bandbeschreibung | bestanden | – | – | – | – |

Geschlossen mit dieser Prüfung: 1.3, 5.1, 5.3, 5.4, 6.1, 7.2, 7.3, 7.6 (acht Abschnitte, Freigabeeinträge in `approvals.yml`). Offen mit Grund: 1.1, 1.2, 1.4, 2.1, 2.2, 3.2, 3.3, 4.1, 4.2, 4.3, 5.2, 5.5, 6.2, 7.4. Die vier schon geschlossenen Abschnitte 2.3, 3.1, 7.1, 7.5 sind nicht verändert worden.
