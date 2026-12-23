# Sprachlektorat – Provence und Golfe du Lion Band 1 (Reviergrundlagen)

Stand 23.12.2026 · Buchbranch `buch/revier-provence-und-golfe-du-lion-grundlagen` (geprüft auf dem Stand nach #2796 und #2797) · Welle 4, Schritt Sprache · Stufe gering
Grundlage: `docs/LEKTORAT.md` (Sprachlektorat), Startnachricht F (`initialisierung/LIESMICH.md`), Stil aus `ghostwriter.yml` → `style` (Präsens, sachlich, Hafenhandbuch-Ton, „nicht ermittelt“ als Kennzeichnung), KI-Muster `templates/qa/ki-muster.yml`. Gelesen: alle 31 Abschnitte (Teil „Manuskript“). Musterprüfung ohne KI (`analyze.py --kind language`): 35 Hinweise, überwiegend Wortwiederholungen bei Fachwörtern (Wind, Sturm, Nebel) und „lange Sätze“ in Tabellen und Listen; diese sind dem Gegenstand geschuldet und nicht geändert.

## Ergebnis kurz

- Der Text ist sachlich, knapp und fachlich sauber. Keine KI-Floskeln, keine ankündigenden Schlusssätze, keine Werbeformeln. Durchgehend Präsens, keine Leseransprache.
- 25 sprachliche Korrekturen in 17 Abschnitten, im selben PR behoben. Inhalt und Angaben unverändert.
- Wiederkehrendes Muster: uneinheitliche Begriffe für dieselbe Sache (Quelle „Seehandbuch“ statt Pub. 131, „nicht geprüft“ / „nennt die Quelle nicht“ statt „nicht ermittelt“, Höchstgeschwindigkeit „gelten höchstens 5 kn“).
- Ergebnis: **bestanden mit Hinweisen** (Sprache). Kein Abschnitt in #1699 abgehakt: Die Abschnittspunkte im INITIAL #1408 sind alle noch offen (Startnachricht F). Nichts geschlossen.

## Korrekturen (behoben im PR)

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| L1 | 1.1 | Zwei Sätze nacheinander mit „Dieser Band“. | Zweiter Satz: „Er bündelt …“. |
| L2 | 1.3 | Amtsdeutsch („ausgewiesenen Abgleich …, keine flächendeckende Neubestätigung“). | „Er gilt für die in diesem Band abgeglichenen Grundlagenangaben und bestätigt nicht alle Revierangaben neu.“ |
| L3 | 2.1 | „schlechten Ruf … schlechtes Wetter … Wetterumschwünge“. | „raues Wetter und plötzliche Umschwünge“. |
| L4 | 2.2 | Dreierreihe „kurz, steil und ermüdend“ mischt Seegang und Wirkung. | „kurz und steil, das Segeln ermüdend“. |
| L5 | 2.3 | Zahlen stoßen aneinander („1981 bis 2010 122 Tage“). | „122 Tage im Jahr (1981 bis 2010)“. |
| L6 | 2.4 | „ist man … ungeschützt“. | „liegt man … ungeschützt“ (Ankerlieger). |
| L7 | 2.5 | „Bei Marseille … bei Ostwind“. | „Vor Marseille …“. |
| L8 | 3.1 | „nennt die Quelle nicht“ weicht von der Kennzeichnung in 1.3 ab. | „ist nicht ermittelt“. |
| L9 | 3.4 | Satz mit 47 Wörtern hinter Doppelpunkt. | In zwei Sätze geteilt. |
| L10 | 3.4 | „Gemessen ist Ähnliches:“ holprig. | „Messungen bestätigen solche Höhen.“ |
| L11 | 4.1 (2×) | „gelten höchstens 5 kn“ (Zahlwort als Subjekt). | „gilt eine Höchstgeschwindigkeit von 5 kn“ bzw. „gilt die Grenze von 5 kn“. |
| L12 | 4.3 | Doppelter Einstieg (SHOM zweimal in zwei Sätzen). | Zusammengezogen. |
| L13 | 4.3 | „nicht geprüft“ statt Kennzeichnung nach 1.3. | „nicht ermittelt“. |
| L14 | 4.4 | 300-m-Regel ein zweites Mal ausformuliert (steht in 4.1). | Verweis auf 4.1, die Ausnahme für die Hafenzufahrten bleibt. |
| L15 | 4.4 | „Tagsüber steht … ein Ball … oder zwei Bälle“ (Kongruenz). | „zeigt der Signalmast einen schwarzen Ball … oder zwei schwarze Bälle“. |
| L16 | 4.4 | „heute (Stand September 2026)“ doppelt. | „heute“ gestrichen. |
| L17 | 4.4 | „der Viadukt“ / „das Eisenbahnviadukt“ im selben Abschnitt. | Einheitlich maskulin. |
| L18 | 4.4 | „nicht ermittelt; sie stehen in den Hafenkapiteln“ widersprüchlich, Hafenteile sind eigene Bände (S1). | „hier nicht ermittelt; sie gehören in die Hafenbände“. |
| L19 | 5.1 | „geht es vor dem Auslaufen ab“ (Bezug unklar). | „geht das Formular …“. |
| L20 | 6.1 | „reichen der Meeresnaturpark und die Reserve … bis Leucate“: Die Reserve reicht nach 6.4 nur von Cap Peyrefite bis Banyuls. | Satz getrennt: Park bis Leucate, „dazu kommt vor Banyuls die Reserve“. |
| L21 | 6.2, 6.4 | Quelle „Seehandbuch (Berichtigungsstand 2026)“; sonst überall „Pub. 131“. | „Pub. 131 (Stand 2026)“. |
| L22 | 6.3 | „Korallenriffen (Coralligène)“: Das Coralligène ist kein Korallenriff, sondern von Kalkalgen aufgebauter Hartboden. | Begriff berichtigt. |
| L23 | 6.3 | H3 aus dem Strukturlektorat: Ankerregeln 24 m / 45 m in 6.3 und 6.5. | In 6.3 Verweis „(Erlasse in Abschnitt 6.5)“; Zahlen unverändert. |

(L11 und L21 je zwei Fundstellen; zusammen 25 Änderungen.)

## Hinweise (nicht behoben, für Fakten- oder Schlussschritt)

- H1 3.3: „In Port-Vendres steigt das Wasser bei Springzeit um etwa 0,4 m, bei Nippzeit um 0,3 m“ passt nicht zur Tabelle darunter (0,4 m und 0,3 m sind dort Hochwasser über Kartennull, der Springhub ist 0,2 m). Bedeutungsänderung, daher nicht geändert: Fakten-Schritt.
- H2 4.4: „Das Ministerium rät, UKW dem Telefon vorzuziehen“: Welches Ministerium, ist nicht gesagt. Quelle nachsehen (Fakten-Schritt).
- H3 2.2, 2.3: Böen in km/h (Météo-France, Figaro Nautisme), sonst Wind in kn bzw. Beaufort. Umrechnung in kn bei der Schlusskorrektur erwägen.
- H4 6.3 / 6.5: „über 45 m“ (6.3, Seiten des Parks) gegen „ab 45 m“ (6.5, Erlass). Nur mit Quelle angleichen (Fakten-Schritt).
- H5 Kapitel 5: Abschnittstitel „Was die Vorlage regelt“ (aus dem Strukturlektorat H1) bleibt offen; eigener Auftrag.

## Nicht geändert

Fachwiederholungen (Wind, Sturm, Nebel, Südost) in den Windabschnitten, Listen in 2.4, 3.2, 3.4, 6.7 und 6.8 sowie die Tabellen in 3.3 und 4.2: dem Gegenstand angemessen.
