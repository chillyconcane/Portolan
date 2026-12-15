# Quellenrecherche für Seegebiete und Hafenbände

Stand: 14.12.2026. Leitfaden für die Bibliothek Portolan. Er ergänzt [`README.md`](README.md) und [`quellen.yml`](quellen.yml); das Register bleibt `quellen.yml`, es entsteht kein zweites Quellenverzeichnis.

## Kurzauftrag

1. Seegebiet abgrenzen und zuständigen NGA-Band bestimmen.
2. NGA-Übersicht und Ersatzwege prüfen; Status notieren.
3. Drei Suchvarianten je Ort: amtlich/englisch, Landessprache, Community.
4. Jede Fundstelle im Volltext prüfen; Downloads technisch validieren.
5. Quelle in `quellen.yml` eintragen, auch Negativbefunde.
6. Widersprüche stehen lassen und beide Quellen nennen.
7. Erst danach gegen den Buchtext abgleichen (Abschnitt 5).

## 1. Gebiet und NGA-Band

- Küstenabschnitt, Inseln, Randmeere und Meerengen festlegen.
- Prüfen, ob das Gebiet in einem NGA-Band liegt oder an einer Bandgrenze (dann zwei Bände).
- Landessprache(n) notieren: Suchanfragen in der Landessprache liefern oft die einzigen Hafen- und Forendetails.

Die NGA-Reihe *Sailing Directions (Enroute)* ist über die offizielle Übersicht erreichbar:

- Startseite: `https://msi.nga.mil/home`
- Publikationen: `https://msi.nga.mil/Publications/NGAPublications`

Ist das Portal in Wartung (HTTP 503), die Ersatzliste auf derselben Seite und bekannte Spiegel prüfen. Die vollständige Bandliste steht im Anhang; sie ist ein Startpunkt und vor jeder Nutzung gegen die NGA-Übersicht zu prüfen.

### Bekannte Lücken (Mittelmeer)

- **Pub. 132, 17. Aufl. 2026:** nennt die Dardanellen (Abschnitt 20.23) und erwähnt das Marmarameer in mehreren Sektoren; ob und wie weit die nordthrakische Marmaraküste beschrieben ist, ist noch nicht geprüft. Für Band 3 (Thrakische Küste) daneben Pub. 113 und amtliche türkische Quellen heranziehen; die Inhaltsabdeckung ist ein eigener Prüfschritt.
- **Pub. 140, 18. Aufl. 2025:** Planungsleitfaden, kein Enroute-Band. Enthält Special Security Areas, ersetzt aber keine Revierbeschreibung.
- **Pub. 113, List of Lights 2025:** eigene Reihe; Abschnitt 12 deckt das Marmarameer ab. Leuchtfeuer und Seezeichen immer separat prüfen.

## 2. Quellen finden

### Drei Suchvarianten je Ort

1. **Amtlich/englisch:** `"{Ort}" harbour sailing directions`
2. **Landessprache:** `"{Ort}" demirleme` (tr), `"{Ort}" αγκυροβόλιο` (el), `"{Ort}" ancrage` (fr) usw.
3. **Community:** `"{Ort}" anchorage review`, `"{Ort}" marina price`, `site:cruiserswiki.org "{Ort}"`

Zusätzlich eine Revierfrage ohne Ortsnamen, z. B. `"{Seegebiet}" anchoring rules yacht`.

### Query-Bausteine

```
"Pub. {PUB}" sailing directions {GEBIET}
"Sailing Directions" "{GEBIET}" filetype:pdf
site:msi.nga.mil "{GEBIET}"
"Pub{PUB}bk.pdf"

"{ORT}" harbour depths anchorage
"{ORT}" marina berth price {JAHR}
"{ORT}" {SPRACHE} demirleme / αγκυροβόλιο / ancrage
"{GEBIET}" anchoring restrictions coast guard

"{ORT}" anchorage review
site:cruiserswiki.org "{ORT}"
site:cruisersforum.com "{ORT}"
site:navily.com "{ORT}"
site:{FORUM} "{ORT}"

"{LAND}" anchoring rules yacht {JAHR}
"{LAND}" coast guard anchoring fine
"{GEBIET}" pipeline anchoring prohibited
```

### Amtliche Quellen zuerst

1. NGA-Übersicht öffnen, Bandnummer(n) notieren.
2. Prüfen, ob der Band als PDF verlinkt ist.
3. Ersatzwege testen: Ersatzliste der NGA, Internet Archive, GovInfo, offizielle Spiegelserver.
4. Erst danach Community-Quellen suchen.

### Tavily nutzen

Die konkrete Bedienung von Search, Extract und Research steht in [`TAVILY.md`](TAVILY.md). Kurz:

- **Search** liefert Kandidaten; `content` ist ein Snippet, kein Beleg.
- **Extract** prüft den Volltext; unter ca. 1.000 Zeichen gilt die Seite als nicht im Volltext geprüft.
- **Research** liefert eine Synthese; jede übernommene Aussage am Original prüfen.
- `failed_results` und Negativbefunde kommen mit Datum in `quellen.yml`.

### Beispiel Marmarameer (14.12.2026)

| Suchanfrage | Zweck |
| --- | --- |
| `Marmara Sea anchorage Turkey sailing forum` | Einstieg, Forenlage |
| `site:cruisersforum.com Marmara` | gezielte Forenprüfung |
| `Marmara Denizi demirleme koy forum` | türkische Foren |
| `site:heyamolahey.com Marmara koy demir` | türkisches Segelforum |
| `Marmara Adası Avşa demirleme yat` | Marmara-Inseln |
| `Şarköy liman yat` | Thrakische Küste |
| `NGA PUB 132 sailing directions planning guide Mediterranean pdf` | Band identifizieren |
| `"Pub132bk.pdf"` | offiziellen oder gespiegelten Download finden |

## 3. Quellen prüfen

### Technische Downloadprüfung

Für jede Datei:

1. `curl -sIL` → HTTP-Status, `Content-Type`, `Content-Length`.
2. Datei vollständig laden.
3. `pypdf` → Seitenzahl und Text der ersten Seite (Edition/Jahr).
4. `sha256sum` → Prüfsumme.
5. Abgleich: Passt der Inhalt zum gesuchten Gebiet? Deckblatt, Inhaltsverzeichnis und Ortsnamen im Text prüfen.

Nur wenn 1–5 erfüllt sind, gilt die Quelle als **vorhanden und abrufbar**.

### Evidenzgrade

- **A:** amtlicher Text oder am Original geprüfte Primärquelle (Gesetz, Hafenverordnung, NGA-Band).
- **B:** redaktionelle Quelle mit Datum (Wiki-Seite, Hafenhandbuch, Reisebericht).
- **C:** einzelne Nutzeraussage (Forum, Navily) ohne Gegenprüfung.

Regel: C-Aussagen nie als Tatsache weitergeben, sondern als „Nutzer X berichtet …“ mit Datum. Eine C-Aussage allein löst keinen harten Widerspruch aus.

### Status

- **abrufbar:** HTTP 200, richtiges Format, Inhalt passt, Edition lesbar.
- **gesperrt:** 401/403/503, Paywall, Bot-Schutz, Anmeldung nötig.
- **veraltet:** abrufbar, aber Edition älter als die aktuelle NGA-Ausgabe.
- **nicht vorhanden:** keine Quelle gefunden; Suchweg und Datum dokumentieren.

## 4. In `quellen.yml` eintragen

Neue Quellen bekommen eine eigene `id` im vorhandenen Register. Die technischen Prüfdetails stehen in `note` und `terms`, damit es bei einem Register bleibt.

| Information | Feld in `quellen.yml` |
| --- | --- |
| ID | `id` (sprechend, z. B. `nga-pub-132-2026`) |
| Titel/Herausgeber | `name` |
| Typ | `kind`, `category` |
| Gebiet | `coverage` |
| URL | `url` |
| Suchweg | `note` (z. B. „gefunden über …“) |
| Abrufdatum | `terms` oder `note` |
| HTTP, Format, Edition, Volltext | `note` |
| Evidenz A/B/C | `note` als `Evidenz: A` |
| Status | `note` |
| Verwendung im Buch | `used_in` |

Negativbefunde werden ebenfalls eingetragen, mit Suchweg und Datum. Wird ein Feld dauerhaft gebraucht, ergänzen wir das Schema; bis dahin bleibt `note` der Ort für Prüfdetails.

## 5. Vom Befund zum Buchabgleich

Der Quellenabgleich läuft **nur in eine Richtung: Quelle → Buch**. Das Buch muss nicht jede Quelle widerlegen; es wird geprüft, ob die Quelle eine Änderung, eine Lücke oder einen Widerspruch im Buch begründet.

### Auslöser

- **`quellenänderung`:** Die Quelle ist neu oder hat sich geändert; der Buchstand ist zu prüfen.
- **`buchlücke`:** Die Quelle nennt ein Detail, das im Buch fehlt. Schwacher Auslöser; nur aufnehmen, wenn es für die Nutzung relevant ist.
- **`widerspruch`:** Quelle und Buch widersprechen sich. Harter Auslöser; nur nach Prüfung am Original.

Kein Eintrag, wenn:

- das Buch ausführlicher ist als die Quelle,
- die Quelle zu einem Punkt schweigt,
- ein Forumhinweis ungeprüft bleibt.

### Eintragsschema

```
topic: M1–M11
priority: P1–P3
change_type: quellenänderung | buchlücke | widerspruch
book_ref: <Abschnitt>
source_ref: <id aus quellen.yml>
source_claim: <wortnahe Aussage>
book_state: <was das Buch sagt>
action: <prüfen | ergänzen | korrigieren | beobachten>
status: <offen | bestätigt | geändert | verworfen>
```

### Themen und Prioritäten

Die Kürzel sind eine Arbeitslegende, aus den Abgleichdateien rekonstruiert und am 14.12.2026 bestätigt:

| Code | Thema |
| --- | --- |
| M1 | Zugang |
| M2 | Häfen |
| M3 | Marinas |
| M4 | Tiefen/Liegeplätze |
| M5 | Navigation/Feuer |
| M6 | Regeln/Behörden |
| M7 | Wind und Wetter |
| M8 | Seezeichen |
| M9 | Karten und Funk |
| M10 | Sperr- und Schutzgebiete |
| M11 | Versorgung und Preise |

Prioritäten: **P1** = harter oder wichtiger Befund, **P2** = mittel, **P3** = niedrig.

Es werden **keine Einträge in #1083 oder eine Seegebiets-Queue geschrieben**; der Abgleich bleibt eine eigene, dokumentierte Prüfung.

## 6. Aktualisierung

| Was | Rhythmus | Wo |
| --- | --- | --- |
| NGA Notice to Mariners für das aktive Revier | wöchentlich | manuell, nur für den Band in Arbeit |
| NGA Pub. 113 (List of Lights), NGA-Publikationsübersicht, Spiegellinks | monatlich | `quellen.yml` und Prüfvermerk |
| Neue Auflagen Pub. 131/132/140, nationale Seehandbücher | vierteljährlich | `quellen.yml` |
| Vollprüfung eines Bandes, Community-Preise und -Regeln | jährlich bzw. vor jeder neuen Auflage | Buchprüfung |

Die Wochenprüfung gilt nur für das Revier, an dem gerade gearbeitet wird (aktuell Band 3), nicht für alle 155 Bände. Spiegelserver: monatlich Status und Prüfsumme erneut testen; Dateien verschwinden. Community-Preise nur mit Datum übernehmen; älter als 24 Monate als historisch markieren.

Diese Rhythmen laufen nicht als Queue-Aufträge. Sie gehören in die bestehende Beobachtung #1083 oder bleiben manuell.

## 7. Grenzen

- **Synthese ist kein Beleg.** Tavily Research kann falsche Zahlen liefern. Nur am Original geprüfte Aussagen übernehmen.
- **Snippets sind kein Volltext.** Foren-Snippets können aus dem Zusammenhang gerissen sein.
- **Alte Editionen sind keine Navigationsgrundlage.** Spiegel von 2004–2012 nur als Referenz.
- **Rechte beachten.** NGA-Bände sind US-Government-Publikationen; kommerzielle Reihen (UKHO) nicht weitergeben.
- **Alles datieren.** Jede Aussage braucht Abrufdatum und, wenn möglich, Editionsdatum.
- **Negativbefunde sind Ergebnisse.** „Nicht gefunden“ mit Suchweg und Datum ist wertvoller als eine vage Behauptung.
- **Keine Geoblock-Umgehung.** Offizielle Spiegel und Archive nutzen; Sperren dokumentieren, nicht umgehen.

## 8. Checkliste

- [ ] Seegebiet abgegrenzt, Landessprache(n) notiert
- [ ] NGA-Band(nummern) bestimmt
- [ ] NGA-Übersicht und Ersatzliste geprüft, Status notiert
- [ ] Mindestens drei offizielle Quellen geprüft (NGA, Hafenbehörde, Leuchtfeuerverzeichnis)
- [ ] Fünf Community-/Revierquellen gesucht und extrahiert
- [ ] Alle Downloads technisch validiert (HTTP, PDF, Seiten, Edition, SHA-256)
- [ ] Register vollständig, inklusive Negativbefunden
- [ ] Zitate mit Datum und Quelle, C-Aussagen als solche markiert
- [ ] Widersprüche dokumentiert statt geglättet
- [ ] Nächster Prüftermin notiert

**Zeitbedarf:** pro Seegebiet 2–4 Stunden, pro NGA-Band 1–2 Stunden, für eine reine Verfügbarkeitsprüfung ohne inhaltliche Auswertung 30–60 Minuten.

## Anhang: NGA-Bände und ihre Gebiete

Stand 14.12.2026. Vor Nutzung gegen die NGA-Übersicht prüfen.

| Pub | Gebiet |
| ---: | --- |
| 120 | Pacific Ocean and Southeast Asia (Planning Guide) |
| 123 | Southwest Coast of Africa |
| 124 | East Coast of South America |
| 125 | West Coast of South America |
| 126 | Pacific Islands |
| 127 | East Coast of Australia and New Zealand |
| 131 | Western Mediterranean |
| 132 | Eastern Mediterranean (inkl. Dardanellen) |
| 140 | North Atlantic Ocean and Adjacent Seas (Planning Guide, inkl. Mittelmeer) |
| 141 | Scotland |
| 142 | Ireland and the West Coast of England |
| 143 | West Coast of Europe and Northwest Africa |
| 145 | Nova Scotia and the St. Lawrence |
| 146 | Newfoundland, Labrador, and Hudson Bay |
| 147 | Caribbean Sea – Volume I |
| 148 | Caribbean Sea – Volume II |
| 153 | West Coasts of Mexico and Central America |
| 154 | British Columbia |
| 155 | East Coast of Russia |
| 157 | Coasts of Korea and China |
| 158 | Japan – Volume I |
| 159 | Japan – Volume II |
| 160 | South Atlantic Ocean and Indian Ocean |
| 161 | South China Sea and the Gulf of Thailand |
| 162 | Philippine Islands |
| 163 | Borneo, Jawa, Sulawesi, and Nusa Tenggara |
| 164 | New Guinea |
| 171 | East Africa and the South Indian Ocean |
| 172 | Red Sea and the Persian Gulf |
| 173 | India and the Bay of Bengal |
| 174 | Strait of Malacca and Sumatera |
| 175 | North, West, and South Coasts of Australia |
| 180 | Arctic Ocean |
| 181 | Greenland and Iceland |
| 182 | North and West Coasts of Norway |
| 183 | North Coast of Russia |
| 191 | English Channel |
| 192 | North Sea |
| 193 | Skagerrak and Kattegat |
| 200 | Antarctica |

**List of Lights** (u. a. Pub. 113) ist eine eigene Reihe und wird separat geprüft.

### Andere hydrographische Reihen

Wenn die NGA-Reihe nicht ausreicht:

- **UKHO Admiralty Sailing Directions (NP-Bände)** – kostenpflichtig, weltweit.
- **SHOM (Frankreich), BSH (Deutschland), IIMM (Italien), HNHS (Griechenland)** – nationale Seehandbücher, teils frei.
- **Hafenbehörden** – oft die einzige Quelle für aktuelle Gebühren und Verbote.
