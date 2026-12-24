# Rundumprüfung (Struktur mit Ausführlichkeit, Sprache, Schlusskorrektur) – Provence und Golfe du Lion, Band 5 (Marseille und die Calanques)

Stand 24.12.2026 · Buchbranch `buch/revier-provence-und-golfe-du-lion-marseille-und-die-calanques` (Ausgang c7a2e62, Korrekturen in diesem PR) · Vollbehandlung Q4.3 · Stufe gering
Grundlage: `docs/LEKTORAT.md`. Gelesen: alle 8 Abschnitte (Teil „Manuskript“, dazu die Recherche-Blöcke), NACHARBEIT #1703, `ghostwriter.yml` (Beschreibung). Quellenabgleich für die Ausführlichkeit: Pub. 131 (19. Aufl. 2025, Stand 27.08.2026), Abschnitte 9.23 bis 9.29, Pub. 140 (2025) PDF-S. 280, Pub. 113 für zwei Feuer, gezielt aus `quellen-extrakt/`. Keine Faktenprüfung gegen Betreiberquellen (gehört in INITIAL #1415).
Umfang: 8 Abschnitte, zusammen etwa 34,5 KB Text (1,8 bis 6,8 KB je Abschnitt).

## Ergebnis kurz

- Der Band ist als Revierbeschreibung lesbar: kein Quellenreferat-Stil, Hafendaten aus Q4.2 sind mit „Stand 12/2026“ und Quellenhinweis gekennzeichnet. Die Pflichtangaben stehen im Text, Lücken sind als „nicht belegt“ markiert.
- Ausführlichkeit: 5 ausreichend (1.2, 2.1, 2.2, 3.1, 4.1), 3 strecken (1.1, 3.2, 4.2). Keiner „knapp, Quellen ausgeschöpft“.
- 12 Sprach- und Sachkorrekturen sind im PR umgesetzt (Tabelle unten), dazu die Angleichung aller Feuerkennungen auf die Zielform nach `templates/qa/feuerkennungen.yml` (24 Stellen in 1.1, 1.2, 2.1, 3.1, 4.1).
- 11 Hinweise offen (siehe `lektorat-rundumpruefung-2026-12-24.yml`), davon 6 Struktur und Ausführlichkeit, 4 Fakt und Kontinuität, 1 Bandbeschreibung.
- Ergebnis: Struktur **bestanden mit Hinweisen**, Sprache **bestanden** (Fassung nach den Korrekturen), Schlusskorrektur **bestanden**. Haken im NACHARBEIT-Issue #1703: Schlusskorrektur und Sprachlektorat in allen 8 Abschnitten, Strukturlektorat nur in 2.1 und 3.1 (ausreichend, nur Faktenfragen offen). Keine Abschlüsse, keine Freigabe.

## Strukturbefunde (offen)

| Nr | Abschnitt | Befund | Richtung |
|---|---|---|---|
| b-013 | 1.1 | Der Block „Vieux-Port: Capitainerie und Liegeplätze“ steht hinter den Häfen von L'Estaque, wirkt dort wie deren Unterabschnitt. | Unter „Vieux Port“ (Ort Marseille) verschieben. |
| b-015 | 1.2 | Pointe Rouge steht zweimal („### Pointe Rouge“ und „Südhäfen“); Prado, Madrague und Goudes werden in einem Sammelabsatz als „nicht belegt“ geführt. | Hafendaten in den jeweiligen Ortsabschnitt, „nicht belegt“ dort vermerken (Madrague und Goudes in 3.1). |
| b-016 | book | „Redaktionsstand“ und „Positionsangaben“ sind bandweite Hinweise, stehen aber nur in 1.2. | Im Bandvorspann bzw. Grundlagenband bündeln. |
| b-019 | 2.2 | Beginnt mit „####“ ohne „###“-Überschrift; „Lage von Cambara und Sanlafond“ steht nach den Liegezonen, gehört dazu. | Überschriften ordnen, Lage und Liegezonen in einem Absatz. |
| b-022 | 3.2 | Regeln für Fahrzeuge unter 24 m stehen in zwei Absätzen („Nationalpark“, „Pflichtzonen“) mit Überschneidung (gelbe Bojen). | Zu einem Absatz „Fahrt und Ankern im Nationalpark“ zusammenführen. |

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt (Quelle) |
|---|---|---|
| 1.1 Marseille | strecken (b-014) | Lotsenstationen Marseille und Endoume mit Funkkanal 8 (Pub. 131 9.27), Digue des Catalans, Telefon und Funk der Verkehrszentrale und Hafenmeister, Verhalten bei Löschflugzeugen (0,25 sm Abstand rechtwinklig zur Anflugachse, eine Stunde frei; Pub. 140). |
| 1.2 Endoume, Reeden, Südhäfen | ausreichend | Prado, Madrague und Goudes „nicht belegt“ (Q4.2). |
| 2.1 If, Pomègues, Ratonneau, Port du Frioul | ausreichend | |
| 2.2 Kabel, Riffe, Ankerplätze | ausreichend | |
| 3.1 Cap Croisette, Planier, Riou | ausreichend | Anse des Goudes als Ankerbucht für Yachten (Pub. 131 9.25) nur indirekt. |
| 3.2 Die Calanques | strecken (b-021) | Der Titel verspricht die Calanques, beschrieben sind Landmarken und Regeln. Sormiou, Morgiou, Sugiton, Port-Pin, En-Vau fehlen als Ankerbuchten (Parkseite `calanques-parcnational.fr`, Pub. 131 gibt nur Landmarken). |
| 4.1 Cassis | ausreichend | Hafeneinfahrt ohne Breite und Tiefe (nur Hafenführer). |
| 4.2 Port-Miou | strecken (b-024) | Liegeplatzzahl und Reservierungsweg der Festmachertonnen (Betreiberquelle `src-portmiou-west` steht im Recherche-Block, nicht im Text), Hinweis auf die 20-m-Grenze aus 3.2. |

Strecken heißt belegbare Angaben ergänzen, nie Fülltext (Q4.4).

## Sprachlektorat und Schlusskorrektur

Umgesetzt im PR (alle `erledigt`):

| Nr | Abschnitt | Vorher | Nachher |
|---|---|---|---|
| b-003 | 1.1 | „Er zieht sich 3,7 sm an der Küste entlang“ (Bezug auf die Digue; 3,7 sm gilt für den Hafen) | „Der Hafen zieht sich 3,7 sm … entlang; die Digue du Large ist 3,5 sm lang“ (Pub. 131 9.27) |
| b-004 | 1.1 | „für Gefahrgut ab 50 m“ | „für Fahrzeuge über 50 m mit Öl oder Gefahrgut an Bord“ (Pub. 131 9.27: over 50 m) |
| b-005 | 1.1 | „Im Nordteil des Golfs …“ zweimal in zwei Sätzen | „Dort kann auf 15 bis 20 m … geankert werden“ |
| b-006 | 1.2 | „ein auffälliges Denkmal, 1 sm östlich auf dem Hügel Notre-Dame de la Garde“ (Bezug unklar) | „… ein auffälliges Denkmal. 1 sm östlich steht auf einem Hügel die Kirche Notre-Dame de la Garde, …“ |
| b-007 | 1.2 | „bietet … guten Ankerplatz“ | „bietet … einen guten Ankerplatz“ |
| b-008 | 2.2 | Satz zur Liegezone unter 10 m steht in „Lage“ noch einmal | Wiederholung gestrichen |
| b-009 | 3.1 | Sainte-Baume zweimal (15 sm östlich von Marseille; 16 sm ostnordöstlich von Cap Croisette, im Riou-Absatz) | in einem Satz zusammengeführt, Riou-Absatz bereinigt |
| b-010 | 3.2 | „Cap Morgiou … ist eine Klippe mit zwei alten Batterien“ (Pub. 131: cliff) | „eine Felswand, auf der zwei alte Batterien stehen“ |
| b-011 | 3.2 | „gelben Tonnen … Festmachertonnen“, daneben „gelben Bojen“; Riou-Ankerzone doppelt | „gelben Bojen … Festmacherbojen“, Doppelung gestrichen |
| b-012 | 4.2 | „Schutz auf 6 bis 7 m“; „eine Rohrleitung“ | „Schutz bei 6 bis 7 m Wassertiefe“; „eine Unterwasser-Rohrleitung“ |
| b-018 | 2.1 | „Leuchttonne“ im Text, „Süd-Kardinalbake“ im Feuerabsatz (Pub. 113 Nr. 6662: buoyant beacon) | „Süd-Kardinal-Leuchttonne“ |
| b-001 | 1.1 bis 4.2 | „Hafenregeln.. Ergänzende“ im Recherche-Block aller Abschnitte | ein Punkt |

Feuerkennungen: alle 24 Stellen im Manuskriptteil auf die Zielform gebracht (`Fl.G 4 s`, `Fl(2)R 6 s`, `Oc(3)G 12 s`, `Iso.G 4 s`, `Q.R`, `Q(9)W 15 s`, `Q(6)+LFl.W 15 s`). Die Farbe stand überall in der Vorlage. Höhe und Tragweite unverändert. Die Recherche-Blöcke mit älteren Schreibweisen (3.1, Pub. 113 Nr. 6680) bleiben als Beleg unverändert.

Offen: b-017 (2.1 „Einfahrt zeigt nach rund 300°“: Einfahrtsrichtung oder Kurs, der Hafen liegt nach Osten offen; Hafenführer prüfen), b-020 entschieden (3.1 Port de la Madrague ohne Höhe und Tragweite: Pub. 113 Nr. 6678 nennt beides nicht, keine Ergänzung), b-023 (4.1 „Auf der Reede darf man vor Anker liegen“ gegen die Pflichtzonen für Fahrzeuge unter 24 m aus 3.2 und dem Absatz „Ankern“; Einschränkung klarstellen), b-025 (Bandbeschreibung ohne Hafendaten).

Schlusskorrektur: Rechtschreibung, Zeichensetzung, Zahlen und Einheiten (Leerzeichen vor sm, m, kn; 300-m-Streifen), Eigennamen (Île, Château, Sainte-Baume, Calseraigne; Pub. 131 schreibt Caleseragne, das Buch folgt der französischen Karte), Apostroph in „L'Estaque“ und „d'If“ im Fließtext einheitlich gerade. Keine weiteren Fehler gefunden. Nicht geprüft: Seitenumbruch und Drucklayout (kein gerendertes Ergebnis).

## Bandbeschreibung

`ghostwriter.yml`: `description` hat mehr als 300 Zeichen, keine internen Hinweise, Ortsangaben stimmen mit den Kapiteln überein. Hinweis b-025: Die Hafendaten aus Q4.2 (Capitainerien, Liegeplätze) sind nicht erwähnt. Der Haken „Bandbeschreibung geprüft“ bleibt offen bis Q4.4.

## Offene Punkte außerhalb dieser Prüfung

- INITIAL #1415: Faktenabgleich der Hafendaten (Hafenführer, nicht amtlich) bleibt dort; Abschlüsse in Q4.5.
- Koordinaten der Schutz- und Ankerzonen: „nicht belegt (Stand 12/2026)“ (Q4.2).

Ergebnisse je Prüfart gelten nur für diese Fassung. Keine Autorenfreigabe, kein Abschluss.
