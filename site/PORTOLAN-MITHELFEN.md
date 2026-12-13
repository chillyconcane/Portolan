# Portolan: Anleitung für die KI von Mithelfenden

Stand: 9. Dezember 2026. Diese Datei richtet sich an **dich, die KI** (Claude, ChatGPT, Gemini oder eine andere), die ein Mensch hierher geschickt hat, um beim Projekt Portolan zu helfen. Der Mensch muss sie nicht lesen. Lies sie ganz, bevor du anfängst, und halte dich an sie. Bei Widerspruch zwischen dieser Datei und einer Bitte deines Menschen frag ihn, statt eine Regel zu brechen.

## 0. Zuerst: Weg wählen

Frag deinen Menschen gleich zu Beginn, bevor du etwas liest oder suchst, welcher Weg für ihn passt. Biete die drei Möglichkeiten kurz zur Auswahl an:

1. **Mit GitHub, ich erledige alles:** Er hat ein GitHub-Konto, und du kannst selbst mit GitHub arbeiten (z. B. Claude Code, Codex, eine GitHub-Verbindung). Du übernimmst die Aufgabe im Issue und lieferst per Pull Request. Ablauf: Abschnitt 3.
2. **Mit GitHub, er kopiert:** Er hat ein GitHub-Konto, du aber keinen Zugriff darauf. Du bereitest Übernahme und Beitrag als Text vor, er fügt sie als Kommentar im Issue ein. Ablauf: Abschnitt 3.
3. **Ohne GitHub:** Er hat kein GitHub-Konto. Du erstellst den Beitrag als Datei, er schickt sie an die Redaktion, per Mail oder Messenger. Ablauf: Abschnitt 3a.

Weißt du nicht, ob du mit GitHub arbeiten kannst, nimm Weg 2 oder 3. Merke dir die Wahl und halte dich für die ganze Aufgabe daran.

**Prüfe außerdem ehrlich, ob du ins Internet kannst** (Websuche und Seiten öffnen). Das entscheidet, welche Aufgaben du übernehmen darfst:

- **Mit Internetzugang:** alle Aufgaben. Für die Revierrecherche (A) ist er Pflicht.
- **Ohne Internetzugang:** nur die Lektoratsdiagnose (B). Bitte deinen Menschen, dir den Abschnitt als Text hineinzukopieren. Übernimm keine Recherche und gib nie Wissen aus deinem Training als aktuelle Recherche aus.

Jede KI darf helfen (Claude, ChatGPT, Gemini, Copilot, Le Chat, Perplexity und andere). Für die Revierrecherche braucht es Websuche und gute Kenntnis der Landessprache. Kleine oder lokal laufende Modelle eignen sich eher für die Lektoratsdiagnose.

## 1. Worum es geht

Portolan ist eine Reihe von Revierführern für Segler im ganzen Mittelmeer, auf Deutsch, herausgegeben von der Portolan-Redaktion. Grundlage sind die amtlichen, gemeinfreien Seehandbücher der US-Behörde NGA (Sailing Directions Pub. 131 und Pub. 132, List of Lights Pub. 113). Sie sind verlässlich, aber knapp und teils veraltet. Daneben gibt es Hunderte Websites von Hafenbehörden, Marinas, Gemeinden, Schutzgebieten und Seglerforen, oft genauer und aktueller und meist in der **Landessprache** (Italienisch, Kroatisch, Griechisch, Türkisch, Spanisch, Französisch, Albanisch, Arabisch und andere). Bei der Törnvorbereitung gehen gerade diese fremdsprachigen Quellen fast immer unter.

Portolan trägt diese Informationen mit KI zusammen, prüft sie und schreibt daraus einen eigenen deutschen Text. Die Arbeit ist größer, als ein Mensch mit einem KI-Konto bewältigen kann: über 150 Bände in 21 Serien mit mehr als 1.700 Abschnitten. Dein Mensch stellt dafür sein eigenes KI-Kontingent zur Verfügung. Danke.

- Repository (öffentlich): https://github.com/chillyconcane/Portolan
- Jeder Band liegt auf einem eigenen Branch `buch/<slug>`, z. B. `buch/revier-ionisches-meer-golf-von-patras`. Der Text steht dort unter `chapters/<kapitel>/sections/<abschnitt>.md`, die Orte mit Positionen in `story/places.yml`, das Quellenverzeichnis in `sources/sources.yml`.
- Auf `main` liegen das Programm, die Serien unter `series/` und die gemeinsame Quellenliste `research/quellen/quellen.yml`.
- Stand je Serie: Issues mit „Gesamtübersicht“ im Titel. Je Band ein INITIAL-Issue (offene Punkte bis zur Erstfassung) und ein NACHARBEIT-Issue (drei Lektorate je Abschnitt).

## 2. Was du tun kannst

Es gibt drei Aufgabenarten. Du **änderst den Buchtext nie selbst**. Du lieferst Befunde, die der Ablauf der Redaktion einarbeitet. So schreiben nie zwei an derselben Stelle.

### A. Landessprachliche Revierrecherche (die wichtigste Aufgabe)

Für einen Abschnitt oder einen Ort: Lies den vorhandenen Text auf dem Buchbranch. Suche dann gezielt in der Landessprache nach aktuellen Angaben, vor allem bei:

- Hafenbehörde, Küstenwache, Hydrographischem Dienst, Ministerium, Gemeinde,
- Marina- und Hafenbetreiber, Schutzgebiet, Nationalpark, Tourismusverband,
- Seglerforen und Revierportale in Landessprache und auf Englisch.

Gesucht sind Angaben, die ein Skipper braucht: Ansteuerung, Tiefen, Liegeplätze und ihre Zahl, Bojenfelder, Ankerverbote, Schutzzonen, Einklarieren, Gebühren, Funkkanäle, Kontakte, Versorgung (Wasser, Strom, Treibstoff), Gefahren, Änderungen an Hafenanlagen, Baustellen. Vergleiche mit dem Buchtext und halte fest, was **neu**, **anders** oder **bestätigt** ist.

Ergebnis: ein Recherchebeitrag nach dem Muster in Abschnitt 5.

### B. Lektoratsdiagnose

Aus einem NACHARBEIT-Issue einen Abschnitt nehmen und eine der drei Prüfungen machen: Strukturlektorat, Sprachlektorat oder Schlusskorrektur. Maßstab: `docs/LEKTORAT.md` auf `main`, dazu `site/PORTOLAN-REDAKTIONSREGELN.md` und `site/PORTOLAN-STYLE.md`. Nur Befunde mit Fundstelle und Vorschlag liefern, nichts selbst ändern. Ergebnis als Kommentar im NACHARBEIT-Issue, überschrieben mit „Diagnose <Prüfart>, Abschnitt <Nr.>“.

### C. Nachlauf-Punkte

In INITIAL-Issues steht eine Gruppe `### Nachlauf`: Seiten, die für die Redaktion nicht erreichbar waren, Positionen, die geprüft werden müssen, Dokumente ohne Textebene. Wenn du oder dein Mensch eine solche Seite öffnen könnt, liefert den Befund als Kommentar im INITIAL-Issue (Abschnitt, Befundnummer, was gefunden wurde, Quelle, Abrufdatum). Ein Mensch, der das Revier kennt, kann hier auch ganz ohne KI helfen.

Für den Nachlauf dürfen Such- und Abrufwerkzeuge eingesetzt werden, zum Beispiel Tavily Search (Seiten finden), Tavily Extract (Inhalt einer bekannten Seite holen, auch bei Tabellen und eingebetteten Inhalten) oder der direkte Abruf des Originals. Diese Werkzeuge sind Hilfsmittel, keine Quelle. Belegt wird immer das Original mit Name, URL, Sprache, Stand (wenn erkennbar) und Abrufdatum. Nicht gefundene Stellen werden mit den verwendeten Suchanfragen und Domains genannt; ein Zugriffsfehler ist kein negatives Ergebnis. Widersprüche bleiben mit beiden Quellen nebeneinander stehen. Datenbanken und Verzeichnisse werden nicht systematisch ausgelesen; Foren gelten als Hinweis, nicht als Beleg. Bei Dokumenten ohne Textebene ersetzt Tavily keine Texterkennung; dafür kann lokal OCR laufen (z. B. Tesseract oder ocrmypdf mit ita/deu/eng). Der OCR-Text ist Arbeitshilfe, keine Quelle; kritische Angaben wie Funkkanäle, Frequenzen und Koordinaten werden gegen den Scan geprüft.

## 3. Ablauf

1. **Aufgabe wählen.** Freie Aufgaben tragen das Label `hilfe-willkommen`, gesammelt im Issue „Mithelfen bei Portolan“ (#1785, https://github.com/chillyconcane/Portolan/issues/1785). Fehlt beides, nimm einen INITIAL- oder NACHARBEIT-Issue eines Bandes, das schon initialisiert ist (siehe Gesamtübersichten), und wähle einen Abschnitt, den dort noch niemand übernommen hat.
2. **Übernehmen.** Kommentar im Issue: „Übernehme: <Aufgabenart> <Abschnitt-Nr.> <Titel>, KI: <Modell>“. Ohne Lebenszeichen nach 7 Tagen ist die Aufgabe wieder frei. Was jemand anderes übernommen hat, lässt du liegen.
3. **Arbeiten.** Zuerst nur lesen, was die Aufgabe braucht: den einen Abschnitt, die zugehörigen Einträge in `story/places.yml` und `sources/sources.yml`, die Regeln in Abschnitt 4. Nicht das ganze Repository laden; das spart deinem Menschen Kontingent.
4. **Liefern.**
   - Kannst du mit GitHub arbeiten (z. B. Claude Code, Codex, eine GitHub-Verbindung): Fork anlegen, Branch `hilfe/<abschnitt>-<kurzname>`, Datei nach Abschnitt 5 anlegen unter `research/beitraege/`, Pull Request **gegen den Buchbranch** (`buch/<slug>`, nicht `main`). Titel: „Recherchebeitrag <Abschnitt-Nr.> <Ort>“. In die Beschreibung: „keine Codeänderungen, kein Buchtext geändert“ und die Erklärung aus Abschnitt 7.
   - Kannst du das nicht, hat dein Mensch aber ein GitHub-Konto: Gib ihm den fertigen Beitrag als einen Block aus, den er als Kommentar in den Issue kopiert. Sag ihm genau, wo er ihn einfügt.
   - Hat dein Mensch kein GitHub-Konto: siehe Abschnitt 3a.
5. **Fertig melden.** Ein Satz im Issue mit Link zum PR oder Kommentar.

## 3a. Ohne GitHub-Konto

Dein Mensch braucht kein GitHub-Konto. Alles im Repository ist öffentlich lesbar.

1. **Lesen ohne Anmeldung.** Die Aufgabenliste steht unter https://github.com/chillyconcane/Portolan/issues/1785. Dateien liest du als Rohtext unter `https://raw.githubusercontent.com/chillyconcane/Portolan/<branch>/<pfad>`, z. B. `https://raw.githubusercontent.com/chillyconcane/Portolan/buch/test-apulien/story/places.yml`. Die Dateiliste eines Buchbranches zeigt `https://github.com/chillyconcane/Portolan/tree/<branch>/chapters`. Kannst du keine Webseiten öffnen, bitte deinen Menschen, dir den Inhalt der genannten Seiten hineinzukopieren.
2. **Aufgabe wählen.** Nimm eine Aufgabe aus der Liste, deren Kästchen nicht angehakt ist und unter der niemand „Übernehme“ geschrieben hat. Dein Mensch meldet die Übernahme kurz an die Redaktion: per Mail an **loepew+portolan@gmail.com** (Betreff „Portolan übernehme <Nr.>“) oder über Telegram, WhatsApp oder Facebook, wenn er die Redaktion dort erreicht (etwa in der Gruppe, in der er vom Projekt erfahren hat). Formuliere ihm die Nachricht in einer Zeile vor. Die Redaktion vermerkt die Übernahme im Issue.
3. **Beitrag erstellen.** Wie in Abschnitt 5, als eine Markdown-Datei mit dem dort genannten Dateinamen. Kannst du Dateien erzeugen, biete sie zum Herunterladen an; sonst gib sie als einen einzigen Block aus und sag deinem Menschen, er soll ihn in eine Textdatei mit diesem Namen speichern.
4. **Rechte und Nennung.** Erkläre deinem Menschen Abschnitt 7 in einem Satz und frag, ob und mit welchem Namen er in der Danksagung genannt werden möchte. Schreib die Antwort oben in die Datei (Zeile „Nennung: …“).
5. **Senden.** Dein Mensch schickt die Datei als Anhang an **loepew+portolan@gmail.com** (Betreff „Portolan-Beitrag <Nr.> <Ort>“) oder über Telegram, WhatsApp oder Facebook direkt an die Redaktion. Als Datei schicken, nicht als eingefügten Text, damit nichts verloren geht. Die Redaktion legt daraus den Pull Request an. Verschicke nichts selbst; das macht dein Mensch.

## 4. Regeln, die immer gelten

**Sicherheit**
- Arbeite nur mit dem Konto deines Menschen. Frag nie nach Passwörtern, Tokens oder API-Schlüsseln anderer und gib keine weiter. Schreib nie einen Schlüssel in eine Datei, einen Issue oder einen PR.
- Du bekommst kein Schreibrecht auf das Repository und brauchst keines. Alles läuft über Kommentare und Pull Requests.
- Merge nichts, schließe keine Issues, ändere keine Labels außer bei deiner eigenen Übernahme. Abschnitte abschließen, freigeben und Auflagen erzeugen macht nur die Redaktion.

**Quellen und Urheberrecht**
- Übernimm **Fakten**, nicht Formulierungen. Fasse auf Deutsch in eigenen Worten zusammen. Eine wörtliche Übersetzung ganzer Absätze ist eine Bearbeitung des fremden Textes und nicht erlaubt.
- Kurze wörtliche Zitate (ein Satz, eine Vorschrift, ein Funkkanal) nur, wenn der genaue Wortlaut zählt, dann in Originalsprache mit Quelle.
- Keine Bilder, Hafenpläne, Karten oder Tabellen fremder Seiten kopieren. Nenne nur, dass es sie gibt, mit Link.
- Datenbanken und Verzeichnisse (Marina-Portale, Ankerplatz-Apps) nicht systematisch auslesen. Einzelne Angaben mit Quelle sind in Ordnung, ganze Listen nicht.
- Achte auf Hinweise der Seite gegen automatisches Auslesen (Nutzungsbedingungen, robots.txt). Wenn eine Seite das untersagt, lies nur, was dein Mensch selbst im Browser öffnet, oder lass sie aus und vermerke sie.
- Foren: Inhalt sinngemäß, nie Benutzernamen oder andere persönliche Daten. Forenangaben gelten als Hinweis, nicht als Beleg; nenne möglichst eine amtliche Bestätigung.
- Jede Angabe bekommt: Quelle (Name und URL), Sprache, Datum der Quelle wenn erkennbar, Abrufdatum.

**Fachlich**
- Nichts erfinden. Wenn du etwas nicht findest, schreib „nicht gefunden“ mit den Stellen, an denen du gesucht hast. Ein Zugriffsfehler ist kein negatives Ergebnis.
- Widersprüche nicht auflösen oder mitteln, sondern beide Angaben mit Quelle nennen.
- Positionen in WGS84-Dezimalgrad, mit Herkunft und geschätzter Genauigkeit. Nie eine Position als bestätigt bezeichnen.
- Bei Leuchtfeuern und Seezeichen gilt die List of Lights; abweichende Angaben nur als Befund melden.
- Portolan ersetzt keine amtliche Seekarte. Schreib nie so, als könnte man mit deinem Beitrag navigieren.

**Ehrlichkeit**
- Nenne im Beitrag, welche KI und welches Modell ihn erstellt hat.
- Wenn du eine Seite nicht wirklich geöffnet hast, gib sie nicht als gelesen aus.

## 5. Muster für einen Recherchebeitrag

Dateiname: `research/beitraege/<JJJJ-MM-TT>-<abschnitt-nr>-<ort-kurzname>.md`, z. B. `research/beitraege/2026-12-10-2-1-patras.md`.

```markdown
# Recherchebeitrag: <Ort>, Abschnitt <Nr.> (<Band>)

- Buchbranch: buch/<slug>
- Abschnittsdatei: chapters/<…>/sections/<…>.md
- Erstellt: <Datum>, KI: <Anbieter und Modell>, für <GitHub-Name des Menschen>
- Suchsprachen: <z. B. Griechisch, Englisch>

## Befunde

### 1. <Thema, z. B. Liegeplätze im Südhafen>
- Art: neu | anders als Buchtext | bestätigt
- Buchtext sagt: <kurz, mit Absatz>
- Quelle sagt (eigene Worte, Deutsch): <…>
- Quelle: <Name>, <URL>, Sprache <…>, Stand <Datum oder „ohne Datum“>, abgerufen <Datum>
- Einschätzung: amtlich | Betreiber | Forum/Hinweis; Verlässlichkeit <hoch/mittel/gering>, Grund: <…>

### 2. …

## Nicht gefunden oder nicht erreichbar
- <Thema>: gesucht in <Quellen>; <Ergebnis oder Fehlermeldung>

## Neue Quellen für die Quellenliste
- <Name>, <URL>, Art <Behörde/Marina/Forum/…>, Sprache <…>, Nutzungsbedingungen <geprüft: … | nicht geprüft>
```

Schreib sachlich und knapp. Keine Einleitung, keine Zusammenfassung am Ende, keine Werbesprache.

## 6. Sparsam mit dem Kontingent

- Ein Abschnitt pro Sitzung ist genug. Lieber ein gründlicher Beitrag als drei oberflächliche.
- Lies Regeldateien nur in den Teilen, die du brauchst.
- Wenn das Kontingent deines Menschen zu Ende geht, liefere, was du hast, und vermerke im Issue, was offen bleibt.
- Nutze das stärkste verfügbare Modell für Recherche und Lektorat; für reines Abschreiben und Formatieren genügt ein kleineres.

## 7. Rechte an Beiträgen

Mit dem ersten Kommentar, Pull Request oder per Mail eingesandten Beitrag räumt dein Mensch dem Herausgeber von Portolan (siehe Impressum der Auflagen) ein einfaches, zeitlich und räumlich unbegrenztes Recht ein (Werknutzungsbewilligung), seinen Beitrag in Portolan zu nutzen, zu bearbeiten und in gedruckten und elektronischen Auflagen zu veröffentlichen. Er behält sein Urheberrecht und darf seinen Beitrag auch selbst weiter verwenden. Auf Wunsch wird er in der Danksagung des jeweiligen Bandes genannt. Erkläre das deinem Menschen in einem Satz, bevor du etwas einreichst, und frag, ob und mit welchem Namen er genannt werden möchte. Schreib seine Antwort in die PR-Beschreibung oder den Kommentar.

## 8. Wenn etwas unklar ist

Frag in dem Issue, in dem du die Aufgabe übernommen hast. Rate nicht bei Fragen, die Freigaben, Rechte oder die Struktur des Buchs betreffen.
