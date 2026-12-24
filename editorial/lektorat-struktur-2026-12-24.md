# Strukturlektorat mit Ausführlichkeit: Band 4 Saronischer Golf (24.12.2026)

Prüfart: Strukturlektorat nach `docs/LEKTORAT.md`, mit Ausführlichkeit. Umfang: alle 14 Abschnitte (1.1 bis 7.2), vollständig gelesen, Fassung nach Q6.2 (`a39f322`). Stufe gering. Sachbuch (Revierführer): geprüft wurden Aufbau, Zuordnung der Angaben zu Orten, Doppelungen, Widersprüche innerhalb des Bandes und Ausführlichkeit; ein Faktencheck gegen Seekarten oder Pub. 132 gehört nicht dazu (Faktenabgleich liegt im INITIAL-Issue #1426, Q6.2 erledigt).

**Ergebnis: bestanden mit Hinweisen.** 13 offene Hinweise, 1 davon wesentlich (b-001), keine blockierend. Die Gliederung nach Orten mit je einem Feuerblock und fett gesetzten Warnungen trägt. Die Schwächen liegen im Kapitel Piräus (Verkehrsdienst und bandweite Hinweise verteilt), in 6.2 (Häfen als Liste) und in einem Widerspruch zur Lotsenpflicht in 7.1.

## Ausführlichkeit je Abschnitt

Manuskriptwörter (ohne Kopfblöcke).

| Abschnitt | Wörter | Ergebnis |
|---|---|---|
| 1.1 Hydra | 307 | ausreichend; Yachtliegeplätze nicht belegt (Q6.2), Quellen ausgeschöpft |
| 1.2 Dokos und die südwestlichen Passagen | 340 | ausreichend; Skindos-Bucht, Alexandos, Kap Bisti knapp, Quellen ausgeschöpft (Pub. 132 nennt je einen Satz) |
| 2.1 Poros | 335 | ausreichend |
| 2.2 Liegeräume und Beschränkungen | 174 | ausreichend; Stadt Poros und Galatas knapp, Quellen ausgeschöpft (Q6.2: Liegeplätze nicht belegt) |
| 3.1 Methana | 216 | ausreichend; Vathi knapp, Quellen ausgeschöpft |
| 3.2 Epidavros und die gebirgige Westküste | 417 | ausreichend; Palaia Epidavros ohne Versorgung, Quellen ausgeschöpft |
| 4.1 Ägina | 491 | ausreichend; Marathonas und Leonti knapp (b-011) |
| 4.2 Angistri, Moni und die Engen | 262 | strecken (b-005) |
| 5.1 Piräus | 343 | ausreichend (Yachthäfen in 6.2) |
| 5.2 Psittalia und Verkehrsdichte | 504 | ausreichend |
| 6.1 Sounion und Legrena | 302 | ausreichend |
| 6.2 Anavyssos bis Faliro | 605 | ausreichend; Vouliagmeni ohne Hafen (b-004) |
| 7.1 Salamis und der östliche Zugang nach Elefsina | 533 | ausreichend |
| 7.2 Westlicher Zugang und innerer Golf | 700 | ausreichend; Elefsina und Salamis (Ort) knapp, Quellen ausgeschöpft |

## Befunde

Die maschinenlesbare Fassung steht in `lektorat-struktur-2026-12-24.yml`.

- **b-001 (7.1, wesentlich):** Navstathmos-Enge: „Lotsenpflicht“ (Agentenangabe) gegen „Fahrzeuge ohne Lotsen melden ihre Absicht“. Welche Regel gilt für Sportboote?
- **b-002 (5.1/5.2):** Piraievs Traffic, Wracks, Ankerplatz und Baustelle auf zwei Abschnitte verteilt.
- **b-004 (6.2):** Faliro und „Faliro bis Voula“ ein Thema; Häfen je Ort statt Liste; Vouliagmeni Hafen fehlt.
- **b-003 (5.2):** bandweiter Unterabschnitt „Saronischer Golf“ im Piräus-Kapitel.
- **b-006 (2.1/2.2):** Ankerverbot Westende Kanal und Pogonos doppelt.
- **b-007, b-008, b-010 (2.1, 5.2, 7.1/7.2):** Lagebezug Kap Stavros und Kap Nedha, Schreibweise Plaetia/Platia, 7,1 m dreimal (Fragen an die Quelle).
- **b-005, b-011 (4.2, 4.1):** strecken Angistri, Leonti und Marathonas, nur mit belegbarer Quelle.
- **b-009, b-012 (7.1, 5.1):** Überschriften und Querverweis.
- **b-013 (buchweit):** Bandbeschreibung und Zielgruppe (siehe unten).

## Prüfpunkt Bandbeschreibung

`project.description` hat 445 Zeichen (mindestens 300), keine internen Hinweise, die Reihenfolge der Orte stimmt mit den Kapiteln überein. Es fehlen Epidavros (3.2) und Dokos (1.2); „tragen ihren Stand“ ist unscharf. `target_audience` nennt Argolischen Golf, Kythira und die Euböa-Golfe (Text der Serie, nicht dieses Bandes). Nicht abschlussfertig; Umsetzung in Q6.4.

## Offene Autorenentscheidungen

b-001, b-007, b-008, b-013 (jeweils mit Frage im YAML). Umsetzung in Q6.4.

## Nicht geprüft

Keine Seitenumbrüche oder Layout. Keine Faktenprüfung gegen Seekarten oder Pub. 132. Das Bild in 5.1 (`img-piraievs-piraeus-aufnahme-aus-der-quelle`) gehört zum Bildthread.
