# Sprachlektorat Kapitel 2 – Triest

- **Buch:** Golf von Triest, Slowenien und Westistrien (Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `e02a24b` (nach Strukturlektorat, PR #1795)
- **Prüfart:** Sprachlektorat nach `docs/LEKTORAT.md` (Sachbuch, Revierführer), mit kurzer Nachprüfung der Struktur
- **Umfang:** Manuskript der Abschnitte 2.1 bis 2.3 vollständig; Kapitel-README, Ziele, Kurzbeschreibungen und Recherche-Blöcke für den Zusammenhang gelesen
- **Referenzen:** Buchprofil `ghostwriter.yml` (`style`), `assistant.yml` (`voice`), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Hauptbranch), `templates/qa/ki-muster.yml`, Strukturbericht `editorial/kapitel-02-strukturlektorat-2026-12-09.md`, Sprachanalyse ohne KI (`scripts/analyze.py`, nur Wortwiederholungen; LanguageTool nicht verfügbar)
- **Nicht geprüft:** Faktenrichtigkeit (INITIAL-Issue #1305, dort u. a. b-003 Kanalquerung), Schlusskorrektur (eigener Lauf)
- **Datum:** 9. Dezember 2026

## Stimme

`assistant.yml` nennt als Standard-Erzählstimme der Bibliothek „dritte Person, Imperfekt“; das Buchprofil dieses Bandes (`style.tense: Präsens`) und die Portolan-Kurzregel („sachliches Präsens“) sind spezifischer, und der ganze Band steht im Präsens. Geprüft wurde deshalb gegen Präsens, keine direkte Leseransprache, Handlungsempfehlungen knapp und unpersönlich. Kapitel 2 hält das ein; ein „man“ in 2.2 ist behoben (b-006).

## Nachprüfung der Struktur

Das Strukturlektorat hat ein anderer Thread geprüft, überarbeitet und wiederholt. Hier kurz unabhängig gegengeprüft:

- **Marina San Giusto, Bacino Sacchetta, Hafenbehörde in 2.2:** stehen als eigene Orte nach dem Hafenüberblick `### Triest`. Stimmt.
- **Lageplan:** am Anfang von 2.1 nach einem Einleitungssatz. Stimmt.
- **Leitung Duino–Triest in 2.1:** Warnsatz mit „(siehe 1.6)“ unter dem Thema am Ende von 2.1; 2.2 verweist nur. Stimmt.
- **Überschriftenebenen 2.2:** `### Triest`, Themen als `####`. Stimmt.
- **Recherchevermerke im Lesetext:** drei Reste, im Sprachlektorat behoben: „Die aktuelle Betreiberzuordnung ist nicht unabhängig bestätigt“ in 2.3 (kein Betreiber im Text genannt; in den Recherche-Block verschoben, b-015), „Liegeplätze für Gastyachten sind hier nicht belegt“ in 2.3 (b-014) und das Quellenreferat „ist … beschrieben“ in 2.2 (b-007).
- **Abweichung:** Der Hinweis zu Kapazitäten, Längen, Tiefen und Marina-Funkkanälen stand nach dem Umbau unter „Triest – Hafenbehörde“ statt bei den Liegeplätzen. Ans Ende der Liegeplätze verschoben (b-012).

Ergebnis: Das Strukturergebnis **bestanden** hält; die Abweichung war eine Folge des Umbaus, kein Gliederungsfehler.

## Gesamteinschätzung

Knapper, sachlicher Hafenhandbuch-Ton, Fachbegriffe sicher, Zeitstände an den veränderlichen Angaben. Die Schwächen lagen in einigen Quellenreferaten und belehrenden Formeln („sind … angegeben“, „dürfen … nicht verwendet werden“, „Die Küstenbeschreibung und der Lageplan geben keine Freigabe“), zwei schwer lesbaren Satzbauten (Hafenteile in 2.2, Position Muggia in 2.3), einem falschen Relativbezug (Faro della Vittoria) und einer dreifachen Wiederholung der Klärungspflicht in 2.2. Erhalten bleiben sollten die kurzen Datenzeilen der Liegeplätze, die Trennung von Lotsen-, Operations- und VTS-Kanal und die ausdrücklichen Prüfgrenzen.

## Befunde und Umsetzung

| ID | Abschnitt | Schweregrad | Art | Befund | Umsetzung |
|---|---|---|---|---|---|
| b-001 | 2.1 | gering | sprache | „Vor dem Ort … Vor dem Hafen“, „mit 200 m Liegeplätzen“ | „Der Ort hat einen kleinen … Hafen mit Liegeplätzen auf 200 m Länge“ |
| b-002 | 2.1 | gering | wiederholung | „auffällig“ zweimal im Absatz | „Auf der Landspitze Miramare steht das weithin sichtbare Schloss.“ |
| b-003 | 2.1 | gering | sprache | Überschrift „Leitungen“, beschrieben ist eine | „Wasserleitung, Wasserungs- und Schutzgebiete“ |
| b-004 | 2.1 | wesentlich | sprache | Selbstbezug „Die Küstenbeschreibung und der Lageplan geben keine Freigabe …“ | „Ihre Grenzen und die örtlichen Regeln für Einfahren und Ankern sind vor der Fahrt gesondert zu prüfen; Küstenbeschreibung und Lageplan ersetzen das nicht.“ |
| b-005 | 2.2 | wesentlich | satzbau | Aufzählung der Hafenteile durch eingeschobenen Relativsatz unterbrochen; „abgesetzte Wellenbrecher“ | Nutzung des Porto Doganale als eigener Satz; „vorgelagerte Wellenbrecher“ |
| b-006 | 2.2 | gering | sprache | „bis man nahe heran ist“ | „oft bis auf kurze Entfernung“ |
| b-007 | 2.2 | wesentlich | sprache | Quellenreferat „ist eine vorherige Abstimmung … beschrieben“, Stand nur „(2025)“ | „Das Queren des Canale Nord ist vorher mit der Lotsenstation abzustimmen; andernfalls muss ein Lotse an Bord sein (Stand 2025).“ |
| b-008 | 2.2 | gering | wiederholung | „Die aktuelle örtliche Anweisung … bleibt gesondert zu klären“ doppelt zu Freigabe vor Ort und Schlusshinweis; „Beschreibungsstand“ | Satz gestrichen; „(Stand 2025)“ |
| b-009 | 2.2 | wesentlich | satzbau | „Im Winter und Spätherbst weht die Bora … am stärksten in der Nähe des Hafens“ | „Die Bora weht vor allem im Spätherbst und Winter; im Golf von Triest ist sie in Hafennähe am stärksten.“ |
| b-010 | 2.2 | wesentlich | sprache | „sind … angegeben“, „dürfen … nicht verwendet werden“ | „Die Hochwasserhöhe liegt bei Springzeit um 0,6 m, bei Nippzeit um 0,5 m. Ohne gesicherten Bezugsstand sind diese Werte weder Tidenhub noch verfügbare Wassertiefe.“ |
| b-011 | 2.2 | gering | sprache | „(Beschreibungsstand 2025)“, sonst im Band „Stand“ | „(Stand 2025)“ |
| b-012 | 2.2 | wesentlich | aufbau | Liegeplatz-Hinweis unter „Triest – Hafenbehörde“ | ans Ende der Liegeplätze nach Bacino Sacchetta, mit Bezug auf beide; „größte Längen“ statt „Maximallängen“ |
| b-013 | 2.3 | gering | sprache | „Ankergebiet“ und „Tankerankerplatz“ für dasselbe; Merksatz am Absatzende | „…liegt ein Ankergebiet für Tanker; für Yachten ist es nicht ausgewiesen.“ |
| b-014 | 2.3 | wesentlich | satzbau | Position als angehängte Ergänzung; „nicht belegt“ (Recherchesprache, doppeldeutig) | „Ein Punkt vor der Einfahrt liegt etwa auf … Ob der Hafen Liegeplätze für Gastyachten hat, ist nicht bekannt.“ |
| b-015 | 2.3 | wesentlich | sprache | „Die aktuelle Betreiberzuordnung ist nicht unabhängig bestätigt“ ohne Bezug im Lesetext | gestrichen, Vermerk im Recherche-Block von 2.3 |
| b-016 | 2.3 | gering | sprache | „Kapazität, Maximallänge“ | „Platzzahl, größte Länge“ |
| b-017 | 2.2 | gering | satzbau | „…0,5 sm nördlich des Hafens, der ein Leuchtfeuer trägt“: Bezug auf den Hafen | Lageangabe vor die Apposition gestellt |
| b-018 | 2.3 | gering | wiederholung | viermal „liegt“ im Absatz | „Im Inneren hat der Ölterminal SIOT … zwei Anleger“ |
| b-019 | 2.3 | gering | satzbau | Satzanfang mit Ziffer (Folge von b-013) | „Ein Wasserungsgebiet für Löschflugzeuge liegt 1 sm westlich der Punta Sottile.“ |
| b-020 | 2.1 | gering | wiederholung | „kleiner Hafen … vor allem für Sportboote“ dreimal | belassen: gleichförmige Datenzeile je Ort |

Inhalt und Fakten blieben erhalten. b-007 formuliert die Kanalquerung jetzt direkt statt als Quellenreferat; der Faktenstand dazu bleibt im INITIAL-Issue #1305 (b-003) offen. Die Zahl „rund 226 Plätze“ (2.2) ist nicht geglättet, weil „rund“ die Unsicherheit ausdrückt.

## Ergebnis

**Bestanden** für 2.1, 2.2 und 2.3 nach Umsetzung. 19 Befunde umgesetzt (8 wesentlich), 1 bewusst belassen, 0 offen.

Alle geänderten Sätze wurden mit ihren Nachbarsätzen neu gelesen (Zeitform, Bezüge, Echos); daraus kamen b-017 bis b-019. Die Nachprüfung ist nicht unabhängig (derselbe Thread). Die Abschnitte 2.1 bis 2.3 wurden für die Umsetzung geöffnet (Freigabe Peter, 09.12.2026) und bleiben offen, bis Struktur, Sprache und Schlusskorrektur bestanden sind; das Schließen macht Peter. Das Ergebnis gilt nur für das Sprachlektorat dieser Fassung, nicht für Schlusskorrektur oder Faktenabgleich.
