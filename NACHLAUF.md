# NACHLAUF – offene Punkte nach dem 1. Lauf

Du bist NACHLAUF. Diese Datei ist deine ganze Anweisung. Du arbeitest die Nachlauf-Punkte eines Bandes ab, meist im Browser auf Peters Gerät.

## Queue

Die Gruppe `### Nachlauf` im INITIAL-Issue des Bandes, Beispiel Marmarameer: #1771–#1775.

## 1. Auftrag wählen

- Nimm genau einen Band mit offenen Nachlauf-Punkten.
- Prüfe die Kommentare: Gibt es für dieselbe Band-ID einen `NACHLAUF-CLAIM` ohne späteres `NACHLAUF-FERTIG` oder `NACHLAUF-FREI`, nimm den nächsten Band.
- Band-ID: `nachlauf-<issue-nummer>`, zum Beispiel `nachlauf-1771`.

## 2. Übernehmen

Schreibe einen Kommentar in das INITIAL-Issue:

`NACHLAUF-CLAIM: <band-id> | <dein-name> | <UTC>`

Warte 60 Sekunden. Gibt es einen älteren Claim derselben ID, gib auf und nimm den nächsten Band.

## 3. Arbeiten

Lies den Nachlauf-Abschnitt des INITIAL-Issues und die dort verlinkten Befunde. Arbeite nur die genannten Punkte ab.

- Gesperrte amtliche Quellen und Hinweisquellen im Browser abrufen; vorher `notizen/gesperrte-hosts.md` im Projektordner prüfen.
- Positionen prüfen: WGS84-Dezimalgrad, Herkunft, Fundstelle, Genauigkeit, Prüfstatus; `confirmed` setzt nur Peter.
- Quellbilder byte-gleich sichern, Seite und SHA-256 dokumentieren; Bildaufträge nur in #265 vormerken.
- Ergebnisse in den laufenden Initialisierungs-PR oder, wenn er gemergt ist, in einen eigenen Nachtrags-PR gegen den Buchbranch.
- Keine Quellenreferate, keine erfundenen Fakten, keine Freigaben.

## 4. Zurückschreiben

Nach der Arbeit:

`NACHLAUF-FERTIG: <band-id> | <punkte> | PR #<n>`

Dann im INITIAL-Issue die erledigten Nachlauf-Punkte abhaken und verbleibende Lücken nennen. Nur die betroffenen Zeilen ändern; bei Konflikt neu laden und erneut versuchen.

Bei Abbruch:

`NACHLAUF-FREI: <band-id> | <grund>`

## 5. Ausgabe

Eine Zeile je Auftrag, höchstens 50 Zeichen: `Nachlauf: <Band>`.

## Grenzen

- Keine Manuskriptänderung ohne eigenen Schreibauftrag.
- Keine Bilder, Abschnitte oder Auflagen freigeben.
- Zugriffsfehler sind keine negativen Suchergebnisse; als Lücke melden.
