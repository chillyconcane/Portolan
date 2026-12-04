# Recherchequellen der Bibliothek

Gemeinsame Quellenliste für alle Revierbücher dieser Bibliothek. Eingetragen sind sie in [`quellen.yml`](quellen.yml): Name, Link, Art der Quelle, Verlässlichkeit und, soweit bekannt, Nutzungsbedingungen. Buchtexte stehen hier nicht.

Die Erstfassung stammt aus der Quellenauswertung des Buchs „Adria“ (Stand 29.11.2026), ergänzt um die Nachrecherche zu Adria, Kapitel 1 (Stand 2.12.2026). `used_in` zählt, in wie vielen Abschnitten eines Buchs die Quelle genannt ist; „+n“ heißt: zusätzlich in n Abschnitten nur in den Recherchedateien.

## Rangfolge

| Stufe | `authority` | Bedeutung |
|---|---|---|
| Hauptquellen | `primary` | NGA Pub. 131, Pub. 132 und die List of Lights (PDFs im Google Drive unter Privat/Segeln). Grundlage für Recherche und Einarbeitung ins Buch. |
| Amtliche Stellen | `official` | Behörden, Hydrographie, Schutzgebiete, Tourismusverbände. Für aktuelle Regeln, Gebühren und Schutzzonen vorrangig. |
| Ergänzend | `supplementary` | Revierportale, Datenbanken, Charter, Presse, Reiseseiten. Zum Abgleich und für Hinweise; nicht amtlich, nicht zur Navigation. |

Die Hauptquellen sind von 2011. Angaben, die sich ändern (Liegeplätze, Gebühren, Vorschriften, Kontakte), werden mit einer amtlichen oder ergänzenden Quelle neueren Datums abgeglichen. Bei Widerspruch zu Leuchtfeuern und Seezeichen gilt die List of Lights.

## Übersicht

| Bereich | Quellen | Beispiele |
|---|--:|---|
| Gedruckte Quellen und PDF-Werke | 6 | NGA Pub. 131 und 132, List of Lights, HHI Adriatic Sea Pilot, Imray Adriatic Pilot |
| Behörden und amtliche Stellen | 18 | Narodne novine, gov.si, Plovput, DHMZ, MMPI, Seeverwaltungen Montenegro und Albanien |
| National- und Naturparks | 9 | Telašćica, Brijuni, Mljet, Kornati, Krka, Tremiti |
| Tourismusverbände | 9 | Istrien, HTZ, Turismo FVG, Dubrovnik |
| Revierportale, Wikis, Seglerdienste | 18 | CruisersWiki, noonsite, ADAC Skipper-Portal, PredictWind, SeaHelp |
| Foren und Community-Plattformen | 5 | Cruisers Forum, YBW Forum, Cruiser Log, Trans-Ocean, Segeln-Forum (dazu noonsite, noforeignland und Navily) |
| Marinas, Charter, Yachtagenturen | 19 | Marina Punat, Marina Frapa, Croatia Yachting Charter |
| Fachzeitschriften und Presse | 16 | Yacht, Yachtrevue, Dockwalk, Total Croatia News |
| Reiseportale und Reiseblogs | 9 | secret-adriatic, croatiatraveller |
| Kartenwerke und Datenbanken | 7 | OpenSeaMap, OpenStreetMap, mySea, Navily, NGA DNC |

## Pflege

- Neue Quelle aus einem anderen Revierbuch: Eintrag mit eigener `id` ergänzen und unter `used_in` das Buch nennen, z. B. `revier-ionisches-meer: 4`.
- Foren und Community-Plattformen (`category: forum`, ebenso noonsite, noforeignland, Navily) sind nutzergenerierte, nicht amtliche Quellen: für Erfahrungsberichte und Hinweise gut, Angaben aber vor der Übernahme gegen amtliche Quellen oder die Hauptquellen prüfen. `language` nennt die Sprache, `use` wofür die Quelle taugt.
- Nutzungsbedingungen (`terms`) nur eintragen, wenn sie geprüft sind. Ohne Eintrag gilt: vor dem Übernehmen von Inhalten prüfen, Fakten mit eigenen Worten wiedergeben, Quelle nennen.
- Quellen, die abgefragt werden (Schnittstellen), stehen zusätzlich unter [Werkzeuge](../werkzeuge/README.md) mit Anleitung.

Ein Quellenverzeichnis mit Belegen und Fundstellen im Programm ist für GhostWriter v1.8 geplant. Bis dahin ist diese Liste die gemeinsame Ablage.
