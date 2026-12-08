# Portolan – Bände token-sparend initialisieren

Stand: 8. Dezember 2026. Werkzeuge umgesetzt und an Band 9 Golf von Tarent erprobt (PR #1612). Ändert keine der geltenden Regeln in [Initialisierungs-PR](PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md), [Redaktionsregeln](PORTOLAN-REDAKTIONSREGELN.md) und [Rechercheanweisung](RECHERCHEANWEISUNG.md); er verteilt nur die Arbeit anders auf Skript, Sonnet und Opus.

Grundlage: Band 4 Norddalmatien (PRs #1248, #1272, #1287, #1289, #1291, INITIAL-Issue #1307) und die Quellenabgleichs-Werkzeuge in den Projektdateien (`quellenabgleich-test/werkzeuge/`, `quellenabgleich-adria/`).

## Die drei wirksamsten Maßnahmen

1. **Bandauszüge statt ganzer Quellen und Sammelberichte.** Ein Skript schneidet aus den bereits extrahierten Quellen (`pub131.json`, `pub132.json`, `pub113.json`) je Abschnitt eine kleine Datei zurecht: zugeordnete Quellabsätze mit Seite, Feuer mit Kennung und Position, Koordinaten, Warnhinweise, Bildfunde. Ablage nur im **Projektordner** (`/mnt/project-files/bandauszuege/<band>/`), nicht im öffentlichen Repo; die Original-PDFs bleiben im Drive. Ein Text-Thread liest dann 3–8 KB je Abschnitt statt rund 325 KB Abgleichsbericht pro Band.
2. **Strukturdaten schreibt ein Skript, nicht das Modell.** Bei #1272 waren über 80 % der neuen Zeilen YAML (Feuerabgleich 2.431 Zeilen, Ortsunterabschnitte 453, Freigaben 378, Ortsregister 346). Soweit das Modell solche Zeilen selbst schreibt, sind es Ausgabe-Token, und die sind die teuersten. Ortsunterabschnitte, Feuerabgleich, Positionsübernahme, Freigaben öffnen/schließen und Quellenverzeichnis-Einträge lassen sich aus Überschriften, Auszügen und kurzen Entscheidungslisten erzeugen.
3. **Kleine Threads mit Kurzregel und fester Leseliste.** Jeder Thread startet heute mit rund 35.000 Token Anleitungen (CLAUDE.md, START.md, AGENTS.md, Skill, Qualitätssicherung, drei Regelwerke) und wächst dann über viele Stunden. Besser: ein Thread je Aufgabentyp und Kapitel, Einstieg über den INITIAL-Issue des Bandes und die [Kurzregel](PORTOLAN-KURZREGEL-INITIALISIERUNG.md); die vollen Regelwerke nur bei Zweifelsfällen nachschlagen. Opus nur für Buchtext.

## Wo die Token heute anfallen (Schätzung Band 4)

Faustregel 1 Token ≈ 4 Byte deutscher Text; Werte gerundet.

| Posten | Umfang | Token | Häufigkeit |
|---|---|---|---|
| Anleitungen beim Thread-Start (CLAUDE, START, AGENTS, Skill, QS, drei Regelwerke) | ≈ 135 KB | ≈ 35.000 | jeder Thread, im Verlauf bei jeder Runde mitgeschleppt |
| Quellenabgleichsberichte des Bandes (Bericht, Belege, ohne Zuordnung) | ≈ 325 KB | ≈ 80.000 | in jedem Thread, der Fakten abgleicht |
| Extrahierte Quellen (`pub13x.json`) | 7–9 MB je Datei | nicht lesbar | wird deshalb über Berichte umgangen |
| Manuskript (78 Abschnittsdateien) | ≈ 175 KB | ≈ 45.000 | Sichtung, Ausarbeitung, Schlussprüfung: 2–3 Mal |
| `approvals.yml`, `story/places.yml`, `research/ortsunterabschnitte.yml` | ≈ 260 KB | ≈ 65.000 | bei jedem Nachziehen |
| YAML-Dateien in #1272, soweit vom Modell geschrieben | ≈ 300 KB | ≈ 75.000 Ausgabe | einmal, plus Korrekturen |
| Wiederholte Abrufe gesperrter Seiten (narodne-novine, zakon.hr, hhi.hr, ACI, OSM …) | – | je Versuch einige Tausend | in mehreren Threads erneut |
| Nachfolge-PRs (#1287, #1289, #1291) mit erneuter Sichtung | – | jeweils erneut Anleitung + Band | 3–4 Mal je Band |

Die größten Hebel sind also: Berichte und Strukturdateien nicht mehr vollständig lesen, YAML nicht mehr vom Modell schreiben lassen und den Anleitungsblock nicht in jedem langen Thread mitzuschleppen.

## Zwei Läufe: 1. Lauf und Nachlauf

Die Initialisierung ist in zwei Läufe gegliedert.

- **1. Lauf (Cloud):** Schritte 0–6, 8 und 9 der Tabelle unten. Skripte erzeugen Auszüge und Strukturdaten, Opus schreibt den Buchtext, das Prüfskript liefert den Bericht, am Ende steht der Initialisierungs-PR gegen den Buchbranch. Gesperrte Seiten werden nicht erneut versucht, sondern als Befund und Nachlauf-Punkt vermerkt.
- **Nachlauf (Browser auf Peters Gerät):** Schritte 7 und 10 sowie alles, was im 1. Lauf offen blieb: gesperrte amtliche Quellen und Hinweisquellen, Positionsprüfung, Bildabgleich, Lesen von Bildscans ohne Textebene. Ergebnisse gehen als kleiner Nachtrag in den Initialisierungs-PR oder, wenn dieser schon gemergt ist, in einen eigenen PR.

Der INITIAL-Issue führt die Nachlauf-Punkte als eigene Aufgabengruppe `### Nachlauf` (Abschnitt, Befundnummer, was fehlt). Erfahrung Golf von Tarent: Der Nachlauf klärte das Meeresschutzgebiet Porto Cesareo; die Verordnungen des Hafenamts Tarent liegen nur als Bildscan vor und brauchen das Gerät mit sichtbarem Fenster.

## Danach: Nacharbeit mit Lektoraten

Auf die Initialisierung folgt je Band die **Nacharbeit**, erst danach die Veröffentlichung: INITIAL (1. Lauf und Nachlauf) → NACHARBEIT → Veröffentlichung. Lektorate und ihr Bestehen stehen nicht im INITIAL-Issue, sondern in einem eigenen Issue „NACHARBEIT Band N – Name“ (Adria: #1628 bis #1639). Er führt je Abschnitt, der im Buchbranch vorhanden ist, drei Checkboxen: Strukturlektorat, Sprachlektorat und Schlusskorrektur bestanden. Erzeugt wird er mit `site/werkzeug/nacharbeit_issue.py`; die Gesamtübersicht der Serie zählt ihn mit (Spalte „Nacharbeit“).

- Angestoßen wird jedes Lektorat als gezielter Prüfauftrag in einem eigenen Thread nach `docs/LEKTORAT.md`, je Prüfart und Kapitel oder Abschnitt, in der Reihenfolge Struktur, Sprache, Schlusskorrektur. Eine Rundumprüfung bündelt die drei.
- Ein Abschnitt kommt in die Nacharbeit, wenn sein Punkt im INITIAL-Issue erledigt ist. Faktenabgleich und technische Prüfung bleiben dort ([Revierregeln, Abschnitt 8](PORTOLAN-REVIERUEBERSICHTEN.md#8-prüfung-und-abschluss)).
- `validate` und der LanguageTool-Lauf („Analyse im Hintergrund“, `language`) sind kein Lektorat; der LanguageTool-Lauf dient nur als Vorlauf zur Schlusskorrektur.
- Befunde behebt ein eigener Schreibauftrag am Abschnitt; danach dieselbe Prüfart wiederholen. Ändert sich ein Text inhaltlich, die betroffenen Haken wieder entfernen.

## Ablauf je Band

| Nr. | Schritt | Wer | Liest | Ergebnis |
|---|---|---|---|---|
| 0 | Quellen einmal extrahieren (je Quellausgabe, nicht je Band) | Skript | PDFs aus dem Drive | `quellen-extrakt/` im Projektordner |
| 1 | Bandauszug erzeugen | Skript `bandauszug.py` | Extrakte, Abschnitte und Ortsregister des Bandes | `/mnt/project-files/bandauszuege/<band>/abschnitte/*.md`, `index.md`, `feuer.yml`, `positionen.yml`, `bilder.yml` |
| 2 | Sichtung | Sonnet, kurzer Thread | INITIAL-Issue, `BUCHSTATUS.md`, Kurzregel, Auszugsübersicht | Abschnittsliste mit Ortskandidaten; offene Punkte in den INITIAL-Issue |
| 3 | Ortsgliederung | Skript `ortsgliederung.py vorschlag`; Sonnet prüft die kurze Vorschlagsliste; `ortsgliederung.py anwenden` schreibt `places.yml`, `ortsunterabschnitte.yml` und Positionen | Auszüge, Abschnittsköpfe | PR „Ortsgliederung“ |
| 4 | Freigaben öffnen | Skript bzw. vorhandener Freigabe-Workflow (`approval.yml`), mit Peters Freigabe | Abschnittsliste | Schreibfreigaben erneuert |
| 5 | Feuer, Positionen, Quellenverzeichnis | Skripte `feuerabgleich.py`, `quellen_eintrag.py` | `feuer.yml`, `positionen.yml` | `research/feuerabgleich-*.yml`, `sources/sources.yml`; nur `feuer-pruefliste.md` für das Modell |
| 6 | Buchtext je Kapitel | **Opus**, ein Thread je 1–2 Kapitel | Kurzregel, Stimme, Abschnittstext, Auszug dieses Abschnitts, Abweichungsliste | Überarbeitete Abschnitte und kurze Entscheidungsliste (Beleg-IDs je Aussage) |
| 7 | Amtliche Zweitquellen (Nachlauf) | Sonnet mit Browser auf Peters Gerät, ein Thread je Land/Thema für alle Bände | Liste gesperrter Hosts, Themenliste | Ein gemeinsamer Belegsatz (z. B. Verordnung NN 52/2025), den alle Kapitel-Threads nur verlinken |
| 8 | Mechanische Prüfungen | Skript `initialisierung_pruefen.py` | Branch | Ein Prüfbericht, den der Schluss-Thread nur liest |
| 9 | Schlussprüfung | Sonnet; Opus nur für beanstandete Abschnitte | Prüfbericht, Diff, INITIAL-Issue | Ein Initialisierungs-PR, INITIAL-Issue nachgezogen |
| 10 | Bilder (Nachlauf) | eigener Thread je Revier (wie bisher in `grafikauftraege/`) | `bilder.yml`, Queue #265 | Skizzen nach Stilvorlage |

OSM-Positionsabgleich bleibt nach den geltenden Regeln im Korrekturlauf; er ist ein reiner Skriptlauf mit Sonnet-Kontrolle der Treffer.

## Regeln für die Threads

- **Einstieg:** INITIAL-Issue des Bandes + [Kurzregel](PORTOLAN-KURZREGEL-INITIALISIERUNG.md) + die im Issue verlinkten Dateien. Nicht das ganze Manuskript, nicht `approvals.yml`, nicht die Sammelberichte.
- **Lesen nur nach Bedarf:** einzelne Abschnitte und Auszüge; Strukturdateien nur über Skriptausgaben (z. B. „Orte ohne Position in Kapitel 6“).
- **Schreiben:** Das Modell schreibt Manuskripttext und kurze Entscheidungslisten. YAML, Freigaben, Quellenverzeichnis und Zählungen erzeugt das Skript.
- **Ein Thread, ein Schritt:** nach Abschluss Stand in den INITIAL-Issue, dann neuer Thread. Lange Threads vermeiden, weil jede Runde den gesamten Verlauf erneut verarbeitet.
- **Gesperrte Hosts:** vor dem Abruf `notizen/gesperrte-hosts.md` im Projektordner ansehen; gesperrte Seiten nicht erneut abrufen, sondern die Lücke als Befund und unter `### Nachlauf` im INITIAL-Issue vermerken.
- **Keine doppelten Prüfungen:** Was `validate` auf GitHub prüft, nicht zusätzlich lokal wiederholen; was ein Skript prüft, nicht noch einmal vom Modell lesen lassen.
- **Modell:** Opus für Buchtext und für Abwägungen bei widersprüchlichen Quellen; Sonnet für alles andere.

## Bausteine

Werkzeuge und Startnachrichten für die Threads: `initialisierung/LIESMICH.md` im Projektordner. Die Skripte liegen dort, nicht im Buch-Repository; Quellauszüge und Extrakte kommen nicht ins öffentliche Repository.

| Baustein | Ort | Stand |
|---|---|---|
| Kurzregel | [site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md](PORTOLAN-KURZREGEL-INITIALISIERUNG.md) | vorhanden |
| Quellextrakte | Projektordner `quellen-extrakt/` (mit `STAND.md`) | vorhanden |
| `bandauszug.py` | Projektordner `initialisierung/werkzeuge/` | vorhanden; Auszüge für Golf von Tarent, Apulien, Golf von Venedig erzeugt |
| `ortsgliederung.py` (vorschlag, anwenden) | ebenda | vorhanden |
| `feuerabgleich.py` | ebenda | vorhanden |
| `quellen_eintrag.py` mit `standardquellen.yml` | ebenda | vorhanden; neue Einträge über `scripts/sources.py add` |
| `initialisierung_pruefen.py` | ebenda | vorhanden; nutzt `validate_project.py`, `sources.py check`, `positions.py`, `place_refs.py`, KI-Muster der Analyse |
| Liste gesperrter Seiten | Projektordner `notizen/gesperrte-hosts.md` | vorhanden, Stand 08.12.2026 |
| Leseliste im INITIAL-Issue | Workflow der INITIAL-Issues | offen |

Allgemein nützliche Teile wie die Ortsgliederung wären als Wunsch im Hauptrepository GhostWriter zu melden.

## Erwartete Ersparnis

Grob geschätzt sinkt der Verbrauch je Band um etwa die Hälfte bis zwei Drittel: Die Quellenberichte (≈ 80.000 Token je Lesung) entfallen fast ganz, die YAML-Ausgabe (≈ 75.000 Ausgabe-Token) entfällt, und kürzere Threads schleppen den Anleitungsblock nicht über viele Runden mit. Der Opus-Anteil bleibt beim Buchtext etwa gleich, weil dieser Teil die eigentliche Arbeit ist. Messbar wird das erst an einem Probeband; vorgeschlagen ist ein Band, der noch nicht initialisiert ist.
