### Aufträge an markierter Stelle (#1051, #1969)

Markierst du im Manuskript Text, bietet die Leiste über dem Editor Aufträge an genau diese Stelle: **Marker setzen** (ohne KI), **KI: Recherche**, **KI: Umformulieren**, **KI: Beschreiben**, **KI: Ausbauen** und **KI: Prüfen**. „Beschreiben“ schlägt Sinneseindrücke zur Stelle vor (Sehen, Hören, Riechen, Tasten, Schmecken), passend zu Figur, Ort und Stil; „Ausbauen“ verlängert den Moment in einer Richtung, die du im Formular wählst: mehr Handlung, mehr Innensicht oder mehr Umgebung. Umformulieren, Beschreiben und Ausbauen liefern bis zu drei Varianten.

1. **Nur Vorschlag:** Das Ergebnis steht als Gegenüberstellung Alt/Neu im Editor, mit Befund und den erfassten Kosten. Übernommen wird ausschließlich die Variante, die du anklickst – je Stelle und je Änderung; ohne Klick ändert sich nichts.
2. **Schreibrecht:** Umformulieren, Beschreiben und Ausbauen ändern Text und brauchen deshalb die Schreibfreigabe des Abschnitts; abgeschlossene Abschnitte sind gesperrt. Recherche und Prüfen liefern nur Befunde und brauchen sie nicht.
3. **Fundstelle:** Vor dem Übernehmen wird die markierte Stelle erneut gesucht. Ist sie verschwunden, mehrdeutig oder inzwischen geändert, wird nichts übernommen; markiere neu.
4. **Grenzen:** Ein Auftrag gilt genau einer Stelle und einem Abschnitt. Keine erfundenen Figurenfakten, Orte, Namen oder Quellen; KI-typische Muster bleiben draußen (`templates/qa/ki-muster.yml`).
5. **Im Chat gleichwertig:** Ohne Web-App verlangst du dieselbe Arbeit im Chat: Abschnitt, markierte Stelle mit ihrem Anfang und Ende, die Art (Recherche, Umformulieren, Beschreiben, Ausbauen, Prüfen) und beim Ausbauen die Richtung nennen. Der Chat antwortet mit derselben Gegenüberstellung und den Varianten und ändert den Text nur, wenn du eine Fassung ausdrücklich freigibst; einen Auftrag über die Warteschlange legt er als `request-NNN.yml` an, den Lauf schreibt er nach `templates/ki-textstelle-lauf.md`.

