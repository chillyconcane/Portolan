# Schlusskorrektur Kapitel 1 – Grado und Monfalcone

- **Buch:** Golf von Triest, Slowenien und Westistrien (Adria, Band 2)
- **Textfassung:** Stand von PR #1813 (Sprachlektorat Kapitel 1, Commit `de505b9`), aufgesetzt auf dessen Branch
- **Prüfart:** Schlusskorrektur nach `docs/LEKTORAT.md`
- **Umfang:** Manuskript der Abschnitte 1.1, 1.2, 1.4, 1.5 und 1.6 vollständig und linear gelesen; dazu Kapitel-README (Abschnittstabelle, Ziel), Abschnittsköpfe (Status, Freigaben) und Querverweise. **Ausgenommen:** 1.3 Grado (INITIAL-Issue #1305).
- **Referenzen:** Buchprofil `ghostwriter.yml` (`style`), Struktur- und Sprachbericht (`editorial/strukturlektorat-kapitel-1-2026-12-09.md`, `editorial/sprachlektorat-kapitel-1-2026-12-09.md`), Schreibweisen in den Kapiteln 2 bis 10 zum Abgleich (UKW, Positionsangaben, Querverweise, Capitaneria), Mustersuche über das Kapitel (Doppelleerzeichen, Leerzeichen vor Satzzeichen, doppelte Wörter, Anführungszeichen, Gedankenstriche, Klammerpaare)
- **Prüfstimme:** frischer Blick; Struktur und Sprache stammen vom Thread, der den Text umgeschrieben hat, diese Prüfung ist unabhängig davon
- **Nicht geprüft:** Faktenrichtigkeit (INITIAL-Issue #1305), Seitenumbruch, Silbentrennung und Drucklayout (keine gerenderte Ausgabe); bandweite Punkte („Koprski zaliv“, `###` gegen `####`) bleiben bewusst außerhalb dieses Kapitels
- **Datum:** 9. Dezember 2026

## Gesamteinschätzung

Der Manuskripttext ist sauber. Rechtschreibung, Zeichensetzung, Zahlen- und Einheitenschreibung (Dezimalkomma, `sm`, `kn`, `m`, `km`), Positionsangaben in Grad und Minuten, Klammerpaare und Anführungszeichen („…“) sind einheitlich. Es gibt keine doppelten Wörter, keine Leerzeichenfehler und keine Reste aus der Umarbeitung (kein Recherche- oder Quellenvermerk im Lesetext, keine Platzhalter). Namen und Zahlen sind zwischen den Abschnitten stimmig: Punta Sdobba (1.4 „7 sm ONO“ von Grado, 1.5 Landspitze), Golfo di Panzano mit Monfalcone in der Nordwestecke (1.5 und 1.6 gleich), Duino am Nordostende (1.5) und die Leitung Duino–Triest (1.6; Verweise „siehe 1.6“ in 2.1 und 2.2 treffen sie). Die Umrechnung „2,4 sm (4,5 km)“ stimmt. Der Positionshinweis in 1.1 ist unverändert.

Gefunden wurden zwei Punkte, beide in der Kapitel-README, nicht im Manuskript.

## Befunde und Umsetzung

| ID | Fundstelle | Schweregrad | Art | Befund | Umsetzung |
|---|---|---|---|---|---|
| b-001 | Kapitel-README, Tabelle „Abschnitte“ | wesentlich | kontinuitaet | Die Tabelle zeigt 1.1, 1.2, 1.4, 1.5 und 1.6 als `approved`, die Abschnitte stehen aber auf `revision` mit `approvals.section: false` (geöffnet für die Lektorate); in Kapitel 2 ist das richtig geführt | fünf Zeilen auf `revision` gesetzt; 1.3 war schon `revision`; Kapitelstatus `in_progress` unverändert |
| b-002 | Kapitel-README, „Ziel des Kapitels“ | gering | satzbau | „im Nordwesten des Golfs von Porto Buso bis Duino“ liest sich als „Golf von Porto Buso“ | „im Nordwesten des Golfs, von Porto Buso bis Duino, so beschreiben …“ |

Geprüft und bewusst belassen:

- „UKW-Kanal 12“ in 1.2 gegen „UKW 09“ und „UKW 08“ in 1.6: Beide Formen kommen im Band in vielen Kapiteln vor (24 gegen 11 Stellen); ein Angleichen ist bandweit zu entscheiden, nicht im Kapitel.
- „(beide 1.6)“ in 1.5 gegen „(3.2)“ und ähnliche Verweise in den anderen Kapiteln: gleiche Klammerform, „beide“ ist sachlich nötig.
- „Capitaneria di porto Monfalcone“: gleiche Kleinschreibung wie „Capitaneria di porto Trieste“ im Band.
- Koordinaten in 1.2, 1.5 und 1.6 (`45°43'N` und `45°46,1'N`): ganze Minuten und Dezimalminuten folgen dem Muster der übrigen Kapitel.
- Der Titel „Das Revier im Überblick“ (Band 1) steht nur in 1.1; er ist ein Faktenpunkt für den Abgleich, kein Schreibfehler.
- 1.6: „Vom Golfo di Panzano führt eine Leitung nach SSO“ und „Bacino di Panzano“ bleiben die offenen Hinweise b-015 und b-016 aus dem Sprachlektorat; sie brauchen den Faktenabgleich und werden hier nicht geändert.

## Nachprüfung der Änderungen

Die README-Tabelle wurde mit den Abschnittsköpfen (`status: revision`) und der Kapitel-README von Kapitel 2 verglichen: stimmig. Der geänderte Satz im Ziel wurde im Zusammenhang gelesen. `validate_project.py` ist grün.

## Ergebnis

**Bestanden mit Hinweisen** für 1.1, 1.2, 1.4, 1.5 und 1.6 nach Umsetzung. 2 Befunde umgesetzt (1 wesentlich), 0 neue offen. Mitgeführt aus dem Sprachlektorat bleiben b-015 und b-016 (1.6), beide Faktenfragen. Das Ergebnis gilt nur für die Schlusskorrektur dieser Fassung; Struktur und Sprache sind eigene Prüfarten, Fakten und Drucklayout sind nicht geprüft. 1.3 Grado ist nicht Teil der Prüfung. Die Abschnitte bleiben offen (`approvals.section: false`); das Schließen macht Peter.
