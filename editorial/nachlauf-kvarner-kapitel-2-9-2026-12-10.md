# Kvarner: Nachlauf Kapitel 2–9

10.12.2026. Ausgangscommit `b1029c707fddd98fd6dcdf3e57225a2e0eab494d`; Bibliotheksstand `3b30391ecb3ece34441e9cffa7fcc586162fcd80`. Alle 38 Abschnitte dieser acht Kapitel gelesen;16 Manuskriptabschnitte begrenzt korrigiert, übrige 22 inhaltlich erhalten. Kapitel 1 bleibt durch seinen eigenen Bericht nachgewiesen. **Fachlicher Nachlauf unvollständig; keine Abschlussfertigkeit.** Keine neue Autoren-, Bild-, Kapitel- oder Auflagenfreigabe; keine Übernahme.

## Quellen Bibliothek / Serie / Band

Der Abgleich dieser Ebenen wurde nach der Rückfrage des Autors ausdrücklich nachgeholt. Bibliothek: `research/quellen/README.md` und `quellen.yml` auf main (169 Einträge). Serie: `series/ser-revier-adria/series.yml`, `library.json` und die Adria-Zuordnung in `research/quellen/eu-serien.yml`. Band: `sources/sources.yml`, `sources/belege.yml`, vorhandene Recherche und lokale Extrakte. Auf diesem main-Stand gibt es weder `sources/sources.yml` noch `series/ser-revier-adria/sources/sources.yml`; das redaktionelle Register unter research ist deshalb mitzulesen. Ein CLI-Aufruf „list --level all“ allein weist diesen Bestand nicht nach.

| Quelle/Ebene | Tatsächliche Verwendung | Grenze |
|---|---|---|
| Bibliothek nga-pub-132-2020 → Band src-nga-pub132-2020-stand2024 | lokale Auszüge und dokumentierter Küstenabgleich07.12.;2020, berichtigt06.04.2024 | historische Hydrographie, kein heutiger Betrieb |
| Bibliothek list-of-lights-2025 → Band src-nga-pub113-2025 | zugeordnete Feuerdaten, insbesondere vorhandener Galiola-Nachweis; November2025/Info15.11.2025 | keine bestätigte Ausgabe2026; keine vollständige neue Feuerprüfung aller38 Abschnitte |
| Bibliothek nga-pub-131-2025 | Bestand und Raumbezug geprüft | keine neue Verwendung für diese Kvarner-Kapitel behauptet |
| Bibliothek nga-pub-140-2017 | vorhandene Fassung2017/Stand2018 identifiziert | hier nicht neu ausgewertet; b-011 |
| Bibliothek HHI, Plovput, MMPI, Narodne novine, Losinj, Punat | konkrete amtliche/Betreiberstellen im Nachlauf, Fundstellen im Band ergänzt | Registrierung eines Portals bedeutet keine Prüfung aller Inhalte |
| Bibliothek HHI-Pilot / Imray-Supplement Mai2024 | als geeignete weitere Quellen identifiziert | Originale nicht neu inhaltlich ausgewertet; keine Verwendung erfunden |
| Adria-EU-Quellenzuordnung | Bezug auf kroatische/EU-An-/Abreise und Verweis in1.1 festgestellt | keine neue Zoll-/Schengen-Anleitung in2–9 eingefügt; b-008 bleibt offen |

Die lokalen PDF-Extrakte und Recherchedateien liegen außerhalb des öffentlichen Repos unter `nacharbeit/kvarner-kapitel2-9-2026-12-10/` im lokalen Projektordner. Die Quellen werden nur mit tatsächlich belegten Aussagen ins einzige Band-Endverzeichnis aufgenommen. Verwendungszähler der Bibliothek nicht künstlich erhöht.

## Fachlicher Nachlauf je Kapitel

| Kapitel | Einarbeitung / Prüfung | Verbleibend |
|---|---|---|
|2 Opatija/Rijeka|Sektor2026 bildlich geprüft, UKW9 und Geltungsbereich der5kn getrennt; Admiral160/40 und Einfahrt4m mit Betreiberbelegen; 2.1/2.2/2.4 gegen bestehenden Kontext gelesen|Reeden-/Bakar-Nutzungsflächen, Gastliegeplätze, konkrete Yachtpflichten; zusätzliche lokale Tiefen-/Wetterbelege|
|3 Nordkrk|alte Lotsenkanalliste nicht als Ankunftsanweisung; Omišalj und Malinska Manövriersektor; kommunale/nautische/operative Nutzung getrennt; Juniänderung2025 statt alter pauschaler200 Plätze; Port-Dina-Werte als historisch|Terminal-/Sperrflächen, Tiefen und zulässige Bootsmaße; aktuelle Ort-/Feuerzuordnung einschließlich Sapan-Hinweis|
|4 Südkrk|Punat bis40m und Anmeldung/Zuweisung aus Betreiberunterlagen; übrige vier Abschnitte im Zusammenhang geprüft|aktueller maximaler Tiefgang, Krk/Baška-Betriebsfunk und Ankernutzung, ergänzende Passagenbelege; keine neuen Untiefenwerte gewählt|
|5 Vinodol/Tihi|ungesicherte50/60m aus verbindlicher Brückenbehauptung entfernt; Novi/Mitan/öffentlicher Hafen getrennt; Novi204/bis20m und Wassertiefen2,9–5,7m; Selce-Zonen statt unbestätigter Gastplatzzusage|b-001 Höhenbezug/Fenster, lokale Passageanordnungen; Crikvenica/Selce heutige nutzbare Tiefen und Betrieb|
|6 Cres|ACI-Daten begrenzt bestätigt; 50m Abstand ausdrücklich vom Kap Melin erhalten; ergänzende Stadthafen-/Valun-/Martinšćica-Zusagen als ältere/unbestätigte Angaben eingeordnet|Zuweisung und Tiefen kleiner Häfen, aktuelle Ankerflächen, zusätzliche örtliche Belege; Ostküsten-Landmarken keine neue Feuerfreigabe|
|7 Lošinj/Unije/Susak|Marina-Namen nicht addiert, Losinia150/160-Konflikt ergänzt; Osor-Tiefgangsfreigabe gestrichen, Nordwärtsvorrang eindeutig; Unije22 kommunal/8 nautisch aus Jahresplan|b-002 Tiefe, b-012 Tagesbetrieb Osor, weitere Marinaidentitäten; Bojen-/Ankerregeln Unijski kanal und Maračol; keine neue Galiola-Tageskontrolle|
|8 Rab|ACI-Rab-Daten gegengeprüft, Supetarska274/344 bleibt; Buchtbeschreibung nicht als aktuelle Ankerfreigabe ausgegeben; Dolin/Lopar-Nachbarn mitgelesen|Behördenfunk separat von Marina17, Tiefgangsgrenzen, Anker-/Konzessionsflächen und ergänzende lokale Belege|
|9 Senj/Velebit|Widerspruch „zahlreiche Ankerplätze“/wenige Borazufluchten eingegrenzt; Fährverbindung Stinica–Mišnjak statt Jablanac; unbestätigte Senj-Gastlage eingeordnet|aktuelle Tiefen/Bootsgrenzen, Senj/Jablanac-Betriebsfunk, zulässige Zufluchts-/Ankerflächen; alte Hafenordnung kein neuer Betriebsstand|

Prüfprotokoll für jeden Abschnitt mit Kennung, Fundstellen des historischen Küstenabgleichs, Ausgangs-/Zielfingerabdruck, Änderungsumfang und Restpunkten: [Abschnittsliste](../research/nachlauf-kvarner-kapitel-2-9-2026-12-10.yml). Bei35/38 Abschnitten war der Text zu Beginn identisch mit dem am 07.12. dokumentierten Küstenabgleich;2.2,2.3 und5.3 waren bereits geändert. Diese Gleichheit rechtfertigt nur Wiederverwendung des damaligen begrenzten Nachweises, keine Umbenennung in eine heutige Vollprüfung. Aktuelle Primärrecherche und ihre Grenzen: [Recherchebericht](../research/nachlauf-kvarner-kapitel-2-9-2026-12-10.md).

## Strukturlektorat

**Nicht begonnen.** Die38 INITIAL-Punkte sind nicht als fachlich erledigt nachgewiesen. Nach dem Stufenauftrag#1630 beginnt das Strukturlektorat erst nach dem entsprechenden INITIAL-Abschluss. Vor allem keine alten Prüfungen vom 07.12. als Nacharbeit nach der seit 09.12. verlangten Ausführlichkeitsprüfung umgedeutet. Ausführlichkeit muss nach fachlicher Vorbereitung je Abschnitt beurteilt werden; Wortzahl ersetzt diese Prüfung nicht.

## Sprachlektorat

**Nicht begonnen.** Bestandene Strukturstufe fehlt. Die geänderten Passagen wurden auf sachliches Präsens, Fachbegriffe, eindeutige Vorrangrichtung und auf die Trennung von Wassertiefe/Tiefgang, Hörwache/Teilnahme sowie Bestand/Verfügbarkeit gegengelesen. Das ist begrenztes Gegenlesen im Nachlauf.

## Schlusskorrektur

**Nicht begonnen.** Keine vollständige Satz-/Druckprüfung. Alle 16 Bildmetadaten stehen bereits auf approved; der frühere pauschale Draft-Befund war veraltet. Diese Bestandskorrektur erteilt keine neue Bildfreigabe und ersetzt keine nautische Bildprüfung. XeLaTeX ist inzwischen vorhanden; Export und optische Kontrolle aller Seiten bleiben offen.

## Technische Prüfung

Projektvalidierung und Quellen-/Belegprüfung erfolgreich ausgeführt; Frontmatter/Freigaben aller 42 Abschnitte unverändert, alle Kontextprüfsummen aktuell. Whitespace-Prüfung ohne Befund. Diese technischen Ergebnisse bestätigen keine nautischen Freigaben. Pro Kapitel ausschließlich `quality_correction`, Ergebnis `incomplete`; keine erfundenen bestandenen Lektorate. Änderungen im bestehenden Entwurf gegen `buch/test-kvarner` speichern. Keine Programmdatei ändern.
