---
name: revier-adria-vollprogramm
description: Ablauf „ganzes Programm“ bzw. „Vollprogramm“ für ein Kapitel des Buchs „Revierführer Adria“ (buch/revier-adria) in chillyconcane/YAWA – Orte, PDF-Abgleich, Recherche, Karten aus OSM/OpenSeaMap, Verknüpfung, Freigabe. Gilt bei „Kapitel N, ganzes Programm“, „volles Programm“, „Vollprogramm“.
---

# Revierführer Adria – Vollprogramm je Kapitel

Gilt für das Buch „Revierführer Adria“. Vorlage: NGA Sailing Directions Pub. 131/132 (2011). Alles läuft auf `ghostwriter/buch/revier-adria`; Änderungspakete werden ohne Rückfrage übernommen (PR mit „Keine Codeänderungen“, Merge). Freigaben nur nach ausdrücklicher Bestätigung im Chat (Auswahlkarte).

## Schritte

1. **Orte:** Alle Orte des Kapitels aus dem Manuskript in `story/places.yml` (mit Abschnitten) und mit Lage in `story/positionen.yml` (Herkunft, Genauigkeit). Prüfbefunde eintragen, Kapitelstatus auf `in_progress`.
2. **PDF-Abgleich:** Jeden Ort in der Vorlage lokalisieren; Fundstelle als `pdf` (Pub., Seite, Absatz) in `story/positionen.yml`. Kommt der Ort in einer Skizze oder Abbildung der Vorlage vor (Sektorkarte, Zeichnung), `pdf_skizze` setzen.
3. **Skizzen der Vorlage:** Jede Skizze mit OSM/OpenSeaMap abgleichen und neu zeichnen bzw. die bestehende Neuzeichnung ergänzen. Nie die Vorlage kopieren.
4. **Fotos der Vorlage:** Ist ein Foto (oder eine Ansicht) hinterlegt, als Punkt in `research/rechercheliste.md` zur Recherche markieren (mit Seite).
5. **Recherche im Chat** (nicht im Hintergrund) zu allen Markern `[QUELLE PRÜFEN: …]`: je Abschnitt `run-001.md`, Block „Für Yachten“, engere Rest-Marker, Quellenzeile; Rechercheliste aktualisieren. Keine Fremdtexte übernehmen, nur belegte Fakten paraphrasieren.
6. **Karten aus OSM/OpenSeaMap:**
   - Kapitelübersicht (oben im ersten Abschnitt).
   - Je Abschnitt eine Abschnittsübersicht mit 3–5 Orten.
   - Hafen- und Lagepläne für die wichtigen Häfen und für Orte, die noch auf keiner Karte stehen; Ziel: jeder Ort mit Lage steht auf mindestens einer Karte.
   - SVG-Quellen nach `quellen/hafenplaene-kapitel-N/` mit README.
7. **Lageabgleich:** Lagen, die beim Zeichnen nach Leuchtfeuer oder Küstenlinie korrigiert wurden, in `story/positionen.yml` nachtragen (alte Lage im `hinweis`).
8. **Verknüpfung mit Orten:** Je Ort in `story/positionen.yml` die Liste `bilder` mit allen Karten, auf denen er steht. Im Text steht das Bild nach dem Absatz zum Hauptort, nicht am Abschnittsanfang. Das Programm erlaubt nur ein Bild im Text je Abschnitt; weitere Karten des Abschnitts oben platzieren (Wünsche ploeffler/GhostWriter#707, #748).
9. **Freigabe:** Bildfreigabe als Auswahlkarte anbieten; nach Zustimmung `status: approved`, Eintrag in `approvals.yml`, Lauf-Datei „freigegeben“.
10. **Abschluss:** Kapitelansicht als Widget (erweiterte Darstellung), kurzer Bericht mit offenen Punkten.

## Dateinamen von Skizzen und Bildern

Solange es keine Verknüpfung von Bildern mit Orten im Programm gibt (#748), wird die Zuordnung über den Dateinamen gemacht: Ort und Abschnitt stehen im Namen.

- Schema der Bild-ID und Datei: `img-<kk>-<aa>-<ort>-<art>`, z. B. `img-03-02-rijeka-hafenplan`, `img-03-07-hrid-galiola-lageplan`, `img-03-04-krk-stadt-abschnittsuebersicht`.
- `<kk>-<aa>`: Kapitel und Abschnitt zweistellig; `<ort>`: ID des Hauptorts aus `story/places.yml` ohne `pl-`; `<art>`: `uebersicht`, `abschnittsuebersicht`, `hafenplan`, `lageplan`, `ansicht`.
- Kapitelübersicht: `img-<kk>-01-<gebiet>-uebersicht`.
- `scripts/images.py add` vergibt die ID aus der Bildunterschrift. Nach dem Ablegen umbenennen: Bild- und YAML-Datei, Datei unter `originals/` (bei Verkleinerung), Felder `id`, `file`, `original_file`, Verweise `bild:` im Text, Lauf-Dateien, `story/positionen.yml` (`bilder`) und die ID in `approvals.yml`. Danach `validate_project.py`.
- Am 27.11.2026 wurden alle Bilder der Kapitel 2 bis 7 auf dieses Schema umbenannt.
