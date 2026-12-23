# Sprachlektorat – Ionisches Meer Band 1 (Reviergrundlagen)

Stand 23.12.2026 · Buchbranch `buch/revier-ionisches-meer-grundlagen` (geprüft an d39866c, nach Merge von Struktur #2739 und Strecken #2741) · Welle 2, Sprache Ionisch · Stufe gering
Grundlage: `docs/LEKTORAT.md` (Sprachlektorat), Startnachricht F, Stilprofil `ghostwriter.yml` → `style` (Präsens, sachlich, Hafenhandbuch-Ton, keine Leseransprache als Grundform), `templates/qa/ki-muster.yml`, `templates/qa/feuerkennungen.yml`.
Gelesen: Manuskript aller 33 Abschnitte (6 Kapitel), Strukturbericht `strukturlektorat-2026-12-23.md` (Hinweise für die Sprache). Keine Quellen nachgelesen (Sprachprüfung, kein Faktenabgleich).

## Ergebnis kurz

- Der Band ist sprachlich sauber: Präsens, sachlicher Ton, kurze Sätze, keine KI-Floskeln, keine ankündigenden oder zusammenfassenden Schlusssätze, keine Werbeformeln.
- 15 Sprachbefunde, alle im selben PR behoben (Bezug, Terminologie, Doppelungen, Satzbau). Inhalt und Angaben unverändert.
- Ergebnis: **bestanden mit Hinweisen** (H1–H5 offen, keine blockierend).
- NACHARBEIT #1658 **nicht abgehakt**: Im INITIAL #1338 ist kein Abschnittspunkt erledigt (Startnachricht F). Kein Abschnitt kann geschlossen werden; Schlusskorrektur und Fakten fehlen ohnehin.

## Befunde und Behebung

| Nr | Abschnitt | Befund | Behebung (PR) |
|---|---|---|---|
| L1 | 1.1 | „Die beiden letzten Bände wenden sich nach Osten“ bezieht sich grammatisch auf die zuletzt genannten Bände (Zakynthos, Messenien), gemeint sind zwei weitere. | Bände „Golf von Patras“ und „Kanal von Korinth und Golf von Korinth“ genannt. |
| L2 | 2.2 / 2.4 | Regenzeit September bis April steht in beiden Abschnitten. | In 2.2 durch „(Regenzeit siehe 2.4)“ ersetzt. |
| L3 | 3.5, 6.3 | „Ausgabe 2026 der Sailing Directions“ / „Ausgabe 2026 der Pub. 132“ statt der in 1.2 eingeführten Form. | „Pub. 132 (2026)“. |
| L4 | 6.2 | „Pub. 140 (Stand 2026)“, sonst „Pub. 140 (2025)“ (1.2, 4.5). | „Pub. 140 (2025)“. |
| L5 | 4.1 | „nur über Leuchtfeuer … gekennzeichnet“. | „durch“. |
| L6 | 4.2 | „Leuchtturmliste“ (kein Fachwort). | „Leuchtfeuerliste“. |
| L7 | 4.2 | Feuerkennungen in Form `Fl W 10 s`, `Fl(2) W 6 s` statt Buchform (#1102). | 16 Kennungen auf `Fl.W 10 s`, `Fl(2)W 6 s`, `LFl(2)W 15 s` angeglichen (Tabelle, Text, Prüfvermerk). |
| L8 | 4.4 | „ab 05:40 UTC“ widerspricht der Sendezeitenliste (erste Sendung 01.40); Nachsatz „das stimmt mit der Angabe oben überein“ ist Arbeitsnotiz. | „ab 05:40 UTC“ und Nachsatz gestrichen, Zeiten bleiben im zweiten Absatz. |
| L9 | 5.1 | „vor jeder Reise zu prüfen“ doppelt zum Gewähr-Absatz („Maßgeblich sind die zum Zeitpunkt der Reise geltenden Vorschriften“). | Halbsatz gestrichen. |
| L10 | 5.2 | Doppelte Verneinung „Kein Grenzhafen heißt nicht, dass keine Formalitäten anfallen“. | „Auch ohne Grenzhafen fallen Formalitäten an: …“ |
| L11 | 5.3 | Einleitung der Liste ohne Verb. | „… stehen unten von Nord nach Süd …“ |
| L12 | 5.4 | Steuer im Text nicht benannt (nur im Titel), „vor der Ankunft“ widerspricht „spätestens am Tag, an dem das Boot griechische Gewässer erreicht“. | „die Kreuzfahrtsteuer TEPAI“; „und zwar vor der Ankunft …“ gestrichen, die genauere Fälligkeit bleibt. |
| L13 | 5.7 | „Grenzkontrollstelle“, in 5.2 „Grenzübergangsstelle“. | Vereinheitlicht. |
| L14 | 5.7 | Kommaspleiß „… nicht vorgesehen, wer die Erfassung verweigert …“; „Einreise in Korfu“ enger als 5.2 (17 Grenzhäfen). | Semikolon; „im ersten Grenzhafen, meist Korfu (Liste in 5.2)“. |
| L15 | 6.6 | „weiß die örtliche Hafenpolizei Bescheid“ (umgangssprachlich). | „gibt … Auskunft“. |

## Hinweise (offen, nicht blockierend)

- **H1 Prüfvermerke im Lesetext** („wurde nicht ermittelt“, rund 15 Stellen, z. B. 2.5, 4.2, 4.3, 5.5, 6.5): bewusst nach 1.2 („deutlicher Prüfvermerk“), nicht geglättet. Fallen mit dem Faktenabgleich weg.
- **H2 Referierende Quellenangaben** („eine Quelle … eine zweite … eine dritte“ 2.2, „ein Segelportal“ 4.4/5.6, „eine Revierseite“ 5.8): sprachlich vertretbar und vom Stilprofil gefordert (Quelle nennen); genauere Quellennamen gehören zum Einarbeiten.
- **H3 Namensformen** Kerkyra/Kerkira, Pilos/Pylos, Patra/Patras: Funkrufnamen und EU-Liste bewusst in Originalform; 1.3 („eingeführte deutsche Namen“) weicht vom Stilprofil ab (Autorentscheidung, schon im Strukturbericht).
- **H4 Für die Schlusskorrektur:** Maßstab „1: 500.000“ (4.3, Leerzeichen), Uhrzeiten „05.40“ neben „8 bis 22 Uhr“ (4.4, 5.8), „bekanntgemacht“ (6.2).
- **H5 4.2** „Eine 2025 überarbeitete Leuchtfeuerliste“ nennt keine Quelle, 1.2 nennt Pub. 113 (Nov. 2025) als Abgleichsausgabe, der Absatz sagt aber „Ob die übrigen Feuer … unverändert bestehen, wurde nicht ermittelt“: Faktenpunkt (INITIAL #1338), kein Sprachbefund.

## Grenzen

Nur Manuskripttext geprüft; Kopf, Ziel und Kurzbeschreibung waren Teil des Strukturlektorats. Abschnitt 3.5 hat `approvals.writing: true`; dort nur L3 (Quellenform), Inhalt unverändert. Kein Abschnitt ist abgeschlossen (`section: false` überall).
