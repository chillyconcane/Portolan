# Initialisierung Band 5 – Östliches Marmarameer: Arbeitsfassung der Abschnitte

Stand: 15. Dezember 2026. Ausgangscommit: `7ee7e4f` (Branch `ghostwriter/buch/revier-marmarameer-oestliches-marmarameer`, PR #2295). Auftrag: Peter, 15.12.2026 („Kapitel in den Marmarameer-Bänden anlegen, Texte aus den Quellen dem Portolan-Stil anpassen und ins Manuskript einpflegen“, nur fehlende Stellen).

## Umfang

- Alle 20 Abschnitte der sieben Kapitel hatten Gliederung und Laufdateien, aber kein Manuskript. Sie sind jetzt als Arbeitsfassung geschrieben (Status `writing`, kein Abschluss).
- Ortsregister ergänzt um Eskihisar (2.2) und Burgaz bei Mudanya (6.2); der Ankerplatz an der Muschelzucht steht wie in der Ortsgliederung vorgesehen in 6.2.
- `sources/sources.yml` und `sources/belege.yml` neu (9 Quellen, 37 Belege).
- Doppelter Schlüssel `structure:` in `ghostwriter.yml` beseitigt.

## Quellen und Evidenz

| Quelle | Evidenz | Verwendung |
|---|---|---|
| NGA Pub. 113, List of Lights, November 2025 | A | Feuer, Kennungen, Positionen (Nr. 17192 bis 17300) |
| NGA Pub. 140, 18. Aufl. 2025, berichtigt bis 24.09.2026 | A | Sperr- und Sicherheitsgebiete, Brücke, Lotsenpflicht, Übungsgebiete, Kompassablenkung |
| NGA Pub. 132, 17. Aufl. 2026 | A | nur Nachweis: beschreibt das östliche Marmarameer nicht (Q3d) |
| Marinaverzeichnisse (Coast Guide TR, Dockwalk, PredictWind, Portbooker, Noonsite) | B | Platzzahlen, UKW-Kanäle, Liegemöglichkeiten Mudanya; nur Suchvorschau gelesen, Direktabruf teils HTTP 403 |
| Navily (Community-Hinweise 14.12.2026) | C | im Text als Seglerhinweise gekennzeichnet; keine Zitate |

## Befunde

| Nr. | Abschnitt | Befund | Status |
|---|---|---|---|
| B5-01 | 1.2 | List of Lights Nr. 17296 „Pendik, breakwater, head“ mit 29°06,0′ E: Länge passt nicht zu Pendik; ebenso Nr. 17288 (29°06,2′ E). Am Original-PDF prüfen. | offen |
| B5-02 | 2.1 | Pub. 140 nennt Gebiet M-21 „Izmir Korfezi“, die Positionen liegen im Golf von İzmit. Im Text als irreführende Bezeichnung vermerkt. | erledigt (Text) |
| B5-03 | 1.2, 1.3, 3.2 | Platzzahlen und Längengrenzen der Marinas weichen zwischen Verzeichnissen ab; Betreiberangaben fehlen. | offen |
| B5-04 | 3.2 | Zuordnung der Molenfeuer Yalova (Samanlı) zur Setur Yalova Marina nicht geklärt. | offen |
| B5-05 | 6.3 | Verhältnis Zeytinbağı – Trilye im Ortsregister nicht geklärt. | offen |
| B5-06 | 4.2, 4.3, 5.2, 5.3, 7.2 | Hafen- und Ankerplatzangaben beruhen nur auf Navily (Evidenz C); Tiefen, Betreiber, Feuer fehlen. | offen |
| B5-07 | alle | Positionen der Orte weiter offen (`research/positionsluecken.yml`); Feuerpositionen sind im Text nur Ansteuerungsbezug. | offen, Korrekturlauf |

## Prüfung

- Alle 20 Abschnitte nach dem Schreiben vollständig gelesen; Entfernungen aus den Feuerpositionen nachgerechnet.
- Sachliches Präsens, keine Quellenreferate, keine wörtlichen Übernahmen; KI-Musterliste (`templates/qa/ki-muster.yml`) per Regex geprüft: keine Treffer.
- `python3 scripts/validate_project.py .`: ✓ Strukturprüfung.
- Kein Abschnitt abgeschlossen; Abschließen bleibt Peter vorbehalten.

## Nacharbeit 15.12.2026 (Stufe gering)

Quelle: NGA Pub. 113, List of Lights, November 2025. Keine Abschnitte geschlossen.

- Vorwort `matter/vorwort.md` mit Redaktionsstand und Pflichtsatz zu Positionsangaben angelegt, in `structure.front_matter` eingetragen.
- Themenüberschriften der Überblicksabschnitte auf `####`; „Setur Yalova Marina“ (pl-yalova) und „Ankerplatz an der Muschelzucht“ (pl-midye-ciftligi) in `research/ortsunterabschnitte.yml` zugeordnet.
- Feuer nach Pub. 113 (November 2025) berichtigt: Hayırsızada (17286, 17 m, 10 sm), Aydınbey Südkopf (17295, Lage, 8 sm), Tuzla Körfezi Wellenbrecher (17287, Fl(2)W 6s, 12 m, 8 sm), Gemlik Kai (17220, F.R, 12 m), Tuzla Burnu im Golf von Gemlik (17216, Breite, 12 sm), Çınarcık (17238, F.G, 9 m, 3 sm), Yalova Molen (17240/17244, 8 sm).
- Ohne Änderung: Tuzla Außenhafen (17289) stimmt; Treffer Tuzla Burnu (17216) in 1.1/1.3 ist eine Namensverwechslung mit Tuzla bei Istanbul.
- Offen: Anleger Roda Fl(3)Y 10s (40°24,8′ N 29°04,5′ E, 5.2) steht nicht in Pub. 113. 1.3 „Ankerplätze in der Bucht“ bleibt `###` ohne Ortseintrag.

## Abschluss des 1. Laufs 16.12.2026

Abgleich mit dem Stand der übrigen Serien. Keine Abschnitte geschlossen.

- Befundtabelle B5-01 bis B5-07 als `editorial/initialisierung-oestliches-marmarameer-2026-12-15.yml` (b-001 bis b-007) übernommen; b-002 im Text erledigt. Neu b-008: Anleger Roda (5.2) steht nicht in Pub. 113.
- 1.3: „Ankerplätze in der Bucht“ ist ein Thema am Ort Tuzla; Überschrift auf `####`.
- Ausführlichkeit (Vorprüfung): 4.2, 4.3, 5.2, 5.3, 6.2, 7.2 kurz (vgl. b-006); Prüfung im Strukturlektorat.
- Prüfbericht (`initialisierung_pruefen.py`): 0 Fehler, KI-Muster 0, Beschreibung ohne Befund, `###`-Überschriften ohne Ortszuordnung 0.
- Offene Befunde stehen als Gruppe „Nachlauf“ im INITIAL-Issue des Bandes.
- Band- und Kurzbeschreibung ausformuliert: Arbeitsstand und interne Entscheidungsdaten entfernt (`beschreibung.py` ohne Befund).
