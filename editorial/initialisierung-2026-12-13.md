# Prüfbericht: Initialisierung Band 1 – Marmarameer – Reviergrundlagen

## Buch und Stand

- Buch: Marmarameer – Reviergrundlagen, Buchbranch `buch/revier-marmarameer-grundlagen`
- Ausgangsstand: `2d4183d`
- Prüfdatum: 13.12.2026
- Auftrag: Queue #2282, Eintrag „Band 1 · Kapitel und Abschnitte anlegen“; INITIAL #1771
- Prüfart: Gliederung, Belegziele und erster Fachabgleich (Initialisierung)

## Umfang

Angelegt wurden sieben Kapitel mit 23 Abschnitten:

1. Zum Gebrauch des Buchs (4 Abschnitte)
2. Dardanellen (3)
3. Bosporus (4)
4. Wind und Wetter (3)
5. Seezeichen, Karten und Funk (3)
6. Einreise, Häfen und Formalitäten (4)
7. Sperr- und Schutzgebiete (2)

Alle Abschnitte sind als Arbeitsfassung (`status: writing`) mit `fact_check: requested` angelegt. Die Kapitel stehen auf `in_progress`. Die Abschnitte enthalten Ziel, Kurzbeschreibung, Recherchehinweis und einen ersten Manuskripttext. Die Manuskripttexte sind eigenständig formuliert; Quellenreferate, Fußnoten und Abschnittsquellenlisten stehen nicht im Lesetext.

## Ausgeführte Prüfungen

- Gliederung gegen `site/PORTOLAN-REVIERUEBERSICHTEN.md`: Gebrauch und Abgrenzung, Wind und Wetter, Strömung und Seegang, Seezeichen/Karten/Funk, Einreise und Formalitäten, Sperr- und Schutzgebiete sind als Kapitel vorhanden.
- Belegziele: 26 Belege in `sources/belege.yml`, jeweils mit Quelle, Fundstelle, Aussage und Abschnittszuordnung.
- Quellen: acht Quellen in `sources/sources.yml`; Fassung und Abrufdatum sind angegeben.
- Verkehrsregeln: Abgleich von VTS-Leitfaden 2020 und Durchführungsanweisung 2025. Abweichende Strömungsschwellen sind erkannt und im Text nach der 2025er Fassung geführt.
- Wind und Wetter: Windnamen und Seewetterbericht an den MGM-Seiten geprüft.
- Einreise: Grenzhäfen und Passvermerk an der KTB-Seite geprüft.
- Technische Prüfung: `python3 scripts/validate_project.py .` (Ergebnis im Änderungspaket).

## Feststellungen nach Schwere

### Blockierend

Keine.

### Wesentlich

1. **Pub. 132 deckt das Revier nicht vollständig ab.** Die 16. Auflage 2020 behandelt in Sector 20 nur die Annäherung an die Dardanellen. Die Bandplanung nennt Pub. 132 für Marmarameer, Dardanellen und Bosporus. Die Angabe ist zu berichtigen; für den Bosporus ist die Schwarzmeer-Ausgabe zu prüfen.
2. **Fassungsstand der Verkehrsregeln.** Die Strömungsschwellen unterscheiden sich zwischen Leitfaden 2020 und Durchführungsanweisung 2025. Die Sichtstufen sind nur im Leitfaden 2020 belegt. Vor einer Veröffentlichung ist die geltende Fassung insgesamt gegenzulesen.

### Hinweise

3. Abfertigungsstellen, Öffnungszeiten und Gebühren der Grenzhäfen sind nicht belegt.
4. Die aktuelle Fassung der Seetourismus-Verordnung und die örtliche Praxis des Seyir İzin Belgesi sind offen.
5. Einzelne Leuchtfeuerkennungen wurden nicht ausgewertet.
6. Schutzgebietsgrenzen, Kabeltrassen und Umweltauflagen wurden nicht an aktuellen amtlichen Quellen geprüft.
7. Wasserstandsreihen für den Bosporus wurden nicht ausgewertet.
8. Ein Vorwort mit dem verbindlichen Positionshinweis ist noch nicht angelegt; der Hinweis steht vorläufig in Abschnitt 1.4.
9. Die neuen Quellen sind im Buchregister erfasst; die Ergänzung des zentralen Registers auf `main` steht aus.

## Verbleibende offene Punkte

Die neun Feststellungen sind offen. Sie sind maschinenlesbar in `editorial/initialisierung-2026-12-13.yml` geführt. Die Belegzuordnung und der ausführliche Fachabgleich stehen in `research/marmarameer-fachabgleich-2026-12-13.md`.

## Ergebnis

**Initialisierung in Arbeit.** Die Gliederung und die Belegziele sind angelegt, der erste Fachabgleich ist dokumentiert. Die wesentlichen Punkte 1 und 2 sind vor einer Autorenprüfung zu klären. Ein grüner technischer Lauf bestätigt keine fachliche Richtigkeit. Abschnitts-, Kapitel- und Bildfreigaben wurden nicht erteilt.

## Nacharbeit 15.12.2026 (Stufe gering)

Quelle: NGA Pub. 113, List of Lights, November 2025. Keine Abschnitte geschlossen.

- Vorwort `matter/vorwort.md` mit Redaktionsstand und Pflichtsatz zu Positionsangaben angelegt, in `structure.front_matter` eingetragen.
- Beschreibung: Arbeitsstand „noch nicht initialisiert“ ersetzt.
- Feuer-Prüfliste: Nr. 16996 Çanakkale Kalesi (Çimenlik) wird in 1.3 nur als Name genannt; keine Änderung nötig.
- Offen: nichts aus dieser Nacharbeit.

## Abschluss des 1. Laufs 16.12.2026

Abgleich mit dem Stand der übrigen Serien (gezielter Abgleich wie bei den anderen Grundlagenbänden). Keine Abschnitte geschlossen.

- Bewertung: kein neuer vollständiger 1. Lauf nötig. Alle 23 Abschnitte sind ausgearbeitet (#2289), gegen Pub. 132 (17. Aufl. 2026) und Pub. 140 (2025) abgeglichen (#2336, #2398), Vorwort und Feuer nach Pub. 113 (November 2025) nachgezogen (#2418).
- Quellenreferate aus dem Lesetext genommen: 6.1 (Lotsenpflicht) und 7.2 (Sperr- und Übungsgebiete). Inhalt unverändert, Belege in den Recherche-Notizen.
- Befunde: b-001 und b-008 erledigt, b-010 neu (Positionen nur in Worten, Sperrgebietsgrenzen nur nach Pub. 140). Offen bleiben b-002 bis b-007, b-009 und b-010; sie stehen als Nachlauf im INITIAL-Issue.
- Prüfbericht (`initialisierung_pruefen.py`): 0 Fehler, KI-Muster 0, Beschreibung ohne Befund, Ausführlichkeit ohne Hinweis (Bandmedian 159 Wörter). Hinweis: `src-uab-deniz-turizmi-yonetmeligi` ohne Fassungsdatum (gehört zu b-004).
- Band- und Kurzbeschreibung ausformuliert: Arbeitsstand und interne Entscheidungsdaten entfernt (`beschreibung.py` ohne Befund).
