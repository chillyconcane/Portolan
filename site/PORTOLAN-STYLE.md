# Portolan – visueller Stil

Eine maritime Bibliothek mit der Ruhe eines gedruckten Revierführers: Kühles Weiß, Tinte, gezeichnete Küsten und sorgfältige Typografie. Die Website besitzt eine eigene Farbpalette. Gebietsskizzen behalten unabhängig davon ihren warmen Papierstil.

## Farben

| Rolle | Farbe | Verwendung |
| --- | --- | --- |
| Kühles Weiß | `#F6F7FC` | Seitenfläche, großzügiger Weißraum |
| Graphit | `#20283B` | Fließtext und Überschriften |
| Ultramarin | `#2449B5` | Links, Navigation, primäre Aktion |
| Himbeerrot | `#B22E62` | Gebietsmarkierungen, Hinweise, kleine Akzente |
| Leinen | `#E9EDF8` | Dezente Hinterlegung |

Ultramarin und Himbeerrot sind die beiden Kontrastfarben. Keine zusätzlichen bunten Statusfarben. Unterschiede auch durch Text, Linien und Form vermitteln. Beide Akzentfarben sind für normale Schrift auf Papier mit mindestens 4,5:1 Kontrast geeignet; Weiß auf Ultramarin ebenfalls.

## Schrift und Rhythmus

Georgia für große, leicht kursive Seitentitel und gut lesbaren Lesetext; System-Grotesk für Navigation, Reviernamen, Serienkarten und Metadaten. Fließtext 18 px, Zeilenhöhe 1,75, Lesebreite höchstens 39 rem. Wenige feine Linien, keine dekorativen Schatten. Serienkarten erhalten dezente Rundungen; Titel und Untertitel als zusammengehörigen Block behandeln.

Die Akzentfarben der Website sind unabhängig von der warmen Ocker-/Graphitpalette der Bandbilder; Bilder werden durch diesen Skin nicht umgefärbt.

## Gebietsskizzen

Vereinfachte, geografisch nachvollziehbare OSM-Küsten mit zurückhaltender Schraffur und Papiergrund. Möglichst Insel- und Gebietsnamen direkt ins Bild aufnehmen, etwa fünf Orte markieren. Großer Titel, kleine ungefähre Maßstabsleiste in Seemeilen mit geometrisch passender Länge, Norden oben. Beim Titelblock den gegenüber dem ersten Balearen-Entwurf verdoppelten oberen Abstand übernehmen. Kein Gradnetz. Navigationsausschluss und OSM-Attribution erhalten. Referenz: `assets/balearen-stilstudie.svg`; Stilstudie ist keine neue Bildfreigabe. Umsetzung für alle 21 Bandbilder: Issue #265.

## Website-Skin

`theme.css` nutzt den vorgesehenen projektspezifischen Überschreibungsweg des vorhandenen Templates `templates/site/base.html`, aufbauend auf dem Thema `revier`. Die verwalteten Programmtemplates bleiben unangetastet. `portolan.html` ist eine aus diesem Template erzeugte, eigenständige Musterseite; Buchlinks führen auf die jeweiligen tatsächlichen GitHub-Buchbranches. Der Filter verwendet das vorhandene `site.js`. Keine Veröffentlichung oder Freigabe von Manuskripttexten durch die Musterseite.

Der Stil ist bewusst hell; die dunkle Systemeinstellung ändert die Papierfarben nicht. Die Seite bleibt ohne JavaScript vollständig lesbar. Die 21 Bandnamen stammen aus `library.json`.

## Bandcover

Das vollständige verbindliche [Coverregelwerk](COVERREGELWERK.md) beschreibt Vorderseite, Rücken, Rückseite und ihr Zusammenspiel samt bestätigten Referenzen. Es gilt für alle 21 Bände. Aufträge: [Queue #265](https://github.com/chillyconcane/Portolan/issues/265).

## Portolan-Logo

Bestätigte Fassung: `logo.png`. Modernes rundes Emblem mit einfachem ultramarinblauem Ring, serifenlosem Schriftzug „PORTOLAN“, vereinfachter blauer Mittelmeerkontur und großem himbeerrotem Anker davor. Kein Tauwerkrand, keine Sterne und keine klassischen Wappenzusätze. Farben und kühler heller Hintergrund passen zur Website. Referenz ist die vom Benutzer mit „passt“ bestätigte reduzierte Marine-Emblem-Fassung.

Die PNG-Datei nutzt den vorgesehenen `site/logo.*`-Slot und dient auch als Favicon. CSS regelt Größe und Abstand. Diese Fassung ist ein Rasterbild; sie wird nicht als skalierbare Vektordatei ausgegeben. Für hochwertige Druckausgaben ist eine saubere Vektor-Reinzeichnung nach dieser Referenz anzufertigen. Vorherige Entwürfe mit P-Monogramm oder Tauwerkrand sind nicht die gültige Logoreferenz.

## Regal und Serienkarten (Entscheidung 4.12.2026)

Die bisherige Variante A wird durch **Marineatelier mit modernen Serienkarten** ersetzt, bestätigt im Designchat am 4.12.2026. Umsetzung ausschließlich in `site/theme.css`; keine Erweiterung des Generators, keine zusätzlichen Skripte oder Datenfelder.

- Hellblauer Auftakt (`#e8edf9`) mit großem kursivem ultramarinblauem Titel, kleinem roten Kategoriehinweis und dem vorhandenen Portolan-Emblem rechts. Auf schmalen Bildschirmen wird das Emblem kleiner.
- Die Überschrift „Regal“ wird nur auf der Bibliotheksstartseite per CSS ausgeblendet. Filter, Bücher und die übrigen Überschriften bleiben erhalten.
- Serien als breite, leicht gerundete Einträge in `#eef2fb`: große serifenlose Reviernamen links, dezente weiße Bandanzahl-Marke, roter Randakzent und runder blauer Öffnungspfeil.
- Vorhandene Bandcover rechts größer, leicht gedreht und überlappend, vor einer zurückhaltenden blauen Fläche (`#dce5f8`). Keine zusätzlichen Reihenbilder nötig. Bis zu vier Cover und die vorhandene Restanzahl bleiben erhalten.
- Ganze Einträge sind mit der vorhandenen `details`-/`summary`-Funktion aufklappbar, auch ohne JavaScript. Geöffnet erscheinen die vorhandenen Reihenangaben und Bandlinks als gut lesbare Buchkarten mit sanftem Leinenhintergrund (`#e9edf8`) statt hartem Weiß. Auf sehr schmalen Bildschirmen stehen die Cover unter dem Reviernamen.
- Das Marineatelier ändert weder Buchinhalte noch öffentliche Sichtbarkeit, Suche oder Freigaben. Buch- und Leseseiten behalten die bestehende Grundgestaltung.

Verworfen bleiben die warme Papierpalette (Petrol/Terrakotta, Commit 6c8a71d) und das dunkle Kopfband. Ein eigenes Reihen-Cover je Serie gehört nicht zu dieser Umsetzung.
