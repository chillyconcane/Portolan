# Tavily-Arbeitsanleitung für die Quellenrecherche

**Ergänzung zum „Plan zur Quellenrecherche für Seegebiete und Hafenbände“.**
Hier steht die konkrete Bedienung von Tavily: Endpunkte, Parameter, Antwortfelder, Fehlerbehandlung und die Regeln für die Auswertung von Extrakten. Der Plan sagt *was* zu prüfen ist; diese Anleitung sagt *wie*. Das Register bleibt `quellen.yml`; es entsteht kein zweites Quellenverzeichnis. Der Plan steht in [`RECHERCHEPLAN.md`](RECHERCHEPLAN.md).

Stand: 14.12.2026 · Sprache: Deutsch

---

## 0. Überblick

Tavily hat drei Werkzeuge, die in dieser Reihenfolge eingesetzt werden:

| Werkzeug | Aufgabe | Endpunkt | Antwortzeit |
| --- | --- | --- | --- |
| **Search** | Quellen finden | `POST https://api.tavily.com/search` | Sekunden |
| **Extract** | Volltext einer Fundstelle holen und prüfen | `POST https://api.tavily.com/extract` | Sekunden bis Minuten |
| **Research** | Mehrquellen-Synthese für eine Frage | `POST https://api.tavily.com/research`, dann Polling | Minuten |

Dazu kommt `GET https://api.tavily.com/usage` für den Verbrauch.

**Grundregel:** Search liefert Kandidaten, Extract liefert Belege, Research liefert eine Übersicht, die anschließend am Original geprüft werden muss.

---

## 1. Zugang

### 1.1 Authentifizierung

Zwei Varianten, beide gültig:

```bash
# Variante A: Bearer-Header (empfohlen)
curl -s https://api.tavily.com/search \
  -H "Authorization: Bearer $TAVILY_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"Marmara Sea anchorage","max_results":5}'
```

```bash
# Variante B: Schlüssel im Body
curl -s https://api.tavily.com/search \
  -H "Content-Type: application/json" \
  -d "{\"api_key\":\"$TAVILY_KEY\",\"query\":\"Marmara Sea anchorage\",\"max_results\":5}"
```

Den Schlüssel nie in Dateien oder Logs schreiben, nur als Umgebungsvariable.

### 1.2 Bekannte Fehlerbilder beim Zugang

| Symptom | Bedeutung | Vorgehen |
| --- | --- | --- |
| **HTTP 432** | Nutzungslimit des verwendeten Schlüssels/Plans erreicht | eigenen Schlüssel nutzen und den Verbrauch über `/usage` prüfen; die eingebaute MCP-Suche ist nicht der einzige Weg |
| HTTP 401 | Schlüssel fehlt oder ungültig | Header/Body prüfen, Schlüssel neu setzen |
| HTTP 429 | Rate Limit | warten, mit Backoff wiederholen (1 s, 2 s, 4 s) |
| HTTP 5xx | Dienststörung | 3 Versuche mit Backoff, dann dokumentieren |

Beobachtung aus dem Projekt: Die eingebaute Tavily-Suche (MCP-Werkzeug) lieferte **HTTP 432**, während die direkte API mit eigenem Schlüssel funktionierte. In diesem Fall die direkte API nutzen und den Ausfall in `quellen.yml` vermerken.

### 1.3 Verbrauch prüfen

```bash
curl -s https://api.tavily.com/usage -H "Authorization: Bearer $TAVILY_KEY"
```

Antwort enthält `key.usage`, `account.plan_usage`, `account.plan_limit` sowie getrennte Zähler für `search_usage`, `extract_usage`, `research_usage`. Vor und nach einem Lauf notieren.

---

## 2. Search – Quellen finden

### 2.1 Parameter

| Parameter | Werte | Standard | Wofür |
| --- | --- | --- | --- |
| `query` | Text | – | Suchbegriff; eine Idee pro Anfrage |
| `search_depth` | `basic`, `advanced`, `fast`, `ultra-fast` | `basic` | `advanced` für seltene Begriffe, Foren, Landessprache; `basic` für Übersichten |
| `max_results` | 0–20 | 5 | 8–10 für Bestandsaufnahme, 5 für gezielte Fragen |
| `topic` | `general`, `news` | `general` | `news` nur bei ausdrücklich aktuellen Meldungen |
| `include_domains` | Liste | – | nur diese Domains, z. B. `["cruisersforum.com"]` |
| `exclude_domains` | Liste | – | Störer ausschließen, z. B. `["scribd.com"]` |
| `time_range` | `day`, `week`, `month`, `year` | – | filtert nach Veröffentlichungsdatum, nicht nach Ereignisdatum |
| `include_raw_content` | `true`/`false` | `false` | Volltext gleich mitliefern; kann gekürzt sein |
| `include_answer` | `true`/`false` | `false` | kurze Antwort Zusammenfassung; nie als Beleg verwenden |
| `country` | Ländername | – | Ergebnis-Boost, nur bei `topic=general` |

### 2.2 Antwortfelder

```
results[]        Liste der Treffer
  title          Titel
  url            Ziel-URL
  content        Auszug (Snippet), oft 200–500 Zeichen
  score          Relevanz
  raw_content    nur bei include_raw_content=true, ggf. gekürzt
response_time
```

**Wichtig:** `content` ist ein Snippet, kein Volltext. Zitate daraus sind unzuverlässig. Für Belege immer Extract nachschalten.

### 2.3 Entscheidungsregeln für `search_depth`

- `advanced`: Foren, Behörden, türkische/griechische Seiten, seltene Ortsnamen, PDF-Suche.
- `basic`: erste Übersicht, breite Themenfrage, viele erwartete Treffer.
- `fast`/`ultra-fast`: nur wenn Latenz zählt und die Trefferqualität zweitrangig ist.

### 2.4 Beispiele

```bash
# Forensuche mit Domainfilter
curl -s https://api.tavily.com/search \
  -H "Authorization: Bearer $TAVILY_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Erdek anchorage review",
    "search_depth": "advanced",
    "max_results": 10,
    "include_domains": ["cruisersforum.com", "cruiserswiki.org"]
  }'
```

```bash
# Landessprache, letztes Jahr
curl -s https://api.tavily.com/search \
  -H "Authorization: Bearer $TAVILY_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Marmara Adası demirleme",
    "search_depth": "advanced",
    "max_results": 8,
    "time_range": "year"
  }'
```

### 2.5 Typische Fehler

- Zu viele Begriffe in einer Anfrage → wenige Treffer. Besser drei kurze Anfragen.
- Nur englisch suchen → lokale Hafen- und Foreninfos fehlen.
- Snippets als Beleg verwenden → falsche Zitate, fehlender Kontext.
- `time_range` bei Grundsatzdaten setzen → alte, aber gültige Quellen fallen weg.

---

## 3. Extract – Volltext prüfen

### 3.1 Parameter

| Parameter | Werte | Standard | Wofür |
| --- | --- | --- | --- |
| `urls` | Liste (1–20) | – | zu extrahierende Seiten |
| `extract_depth` | `basic`, `advanced` | `basic` | `advanced` für Tabellen, Foren, geschützte Seiten |
| `format` | `markdown`, `text` | `markdown` | `text` für Zitate ohne Formatierung |
| `query` | Text | – | priorisiert relevante Abschnitte; bei Tabellen/Listen leer lassen |
| `include_images` | `true`/`false` | `false` | nur wenn Bilder gebraucht werden |

### 3.2 Antwortfelder

```
results[]           erfolgreich extrahierte Seiten
  url
  raw_content       Volltext (Markdown oder Text)
failed_results[]    nicht extrahierbare Seiten
  url
  error             Fehlerursache
response_time
```

**`failed_results` ist ein Ergebnis, kein Nebenprodukt.** Jede fehlgeschlagene URL mit Fehlertext und Datum in `quellen.yml` eintragen, Status „gesperrt“ oder „nicht prüfbar“.

### 3.3 Die 1.000-Zeichen-Regel

Rückgabtext **unter ca. 1.000 Zeichen** gilt als **kein Volltext**. Ursachen:

- Bot-Schutz oder Login-Wand (403-Seite mit kurzem Text)
- JS-only-Seite (Gerüst ohne Inhalt)
- Fehlerseite (404, Wartung)
- Consent-/Cookie-Interstitial

Vorgehen:

1. Zeichenzahl notieren (`len(raw_content)`).
2. Einmal mit `extract_depth: advanced` wiederholen.
3. Wenn weiterhin unter 1.000 Zeichen: als „nicht im Volltext geprüft“ markieren.
4. Fallback: Browser, offizielle API der Seite, Archiv. Keine Proxy-Umgehung von Zugangssperren.
5. Niemals aus einem Kurzextrakt Zitate ableiten.

### 3.4 Beispiele

```bash
curl -s https://api.tavily.com/extract \
  -H "Authorization: Bearer $TAVILY_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": ["https://www.navily.com/de/mouillage/pasalimani-bay/50988"],
    "extract_depth": "advanced",
    "format": "text"
  }'
```

```python
import json, os, urllib.request

def extract(urls, depth="advanced"):
    body = json.dumps({
        "api_key": os.environ["TAVILY_KEY"],
        "urls": urls,
        "extract_depth": depth,
        "format": "text",
    }).encode()
    req = urllib.request.Request(
        "https://api.tavily.com/extract",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as f:
        return json.loads(f.read())

d = extract(["https://example.org/seite"])
for r in d.get("results", []):
    print(r["url"], len(r["raw_content"]))
for f in d.get("failed_results", []):
    print("FEHLER", f["url"], f.get("error"))
```

### 3.5 Batch-Größe

- 5–10 URLs pro Aufruf sind robust.
- Bei 20 URLs steigt die Wahrscheinlichkeit von Timeouts und Teilausfällen.
- Nach jedem Batch die `failed_results` abarbeiten, bevor der nächste läuft.

---

## 4. Research – Synthese mit Prüfpflicht

### 4.1 Ablauf

1. Auftrag erstellen: `POST /research` mit `input` und `model`.
2. `request_id` aus der Antwort speichern.
3. Status pollen: `GET /research/{request_id}`.
4. Bei `completed`: `content` (Synthese) und `sources` (Quellenliste) übernehmen.
5. Jede übernommene Aussage am Original prüfen (Extract).

### 4.2 Parameter

| Parameter | Werte | Wofür |
| --- | --- | --- |
| `input` | Text | Rechercheauftrag, möglichst präzise |
| `model` | `mini`, `pro`, `auto` | `mini` für enge Fragen, `pro` für breite Themen |
| `stream` | `true`/`false` | Streaming, wenn Zwischenstände gebraucht werden |

**Rate Limit:** 20 Anfragen pro Minute.

### 4.3 Aufbau des Auftrags

Ein guter Research-Auftrag nennt vier Dinge:

1. **Gebiet und Zeitraum** („Marmarameer, 2023–2026“).
2. **Frage** („Welche Ankerverbote gelten für Sportboote?“).
3. **Quellenarten** („Gesetzestexte, Hafenverordnungen, Behörden, Foren, auch türkischsprachig“).
4. **Ausgabeformat** („wortnahe Zitate mit Datum und URL, getrennt nach amtlich und Community“).

Beispiel:

```
Welche öffentlich dokumentierten Regeln, Verbote und Einschränkungen für Ankern und
Festmachen von Sportbooten im Marmarameer gelten 2023–2026? Nenne Behörde, Datum und
wortnahe Aussage mit Quellen-URL, auch in türkischer Sprache. Trenne amtliche Texte von
Medienberichten.
```

### 4.4 Prüfpflicht

Research ist eine **Synthese**, kein Beleg. Im Projekt lieferte die Zusammenfassung die Navily-Note „3,7/10“, korrekt war „3,7/5“. Deshalb:

- Zahlen, Namen und Daten immer am Original nachsehen.
- `sources` als Startliste für Extract verwenden, nicht als Belegliste.
- Nicht prüfbare Punkte ausdrücklich als „nicht verifiziert“ kennzeichnen.

### 4.5 Beispiel (Python, asynchron)

```python
import json, os, time, urllib.request

BASE = "https://api.tavily.com"
KEY = os.environ["TAVILY_KEY"]

def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"},
    )
    with urllib.request.urlopen(req, timeout=120) as f:
        return json.loads(f.read())

def get(path):
    req = urllib.request.Request(BASE + path, headers={"Authorization": f"Bearer {KEY}"})
    with urllib.request.urlopen(req, timeout=120) as f:
        return json.loads(f.read())

job = post("/research", {
    "input": "Ankerregeln für Sportboote im Marmarameer 2023–2026, mit Quellen-URLs",
    "model": "mini",
})
rid = job["request_id"]

while True:
    st = get(f"/research/{rid}")
    if st.get("status") in ("completed", "failed"):
        break
    time.sleep(10)

print(st.get("status"))
print((st.get("content") or "")[:2000])
for s in st.get("sources", []):
    print(s.get("title"), s.get("url"))
```

---

## 5. Fehler- und Ausfallbehandlung

| Fall | Erkennung | Behandlung | Eintrag in `quellen.yml` |
| --- | --- | --- | --- |
| 432 Nutzungslimit | HTTP 432 | eigenen Schlüssel oder direkte API, Verbrauch prüfen | „Limitsperre, Datum“ |
| 429 Rate Limit | HTTP 429 | Backoff 1/2/4 s, max. 3 Versuche | „Rate Limit“ |
| 401 | HTTP 401 | Schlüssel prüfen | „Zugang fehlt“ |
| 5xx | HTTP 500–599 | 3 Versuche, dann aufgeben | „Dienststörung“ |
| Timeout | Socket-Timeout | Timeout erhöhen (120 s), URL einzeln wiederholen | „Timeout“ |
| `failed_results` | Feld in Extract-Antwort | Fehlertext notieren, Fallback | „nicht prüfbar“ |
| Kurzextrakt | < 1.000 Zeichen | `advanced` wiederholen, dann Fallback | „kein Volltext“ |
| Leerer Treffer | `results: []` | Query kürzen, Sprache wechseln, Domainfilter lockern | „keine Treffer“ |

**Fallback-Reihenfolge:** Extract `advanced` → Browser → offizielle API/Archiv → aufgeben und dokumentieren. Keine Proxy-Umgehung von Zugangssperren.

---

## 6. Zusammenspiel im Rechercheablauf

```
1. Search (3 Varianten pro Ort: amtlich, Landessprache, Community)
        ↓ Kandidatenliste mit URL + Snippet
2. Extract (5–10 URLs pro Batch)
        ↓ Volltexte + failed_results + Zeichenzahlen
3. Prüfung: >= 1.000 Zeichen? Inhalt passt zum Ort? Datum vorhanden?
        ↓ ja: Zitat/Beleg   nein: als „nicht geprüft“ markieren
4. Research nur für offene Grundsatzfragen (Regeln, Preisentwicklung)
        ↓ Synthese + sources
5. Jede Synthese-Aussage per Extract am Original prüfen
        ↓
6. `quellen.yml` füllen: Status, Evidenz, Datum, Prüfsumme bei Dateien
```

Reihenfolge nicht umdrehen: Research zuerst führt zu plausiblen, aber unbelegten Aussagen.

---

## 7. Qualitätsregeln

1. **Snippet ≠ Volltext.** Zitate nur aus `raw_content` mit mindestens 1.000 Zeichen.
2. **Ein Beleg pro Aussage.** Mehrere Quellen nur addieren, nicht ersetzen.
3. **Datum mitführen.** Abrufdatum und, falls vorhanden, Editions-/Veröffentlichungsdatum.
4. **Widersprüche stehen lassen.** Beide Quellen nennen, nicht glätten.
5. **Negativbefunde dokumentieren.** „Nicht gefunden“ mit Query und Datum ist ein Ergebnis.
6. **Research-Ergebnisse kennzeichnen.** Als „Synthese, am Original geprüft“ oder „nicht verifiziert“.
7. **Keine Schlüssel in Dateien.** Nur Umgebungsvariablen.

---

## 8. Checkliste für einen Tavily-Lauf

- [ ] Verbrauch vor dem Lauf notiert (`/usage`)
- [ ] Query-Set festgelegt (amtlich, Landessprache, Community)
- [ ] `search_depth` je Query begründet
- [ ] Alle Treffer mit URL und Snippet gespeichert
- [ ] Extracts in Batches zu 5–10 URLs
- [ ] `failed_results` vollständig abgearbeitet
- [ ] Zeichenzahl je Extrakt notiert, Kurzextrakte markiert
- [ ] Research nur für Grundsatzfragen, Synthese am Original geprüft
- [ ] `quellen.yml` aktualisiert
- [ ] Verbrauch nach dem Lauf notiert

---

*Ende der Arbeitsanleitung. Sie ergänzt den Plan, ersetzt ihn nicht.*
