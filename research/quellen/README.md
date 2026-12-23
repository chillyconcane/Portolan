# Recherchequellen der Bibliothek

Gemeinsame Quellenliste für alle Revierbücher dieser Bibliothek. Eingetragen sind sie in [`quellen.yml`](quellen.yml): Name, Link, Art der Quelle, Verlässlichkeit und, soweit bekannt, Nutzungsbedingungen. Buchtexte stehen hier nicht.

Wie ein neues Seegebiet systematisch erschlossen und geprüft wird, steht in [`RECHERCHEPLAN.md`](RECHERCHEPLAN.md). Die konkrete Tavily-Bedienung steht in [`TAVILY.md`](TAVILY.md). Der Plan ist ein Leitfaden; das Register bleibt `quellen.yml`.

Die Erstfassung stammt aus der Quellenauswertung des Buchs „Adria“ (Stand 29.11.2026), ergänzt um die Nachrecherche zu Adria, Kapitel 1 (Stand 2.12.2026). `used_in` zählt, in wie vielen Abschnitten eines Buchs die Quelle genannt ist; „+n“ heißt: zusätzlich in n Abschnitten nur in den Recherchedateien.

## Rangfolge

| Stufe | `authority` | Bedeutung |
|---|---|---|
| Hauptquellen | `primary` | NGA Pub. 131, Pub. 132, Pub. 140 und die List of Lights (PDFs im Google Drive unter Privat/Segeln). Grundlage für Recherche und Einarbeitung ins Buch. |
| Amtliche Stellen | `official` | Behörden, Hydrographie, Schutzgebiete, Tourismusverbände. Für aktuelle Regeln, Gebühren und Schutzzonen vorrangig. |
| Ergänzend | `supplementary` | Revierportale, Datenbanken, Charter, Presse, Reiseseiten. Zum Abgleich und für Hinweise; nicht amtlich, nicht zur Navigation. |

Für neue Recherche sind die neueren vorhandenen Fassungen zu verwenden:

| Werk | Vorhandene Ausgabe und Stand | Quellenkennung |
|---|---|---|
| Pub. 131 | 19. Auflage 2025, berichtigt bis 5.7.2025; Abgleichsfassung mit Berichtigungsstand 27.8.2026 | `nga-pub-131-2025` |
| Pub. 132 | 17. Auflage 2026, berichtigt bis 29.10.2026 (Vorgänger: 16. Auflage 2020, berichtigt bis 6.4.2024, `nga-pub-132-2020`) | `nga-pub-132-2026` |
| Pub. 140 | 18. Auflage 2025, Berichtigungsstand 24.9.2026 (Vorgänger: 16. Auflage 2017, berichtigt bis 1.9.2018, `nga-pub-140-2017`) | `nga-pub-140-2025` |
| Pub. 113 / List of Lights | November 2025, Informationsstand 15.11.2025 | `list-of-lights-2025` |

Die Fassungen von 2026 (Pub. 132, Pub. 140 und der neuere Stand von Pub. 131) liegen als Markdown-Zerlegung im Projektordner, nicht im Repository. Die übrigen PDFs liegen im Google Drive unter Privat/Segeln; die Ablage von Pub. 140 und der List of Lights wurde vom Benutzer am 7.12.2026 bestätigt. Dateinamen und öffentliche Archivquellen stehen in `quellen.yml`. Die älteren Einträge von 2011 bleiben als historische Belegstände erhalten. Ihre Verwendungszahlen werden nicht auf neue Ausgaben übertragen; eine Quellenaktualisierung ist keine erneute Faktenprüfung der Bücher.

Pub. 140 ergänzt die Enroute-Bände mit allgemeinen und länderbezogenen Planungsinformationen. Auch der Stand 2026 belegt keine heutigen Vorschriften. Die List of Lights wird laut NGA monatlich aktualisiert; November 2025 ist der hier geprüfte verfügbare Stand, keine bestätigte Ausgabe 2026.

 Angaben, die sich ändern (Liegeplätze, Gebühren, Vorschriften, Kontakte), werden mit einer amtlichen oder ergänzenden Quelle neueren Datums abgeglichen. Für Leuchtfeuer und Seezeichen die neuere vorhandene List of Lights heranziehen und mit aktuellen amtlichen Berichtigungen und Warnnachrichten abgleichen.

## Übersicht

| Bereich | Quellen | Beispiele |
|---|--:|---|
| Gedruckte Quellen und PDF-Werke | 10 | NGA Pub. 131, 132 und 140, List of Lights (einschließlich historischer Ausgaben), HHI Adriatic Sea Pilot, Imray Adriatic Pilot |
| Behörden und amtliche Stellen | 18 | Narodne novine, gov.si, Plovput, DHMZ, MMPI, Seeverwaltungen Montenegro und Albanien |
| National- und Naturparks | 9 | Telašćica, Brijuni, Mljet, Kornati, Krka, Tremiti |
| Tourismusverbände | 9 | Istrien, HTZ, Turismo FVG, Dubrovnik |
| Revierportale, Wikis, Seglerdienste | 18 | CruisersWiki, noonsite, ADAC Skipper-Portal, PredictWind, SeaHelp |
| Foren und Community-Plattformen | 7 | Cruisers Forum, YBW Forum, Cruiser Log, Trans-Ocean, Segeln-Forum, Gezenbilir, Gezgin Korsan (dazu noonsite, noforeignland und Navily) |
| Marinas, Charter, Yachtagenturen | 19 | Marina Punat, Marina Frapa, Croatia Yachting Charter |
| Fachzeitschriften und Presse | 16 | Yacht, Yachtrevue, Dockwalk, Total Croatia News |
| Reiseportale und Reiseblogs | 9 | secret-adriatic, croatiatraveller |
| Kartenwerke und Datenbanken | 7 | OpenSeaMap, OpenStreetMap, mySea, Navily, NGA DNC |

## Gemeinsame EU-Rechtsquellen aller betroffenen Serien

Die geprüften EU-Zoll- und Schengen-Rechtsfassungen sowie der Yachtleitfaden der EU-Kommission sind unter eigenen Quellenkennungen in `quellen.yml` zentral erfasst. Die amtliche Gebietstabelle ergänzt die räumliche Abgrenzung.

Die vollständige redaktionelle Zuordnung steht in [`eu-serien.yml`](eu-serien.yml): 16 Serien mit EU-Revieranteilen sowie vier weitere Serien für tatsächlich behandelte EU-An- und Abreisen. Auch bei gemischten Revieren gelten die Quellen nur innerhalb ihres sachlichen und räumlichen Anwendungsbereichs. Zollgebiet, Steuergebiet und Schengen-Raum sind getrennt zu prüfen.

Die gemeinsamen Originale und bekannten Fundstellen wiederverwenden. Vor einer fachlichen Übernahme den Rechtsstand und den konkreten Fall prüfen; örtliche Hafen-, Grenz- und Gebührenverfahren bleiben eigenständige Nachweise. Bei Verwendung die Quelle in das einzige Endverzeichnis des betreffenden Buchs aufnehmen und intern zuordnen.

Dieser Index ist eine redaktionelle Quellenzuordnung. Er bewirkt keine automatische Vererbung in Buchverzeichnisse und keine erneute Faktenprüfung aller Bände. Bisherige Verwendungszahlen bleiben erhalten; für nur zugeordnete Serien werden keine Verwendungen erfunden.

## Pflege

- Neue Quelle aus einem anderen Revierbuch: Eintrag mit eigener `id` ergänzen und unter `used_in` das Buch nennen, z. B. `revier-ionisches-meer: 4`.
- Foren und Community-Plattformen (`category: forum`, ebenso noonsite, noforeignland, Navily) sind nutzergenerierte, nicht amtliche Quellen: für Erfahrungsberichte und Hinweise gut, Angaben aber vor der Übernahme gegen amtliche Quellen oder die Hauptquellen prüfen. `language` nennt die Sprache, `use` wofür die Quelle taugt.
- Nutzungsbedingungen (`terms`) nur eintragen, wenn sie geprüft sind. Ohne Eintrag gilt: vor dem Übernehmen von Inhalten prüfen, Fakten mit eigenen Worten wiedergeben, Quelle nennen.
- Quellen, die abgefragt werden (Schnittstellen), stehen zusätzlich unter [Werkzeuge](../werkzeuge/README.md) mit Anleitung.

Ein Quellenverzeichnis mit Belegen und Fundstellen im Programm ist für GhostWriter v1.8 geplant. Bis dahin ist diese Liste die gemeinsame Ablage.
