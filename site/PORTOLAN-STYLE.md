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

Georgia für große, leicht kursive Titel und gut lesbaren Fließtext; System-Grotesk für Navigation und Metadaten. Fließtext 18 px, Zeilenhöhe 1,75, Lesebreite höchstens 39 rem. Wenige feine Linien, kaum Rundungen, keine dekorativen Schatten. Großzügiger oberer Rand; Titel und Untertitel als zusammengehörigen Block behandeln.

Die Akzentfarben der Website sind unabhängig von der warmen Ocker-/Graphitpalette der Bandbilder; Bilder werden durch diesen Skin nicht umgefärbt.

## Gebietsskizzen

Vereinfachte, geografisch nachvollziehbare OSM-Küsten mit zurückhaltender Schraffur und Papiergrund. Möglichst Insel- und Gebietsnamen direkt ins Bild aufnehmen, etwa fünf Orte markieren. Großer Titel, kleine ungefähre Maßstabsleiste in Seemeilen mit geometrisch passender Länge, Norden oben. Beim Titelblock den gegenüber dem ersten Balearen-Entwurf verdoppelten oberen Abstand übernehmen. Kein Gradnetz. Navigationsausschluss und OSM-Attribution erhalten. Referenz: `assets/balearen-stilstudie.svg`; Stilstudie ist keine neue Bildfreigabe. Umsetzung für alle 21 Bandbilder: Issue #265.

## Website-Skin

`theme.css` nutzt den vorgesehenen projektspezifischen Überschreibungsweg des vorhandenen Templates `templates/site/base.html`, aufbauend auf dem Thema `revier`. Die verwalteten Programmtemplates bleiben unangetastet. `portolan.html` ist eine aus diesem Template erzeugte, eigenständige Musterseite; Buchlinks führen auf die jeweiligen tatsächlichen GitHub-Buchbranches. Der Filter verwendet das vorhandene `site.js`. Keine Veröffentlichung oder Freigabe von Manuskripttexten durch die Musterseite.

Der Stil ist bewusst hell; die dunkle Systemeinstellung ändert die Papierfarben nicht. Die Seite bleibt ohne JavaScript vollständig lesbar. Die 21 Bandnamen stammen aus `library.json`.
