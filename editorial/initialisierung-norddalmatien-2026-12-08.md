# Norddalmatien – Initialisierung: Überarbeitung und Prüfung

8. Dezember 2026. Ausgangscommit `ba4ef5c360c045a4aa38dd1ef9d624b1dd224375` (enthält den Kartenabgleich aus PR #1250). Auftrag von Peter: Band 4 der Serie Adria nach den Regeln des Initialisierungs-PR ortsweise gliedern, überarbeiten und publikationsreif machen, wie Golf von Triest und Mitteldalmatien.

Ergebnisstufe: **Entwurf zur Durchsicht.** Peters Regel: nur veröffentlichungsfertige Abschnitte abschließen. Abgeschlossen am 8. Dezember 2026 nach Peters Bestätigung (Auswahl im Projekt-Thread): 1.4, 2.3, 3.1, 3.2, 8.1 und 10.4; sie haben keinen offenen Befund, keine Positionslücke, kein offenes Bild und keinen Hinweis auf fehlende Belege. Die übrigen 34 Abschnitte bleiben auf `revision`.

## Ablauf

1. **Sichtung:** Buchprofil, Abschnitte, Ortsregister, Quellenabgleichsberichte, Kartenabgleich (PR #1250), Nachfolgen zu #556, Bericht Adria Ost Süd.
2. **Ortsgliederung:** Orte als `###`, Themen am Ort als `####`. 80 Orts- und 29 Themenüberschriften. Stabile Orts-IDs; Zuordnung Überschrift → Ort in `research/ortsunterabschnitte.yml`, Abschnittslisten in `story/places.yml`.
3. **Fachabgleich und Ausarbeitung:** jeder Abschnitt neu in eigener Sprache geschrieben, gegen Pub. 132 (Berichtigungsstand April 2024), List of Lights (November 2025), die kroatische Verordnung über die Sicherheit der Seeschifffahrt (NN 52/2025) und Websites der Betreiber und Parks.
4. **Konsistenz:** Verweise, Ortsregister, Belegzuordnung, ein Quellenverzeichnis, KI-Muster und Sprachprüfung.

## Wesentliche Änderungen

- **Gliederung:** 1.5 heißt „Westküste: Šimuni und Novalja“, 5.3 „Biograd und Tkon“, 8.3 „Murter und Vodice“. Velebitski kanal und Bora jetzt in 1.1; Häfen von Silba und Olib als eigene Themen; Božava, Brbinj/Lučina und Marina Veli Rat in 6.1; Iž in 6.2. Kornaten gegliedert nach Prolaz Proversa, Sperrbereich, Nationalpark (Gebühren 2026), ACI Piškera und ACI Žut.
- **Fahrregeln aus der Verordnung 2025 (#556):** Mala Proversa (5 kn u. a.), Pašmanski tjesnac (Fahrstreifen ab 15 m, 8 kn, Ankerverbot), Ždrelac (8 kn bestätigt, Vorrang, Schallsignal), Zrmanja (8 kn, kein Ankern oder Anhalten, keine Nachtfahrt), Sperrbereich Kornaten/Murtersko more (Schiffe ab 500 BRZ, Yachten ab 1.000 BRZ). BRZ beim ersten Vorkommen ausgeschrieben.
- **Verkehrsdienst:** VTS Zadar (UKW 12/60) und Zadar Traffic (UKW 9); VTS Šibenik (UKW 14/60) und Šibenik Traffic (UKW 9). Die Angabe „Hafenbehörde UKW 9“ in 9.3 war falsch und ist berichtigt.
- **Feuer:** 58 Kennungen mit „Stand 2025“ aus der List of Lights; Höhen geprüft (`research/feuerabgleich-2026-12-08.yml`). Rt Deda auf die Feuerposition der Liste gesetzt.
- **Šibenski kanal:** Im Ausgangstext falsch abgegrenzt; jetzt als Zufahrt von SO zwischen Zlarin und Festland.
- **Quellen:** Sichtbare Marker `[@…]` (43), Prüfmarker (7) und neun Abschnittsquellenlisten entfernt; Zuordnung in `research/beleguebertragung-2026-12-08.yml`. Ein Quellenverzeichnis am Buchende aus `sources/sources.yml` (31 Einträge, `scope: all`). Pub. 131 (westliches Mittelmeer) als sachfremd entfernt.
- **Vorwort:** „Gebrauch und Redaktionsstand“ (Dezember 2026, Quellenstände) und der bestätigte Positionshinweis.
- **Freigaben:** Die zehn zuvor abgeschlossenen Abschnitte sind in `approvals.yml` wieder geöffnet, Schreibfreigabe erneuert.

## Prüfungen

| Prüfung | Ergebnis |
|---|---|
| Projektstruktur (`validate_project.py`) | bestanden |
| KI-typische Muster (`templates/qa/ki-muster.yml`) | 0 Treffer in 40 Abschnitten und Vorwort |
| Sprachprüfung ohne KI | fünf überlange Sätze und eine gleiche Satzfolge behoben; Wortwiederholungen bei Fachwörtern (kanal, Bucht, Feuer) belassen |
| Querverweise (x.y) | 20 Verweise, alle Ziele vorhanden und inhaltlich passend |
| Reste von `[@` oder `QUELLE PRÜFEN` im Manuskript | keine |
| Manuskript zusammensetzen | gelingt, rund 9.800 Wörter |
| DOCX-Probedruck | ein Quellenverzeichnis am Ende („Für die Recherche verwendete Quellen“), keine sichtbaren Marker; einige Einträge aus dem Positionsabgleich ohne Urheber und mit Arbeitstitel |
| Satzkontrolle | nicht durchgeführt |

## Offen – braucht Peter oder weitere Quellen

Einzeln in `editorial/initialisierung-norddalmatien-2026-12-08.yml`.

- **Grenzübergänge** Sali, Božava, Primošten: im Text als unbestätigt gekennzeichnet; amtliche Liste nicht abrufbar.
- **Verordnung 2025, Änderungen 2026** (NN 40/26, 53/26, 75/26) und die Artikel zu Ljubačka vrata, Novsko ždrilo, Kanal Sveti Ante und Krka-Mündung (Art. 50a): narodne-novine.nn.hr und zakon.hr waren aus der Arbeitsumgebung gesperrt.
- **Rt Podvara:** 500-BRZ-Sperre nach Pub. 132 in der Verordnung 2025 nicht wiedergefunden.
- **Brückenhöhen:** Ždrelac 16,5 m (Revierquellen) gegen 18 m (Pub. 132); Maslenica 54/77 m (Pub. 132) gegen 55/65 m; ob die Warnung von 1994 aufgehoben ist.
- **Tisno:** Öffnungszeiten außerhalb der Saison nur nach älteren Angaben.
- **Marinadaten:** Šimuni (191–240 Plätze), Jezera (20–24 m), Skradin-Tiefen; Positionsabweichungen Šimuni und Maslinjak zwischen Betreiber und Feuerliste.
- **Kornaten:** Ankerbereiche nach Parkkarte; Preise 2027.
- **Krka:** Höchstgeschwindigkeit 5 kn nur nach Revierquellen.
- **Primošten:** Nutzung des Fährkais.
- **Positionen:** 81 Pflichtlücken aus PR #1250.
- **Formel „für diesen Band nicht belegt“:** steht in neun Abschnitten. Entscheidung: im Lesetext lassen (ehrlicher Hinweis) oder vor der Veröffentlichung kürzen.
- **Bilder:** Ortsskizzen für die Bildwarteschlange #265; Rechte und Originalprüfung der 15 vorhandenen Bildmetadaten.
- **EU-Grundlagen** (np-20261207-eu-grundlagen) bleiben bandübergreifend offen.

## Fortschreibung des Berichts vom 7. Dezember

`editorial/initialisierung-2026-12-07.yml`: b-004, b-005, b-006, b-009, b-013 und b-017 erledigt; die übrigen offenen Befunde sind in den neuen Bericht übernommen und dort verwiesen.

## Vervollständigung (8. Dezember 2026, Nachmittag)

Auftrag Peter: „band 4 (norddalmatien) vervollständigen“; Abschnitte nur abschließen, wenn veröffentlichungsfertig.

**Zugang:** Aus der Arbeitsumgebung war nur die Websuche erreichbar. Narodne novine, zakon.hr, hhi.hr, aci-marinas.com, np-kornati.hr, harbourmaps und OpenStreetMap waren gesperrt; Angaben daraus stammen aus Suchergebnissen und sind in `sources/sources.yml` so vermerkt.

**Nachgezogen:**

- Grenzübergänge Sali, Božava, Primošten nach Grenzübergangsverordnung NN 79/2013 und Polizeiverwaltung Zadar, mit Schengen-Hinweis.
- Kanal Sveti Ante: Genehmigung der Signalstation Jadrija ab 20 m und für Schleppverbände, Fischereiverbot (Verordnung 2025).
- Novsko ždrilo: 8 kn (Pomorski leksikon), Begegnungs- und Überholverbot (Revierquellen), Reste der alten Brücke unter der südlichen Brücke (HHI 4/2015).
- Kornati: Ankerbuchten nach Parkordnung NN 141/2010 und 53/2011; für 2027 noch keine Preisliste.
- Marinas: Verzeichnisangaben als Spannen mit Stand 2026 (Mandre, Šimuni, Olive Island, Veli Iž, Jezera, Betina, ACI Vodice, Mandalina, Solaris, Zaton).
- Tisno-Zeiten (seit 2022, 2024 bestätigt); Ždrelac 16,5 m übereinstimmend; Krka-Brücke der A1 65 m; Primošten ohne Autofähren.
- Alle Hinweise „für diesen Band nicht belegt“ ersetzt oder gestrichen.
- Ortsregister: 31 von 81 Positionslücken aus Feuerliste (Ansteuerungsangabe, Bezugspunkt Feuer) und Seehandbuch geschlossen.
- Quellenverzeichnis: Titel und Urheber der Positionsquellen lesbar; acht neue Quellen.

**Geprüft:** `validate_project.py` grün; KI-Muster ohne Treffer; DOCX-Probedruck mit einem Endverzeichnis, ohne Marker und ohne Belegformeln. PDF-Satz hier nicht möglich (kein LaTeX in der Arbeitsumgebung).

**Weiter offen:** b-003 (Verordnung: Ljubačka vrata, Novsko ždrilo, Krka-Mündung, Änderungen 2026; betrifft 2.2, 2.4, 2.5, 5.2, 5.4, 6.3, 7.1, 9.2, 9.4), b-010 (Krka 5 kn, Šibenski most), b-012 (50 Positionslücken, drei Betreiberwidersprüche), b-014 (Bilder, betrifft 1.2, 2.5, 3.3, 4.2, 5.3, 6.4, 7.1, 8.2, 9.2, 10.2), b-016 (PDF-Satz).

## Verordnung 2026 und Positionen (8. Dezember 2026, Abend)

Auftrag Peter: restliche Abschnitte weiterführen; Bilder warten auf Ortsskizzen; D-Marin-Positionen gerundet übernehmen; fehlende Positionen möglichst mit Google Maps prüfen.

**Zugang:** Narodne novine war erreichbar. Gelesen wurden der amtliche Text der Verordnung NN 52/2025 und ihre einzige Änderung NN 40/2026 (in Kraft seit 25.04.2026) sowie die Begriffsbestimmungen des Seegesetzes in der Fassung NN 17/2019. Google Maps, OpenStreetMap, hhi.hr und die Kartendienste blieben gesperrt.

**Eingearbeitet:**

- Pašmanski tjesnac (5.2): Fahrstreifen jetzt für Schiffe und Yachten über 50 BRZ, 8 kn für alle Fahrzeuge in den bezeichneten Streifenteilen, Ankern und Liegenbleiben verboten, Lotsenpflicht ab 500 BRZ (Schiffe) und 1.000 BRZ (Yachten).
- Kanal Sveti Ante (9.2): vollständige Regel nach Art. 66, darunter das neue Segelverbot, freie Durchfahrt unter 20 m auf der rechten Seite, Anmeldung bei Jadrija Station auf Kanal 9 und Ankerverbotsgebiet.
- Krka (9.4): eigener Teil „Verkehrsregeln“ nach dem neuen Art. 66a; 8 kn statt 5 kn, Ausweichpflicht für Boote bis 15 m, Überholen nur an Backbord, Ankerverbot im Kanal Sveti Josip und im Skradinski kanal.
- Ljubačka vrata (2.2) und Novsko ždrilo (2.4): kein eigener Artikel; allgemeine 8-kn-Regel für enge Kanäle.
- Sperrbereich (7.1, 8.2): Vrgadski kanal und Pašmanski tjesnac ergänzt.
- Verweise auf die Verordnung in 2.5, 5.4, 6.3, 7.1 und im Vorwort auf den Stand 2026 gebracht.
- Ortsregister: drei D-Marin-Positionen gerundet, 14 weitere aus Feuerverzeichnis und Buchtext; 18 Gebiete ohne Punktposition.

**Weiter offen:** b-001 (Abschließen), b-010 (lichte Höhe der Šibenski most), b-012 (15 Orte ohne Kartenabgleich), b-014 (Bilder; betrifft 1.2, 2.5, 3.3, 4.2, 5.3, 6.4, 7.1, 8.2, 9.2, 10.2), b-016 (PDF-Satz).
