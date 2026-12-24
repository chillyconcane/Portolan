# Rundumprüfung (Struktur mit Ausführlichkeit, Sprache, Schlusskorrektur) – Rund um Athen, Band 5 (Attika und der Petalische Golf)

Stand 24.12.2026 · Buchbranch `buch/revier-rund-um-athen-attika-und-der-petalische-golf` (Ausgang 6da1082, Korrekturen in diesem PR) · Vollbehandlung Q6.3 · Stufe gering
Grundlage: `docs/LEKTORAT.md`. Gelesen: alle 8 Abschnitte (Teil „Manuskript“ und Recherche-Blöcke), NACHARBEIT #1709, `ghostwriter.yml` (Beschreibung), Q6.2-Ergebnis. Quellenabgleich gezielt aus `quellen-extrakt/`: Pub. 132 (2026) Abschn. 15.3 bis 15.8 (Ausführlichkeit, Verkehrsdienst, 29-sm-Angabe, Westwellenbrecher) und Pub. 113 für alle 31 Feuer des Bandes (Kennung, Periode, Höhe, Tragweite stimmen mit dem Text überein). Keine Faktenprüfung gegen Betreiberquellen (gehört in INITIAL #1428).
Umfang: 8 Abschnitte, zusammen rund 3.700 Wörter.

## Ergebnis kurz

- Der Band liest sich als Revierbeschreibung ohne Quellenreferat; Hafendaten aus Q6.2 tragen „Stand 12/2026“ und „nicht belegt“-Vermerke. Kein KI-Muster, kein Pathos gefunden.
- Ausführlichkeit: 4 ausreichend (1.1, 1.2, 2.2, 4.2), 2 strecken (3.1, 3.2), 2 knapp, Quellen ausgeschöpft (2.1, 4.1).
- 12 Sprach-, Sach- und Formkorrekturen sind im PR umgesetzt (Tabelle unten), darunter die Angleichung aller 24 Feuerkennungen auf die Zielform.
- 12 Hinweise offen (`lektorat-rundumpruefung-2026-12-24.yml`): 7 Struktur und Ausführlichkeit, 4 Fakt und Kontinuität, 1 Bandbeschreibung. Ein Befund ist entschieden (b-025).
- Ergebnis: Struktur **bestanden mit Hinweisen**, Sprache **bestanden**, Schlusskorrektur **bestanden**. Haken im NACHARBEIT-Issue #1709: Sprachlektorat und Schlusskorrektur in allen 8 Abschnitten, Strukturlektorat in 2.2, 4.1 und 4.2 (nur Faktenfragen oder „knapp, Quellen ausgeschöpft“ offen). Keine Abschlüsse, keine Freigabe.

## Strukturbefunde und Ausführlichkeit je Abschnitt

| Abschnitt | Ausführlichkeit | Strukturbefund (offen) |
|---|---|---|
| 1.1 Lavrio und Makronisos-Straße | ausreichend (689 Wörter, Gefahren, Feuer, Hafen, Yachtplätze) | b-013: Lavrio-Absatz in zwei gliedern, Bezug „Tiefen (3 m und mehr)“ fehlt |
| 1.2 Warten und Verkehrsdienst | ausreichend | b-014: Titel passt nicht zum Inhalt; b-015: Insel Agios Georgios nicht verortet |
| 2.1 Porto Rafti | knapp, Quellen ausgeschöpft (b-018) | b-017: Titel deckt den Golfüberblick nicht ab |
| 2.2 Rafina und die nördliche Attikaküste | ausreichend (Hafenaufbau, Reede, Verkehrsdienst) | nur Faktenfragen b-019, b-020 |
| 3.1 Karystos | strecken (b-021): Yachtliegeplätze, Versorgung, Wetterschutz, Hafenamt | – |
| 3.2 Marmari und die Xero-Passage | strecken (b-022): Marmari Yachtplätze, Versorgung, Fährverbindung | – |
| 4.1 Petalii-Inseln und ihre nördlichen Nachbarn | knapp, Quellen ausgeschöpft (b-025, entschieden) | – |
| 4.2 Verdougi und Agia Marina | ausreichend | b-023: Parthenopi nicht eingeführt (gering) |

Buchweit: b-016 (Strömungs- und Funksatz wiederholen sich in 2.1, 3.2, 4.1 und 1.2, 2.2), b-024 (Bandbeschreibung). Strecken heißt belegbare Angaben ergänzen, nie Fülltext (Q6.4, mit Hafenbehörde oder Betreiber im Browser; sonst „nicht belegt (Stand 12/2026)“).

## Sprachlektorat und Schlusskorrektur

Umgesetzt im PR (alle `erledigt`):

| Nr | Abschnitt | Vorher | Nachher |
|---|---|---|---|
| b-001 | 1.1 | „einer kleinen Bucht 1,3 sm nördlich von Kap Fonias, die einen Naturhafen bildet“ | „einer kleinen Bucht, die einen Naturhafen bildet, 1,3 sm nördlich von Kap Fonias“ |
| b-002 | 1.1 | „hat 5,3 m“ | „hat 5,3 m Wassertiefe“ |
| b-003 | 2.1 | „… Kap Mandili 29 sm nordöstlich“ | „… Kap Mandili, das 29 sm nordöstlich liegt“ (Pub. 132 15.6) |
| b-004 | 2.1 | „Die Ufer sind Ferienort mit …“ | „An den Ufern liegt ein Ferienort mit …“ |
| b-005 | 2.2 | „Die Reede ist allerdings schlecht: Der Grund hält schlecht“ | „… wenig empfehlenswert: Der Grund hält schlecht“ |
| b-006 | 2.2 | Satz „Liegeplätze … nicht belegt“ mitten in der Hafen- und Küstenbeschreibung | hinter die Küstenbeschreibung gestellt |
| b-007 | 3.1 | „Am Westwellenbrecher wird gebaut (Stand 2007).“ | „… wurde 2007 noch gebaut; ob die Arbeiten abgeschlossen sind, ist nicht belegt (Stand 12/2026).“ |
| b-008 | 3.2 | Koordinaten mit `'` und Komma | `38°10,8′N 24°12,3′E`, `38°10,5′N 24°12,4′E` |
| b-009 | 3.2 | Ziel und Kurzbeschreibung ohne Nea Stira und Rozani | ergänzt |
| b-010 | 4.2 | „liegt an der Südseite einer Marineeinrichtung ein Sperrgebiet“ | Einschub in Kommas |
| b-011 | 4.2 | Recherche-Block: Nea Stira und Rozani „noch nicht beschrieben“ | Verweis auf 3.2 |
| b-012 | Band | 24 Feuerkennungen in alter Form (`Fl W 2,5s`, `Fl(2) W 14s`, `F R`, `2 F R`, `Fl WR 1,5s`) | `Fl.W 2,5 s`, `Fl(2)W 14 s`, `F.R`, `2 F.R`, `Fl.WR 1,5 s` |

Feuerkennungen: Farbe stand überall in der Vorlage, Höhe und Tragweite unverändert; Abgleich mit Pub. 113 Nr. 15608 bis 16285 ohne Abweichung (Thoriko Nr. 15618 hat in der Liste keine Höhe, der Text nennt 6 m wie beim Südfeuer: bei Faktenabgleich INITIAL #1428 mitprüfen).

Schlusskorrektur: Rechtschreibung, Zeichensetzung, Zahlen und Einheiten (Leerzeichen vor `sm`, `m`, `s`), Eigennamen (Dhiavlos Makronisou, Ormos Rafinas, Nisidhes Verdhouyi), Koordinaten- und Winkelzeichen einheitlich `′` und `°`. Sonst keine Fehler gefunden. Nicht geprüft: Seitenumbruch und Drucklayout (kein gerendertes Ergebnis).

## Fakt- und Kontinuitätsfragen (offen, für Q6.4 oder INITIAL)

- b-019 Verkehrsdienst Rafina und Lavrio: Pub. 132 nennt Probebetrieb mit freiwilliger Teilnahme, der Text nicht; Pub. 140 (2025) führt beide als VTS-Zentrale.
- b-020 Quelle für den Rafina-Hafenaufbau: „Verband der griechischen Häfen“ im Text, „Organismos Limenos Rafinas“ im Recherche-Block.
- b-015 Lage der Insel Agios Georgios; b-023 Lage von Parthenopi.

## Bandbeschreibung

`ghostwriter.yml`: `description` hat über 300 Zeichen, keine internen Hinweise, Orte und Reihenfolge stimmen mit den Kapiteln überein. Hinweis b-024: Hafendaten aus Q6.2 und Nea Stira/Rozani sind nicht erwähnt. Der Haken „Bandbeschreibung geprüft“ bleibt offen bis Q6.4.

## Offene Punkte außerhalb dieser Prüfung

- INITIAL #1428: Faktenabgleich der Hafendaten bleibt dort; Abschlüsse in Q6.5.
- NACHARBEIT #1709 führt für 2.1 und 3.1 noch die alten Abschnittstitel („Inselgeschützte Teilräume“, „Schutz mit Grenzen“); Titel werden mit b-017 nachgezogen.

Ergebnisse je Prüfart gelten nur für diese Fassung. Keine Autorenfreigabe, kein Abschluss.
