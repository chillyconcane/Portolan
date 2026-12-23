# Strukturlektorat mit Ausführlichkeit – Côte d'Azur Band 1 (Reviergrundlagen)

Entwurfs-PR: #2737 · Stand 23.12.2026 · Buchbranch `buch/revier-cote-d-azur-grundlagen` (geprüft auf 9cf5613, Korrektur 43c9cef) · Welle 2, Schritt Struktur · Stufe gering
Grundlage: `docs/LEKTORAT.md`, Startnachricht F (`initialisierung/LIESMICH.md`), Stimme aus `assistant.yml`. Gelesen: alle 28 Abschnitte (Teil „Manuskript“), INITIAL #1332.
Vorprüfung `ausfuehrlichkeit.py`: 28 Abschnitte, Bandmedian 108 Wörter, 9 Hinweise (kein Bandauszug vorhanden). Nach der Korrektur: Median 117, 9 Hinweise.
Quellenabgleich für die Ausführlichkeit: Pub. 131 (19. Aufl. 2025, Stand 27.08.2026), Sector 9 (9.1, 9.38–9.74), gezielte Stichwortsuche in `quellen-extrakt/pub131-2026.json`.

## Ergebnis kurz

- Gliederung folgt dem Grundgerüst (Gebrauch, Wind, Strom/Seegang, Seezeichen/Funk, Formalitäten, Schutzgebiete). Hauptproblem: dieselben Hafenangaben (Saint-Raphaël, Nizza, Monaco) standen bis zu viermal im Band (2.3, 2.4, 2.5, 3.1, 3.3), dazu falsche Verweise und ein falscher Bandaufbau in 1.1.
- 13 Strukturbefunde, alle im Entwurfs-PR behoben (nur Streichen, Verschieben, Verweise berichtigt; kein neuer Sachinhalt).
- Ausführlichkeit: 16 ausreichend, 11 strecken, 1 knapp (Quellen ausgeschöpft).
- Ergebnis: **bestanden mit Hinweisen** (Struktur, Fassung 43c9cef). Kein Abschnitt im NACHARBEIT-Issue #1653 abgehakt: kein Abschnittspunkt im INITIAL #1332 ist erledigt (Startnachricht F). Nichts geschlossen.

## Strukturbefunde (behoben im PR)

| Nr | Abschnitt | Befund | Behebung |
|---|---|---|---|
| S1 | 1.1 | „Die Kapitel 2 bis 5 folgen der Küste: Toulon … Menton“ beschreibt die Hafenbände, nicht diesen Band (Kapitel 2–6 sind Sachkapitel). Falsche Leseanleitung. | Satz gestrichen; Bandaufbau unter „strecken“. |
| S2 | 1.2 / 1.3 | „Bearbeitungsstand“ und „Redaktionsstand“ gehören zur Aktualität (1.3), nicht zur Quellenangabe; „Stand 2011“-Erklärung doppelt. | Beide Absätze nach 1.3 verschoben, doppelter Satz gestrichen. |
| S3 | 1.2 | Neue Abgleichsausgabe stand vor der „bisherigen Textgrundlage“; Satz „Was über die Vorlagen hinausgeht …“ doppelt zu 1.3. | Reihenfolge: bisherige Grundlage, dann Abgleichsausgabe; Satz gestrichen. |
| S4 | 1.2 → 1.5 | Absatz zur Genauigkeit der Positionsangaben gehört zu „Angaben und Abkürzungen“. | Nach 1.5 verschoben (1.5 ist damit nicht mehr reine Liste). |
| S5 | 2.3 | Hafenliste Monaco/Nizza doppelt zu 3.1 und 3.3. | Zu einem Satz mit Verweis auf 3.1 und 3.3 zusammengezogen. |
| S6 | 2.5 / 3.3 | Saint-Raphaël (Südwind), Nizza, Monaco fast wörtlich in 2.5 und 3.3. | In 2.5 nur der Windteil (Saint-Raphaël bei Nordwest), Verweis auf 3.3. |
| S7 | 3.3 | Verweis „siehe Abschnitt 1.4“ für Wetterberichte falsch. | → Abschnitt 4.5. |
| S8 | 4.4 | Nizza: Regeln für Segler und < 20 m doppelt zum Absatz nach Pub. 140 (Stand 2026). | Doppelte Sätze im Nizza-Punkt gestrichen, Sperrgebiet bleibt. |
| S9 | 4.4 / 5.3 | Monaco-Voranmeldung 48/24 h doppelt; gehört zu den Formalitäten. | In 4.4 gestrichen, bleibt in 5.3. |
| S10 | 4.5 | „Zu Wetterberichten enthält die NGA-Unterlagen nichts.“ Quellenbemerkung ohne Nutzen für den Leser. | Gestrichen. |
| S11 | 5.2 | Einstieg mit Handelsschiffsregeln (Tanker, Gefahrgut, Paris MoU) ohne Bezug zur Zielgruppe; Marineübungen gehören zu Kapitel 6; Verweis „Abschnitt 1.6“ für Schutzgebiete falsch. | Handelsschiffsblock gestrichen, Marineübungen nach 6.3, Verweis → Kapitel 6. |
| S12 | 5.3 / 6.4 | Sperrgebiet Hubschrauberlandeplatz Cap-d’Ail–Fontvieille doppelt. | In 5.3 gestrichen, bleibt in 6.4. |
| S13 | 6.5 / 6.2, 6.6 | Rade d’Hyères (> 24 m Ankerverbot) doppelt zu 6.2; „(siehe oben)“ unklar. 6.6: Villefranche/Beaulieu doppelt zur Liste nach Pub. 140. | 6.5 Satz gestrichen, Verweis → 6.2; 6.6 erster Satz gestrichen. |

## Hinweise (nicht behoben)

- H1 2.1: letzter Satz wiederholt 2.4 (Cannes, Ost- und Westwind im Sommer). Im Überblick vertretbar; beim Strecken von 2.1/2.4 auflösen.
- H2 6.1: „Die folgende Übersicht nennt, was die NGA-Unterlagen 2011 verzeichnet“ stimmt nicht mehr (6.2–6.6 nutzen Faltblätter 2025/26, Erlasse, Pub. 140). Beim Strecken von 6.1 berichtigen.
- H3 1.3: „Die Vorlagen sind von 2011“ steht neben der Abgleichsausgabe 2025 (1.2). Beim Sprachlektorat angleichen.
- H4 Abschnittsköpfe: „Ziel des Abschnitts: Der Abschnitt erklärt …“ ist Platzhalter, die Kurzbeschreibung ist in jedem Abschnitt die des Kapitels. Kein Manuskripttext; für W0/Beschreibung oder einen eigenen Auftrag.
- H5 2.5 ist nach S6 sehr knapp. Alternative: mit 3.3 zusammenlegen (Strukturänderung über `ghostwriter.yml`, Titel stehen in #1332/#1653); sonst strecken (siehe unten).
- H6 Sprache: „die NGA-Unterlagen nennt/regelt/verlangt“ (Numerus) mehrfach, „Die Funkangaben den NGA-Unterlagen“ (4.4). Für das Sprachlektorat.

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / vermutliche Quelle |
|---|---|---|
| 1.1 Überblick | strecken | Aufbau dieses Bands (Kapitel 2–6) und die folgenden Bände der Serie in Fahrtrichtung West→Ost. Quelle: Serienaufbau (`ghostwriter.yml` der Buchbranches, Gesamtübersicht #1337). |
| 1.2 Grundlage | ausreichend | |
| 1.3 Wie aktuell die Angaben sind | ausreichend | (H3) |
| 1.4 Namen | knapp, Quellen ausgeschöpft | Gegenstand klein. |
| 1.5 Angaben und Abkürzungen | ausreichend | (nach S4) |
| 1.6 Was dieses Buch nicht ersetzt | ausreichend | |
| 2.1 Überblick | ausreichend | Pub. 131 9.1 ausgewertet. |
| 2.2 Mistral | strecken | Mistral um die Îles d’Hyères und am Cap Camarat „nicht ermittelt“. Quelle: Météo-France (Klimaseiten, Guide marine), Pub. 140 Klimateil; Pub. 131 9.46/9.49 nennt mistralgeschützte Buchten (Cavalaire, Briande, Golf von Saint-Tropez). |
| 2.3 Ost- und Südostwind | ausreichend | (nach S5) |
| 2.4 Sommerwind an der Riviera | strecken | Land- und Seewind, Thermik im Golf von Saint-Tropez, Gewitter Spätsommer/Herbst (Kapitelbeschreibung verspricht sie). Quelle: Météo-France, Pub. 140 (Klima). |
| 2.5 Wind und Häfen | strecken | Pub. 131: Baie de Cavalaire mistralgeschützt, bei E bis SW unhaltbar (9.46); Baie de Briande mistralgeschützt, seewärts offen (9.46); Reede Saint-Tropez mistralgeschützt, offen bei E/SE (9.49); Saint-Raphaël kurze See bei NW (9.53). Oder H5. |
| 3.1 Gezeiten und Wasserstand | strecken | Monaco fehlt: Pub. 131 9.72 Tidenwerte (HAT 0,6 m, MHWS 0,5 m, MSL 0,43 m). Antibes (9.64) steht schon drin. |
| 3.2 Strom | ausreichend | |
| 3.3 Seegang und Schwell | strecken | Wellenhöhen bei Mistral (Îles d’Hyères, Camarat) und bei Ostlagen „nicht ermittelt“. Quelle: Météo-France / CANDHIS-Messbojen (Porquerolles, Nice), Pub. 140. |
| 4.1 Betonnung | strecken | Gelbe Tonnen der 300-m-Uferzone und Zufahrtskanäle (ZIEM) fehlen. Quelle: Préfecture maritime (Arrêtés Plages), Pub. 140. |
| 4.2 Große Leuchtfeuer | ausreichend | (Kennungen Pub. 113 2011, Abgleich 2025 offen im INITIAL-Fachabgleich) |
| 4.3 Seekarten | ausreichend | |
| 4.4 Funk und Verkehrsregeln | ausreichend | |
| 4.5 Wetterberichte | ausreichend | |
| 5.1 Überblick | strecken | 18 Wörter; Inhalt von 5.2/5.3 und Stellung Monacos (EU-Zollgebiet, nicht Schengen) kurz einordnen. Quelle: Textvorschlag mit Belegen im INITIAL #1332, Nachlauf 13.12.2026. |
| 5.2 Frankreich | strecken | Mehrwertsteuer/vorübergehende Verwendung für Drittstaatsyachten, Versicherung, Anerkennung von Führerscheinen, Liegeplatzbuchung „nicht ermittelt“. Quelle: douane.gouv.fr, ecologie.gouv.fr (plaisance), Hafenportale. |
| 5.3 Monaco | strecken | EU/Schengen-Stellung: belegter Textvorschlag im INITIAL #1332 (Nachlauf 13.12.); Inhalt der Sperrzone Arrêté ministériel 2026-489: Journal de Monaco; Ankerregeln: Direction des Affaires Maritimes Monaco. |
| 6.1 Überblick | strecken | Kurz die Gebiete von 6.2–6.6 einordnen (intern), Quellenbemerkung berichtigen (H2). |
| 6.2 Nationalpark Port-Cros | ausreichend | |
| 6.3 Île du Levant und die Reede von Toulon | ausreichend | |
| 6.4 Weitere Gebiete | ausreichend | Liste ist dem Gegenstand angemessen; Pelagos-Verhaltensregeln wären über sanctuaire-pelagos.org belegbar (Randfund). |
| 6.5 Ankern über Seegraswiesen | ausreichend | |
| 6.6 Löschflugzeuge | ausreichend | |

„Strecken“ ist je ein eigener Schreibauftrag (nur belegbare Angaben, Browser erlaubt). Danach Strukturlektorat für den Abschnitt wiederholen.

## Offen

- NACHARBEIT #1653 nicht abgehakt, nichts geschlossen: alle 28 Abschnittspunkte in #1332 offen, dazu bandweit EU/Schengen (np-20261207-eu-grundlagen, wesentlich).
- Sprachlektorat und Schlusskorrektur folgen nach dem Strecken.
