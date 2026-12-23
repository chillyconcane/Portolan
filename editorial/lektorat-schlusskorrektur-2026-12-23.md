# Schlusskorrektur – Sizilien und Malta Band 1 „Reviergrundlagen“ (23.12.2026)

**Buchbranch:** `buch/revier-sizilien-und-malta-grundlagen`, geprüfte Fassung `e624b34` (nach Struktur #2795, Strecken #2799, Sprache #2803, Fakten #2807). **Prüfart:** Schlusskorrektur nach `docs/LEKTORAT.md`. **Stufe:** gering.
**Umfang:** ganzes Band, alle 32 Abschnitte (Manuskript vollständig gelesen), die sechs Kapitel-READMEs und die Kurzbeschreibungen, soweit Schreibweisen betroffen. Keine Prüfung von Umbruch oder Layout (keine gerenderte Ausgabe). Feuerkennungen bereits in Buchform (Sprachlektorat L2), geprüft: einheitlich.

## Befunde (alle im selben PR behoben, Inhalt unverändert)
| Nr. | Stelle | Befund | Korrektur |
|---|---|---|---|
| K-01 | 3.5 | „sie brechen nicht immer; bei ruhiger See fehlen oft die Brecher“: Doppelung (L11 nicht vollständig umgesetzt) | „und bei ruhiger See fehlen oft die Brecher, an denen man sie erkennen könnte“ |
| K-02 | 3.4 | Faktenlauf brachte km/h vor kn zurück („9 km/h (rund 5 kn)“, „20 km/h (knapp 11 kn)“), gegen L10; „bei Zusammentreffen“ | „rund 5 kn (9 km/h)“, „knapp 11 kn (20 km/h)“; „beim Zusammentreffen“ |
| K-03 | 3.6 | „gilt dort schon das Einlaufen und Liegen als gefährlich“ (zwei Subjekte, Singular) | „gelten dort schon Einlaufen und Liegen als gefährlich“ |
| K-04 | 4.5 | „auf UKW-Kanal 10, 13, 14 und 16“ | „auf den UKW-Kanälen 10, 13, 14 und 16“ |
| K-05 | 4.3 | BA 211 als einzige Karte ohne Gebietsangabe | „BA 211 (Pläne der Maltesischen Inseln)“ (Fakten b-003) |
| K-06 | 6.1 | Nach Einschub des Warnsatzes bezog sich „2025 kostete sie“ auf „die Warnung“; Klammereinschub im Satz | „2025 kostete die Genehmigung …“; Hinweis auf die Tabelle 2026 ans Ende des Gebührensatzes |
| K-07 | 6.2 | „zwischen 30. September und 16. Oktober 2026“ | „zwischen dem 30. September und dem 16. Oktober 2026“ |
| K-08 | 6.3 | „Ein Sperrgebiet mit 200 m Radius ließ sich in der Ausgabe 2025 nicht belegen“: Prüfvermerk ohne Bezug für den Leser | „… vor Lampedusa, wie es ältere Angaben nennen, verzeichnen die Seehandbücher in der Ausgabe 2025 nicht.“ |
| K-09 | 5.1 | „15.000 tdw“ (Punkt), sonst Leerzeichen als Tausendertrenner („1:100 000“) | „15 000 tdw“ |
| K-10 | README Kap. 5, Kurzbeschreibung 5.2 | „Capitaneria/Capitanerie di Porto“ gegen Text „di porto“ (L23) | „di porto“ |
| K-11 | README Kap. 4 | Kurzbeschreibung nennt die in 4.5 ergänzte Seenotrettung (S9) nicht | „… Malta VTS und die Seenotrettung“ |

## Geprüft, ohne Befund
- Apostrophe: im ganzen Band einheitlich gerade (d'Orlando, d'Agrò, dell'Armi, ta' l-Aħrax, Ta' Xbiex, St. Paul's Bay); keine Mischung, daher belassen.
- Uhrzeiten (H5 Sprache): „07:30 UTC“ für Sendezeiten, „zwischen 7 und 17 Uhr“ für Schießzeiten; verschiedene Zwecke, vertretbar.
- Querverweise 2.5↔4.4, 4.4↔4.5 (Kanal 11/12), 5.1→5.4/5.6, 5.5→5.1/5.4/5.6/6.1, 6.1↔6.3: stimmen.
- Positionen, Einheiten, Feuerkennungen, Ortsnamen (Capo Mulini, Cap Bon, Grenzübergangsstelle): einheitlich.

## Hinweise, bewusst belassen
- H-01: „Ġordan (Gozo)“ in 4.2 ist der Name des Feuers (Pub. 113); der Hügel heißt Ta' Ġurdan. Kein Fehler.
- H-02: Rund 20 Prüfvermerke „ist hier noch nicht beschrieben/ausgewertet“ (Sprache H1) bleiben bis zum Einarbeiten der Fakten.
- H-03: Meldepflicht Seebezirk Lampedusa steht in 4.5 und 6.3 (Querschnitt, vertretbar; beim nächsten Strukturdurchgang auf eine Stelle mit Verweis kürzen).
- H-04: 4.4 „nach einem Händlerportolano“ ist ein Quellenvermerk im Lesetext; entfällt, wenn die amtlichen Meteomar-Zeiten (b-004) eingearbeitet sind.
- H-05: Sprach-Hinweise H2 (2.1 Abs. 2 ohne Beleg), H3 (Doppelungen Kap. 5) und H4 (Flagge Q in Malta, inzwischen durch Fakten geklärt) bleiben bzw. sind erledigt (H4).

## Ergebnis je Abschnitt
**Schlusskorrektur bestanden** (nach Korrektur): alle 32 Abschnitte 1.1–6.4. **Ergebnis Band:** bestanden mit Hinweisen (5 offene Hinweise, nicht blockierend). Prüfung `python3 scripts/validate_project.py .` grün.
