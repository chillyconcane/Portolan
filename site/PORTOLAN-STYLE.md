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

## Ortsskizzen: Lagepläne und Küstenansichten (Entscheidung 5.12.2026)

Gilt für alle selbst gezeichneten Skizzen in den Abschnitten, insbesondere für die SKIZZE-Aufträge aus #265. Bestätigte Referenz: [Rovinj, von See her](assets/skizzen/rovinj-stilreferenz.png), bearbeitbarer Master [`rovinj-stilreferenz.svg`](assets/skizzen/rovinj-stilreferenz.svg). Die Referenz ist eine Stilvorlage, keine Bildfreigabe für den Adria-Band.

Bewusst anders als die warmen, schraffierten Gebietsskizzen: Die Ortsskizzen sollen wie von Hand gezeichnet wirken, nicht wie eine amtliche Karte.

**Grundlage und Inhalt**
- Rohgrafiken (zum Beispiel aus NGA Pub. 131/132) zeigen nur, was dargestellt werden soll. Neu zeichnen, nichts übernehmen oder abpausen.
- Lageplan: Küstenlinie aus OSM, Feuer, Molen und Seezeichen aus OpenSeaMap, mit der List of Lights abgleichen. Bei Widerspruch gilt die List of Lights.
- Küstenansicht: Seitenlage aus OSM über Peilungen, Höhen nur aus belegten Quellen, sonst schematisch und gestrichelt; Überhöhung angeben.
- Nichts zeigen, was nicht belegt ist. Keine Tiefenangaben, kein Gradnetz.
- In Übersichtsskizzen tendenziell wenige Feuer zeigen: nur ausgewählte, für die räumliche Orientierung hilfreiche Punkte; meist etwa zwei bis vier, bei engem Ausschnitt auch weniger. Kein vollständiger Seezeichenbestand. Die Auswahl im Bild kenntlich machen. Hafenpläne behalten die für ihren örtlichen Zweck erforderlichen Details. (Peter, 10.12.2026)

**Gestaltung**

| Element | Vorgabe |
| --- | --- |
| Papier | `#FBF8F1` |
| Land | flaches warmes Grau `#CFC9C1`, keine Schraffur |
| Küstenlinie | Tinte `#2E241B`, kräftig (Referenz 1,5 bei 446 Einheiten Bildbreite), leicht unruhige Handlinie mit feinem grauem Begleitstrich |
| Wasser | frei, keine Farbflächen oder Uferbänder |
| Leuchtfeuer | einziger Farbakzent: roter Stern `#A3262F`, Kennung kursiv im selben Rot |
| Peilungen | fein gepunktet, Sepia `#6E5B47` |
| Rahmen, Nordpfeil, Maßstab | dünn, handgezeichnet; Maßstab als „etwa N Seemeilen“ |

**Schrift**
- Kursive Serifenschrift (Georgia oder Charter), Graphit-Sepia.
- Ortsnamen gut lesbar (Referenz 7,8 bei 446 Einheiten Bildbreite), Hauptort deutlich größer und fett.
- Namen im Wasser mit schmalem Freisteller in Papierfarbe, auf dem Land ohne. Kein Name auf einer Küstenlinie; Namen nicht überlappen lassen.
- Unter dem Bild: Titel groß, fett und kursiv; darunter kursiv Inhalt und „Skizze, Norden oben, nicht zur Navigation“; darunter Quellenzeile mit „Kartendaten © OpenStreetMap-Mitwirkende (ODbL) · Seezeichen nach OpenSeaMap“.

**Dateien und Freigabe:** je Skizze SVG als Master und PNG als Vorschau, Herkunft und Rohgrafik in den Bildmetadaten. Freigabe je Skizze durch den Benutzer.

## Fotos in den Abschnitten (Entscheidung 5.12.2026)

Gilt für die FOTO-Aufträge aus #265 und jedes weitere Foto eines echten Orts, Leuchtfeuers oder Hafens. Rangfolge:

1. **Freies Foto suchen:** in allen Quellen aus [`research/quellen/quellen.yml`](../research/quellen/quellen.yml) zum Ort (amtliche Stellen, Tourismusverbände, Nationalparks, Marinas, Revierportale, Presse), dazu Wikimedia Commons, Mapillary und Panoramax. Suche über Name und Koordinaten.
   - frei (gemeinfrei, CC0, CC BY, CC BY-SA): verwendbar, mit Nachweis
   - nur mit Erlaubnis (etwa Marina- oder Tourismusfoto): als Kandidat vormerken und eine Anfrage beim Rechteinhaber vorschlagen; verwenden erst nach schriftlicher Zusage
   - unklar oder verboten: nur als Hinweis notieren, nicht verwenden
2. **NGA-Foto selbst:** zulässig als US-Regierungswerk, sofern beim Bild kein fremder Bildnachweis steht.
3. **Eigene Zeichnung oder eigenes Foto:** Zeichnung im Stil der Ortsskizzen, nicht abgepaust.
4. **Nie:** KI-generierte Fotos echter Objekte; Bilder aus Google Street View oder Google Maps (laut Google-Richtlinien für Druck und Führer ausgeschlossen).

Immer: Die Rohgrafik bleibt als Beleg mit Herkunft erhalten. Das Buchfoto muss dasselbe Objekt zeigen und möglichst aktuell sein; zum Abgleich darf auch Street View dienen. Nachweis je Bild (Urheber, Lizenz, Link). Geprüfte Bildrechte einer Quelle in deren `terms` in `quellen.yml` nachtragen. Freigabe je Bild durch den Benutzer.

## Website-Skin

`theme.css` nutzt den vorgesehenen projektspezifischen Überschreibungsweg des vorhandenen Templates `templates/site/base.html`, aufbauend auf dem Thema `revier`. Die verwalteten Programmtemplates bleiben unangetastet. Die frühere Musterseite `portolan.html` (21 Bände der entfernten XX-Serien) ist entfallen; die Website entsteht aus `scripts/build_site.py`. Der Filter verwendet das vorhandene `site.js`.

Der Stil ist bewusst hell; die dunkle Systemeinstellung ändert die Papierfarben nicht. Die Seite bleibt ohne JavaScript vollständig lesbar. 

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
