# Portolan – Kurzregel für Initialisierungs-Threads

Stand: 8. Dezember 2026. Arbeitsfassung für einzelne Threads einer Band-Initialisierung, damit nicht jeder Thread die drei vollen Regelwerke lädt. Maßgeblich bleiben [Initialisierungs-PR](PORTOLAN-INITIALISIERUNGS-PR-REVIERINHALTE.md), [Redaktionsregeln](PORTOLAN-REDAKTIONSREGELN.md) und [Rechercheanweisung](RECHERCHEANWEISUNG.md). Im Zweifel dort den betreffenden Abschnitt nachlesen, nicht das ganze Dokument. Ablauf und Werkzeuge: [Token-sparend initialisieren](PORTOLAN-INITIALISIERUNG-TOKENSPAREND.md).

## Reihenfolge

1. Kurz sichten: Grenzen, Stand, Freigaben, Quellen, Ortsidentitäten. Das ist noch keine Faktenprüfung.
2. Gliedern: Orte als `###`, Themen am Ort als `####`. Stabile Orts-IDs, Abschnittsbezüge, vorhandene Positionen übernehmen, Lücken ausweisen. Kurze Einzelorte nicht künstlich unterteilen.
3. Fachlich prüfen und ausarbeiten, an den nun festen Orten.
4. Zusammenhängend prüfen: Abschnitt, Kapitel, Buch.

## Zwei Läufe

Die Initialisierung eines Bandes läuft in zwei Durchgängen.

1. **1. Lauf (Cloud):** Bandauszug, Ortsgliederung, Feuerabgleich und Quellenverzeichnis mit Skripten, Buchtext mit Opus, Prüfung, Initialisierungs-PR gegen den Buchbranch. Was aus der Cloud nicht erreichbar ist, wird nicht wiederholt abgerufen, sondern als Befund und als Punkt des Nachlaufs vermerkt.
2. **Nachlauf (Browser auf Peters Gerät):** gesperrte amtliche Quellen und Hinweisquellen abrufen, Positionen prüfen, Quellbilder abgleichen, Ergebnisse in den Text einarbeiten und Befunde nachführen. Bildscans ohne Textebene am Gerät lesen.

Der INITIAL-Issue führt die Punkte des Nachlaufs als eigene Aufgabengruppe `### Nachlauf`, je Punkt mit Abschnitt und Befundnummer. Ein Abschnitt kann in der Regel erst nach dem Nachlauf abschlussfertig werden.

## Danach: Nacharbeit

Nach der Initialisierung folgt je Band die Nacharbeit, dann erst die Veröffentlichung. Die Lektorate (Struktur, Sprache, Schlusskorrektur) gehören nicht in den INITIAL-Issue, sondern in den Issue „NACHARBEIT Band N – Name“: je Abschnitt drei Checkboxen „bestanden“. Jedes Lektorat ist ein gezielter Prüfauftrag in einem eigenen Thread nach `docs/LEKTORAT.md`, Reihenfolge Struktur, Sprache, Schlusskorrektur, frühestens wenn der Abschnitt im INITIAL-Issue erledigt ist. `validate` und LanguageTool ersetzen kein Lektorat. Das Strukturlektorat prüft je Abschnitt auch die Ausführlichkeit (Revierübersichten, Abschnitt 8, „Ausführlichkeit je Abschnitt“); die Zeile „Ausführlichkeit (Vorprüfung)“ im Prüfbericht gibt die Hinweise dazu.

## Buchtext

- Das Revier direkt beschreiben. Keine Quellenreferate („laut Handbuch“, „die Vorlage beschreibt“). Eigene Formulierung, kein übernommener Wortlaut.
- Sachliches Präsens, korrekte nautische Fachsprache. Keine Werbung, Anekdoten, Dramatisierung, belehrenden Schlussabsätze. KI-typische Muster meiden (`templates/qa/ki-muster.yml`).
- BRZ beim ersten Auftreten als „BRZ (Bruttoraumzahl)“.
- Den Abschnitt so weit ausarbeiten, wie die Quellen tragen; eine Zeile mit Platzzahl und Tiefe ist keine Ortsbeschreibung, wenn der Auszug mehr hergibt. Nichts erfinden, kein Schema mit Fülltext füllen. Unsicherheiten bleiben im Lesetext; „Angaben ohne Gewähr“ schließt keine Lücke.
- Wiederholungen mit dem Überblicksband durch Verweis begrenzen; örtliche Warnungen bleiben am Ort.
- Keine Bearbeitungsgeschichte, keine Assistentenkommentare im Manuskript.

## Fakten je Ort

Identität und Lage · Ansteuerung · Tiefen und Höhen (Kartentiefe, Wasserstand, Feuerhöhe ≠ Bauwerkshöhe) · Wetter und See (keine Schutzgarantie aus Hafenform) · Seezeichen (Kennung mit Stand, keine Betriebszusage aus alten Listen) · Liegen und Ankern (Sand oder andere Boote sind keine Erlaubnis) · Zugang und Betrieb · Versorgung (nur Belegtes; „Marina“ heißt nicht Wasser und Treibstoff) · Preise und Kontakte mit Stand · Einschränkungen nach Zuständigkeit. Eine Ansteuerung mit ungeklärten wesentlichen Voraussetzungen erscheint nicht als ausführbare Anleitung.

## Positionen

- WGS84-Dezimalgrad in `story/places.yml` mit Herkunft, Fundstelle, Genauigkeit, Prüfstatus; im Lesetext Grad und Minuten.
- Jede Position gehört eindeutig zu ihrem Ort. Feuer, Tonne oder Kap nicht als Marina-Mittelpunkt speichern; Übersichtspunkt, Einfahrt und Wegpunkt trennen.
- `confirmed` setzt nur Peter. Widersprüche nicht mitteln.
- OSM-Abgleich erst im Korrekturlauf, nicht bei der Initialisierung. Zugriffsfehler sind keine negativen Suchergebnisse.
- Pflichtsatz im Vorwort: „Positionsangaben dienen der räumlichen Zuordnung. …“ (Wortlaut in den Redaktionsregeln).

## Quellen

- NGA Pub. 131 (2025), Pub. 132 (2020, Stand 2024), List of Lights Pub. 113 (November 2025): eine Quelle unter mehreren. Je Abschnitt zusätzlich eine amtliche und eine ergänzende Quelle; veränderliche Angaben (Gebühren, Regeln, Kanäle, Schutzgebiete) gegen aktuelle amtliche Stellen.
- Genau ein Quellenverzeichnis am Buchende aus `sources/sources.yml`. Keine sichtbaren Marker, Fußnoten oder Abschnittsquellenlisten im Lesetext; Belege intern (Recherche-Block, `research/`).
- Nur tatsächlich verwendete Quellen aufnehmen, mit Ausgabe und Abrufdatum.
- Foren nur über Queue #1083 vormerken; Übernahme ins Buch ist ein eigener Freigabeschritt.
- Quellbilder: byte-gleich sichern, mit Seite und SHA-256; Auftrag in Queue #265, keine Dubletten. Fund ist keine Bildfreigabe.
- Offene redaktionelle Befunde in #556. Gesperrte Seiten: `notizen/gesperrte-hosts.md` im Projektordner; sie gehören in den Nachlauf.

## Redaktionsstand und Ergebnis

- „Redaktionsstand: Monat Jahr“ vorne, nur im tatsächlich geprüften Umfang; abweichende Prüfstände am Inhalt ausweisen.
- Ergebnisstufen: in Arbeit · redaktionell ausgearbeitet · zur Autorenprüfung vorbereitet · abschlussfertig · freigegeben. Ein grüner technischer Lauf bestätigt keine fachliche Richtigkeit.

## Freigaben und Ablage

- Entwurfs-PR gegen den Buchbranch, nie gegen `main`; Beschreibung mit „keine Codeänderungen“. Keine Programmdateien im Buch ändern.
- Abschnitts-, Bild- und Auflagenfreigaben gibt nur Peter. Geschlossene Abschnitte dürfen für die Initialisierung geöffnet werden.
- Berichte unter `editorial/`, Fundstellen unter `research/`, Quellen in `sources/sources.yml`, im selben Commit wie die Textänderung.
- Quellauszüge und Extrakte bleiben im Projektordner, nicht im öffentlichen Repository.
- Stand und offene Punkte in den INITIAL-Issue des Bandes, Punkte für den Browser unter `### Nachlauf`.
