# Portolan – Bände token-sparend initialisieren (Vorschlag)

Stand: 8. Dezember 2026. **Vorschlag zur Ansicht, nicht beschlossen.** Ändert keine der geltenden Regeln in [Initialisierungs-PR](PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md), [Redaktionsregeln](PORTOLAN-REDAKTIONSREGELN.md) und [Rechercheanweisung](RECHERCHEANWEISUNG.md); er verteilt nur die Arbeit anders auf Skript, Sonnet und Opus.

Grundlage: Band 4 Norddalmatien (PRs #1248, #1272, #1287, #1289, #1291, INITIAL-Issue #1307) und die Quellenabgleichs-Werkzeuge in den Projektdateien (`quellenabgleich-test/werkzeuge/`, `quellenabgleich-adria/`).

## Die drei wirksamsten Maßnahmen

1. **Bandauszüge statt ganzer Quellen und Sammelberichte.** Ein Skript schneidet aus den bereits extrahierten Quellen (`pub131.json`, `pub132.json`, `pub113.json`) je Abschnitt eine kleine Datei zurecht: zugeordnete Quellabsätze mit Seite, Feuer mit Kennung und Position, Koordinaten, Warnhinweise, Bildfunde. Ablage nur im **Projektordner** (`/mnt/project-files/bandauszuege/<band>/`), nicht im öffentlichen Repo; die Original-PDFs bleiben im Drive. Ein Text-Thread liest dann 3–8 KB je Abschnitt statt rund 325 KB Abgleichsbericht pro Band.
2. **Strukturdaten schreibt ein Skript, nicht das Modell.** Bei #1272 waren über 80 % der neuen Zeilen YAML (Feuerabgleich 2.431 Zeilen, Ortsunterabschnitte 453, Freigaben 378, Ortsregister 346). Soweit das Modell solche Zeilen selbst schreibt, sind es Ausgabe-Token, und die sind die teuersten. Ortsunterabschnitte, Feuerabgleich, Positionsübernahme, Freigaben öffnen/schließen und Quellenverzeichnis-Einträge lassen sich aus Überschriften, Auszügen und kurzen Entscheidungslisten erzeugen.
3. **Kleine Threads mit Kurzregel und fester Leseliste.** Jeder Thread startet heute mit rund 35.000 Token Anleitungen (CLAUDE.md, START.md, AGENTS.md, Skill, Qualitätssicherung, drei Regelwerke) und wächst dann über viele Stunden. Besser: ein Thread je Aufgabentyp und Kapitel, Einstieg über den INITIAL-Issue des Bandes und eine zweiseitige Kurzfassung der Regeln; die vollen Regelwerke nur bei Zweifelsfällen nachschlagen. Opus nur für Buchtext.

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

## Ablauf je Band

| Nr. | Schritt | Wer | Liest | Ergebnis |
|---|---|---|---|---|
| 0 | Quellen einmal extrahieren (je Quellausgabe, nicht je Band) | Skript | PDFs aus dem Drive | `pub131.json`, `pub132.json`, `pub113.json` im Projektordner (gibt es schon unter `quellenabgleich-rund-um-athen/quellen/`; an einen festen Ort `quellen-extrakt/` legen) |
| 1 | Bandauszug erzeugen | Skript (fehlt: `bandauszug.py`) | Extrakte, Abschnittsliste des Bandes, `zuordnung-<band>.json` | `/mnt/project-files/bandauszuege/<band>/<abschnitt>.md` und `feuer.yml`, `positionen.yml`, `bilder.yml` |
| 2 | Sichtung | Sonnet, kurzer Thread | INITIAL-Issue, `BUCHSTATUS.md`, Kurzregel, Auszugsübersicht | Abschnittsliste mit Ortskandidaten; offene Punkte in den INITIAL-Issue |
| 3 | Ortsgliederung | Sonnet schlägt Orte und Überschriften vor; Skript (fehlt: `ortsgliederung.py`) schreibt `places.yml`, `ortsunterabschnitte.yml` und Positionsübernahme aus `positionen.yml` | Auszüge, Abschnittsköpfe | PR „Ortsgliederung“ |
| 4 | Freigaben öffnen | Skript bzw. vorhandener Freigabe-Workflow (`approval.yml`), mit Peters Freigabe | Abschnittsliste | Schreibfreigaben erneuert |
| 5 | Feuer, Positionen, Quellenverzeichnis | Skript (fehlt: `feuerabgleich.py` aus `abgleich.py` herauslösen; `quellen_eintrag.py`) | `feuer.yml`, `positionen.yml` | `research/feuerabgleich-*.yml`, `sources/sources.yml`; nur Abweichungen als Liste für Sonnet |
| 6 | Buchtext je Kapitel | **Opus**, ein Thread je 1–2 Kapitel | Kurzregel, Stimme, Abschnittstext, Auszug dieses Abschnitts, Abweichungsliste | Überarbeitete Abschnitte und kurze Entscheidungsliste (Beleg-IDs je Aussage) |
| 7 | Amtliche Zweitquellen | Sonnet, ein Thread je Land/Thema für alle Bände | Liste gesperrter Hosts, Themenliste | Ein gemeinsamer Belegsatz (z. B. Verordnung NN 52/2025), den alle Kapitel-Threads nur verlinken |
| 8 | Mechanische Prüfungen | Skript (vorhanden: `validate_project.py`, KI-Muster, Querverweise, `positions.py`; fehlt: ein Sammelaufruf `initialisierung_pruefen.py`) | Branch | Ein Prüfbericht, den der Schluss-Thread nur liest |
| 9 | Schlussprüfung | Sonnet; Opus nur für beanstandete Abschnitte | Prüfbericht, Diff, INITIAL-Issue | Ein Initialisierungs-PR, INITIAL-Issue nachgezogen |
| 10 | Bilder | eigener Thread je Revier (wie bisher in `grafikauftraege/`) | `bilder.yml`, Queue #265 | Skizzen nach Stilvorlage |

OSM-Positionsabgleich bleibt nach den geltenden Regeln im Korrekturlauf; er ist ein reiner Skriptlauf mit Sonnet-Kontrolle der Treffer.

## Regeln für die Threads

- **Einstieg:** INITIAL-Issue des Bandes + Kurzregel + die im Issue verlinkten Dateien. Nicht das ganze Manuskript, nicht `approvals.yml`, nicht die Sammelberichte.
- **Lesen nur nach Bedarf:** einzelne Abschnitte und Auszüge; Strukturdateien nur über Skriptausgaben (z. B. „Orte ohne Position in Kapitel 6“).
- **Schreiben:** Das Modell schreibt Manuskripttext und kurze Entscheidungslisten. YAML, Freigaben, Quellenverzeichnis und Zählungen erzeugt das Skript.
- **Ein Thread, ein Schritt:** nach Abschluss Stand in den INITIAL-Issue, dann neuer Thread. Lange Threads vermeiden, weil jede Runde den gesamten Verlauf erneut verarbeitet.
- **Gesperrte Hosts:** eine Liste im Projektordner (`notizen/gesperrte-hosts.md`) führen; nicht erneut abrufen, sondern die Lücke direkt als offen vermerken oder über das Gerät des Benutzers abrufen lassen.
- **Keine doppelten Prüfungen:** Was `validate` auf GitHub prüft, nicht zusätzlich lokal wiederholen; was ein Skript prüft, nicht noch einmal vom Modell lesen lassen.
- **Modell:** Opus für Buchtext und für Abwägungen bei widersprüchlichen Quellen; Sonnet für alles andere.

## Was fehlt

| Baustein | Art | Aufwand |
|---|---|---|
| Kurzregel (zwei Seiten aus den drei Regelwerken) | Text, `site/` | klein |
| Fester Ablageort `quellen-extrakt/` im Projektordner mit den drei JSON-Dateien und Ausgabestand | Kopie vorhandener Dateien | klein |
| `bandauszug.py`: Abschnitt → Quellabsätze, Feuer, Positionen, Bilder | Skript, baut auf `abgleich.py`, `zuordnung.py` auf | mittel |
| `ortsgliederung.py`: Überschriften `###`/`####` → `places.yml`, `ortsunterabschnitte.yml` | Skript | mittel |
| `feuerabgleich.py`: Feuer-Teil aus `abgleich.py` als eigene Ausgabe im Buchformat | Skript | klein bis mittel |
| `quellen_eintrag.py`: Quellen aus kurzer Liste ins `sources.yml` | Skript | klein |
| `initialisierung_pruefen.py`: vorhandene Prüfungen in einem Aufruf, ein Bericht | Skript | klein |
| Liste gesperrter Hosts | Text im Projektordner | klein |
| Eintrag „Leseliste“ im INITIAL-Issue-Generator | Workflow-Ergänzung | klein |

Die Skripte gehören in den Projektordner (wie die bisherigen Quellenabgleichs-Werkzeuge), nicht ins Buch-Repository. Allgemein nützliche Teile wie die Ortsgliederung wären als Wunsch im Hauptrepository GhostWriter zu melden.

## Erwartete Ersparnis

Grob geschätzt sinkt der Verbrauch je Band um etwa die Hälfte bis zwei Drittel: Die Quellenberichte (≈ 80.000 Token je Lesung) entfallen fast ganz, die YAML-Ausgabe (≈ 75.000 Ausgabe-Token) entfällt, und kürzere Threads schleppen den Anleitungsblock nicht über viele Runden mit. Der Opus-Anteil bleibt beim Buchtext etwa gleich, weil dieser Teil die eigentliche Arbeit ist. Messbar wird das erst an einem Probeband; vorgeschlagen ist ein Band, der noch nicht initialisiert ist.
