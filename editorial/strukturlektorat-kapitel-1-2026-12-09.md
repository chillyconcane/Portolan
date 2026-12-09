# Strukturlektorat Kapitel 1 – Wind und Wetter

**Buch:** Das Revier im Überblick (Serie Adria, Band 1)
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, unabhängige Prüfung durch einen eigenen Prüfdurchgang (Hilfsagent, Modellklasse groß)
**Datum:** 09.12.2026
**Geprüfte Fassung:** Buchbranch `buch/das-revier-im-ueberblick`, Commit `3a2fcff960f483f99a9a666d679ef869ba039411`
**Umfang:** Abschnitte 1.1 bis 1.4 (Manuskript, Ziel, Kurzbeschreibung) und Kapitel-README, vollständig gelesen.
**Gelesene Referenzen:** `ghostwriter.yml` (Projekt, `style`, Gliederung), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (Buchtext), `templates/qa/ki-muster.yml`, `research/portolan-revieruebersichten-regeln.md`, Abschnitte 2.2 und 3.2 zum Abgleich von Doppelungen und Verweisen, frühere Befunde zu Kapitel 1 in `editorial/*.yml`.
**Nicht geprüft:** Fakten, Zahlen und Quellen (Faktenabgleich gehört in den INITIAL-Issue #1304), Sprache und Rechtschreibung (eigene Prüfarten).

## Vorbefunde aus dem Gesamtlektorat vom 07.12.2026

Die zwei mittleren Befunde aus `editorial/gesamtlektorat-2026-12-07.yml` sind in der Fassung vom 07.12.2026 (Commit `0dc9e2b`, Überarbeitung nach dem Regelwerk) gelöst und dort auf `erledigt` gesetzt:

- b-001 (1.1): Unfallbericht und wiederholender Schlussabsatz mit metatextuellem Einschub sind entfallen.
- b-002 (1.2): „Wasserstau und Acqua alta“ ist auf einen Absatz mit Verweis auf 2.2 gekürzt. Ein kleiner Rest steht unten als b-008.

## Gesamteinschätzung

Das Kapitel ist sachlich, im Präsens, ohne Anekdoten und ohne Quellenmarker im Lesetext. Borapforten, weiße und schwarze Bora, Böenfront und Downburst werden vor ihrem Gebrauch eingeführt. Erhalten bleiben sollen der Gang Wirkung → Wetterlage → Windwechsel → Planung in 1.1, die vorsichtigen Einschränkungen, der knappe Verweis von 1.2 auf 2.2 und die Erklärung der Winde um die Gewitterzelle in 1.4.

Strukturell tragen nicht: der allgemeine Block zu Wetterinformationen in 1.1, der 3.2 doppelt; dasselbe Leerziel in allen vier Abschnitten; die Gliederung von 1.4 ab „Welche Richtung ist sicher?“ mit belehrendem Schlussabschnitt; der Absatz „Kapitelzusammenführung“ der README, der einen nicht mehr gültigen Prüfstand meldet.

## Befunde

| ID | Abschnitt | Schweregrad | Befund | Richtung |
|---|---|---|---|---|
| b-001 | 1.1 Vorzeichen und Törnplanung | mittel | Block DHMZ, Küstenfunk, Sendeplan, NAVTEX ist nicht borabezogen, doppelt 3.2 (anderer Zeitstand) und 1.4, trennt den Ausweichhafen-Absatz von seinem Bezug | Sendeplan, Kanäle, NAVTEX nach 3.2; in 1.1 Borabezogenes mit Verweis; Ausweichhafen-Absatz nach vorn; „ohne Gewähr“ durch Prüfauftrag ersetzen |
| b-002 | 1.1–1.4 Ziel | mittel | Gleiche Arbeitsregel als Ziel in allen Abschnitten | Abschnittseigene Ziele |
| b-003 | README | mittel | „Kapitelzusammenführung“ meldet Lektorate der Fassung vom 06.12.; Kapitelstatus `ready_for_approval` bei vier offenen Abschnitten | Absatz auf Ist-Stand; Status nur mit Freigabe |
| b-004 | 1.4 Welche Richtung ist sicher? | mittel | Überschrift deckt Ausrüstung und Blitzschutz nicht; Seeraum-Absatz abgerissen | Teilen in „Schutzplatz oder Seeraum“ und „Schiff und Besatzung vorbereiten“ |
| b-005 | 1.4 Warnungen und Beobachtung | mittel | Wiederholung und mahnender Schlusssatz | Eigenes an „Entstehung und Entwicklung“, Funk-Verweis auf 3.2, Schlusssatz streichen |
| b-006 | 1.1, 1.2, 1.3 | gering | „Anlaufweg“ vor der Einführung gebraucht, zweimal eingeführt | In 1.1 einführen, danach nur verwenden |
| b-007 | 1.2 Wetterwechsel | gering | Wiederholt 1.1 und verweist dann darauf | Auf Verweissatz kürzen |
| b-008 | 1.2 Wasserstau und Acqua alta | gering | Zweite Seiche-Definition, „Wasserstau“/„Windstau“ | Seiche nur nennen, „Windstau“ |
| b-009 | 1.1 Weiße und schwarze Bora | gering | „Tagbora/Nachtbora“ ungeklärt eingeführt | Satz streichen |
| b-010 | 1.1 Vom Jugo zur Bora | gering | Lehrsatz als Abschluss | Streichen |
| b-011 | 1.3 | gering | Thermische Überlagerung doppelt, Nachtsatz ohne Bezug, belehrender Schluss | Zusammenführen, Schluss als Planungsaussage |
| b-012 | 1.4 Nevera und Neverin; Liegeplatz | gering | Folgerung zur Tageszeit über das Belegte hinaus; Überschrift passt nicht | Auf Jahreszeit begrenzen; Überschrift anpassen |
| b-013 | 1.1 Kurzbeschreibung | gering | Titel „an beiden Küsten“, Kurzbeschreibung ohne Küstenunterschied | Kurzbeschreibung ergänzen |
| b-014 | Kapitel | gering | Kompakte Einordnung nach Jahreszeit und Gebiet fehlt; nicht zwingend | Optional, nur aus vorhandenen Aussagen |

Befunddatei: `editorial/strukturlektorat-kapitel-1-2026-12-09.yml`.

## Ergebnis (erster Durchgang)

- 1.1: bestanden mit Hinweisen
- 1.2: bestanden mit Hinweisen
- 1.3: bestanden mit Hinweisen
- 1.4: nicht bestanden (b-004, b-005)
- Kapitel-README: nicht bestanden (b-003)

**Kapitel 1 gesamt: nicht bestanden.** Prüfprotokoll mit Ergebnis `failed` und 14 offenen Hinweisen.
