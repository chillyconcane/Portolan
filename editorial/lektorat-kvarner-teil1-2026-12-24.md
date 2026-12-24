# Lektorat Kvarner (Band 3), Teil 1: Abschnitte 1.1 bis 3.2

- **Buch:** Kvarner, Buchbranch `buch/test-kvarner` (NACHARBEIT #1630, Auftrag Q3.3, Teil 1 von 4)
- **Datum:** 24.12.2026
- **Prüfarten:** Strukturlektorat mit Ausführlichkeit, Sprachlektorat, Schlusskorrektur
- **Umfang:** 1.1 bis 1.4, 2.1 bis 2.5, 3.1, 3.2, jeweils der vollständige Manuskriptteil (elf von 42 Abschnitten)
- **Gelesene Referenzen:** `docs/LEKTORAT.md`, `templates/qa/ki-muster.yml` (mechanische Mustersuche, keine Treffer), Stilvorgaben `ghostwriter.yml` (sachlich, Präsens, keine Ich-Perspektive), `templates/qa/feuerkennungen.yml` (im Umfang keine Feuerkennungen mit Kennung), Nachbarabschnitte 6.3, 9.3
- **Nicht geprüft:** Fakten über die im Abschnitt genannten Quellen hinaus (gehört in INITIAL #1306), Pub. 132 im Wortlaut (Auszüge liegen nicht im Branch; Ausführlichkeit nach Typ und Umfang beurteilt), Layout und Seitenumbruch (keine gerenderte Ausgabe). Das Skript `ausfuehrlichkeit.py` liegt im Branch nicht vor; die Vorprüfung vom 09.12.2026 wurde herangezogen.
- **Stufe:** gering (Sonnet)

## Gesamteinschätzung

Die elf Abschnitte halten die Stimme: sachlich, Präsens, unpersönlich, Stände ausgewiesen, keine KI-Muster. Der Aufbau trägt in 1.1 bis 1.3, 2.2 und 3.2. Schwächer sind die Übersichts- und Ortsabschnitte 2.4, 2.5 und 3.1: Sie benennen Orte, beschreiben sie aber nicht (Ausführlichkeit „strecken“). In 1.4 gehört Trget zum Raški zaljev (1.3), in 2.3 ist der Verkehrsabsatz zu dicht. Sprachlich bleiben kleine Hinweise; Fehler in Schreibweise oder Zeichensetzung fanden sich nur mechanisch (fehlende Leerzeilen).

## Ausgeführte Korrekturen

- Fehlende Leerzeile vor Überschrift oder Liste ergänzt: 1.2 (Luka Krnica), 1.4 (Plomin Luka, Trget), 2.1 (Kvarnerić, Velebitski kanal), 2.3 (Wind, Ankern), 2.4 (Bakar, Listenpunkt), 2.5 (Marina Admiral, Listenpunkt).
- 3.1: „Ihr Schutz hängt von der jeweiligen Windrichtung ab.“ zu „Der Schutz der Buchten hängt …“ (der Bezug von „Ihr“ war nach „Ihr höchster Punkt“ unklar).

Inhalt, Zahlen und Aussage blieben unverändert.

## Befunde

Maschinenlesbar in `editorial/lektorat-kvarner-teil1-2026-12-24.yml` (b-001 bis b-020, alle offen, keine blockierend).

**Struktur und Ausführlichkeit**

- b-001 (1.1): Küstenform nur zwei Sätze, kein Wegweiser auf 1.2 bis 1.4.
- b-002 (1.2): Krnica ohne Tiefen und Ankerlage; Pub. 132, 11.46 prüfen.
- b-003 (1.4): Trget gehört nach 1.3 (oder Titel von 1.4 erweitern). Mittel.
- b-004, b-005 (1.4): Lücke Plomin–Brestova; Učka- und Seekabelsatz ohne Bezug.
- b-006 (2.1): Verweise auf 2.2 und 4.4 fehlen.
- b-007 (2.3): Verkehrsabsatz gliedern; Yachtliegeplätze und Formalitäten verweisen. Mittel.
- b-008 (2.4), b-009 (2.5), b-010 (3.1): **strecken**. Mittel.
- b-011 (3.2): „ältere Lotsen- und Kanalliste“ ohne Bezug.

**Sprache und Schlusskorrektur**

- b-012, b-013 (1.1): Semikolonsatz; Bezug „Abschnitte 1.2 und 9.3“.
- b-014, b-015 (1.2, 1.3): Bezugspunkt der Entfernung (Rt Arne, Rt Mulac).
- b-016 (1.4): Satz zur Grenzabfertigung; b-020: „Plomin Luka“ gegen „Luka Rabac“.
- b-017 bis b-019 (2.3): Wiederholung „Im Winter“, „Hier“, Nordufer gegen Nordostseite.

## Ergebnis je Abschnitt

| Abschnitt | Strukturlektorat | Ausführlichkeit | Sprachlektorat | Schlusskorrektur |
|---|---|---|---|---|
| 1.1 Überblick | bestanden mit Hinweisen (b-001) | ausreichend | bestanden mit Hinweisen (b-012, b-013) | bestanden |
| 1.2 Rt Marlera bis Luka Krnica | bestanden mit Hinweisen (b-002) | ausreichend, Krnica prüfen | bestanden mit Hinweisen (b-014) | bestanden (Leerzeile behoben) |
| 1.3 Raški zaljev | bestanden | ausreichend | bestanden mit Hinweisen (b-015) | bestanden |
| 1.4 Rt Crna Punta bis Rabac | bestanden mit Hinweisen (b-003 bis b-005) | ausreichend | bestanden mit Hinweisen (b-016, b-020) | bestanden (Leerzeilen behoben) |
| 2.1 Riječki zaljev und seine Zufahrten | bestanden mit Hinweis (b-006) | ausreichend (Übersicht) | bestanden | bestanden (Leerzeilen behoben) |
| 2.2 Vela Vrata | bestanden | ausreichend | bestanden | bestanden |
| 2.3 Rijeka | bestanden mit Hinweis (b-007) | ausreichend | bestanden mit Hinweisen (b-017 bis b-019) | bestanden (Leerzeilen behoben) |
| 2.4 Martinšćica bis Bakar | **nicht abgehakt**, strecken (b-008) | strecken | bestanden | bestanden (Leerzeile behoben) |
| 2.5 Riviera von Opatija | **nicht abgehakt**, strecken (b-009) | strecken | bestanden | bestanden (Leerzeile behoben) |
| 3.1 Überblick | **nicht abgehakt**, strecken (b-010) | strecken | bestanden | bestanden (Satz klargestellt) |
| 3.2 Omišaljski zaljev | bestanden mit Hinweis (b-011) | ausreichend | bestanden | bestanden |

Das Ergebnis gilt für die Fassung vom 24.12.2026 und nur für die genannten Prüfarten. Struktur von 2.4, 2.5 und 3.1 ist nach dem Umsetzen (Q3.4) erneut zu prüfen. Alle elf Abschnitte bleiben offen; Abschluss erfolgt in Q3.5 bzw. durch Peter.
