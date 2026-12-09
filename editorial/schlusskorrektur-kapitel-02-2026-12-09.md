# Schlusskorrektur Kapitel 2 – Triest

- **Buch:** Golf von Triest, Slowenien und Westistrien (Adria, Band 2)
- **Textfassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien` mit dem Stand von PR #1807 (Sprachlektorat Kapitel 2, Commit `8ff5155`)
- **Prüfart:** Schlusskorrektur nach `docs/LEKTORAT.md`
- **Umfang:** Manuskript der Abschnitte 2.1 bis 2.3 vollständig, linear gelesen; dazu Kapitel-README, Abschnittskopf (Status, Freigaben), Querverweise (Kapitel 1.6), Bildverweis `img-02-02-triest-lageplan` und Bildmetadaten
- **Referenzen:** Buchprofil `ghostwriter.yml` (`style`), Strukturbericht `editorial/kapitel-02-strukturlektorat-2026-12-09.md`, Sprachbericht `editorial/sprachlektorat-kapitel-02-2026-12-09.md`, Sprachanalyse ohne KI (`scripts/analyze.py`, nur Wortwiederholungen; LanguageTool nicht verfügbar), Mustersuche über das Kapitel (Doppelleerzeichen, Leerzeichen vor Satzzeichen, doppelte Wörter, Klammerpaare, Anführungszeichen, Sonderleerzeichen)
- **Prüfstimme:** frischer Blick; Struktur und Sprache stammen vom Thread, der den Text umgeschrieben hat, diese Prüfung ist unabhängig davon
- **Nicht geprüft:** Faktenrichtigkeit (INITIAL-Issue #1305), Seitenumbruch, Silbentrennung und Drucklayout (keine gerenderte Ausgabe); bandweite Punkte (Schreibung der Überschriftenebenen `###` und `####`, „Koprski zaliv“) bleiben bewusst außerhalb dieses Kapitels
- **Datum:** 9. Dezember 2026

## Gesamteinschätzung

Der Text ist sauber. Rechtschreibung, Zeichensetzung, Zahlen- und Einheitenschreibung (Dezimalkomma, Punkt als Tausendertrenner, `sm`, `kn`, `m`), Positionsangaben in Grad und Minuten, Klammerpaare, Bindestriche und Gedankenstriche sind einheitlich und passen zu den Kapiteln 1, 3 und 4. Es gibt keine doppelten Wörter, keine Leerzeichenfehler und keine Reste aus der Umarbeitung (kein Recherche- oder Quellenvermerk im Lesetext, keine „nicht belegt“-Formeln, keine Platzhalter). Querverweise stimmen: „siehe 1.6“ in 2.1 und „siehe 2.1 und 1.6“ in 2.2 führen zur Wasserleitung Duino–Triest, die 1.6 unter „Leitungen und Verbotsgebiete“ und 2.1 beschreibt. Der Bildverweis `img-02-02-triest-lageplan` hat Datei, Metadaten und Freigabe.

Gefunden wurden drei kleine Punkte, alle ohne Eingriff in Inhalt oder Stimme umgesetzt.

## Befunde und Umsetzung

| ID | Fundstelle | Schweregrad | Art | Befund | Umsetzung |
|---|---|---|---|---|---|
| b-001 | 2.2, „Hindernisse“ | gering | sprache | „ein Wrack auf 19,5 m“ ohne Angabe, dass die Tiefe gemeint ist; 2.1 schreibt „ein Wrack auf 9 m Tiefe“ | „ein Wrack auf 19,5 m Tiefe (Stand 2025)“ |
| b-002 | 2.3, „Baia di Muggia“ | gering | grammatik | „der Ölterminal SIOT“: Terminal ist im Deutschen überwiegend sächlich (Duden: „das Terminal“, selten „der“) | „das Ölterminal SIOT der Transalpinen Ölleitung“ |
| b-003 | Kapitel-README | wesentlich | kontinuitaet | Abschnittstabelle zeigt 2.1 bis 2.3 als `approved`, die Abschnitte stehen aber auf `revision` und `approvals.section: false` (Kapitel 1 führt `revision` richtig) | 2.1 bis 2.3 in der Tabelle auf `revision` gesetzt; Kapitelstatus `in_progress` unverändert |

Geprüft und bewusst belassen:

- „Marina San Giusto“ und „Bacino Sacchetta“ stehen als Überschrift und wiederholen den Namen im ersten Satz der Datenzeile; das ist die einheitliche Form der Liegeplatz-Datenzeilen im Band (b-020 im Sprachbericht).
- Die Einfahrt von Muggia ist „mit einem roten und einem grünen Feuer bezeichnet“, die von Porto San Rocco „rot und grün befeuert“. Beide Formen sind richtig und stehen in verschiedenen Satzzusammenhängen; das Kapitel 1 verwendet beide ebenso.
- „5 bis 17 m“ und „2 bis 14 m“ in den Datenzeilen (Tiefen) folgen dem Muster der Liegeplatzzeilen im ganzen Band.
- „Triest“ als deutsche Hauptform mit italienischen Namen für Hafenteile und Einrichtungen entspricht dem Buchtitel; die Schreibweise der Exonyme im Band ist eine Buchfrage, keine Kapitelkorrektur.

## Nachprüfung der Änderungen

Die drei geänderten Stellen wurden mit den Nachbarsätzen neu gelesen: „Wrack auf 19,5 m Tiefe (Stand 2025)“ schließt den Absatz stimmig ab; „das Ölterminal SIOT … hat zwei Anleger“ steht in Genus und Bezug (Relativsatz „der … Ölleitung“ ist Genitiv, kein Bezugsproblem). Die Sprachanalyse ohne KI meldet nach der Änderung dieselben 16 Wortwiederholungen wie davor, alles Ortsnamen und Fachbegriffe (Sistiana, Miramare, Muggia, Canale, Marina); keine davon ist ein Fehler.

## Ergebnis

**Bestanden** für 2.1, 2.2 und 2.3 nach Umsetzung. 3 Befunde umgesetzt (1 wesentlich), 0 offen. Das Ergebnis gilt nur für die Schlusskorrektur dieser Fassung; Struktur und Sprache sind eigene Prüfarten (beide bestanden), Fakten und Drucklayout sind nicht geprüft. Die Abschnitte 2.1 bis 2.3 bleiben offen (`approvals.section: false`); das Schließen macht Peter.
