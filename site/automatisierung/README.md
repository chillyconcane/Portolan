# Automatik: zeitgesteuerter OpenHands-Lauf

Ein zeitgesteuerter Lauf in OpenHands bringt bei jedem Aufruf bis zu 40 Bände je eine Stufe weiter Richtung Auflagenreife und mergt die eigenen PRs bei grünem validate. Welche 40 Schritte das sind, wird bei jedem Aufruf neu aus dem aktuellen Stand bestimmt, nie aus einer gespeicherten Liste.

| Datei | Zweck |
|---|---|
| `openhands-lauf.md` | gleichbleibende Anweisung für jeden Lauf |
| `automatik.py` | `plan` (nächste Schritte), `merge` (geprüft mergen), `protokoll` (Laufbericht) |
| `KORREKTUR.md` | Rolle „Lektoratsbefunde beheben“ (die übrigen Rollen liegen im Wurzelordner) |
| `test_automatik.py` | Selbsttest der Schrittbestimmung ohne Netz |

Liegt unter `site/`, damit ein GhostWriter-Update es nicht überschreibt.

## Wie der nächste Schritt bestimmt wird

Quelle sind bei jedem Aufruf die INITIAL- und NACHARBEIT-Issues aller Serien aus `site/werkzeug/serien-gesamtuebersicht.json` (Archiv ist nicht enthalten), deren Kommentare und die offenen PRs. Je Band gilt die erste passende Stufe:

1. **fortsetzen:** eigener Claim (`…-CLAIM: <id> | openhands`) ohne FERTIG/FREI, etwa nach Zeitende mitten in einer Initialisierung.
2. **mergen:** offener Automatik-PR (`ghostwriter/auto/…`) mit grünem oder laufendem validate.
3. **korrektur:** `LEKTORAT-FERTIG` mit Befunden ohne späteres `KORREKTUR-FERTIG`.
4. **lektorat:** frühestes Kapitel mit offener Prüfung an Abschnitten, deren INITIAL-Punkt erledigt ist (oder, nach erledigtem Nachlauf, die nicht „blockierend“ sind); je Schritt eine Prüfart (Struktur → Sprache → Schlusskorrektur).
5. **nachlauf:** offene Punkte unter `### Nachlauf`, höchstens 3 je Schritt; Punkte mit „Automatik: zurückgestellt“ gehen an den Browser-Nachlauf auf Peters Gerät.
6. **initialisierung:** nicht initialisiert, Vorbereitung fertig (`INIT-VOR-FERTIG`).
7. **vorbereitung:** nicht initialisiert.

Nicht automatisch: geschlossen, pausiert, fremder Claim jünger als 48 Stunden, roter Automatik-PR, gesperrt nach zwei `AUTO-FEHLER`, „wartet auf Peter“ (Abschnitte schließen, Auflage). Sortiert wird nach Stufe (nahe an der Auflage zuerst), dann Serien- und Bandfolge. Je Band höchstens ein Schritt je Lauf.

Wiederaufnahme und Idempotenz: Der Stand steckt nur in den Issues (Checkboxen, CLAIM/FERTIG/FREI-Kommentare) und den PRs. Ein abgebrochener Lauf hinterlässt einen offenen Claim, den der nächste Lauf als „fortsetzen“ aufnimmt. Jeder Lauf schreibt einen Bericht ins Issue „AUTOMATIK – OpenHands-Läufe (Protokoll)“.

Vorschau ohne Wirkung (liest nur, ca. 2 Minuten, rund 300 API-Abrufe):

```
python3 site/automatisierung/automatik.py plan --max 40
```

## Einmalig einrichten (Peter)

1. **Token:** Fine-grained Personal Access Token für `chillyconcane/Portolan` mit Contents, Pull requests und Issues (Lesen und Schreiben), Actions und Metadata (Lesen). In OpenHands unter Secrets als `GITHUB_TOKEN` ablegen.
2. **Quellen (empfohlen):** privates Repository, zum Beispiel `chillyconcane/portolan-quellen`, mit den Ordnern `quellen-extrakt/` und `bandauszuege/` aus dem Projektordner. Secret `PORTOLAN_QUELLEN_REPO` mit dem Namen. Ohne dieses Repository lässt der Lauf Vorbereitung und Initialisierung aus, weil die Bandauszüge fehlen.
3. **Automation in OpenHands** (Automate → neue Automation):
   - Name: `Portolan Automatik`
   - Prompt (eine Zeile, bleibt immer gleich): `Lies site/automatisierung/openhands-lauf.md im Repository chillyconcane/Portolan und führe es genau so aus.`
   - Zeitplan: täglich 01:00 Uhr Europe/Vienna (`0 1 * * *`, Zeitzone ausdrücklich nennen, sonst gilt UTC)
   - Modell: Claude Opus (für Buchtext und Lektorat)
   - Repositories: `chillyconcane/Portolan`, falls vorhanden das Quellen-Repository
   - Zeitlimit: so hoch wie die Umgebung erlaubt (Vorgabe sind nur 10 Minuten); `LAUF_MINUTEN` auf diesen Wert setzen.
4. **Erster Lauf als Test:** `LAUF_MAX=3` setzen, „Test“ in OpenHands, Ergebnis im Protokoll-Issue ansehen, dann `LAUF_MAX` entfernen und die Automation einschalten.

Sperre aufheben nach zwei Fehlern: im INITIAL-Issue `AUTO-FERTIG: band-<Nummer> | entsperrt` kommentieren. Anhalten: Automation in OpenHands ausschalten.

## Risiken

- **Kosten:** Initialisierungen mit Opus sind groß; 40 Schritte je Lauf können erhebliche LLM-Kosten erzeugen. Im Testlauf messen.
- **Laufzeit:** 40 Schritte passen kaum in ein Zeitlimit. Der Lauf hört an der Zeitgrenze sauber auf; der Rest kommt beim nächsten Aufruf neu dran.
- **Automatischer Merge prüft nur Technik:** Ein grünes validate bestätigt keine fachliche Richtigkeit. Der Merge geht nur in Buchbranches (`buch/*`), nie nach `main`, und nie mit Änderungen an Freigaben oder Programmdateien. Abschnitte, Kapitel und Auflagen gibt weiter nur Peter frei.
- **Gleichzeitige Threads:** Claude-Threads, die keinen Claim-Kommentar schreiben, kann der Lauf nicht erkennen. Während der Lauf aktiv ist, an denselben Bänden nur mit Claim arbeiten.
- **Netz:** Gesperrte Quellen bleiben gesperrt; solche Punkte werden zurückgestellt, nie als „nicht gefunden“ gewertet.
- **Format der Issues:** Die Schrittbestimmung liest Checkboxen und Überschriften (`### Initialisierung`, `### Abschnitte`, `### Nachlauf`). Ändert sich das Format, zuerst `test_automatik.py` anpassen.
- **Öffentliches Repository:** PRs, Kommentare und Berichte sind öffentlich; keine Quellauszüge.
