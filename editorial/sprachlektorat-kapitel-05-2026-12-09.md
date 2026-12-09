# Sprachlektorat Kapitel 5 – Umag und Novigrad

- **Buch:** Golf von Triest, Slowenien und Westistrien (Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `13f05c7` (nach Strukturlektorat, PR #1792 und #1799)
- **Prüfart:** Sprachlektorat nach `docs/LEKTORAT.md` (Sachbuch, Revierführer), mit kurzer Nachprüfung der Struktur
- **Umfang:** Manuskript der Abschnitte 5.1 bis 5.5 vollständig; Recherche-Blöcke und Kapitel-README nur für den Zusammenhang gelesen
- **Referenzen:** Buchprofil `ghostwriter.yml` (`style`), `assistant.yml` (`voice`), `research/portolan-regionale-revierbaende-regeln.md`, `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Hauptbranch), `templates/qa/ki-muster.yml`, Strukturbericht `editorial/strukturlektorat-kapitel-05-2026-12-09.md`
- **Nicht geprüft:** Faktenrichtigkeit (INITIAL-Issue #1305), Schlusskorrektur (eigener Lauf)
- **Datum:** 9. Dezember 2026

## Stimme

`assistant.yml` nennt als Standard-Erzählstimme der Bibliothek „dritte Person, Imperfekt“, das Buchprofil dieses Bandes (`style.tense`) und die Portolan-Regeln „sachliches Präsens“. Das Buchprofil ist die spezifischere Vorgabe, die Revierregeln gelten für alle Revierbände, und alle Kapitel des Bandes stehen im Präsens. Geprüft wurde deshalb gegen Präsens, unpersönliche Handlungsempfehlungen, keine Leseransprache. Kapitel 5 hält das durchgehend ein; kein Befund.

## Nachprüfung der Struktur

Das Strukturlektorat hat derselbe Thread geprüft, überarbeitet und wiederholt. Kurz gegengeprüft:

- **Marinas bei den Orten:** ACI Marina Umag steht unter 5.2, Marina Nautica unter 5.4; 5.5 verweist nur mit einem Satz auf 5.4. Stimmt.
- **5.2 gegliedert:** Luka Umag (mit Funk und Lotsen), Ansteuerung, Ankern, ACI Marina Umag, Feuer. Stimmt.
- **Recherche-Sprache im Lesetext:** drei Reste, alle gering und im Sprachlektorat mit behoben (b-004, b-008, b-009): das Quellenreferat zur Höchstlänge in 5.2 („nennt die Marina …, an anderer Stelle aber“), „(2025)“ ohne „Stand“ in 5.2 und in 5.4 der Satz „ist keine ACI-Marina“ (Rest der ursprünglichen Rechercheanfrage) mit der Passivform „werden … angegeben“.
- **Themen als `### Ort – Thema`:** weicht von der Kurzregel (`####`) ab, ist aber bandweit so entschieden (Strukturbericht, b-012). Kein neuer Befund.

Ergebnis: Das Strukturergebnis **bestanden** hält; die drei Reste waren keine Gliederungsfehler.

## Gesamteinschätzung

Knapper, sachlicher Hafenhandbuch-Ton, durchgehend Präsens, Fachbegriffe sicher. Die Schwächen lagen in wenigen übersetzt wirkenden Wendungen („mit einer 1,5 sm langen Front“, „durch ein deutliches Tal“), zwei unklaren Bezügen (5.4 „Sie“, 5.5 „1,2 sm NNW“) und dem genannten Quellenreferat. Erhalten bleiben sollten die kurzen Sätze und die einheitlichen Feuerlisten.

## Befunde

| ID | Abschnitt | Schweregrad | Art | Befund | Umsetzung |
|---|---|---|---|---|---|
| b-001 | 5.1 | gering | sprache | „flach und dunkel, mit einer 1,5 sm langen Front“: „Front“ ist übersetzt, nicht idiomatisch | „ein flaches, dunkles Kap, dessen Küste sich über 1,5 sm erstreckt“ |
| b-002 | 5.1 | gering | sprache | „bis 1,3 sm hinaus“ ohne Bezugspunkt | „bis 1,3 sm seewärts“ |
| b-003 | 5.2 | gering | grammatik | „hört UKW-Kanal 10 und 16 ab (2025)“ | „hört die UKW-Kanäle 10 und 16 ab (Stand 2025)“ |
| b-004 | 5.2 | gering | sprache | „mit 24 Stunden Voranmeldung“ | „nach Anmeldung 24 Stunden im Voraus“ |
| b-005 | 5.2 | wesentlich | sprache | Quellenreferat „Für die größte Bootslänge nennt die Marina … an anderer Stelle aber 60 m“; dazu dreimal „Wer …“ im Kapitel | als Leseraussage: „Die Angaben der Marina zur größten Bootslänge sind uneinheitlich: …“; Anmeldung mit „Ankommende Yachten“, Empfehlung im Infinitiv |
| b-006 | 5.3 | gering | wiederholung | „die Küste“ zweimal in einem Satz | „von dort bis Novigrad ist sie flach“ |
| b-007 | 5.3 | gering | sprache | „Ortskundige kleine Fahrzeuge“: Fahrzeuge sind nicht ortskundig | „Kleine Fahrzeuge ankern mit Ortskenntnis“ |
| b-008 | 5.3 | gering | sprache | Feuer-Stand als Klammer, sonst im Kapitel eigene Zeile | „Kennungen nach Stand November 2025.“ als Zeile |
| b-009 | 5.4 | wesentlich | sprache | Marina-Absatz: „Sie hat 365 …“ bezieht sich grammatisch auf die ACI-Marina in Umag; „ist keine ACI-Marina“ ist Rest der Rechercheanfrage; „werden … angegeben“ referiert Quellen | Kenndaten zuerst, Tiefe mit „sollen etwa 4 m Tiefe haben“ als unbestätigt kenntlich, ACI-Verweis als letzter Satz |
| b-010 | 5.4 | gering | satzbau | „liegt auf der Halbinsel, die Rt Lameja bildet, an der Nordseite …“: eingeschobener Relativsatz | „liegt an der Nordseite der Mündungsbucht der Mirna auf der Halbinsel, die in Rt Lameja ausläuft“ |
| b-011 | 5.4 | gering | sprache | „ist vor dem dunklen Mirnatal sehr gut zu sehen“ | „hebt sich von See aus deutlich vor dem dunklen Mirnatal ab“ |
| b-012 | 5.5 | wesentlich | satzbau | „zwischen Rt Zub (6.1) und Rt Lameja, 1,2 sm NNW“: unklar, wovon NNW | „und dem 1,2 sm NNW davon gelegenen Rt Lameja“ |
| b-013 | 5.5 | gering | sprache | „mündet die Mirna durch ein deutliches Tal“ (übersetzt) | „mündet die Mirna; ihr Tal ist von See aus deutlich zu erkennen“ |
| b-014 | 5.5 | gering | satzbau | „bietet guten Ankergrund, geschützt bei …“ | „hat guten Ankergrund und ist bei … geschützt“ |
| b-015 | 5.5 | gering | sprache | „vor dem Ankern vor Ort“; Schlusssatz „Guter Haltegrund heißt nicht, dass …“ wirkt als Merksatz | „vor Ort erfragen, bevor der Anker fällt; guter Haltegrund allein ist keine Ankererlaubnis“ |
| b-016 | 5.3, 5.4 | gering | wiederholung | „kleine … kleine Fahrzeuge“ (5.3, 5.4) | belassen: Größe von Bucht bzw. Hafen und Fahrzeug sind zwei Angaben; übliche Hafenhandbuch-Form |

## Ausgeführte Korrekturen

Peter hat das Umsetzen der Hinweise und das Öffnen der Abschnitte freigegeben (09.12.2026, über den Koordinator). b-001 bis b-015 sind umgesetzt; b-016 bleibt bewusst stehen. Inhalt, Zahlen und Kennungen sind unverändert; einzige inhaltliche Nuance ist b-009 („sollen … haben“), die die vorher schon vorsichtige Tiefenangabe als nicht amtlich bestätigt kennzeichnet.

## Zweite Prüfung

Kapitel 5 nach den Korrekturen vollständig neu gelesen (5.1 bis 5.5). Bezüge eindeutig, keine Quellenreferate oder Arbeitsstände im Lesetext, Präsens durchgehend, keine KI-Muster nach `templates/qa/ki-muster.yml` (keine Schlussmoral, keine Dreierreihen, keine Ankündigungen). Die zweite Prüfung stammt vom selben Thread, der korrigiert hat; sie ist nicht unabhängig.

## Ergebnis

**Bestanden** für 5.1 bis 5.5 (Sprachlektorat dieser Fassung). Offen: 0 Hinweise. Schlusskorrektur steht aus. Kein Ergebnis zur Faktenlage; keine Freigabe durch diesen Bericht.

## Abschluss der Abschnitte

5.1 bis 5.5 sind für die Korrekturen geöffnet (`status: revision`) und bleiben offen, bis die Schlusskorrektur bestanden ist; schließen nur Peter. Danach Freigabeeinträge mit neuem Fingerabdruck in `approvals.yml`.
