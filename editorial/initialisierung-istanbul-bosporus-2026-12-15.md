# Initialisierung Band 4 – Istanbul, Bosporus und Prinzeninseln: Gliederung und Arbeitsfassung

Stand: 15. Dezember 2026. Ausgangscommit: `4cf6c57` (Buchbranch `buch/revier-marmarameer-istanbul-bosporus-und-prinzeninseln`, Gerüst ohne Kapitel). Auftrag: Peter, 15.12.2026 („Kapitel in den Marmarameer-Bänden anlegen, Texte aus den Quellen dem Portolan-Stil anpassen und ins Manuskript einpflegen“, nur fehlende Stellen).

## Umfang

- Ortsgliederung neu: fünf Kapitel, 16 Abschnitte (Küçükçekmece bis Yenikapı; Bosporus-Einfahrt und Goldenes Horn; Bosporus; Moda bis Kartal; Prinzeninseln). Grenzen nach Buchprofil: West Küçükçekmece, Ost Kartal (Pendik in Band 5), Nord Tarabya und Beykoz.
- Alle 16 Abschnitte als Arbeitsfassung geschrieben (Status `writing`). Die Schreibfreigabe ist in `approvals.yml` nicht eingetragen (`approvals.writing: false`); sie folgt mit Peters Bestätigung.
- `story/places.yml` (44 Orte), `research/orter-zuordnung.yml`, `research/positionsluecken.yml`, `research/community-hinweise-2026-12-14.md`, `sources/sources.yml` (8 Quellen) und `sources/belege.yml` (34 Belege) neu.

## Quellen und Evidenz

| Quelle | Evidenz | Verwendung |
|---|---|---|
| NGA Pub. 113, List of Lights, November 2025 | A | Feuer, Kennungen, Positionen (Nr. 17096 bis 17108, 17300.5 bis 17457) |
| NGA Pub. 140, 18. Aufl. 2025, berichtigt bis 24.09.2026 | A | Brücken, Lotsen, Eis, Sperrgebiete Fenerbahçe und Yeşilköy, Übungsgebiet M-24, Verkehrstrennung |
| NGA Pub. 132, 17. Aufl. 2026 | A | nur Nachweis: beschreibt Istanbul und den Bosporus nicht (Q3d) |
| Band Reviergrundlagen (Kapitel Bosporus) | – | Verweis für Durchfahrtsregeln, nicht wiederholt |
| Marinaverzeichnisse (Dockwalk, CruisersWiki, TYHA, PredictWind) | B | Platzzahlen, UKW-Kanäle Ataköy und Kalamış; nur Suchvorschau, Direktabruf teils HTTP 403 |
| Navily (Community-Hinweise 14.12.2026, Kandidatenliste #1626) | C | im Text als Seglerhinweise gekennzeichnet; keine Zitate |

## Befunde

| Nr. | Abschnitt | Befund | Status |
|---|---|---|---|
| B4-01 | 1.1 | Pub. 140 gibt die Yeşilköy Maritime Special Security Area mit 41°58′ N an (Schwarzes Meer). Breite offensichtlich falsch; Lage an der türkischen Seekarte klären. Kandidat für eine NGA-Berichtigungsmeldung. | offen |
| B4-02 | 1.2, 4.2 | Platzzahlen, Längen und Tiefgänge von Ataköy und Kalamış-Fenerbahçe widersprechen sich zwischen Verzeichnissen; Betreiberangaben fehlen. | offen |
| B4-03 | 2.2 | Goldenes Horn: keine Feuer, Brückenhöhen oder Regeln für Yachten in den ausgewerteten Quellen. | offen |
| B4-04 | 3.2, 3.3 | Marinas am Bosporus (İstinye, Tarabya, Kanlıca „Mia“) nur als Navily-Kandidaten ohne Angaben. | offen |
| B4-05 | 5.1 bis 5.4 | Ankerplätze der Prinzeninseln nur Evidenz C; Inselzuordnung aus Navily-Koordinaten abgeleitet, Dil Burnu offen. Ankerverbote (z. B. Kabel, Fähranleger) amtlich zu klären. | offen |
| B4-06 | 4.3 | Kartal ohne Feuer und Liegeplatzangaben. | offen |
| B4-07 | alle | Positionen aller 44 Orte offen (`research/positionsluecken.yml`); Feuerpositionen nur als Ansteuerungsbezug. | offen, Korrekturlauf |
| B4-08 | Vorwort | Bandvorwort mit dem verbindlichen Positionshinweis und Redaktionsstand noch nicht angelegt (Vorspann). | offen |

## Prüfung

- Alle 16 Abschnitte nach dem Schreiben vollständig gelesen; Entfernungen und Inselseiten aus Positionen und Windschutzangaben nachgerechnet.
- Sachliches Präsens, keine Quellenreferate, keine wörtlichen Übernahmen; KI-Musterliste per Regex geprüft: keine Treffer.
- `python3 scripts/validate_project.py .`: ✓ Strukturprüfung.
- Kein Abschnitt abgeschlossen; Abschließen bleibt Peter vorbehalten.
