# Schlusskorrektur Kapitel 8 – Brijuni und Fažanski kanal (09.12.2026)

## 1. Umfang

- **Buch:** Golf von Triest, Slowenien und Westistrien (Serie Adria, Band 2)
- **Textfassung:** Branch `claude/project-thread-jt6ejo`, aufgesetzt auf dem Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien` (Stand nach PR #1825)
- **Prüfart:** Schlusskorrektur nach `docs/LEKTORAT.md`, unabhängiger Durchgang mit frischem Blick (Struktur- und Sprachlektorat sowie die Überarbeitung kamen aus anderen Threads)
- **Umfang:** 8.1 Brijuni und 8.3 Fažana und Küste bis Rt Barbariga (Manuskript), Kapitel-README, Bildunterschrift und Alternativtext von `img-02-08-brijuni-lageplan`. Linear gelesen auf Rechtschreibung, Grammatik, Zeichensetzung, fehlende und doppelte Wörter, Namen, Zahlen, Einheiten, Schreibweisen, Verweise, Überschriften und Textreste. Maschinell geprüft: Zeilenenden, Leerzeichen am Zeilenende, doppelte Leerzeichen, Anführungszeichen, Kennungs- und Kanalschreibweise im Vergleich mit den Kapiteln 1 bis 10, Musterliste `templates/qa/ki-muster.yml`.
- **Ausgenommen:** 8.2 Fažanski kanal (blockiert, INITIAL #1305). Das Ergebnis gilt nicht für das ganze Kapitel.
- **Gelesene Referenzen:** `ghostwriter.yml` (`style`), `templates/qa/ki-muster.yml`, Berichte `kapitel-08-strukturlektorat-2026-12-09.md` und `kapitel-08-sprachlektorat-2026-12-09.md`, Schlusskorrektur Kapitel 3 als Muster.
- **Nicht geprüft:** Seitenumbruch, Silbentrennung, Satzspiegel (keine gerenderte Ausgabe); Fakten gegen Pub. 113 und Pub. 131 (Faktenabgleich im INITIAL-Issue #1305).
- **Auftrag:** Peter hat das Umsetzen der Hinweise freigegeben (über den Koordinator).

## 2. Gesamteinschätzung

Der Text ist sauber: keine Rechtschreib-, Grammatik- oder Zeichensetzungsfehler, keine fehlenden oder doppelten Wörter, keine Textreste (Recherche- und Bearbeitungsvermerke stehen nur im Recherche-Block, nicht im Manuskript), Querverweise (8.1, 8.2) und Abschnittskennungen stimmen, Präsens durchgehend, Namen (Rt Peneda, Rt Pinida nur als Listenname, Rt Mrtulin, Rt Barbariga, Rt Kristo, Saluga, Kabula) und Einheiten einheitlich. Die Feuerzeilen folgen der Bandschreibweise (`Fl.G 5 s`, `Iso.W 4 s`, `Q.W`). Keine KI-typischen Muster (Musterliste ohne Treffer). Erhalten bleiben sollten der knappe Hafenhandbuch-Ton und die klaren Verbotssätze im Nationalparkteil.

## 3. Befunde

| Nr. | Abschnitt | Schwere | Befund | Stand |
|---|---|---|---|---|
| b-001 | 8.1 | gering | „erfragt man“ im Nationalparkteil; die Handlungshinweise sonst im Infinitiv („vor der Anreise erfragen“, „vor der Anfahrt klären“) → „Die Lage der Ankerzone vor der Anreise beim Nationalpark oder über UKW-Kanal 9 erfragen.“ | umgesetzt |

**Hinweise ohne Textänderung:**

- 8.1, Nationalparkteil: „(Stand Dezember 2026)“ und „(Stand 2025)“ stehen nebeneinander. Die Angaben haben verschiedene Quellen (Nautikseite des Nationalparks, Pub. 131); gleichen Stand nur mit Quelle herstellen. Gehört zum Faktenabgleich.
- Funkschreibweise: „UKW-Kanal 9“ in 8.1 ist im Kapitel einheitlich, im Band stehen auch „UKW 17“ und „Kanal 7“. Bandweit nicht vereinheitlicht; keine Änderung im Kapitel.
- Die Tabelle im Kapitel-README zeigt 8.1 und 8.3 noch als `approved`, die Abschnitte selbst stehen für die Lektorate auf `revision` (geöffnet). Erwarteter Zustand bis Peter die Abschnitte schließt; kein Befund.

**Faktenpunkte, an INITIAL #1305 (kein Befund der Schlusskorrektur):** Kabula als Bake NW von Mali Brijun; Saluga-Sektoren und damit die Passierseite in der Ansteuerung Veli Brijun; Tiefen und Liegeplätze in Luka Fažana. Wird dort Text geändert, die Sätze sprachlich kurz nachprüfen.

## 4. Ausgeführte Korrekturen

b-001 ist umgesetzt. Danach wurde der Nationalparkteil neu gelesen; Inhalt, Zahlen und Kennungen sind unverändert. Keine neuen Befunde.

## 5. Ergebnis

| Abschnitt | Ergebnis |
|---|---|
| 8.1 Brijuni | bestanden mit Hinweisen (Faktenpunkte Kabula, Saluga-Seite, #1305) |
| 8.2 Fažanski kanal | nicht geprüft (INITIAL #1305) |
| 8.3 Fažana und Küste bis Rt Barbariga | bestanden mit Hinweisen (Liegen Luka Fažana, #1305) |

3 offene Hinweise, alle Faktenpunkte im INITIAL-Issue #1305; keine offenen Sprachbefunde. Das Ergebnis gilt nur für die Schlusskorrektur dieser Fassung; es belegt weder Struktur noch Fakten. 8.1 und 8.3 bleiben geöffnet; schließen kann nur Peter.
