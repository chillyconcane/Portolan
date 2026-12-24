# Strukturlektorat mit Ausführlichkeit – Côte d'Azur Band 4 (Das Estérel und Cannes)

Stand 24.12.2026 · Buchbranch `buch/revier-cote-d-azur-das-esterel-und-cannes` · Vollbehandlung Q1.3 · Stufe gering
Grundlage: `docs/LEKTORAT.md`, Stimme aus `ghostwriter.yml` (Hafenhandbuch, sachlich). Gelesen: Teil „Manuskript“ aller 8 Abschnitte (zusammen rund 1500 Wörter, 149 bis 285 je Abschnitt), INITIAL #1335, NACHARBEIT #1656. Quellenabgleich für die Ausführlichkeit: Pub. 131 (Stand 27.08.2026), Abschn. 9.52 bis 9.59, Seiten 193 bis 199. Das Skript `ausfuehrlichkeit.py` gibt es in diesem Branch nicht; die Vorprüfung beschränkt sich auf Wortzahl und Quellenabgleich von Hand.

## Ergebnis kurz

- Aufbau trägt: West nach Ost entlang der Küste, vier Kapitel mit je zwei Abschnitten, kein Abschnitt doppelt, keine falschen Verweise. Strukturell nichts zu verschieben.
- Hauptproblem ist die Tiefe: jeder Abschnitt ist ein einziger Absatz mit den Landmarken und Gefahren der Quelle. Häfen, Ansteuerung, Liegeplätze, Versorgung, Formalitäten und Feuer fehlen weitgehend.
- Ausführlichkeit: 2 ausreichend (4.1, 4.2), 6 strecken (1.1, 1.2, 2.1, 2.2, 3.1, 3.2). Strecken heißt belegbare Angaben ergänzen (Auftrag .4, Opus), kein Fülltext.
- Ergebnis: **bestanden mit Hinweisen** (Struktur, Fassung nach den kleinen Sprachkorrekturen vom selben Tag). Kein Abschnitt abgehakt: der Abschnittspunkt im INITIAL #1335 („Durchsicht und Abschluss offen“) ist nicht erledigt, und sechs Abschnitte sind „strecken“.

## Strukturhinweise

| Nr | Abschnitt | Hinweis | Richtung |
|---|---|---|---|
| S1 | 1.2 | Der Absatz „Die umfangreichen Voranmelde- und Tiefgangsangaben der Quelle gelten als Stand Juli 2025 …“ verweist auf Angaben, die im Text nicht stehen. Leser finden keine Voranmeldefristen, keine Funkkanäle, keine Größengrenzen. | Angaben aus Pub. 131, 9.53 aufnehmen (VHF 12, Voranmeldung 8 Tage und 24 h, Anmeldung per UKW 2 h vorher, Schiffe bis 91 m und 4,5 m Tiefgang), danach Hinweis anpassen. Hafenbetrieb mit Betreiberseite abgleichen. |
| S2 | 1.2 | „Redaktionsstand“ und „Positionsangaben dienen der räumlichen Zuordnung …“ sind Bandhinweise und stehen nur hier. Die Grundlagen (Abschnitte 1.3 und 1.5) tragen sie bandübergreifend. | Entscheidung .4: Verweis auf Grundlagen 1.5 statt Wiederholung; Redaktionsstand nur behalten, wenn er den Faktenabgleich b-001 belegt. Nicht still gestrichen. |
| S3 | 1.1, 1.2, 2.1 | Die Bucht von Bougnon (Pub. 131, 9.52, Port San-Pierre-Les Issambres, weitgehend Ankerverbot) liegt an der Bandgrenze und ist weder hier noch im Nachbarband erkennbar belegt. | Band 3 (Maures/Saint-Tropez) prüfen; wenn dort nicht enthalten, in 1.1 einen Satz mit Verweis. |
| S4 | alle | „Ziel des Abschnitts“ und „Kurzbeschreibung“ sind Platzhalter der Initialisierung („Der Abschnitt beschreibt …“, Kurzbeschreibung gleich Titel). Der Block „Recherche- und Brainstorming-Ergebnisse“ trägt Quellenreferate, „Übertragung als ungeprüfter Manuskriptentwurf“ und in 3.2 ein internes Kürzel (`@src-cannes-pierre-canto`). | Kein Manuskripttext; vor Abschluss neu fassen oder entfernen (Q1.5). |
| S5 | 3.1 | Der Schlusssatz („verlangt eine eindeutige Unterscheidung der Einfahrten“) kündigt an, löst aber nicht ein: die Einfahrten werden nicht beschrieben. | Beim Strecken die drei Einfahrten (Théoule, La Rague, Mandelieu-La Napoule, Siagne) mit Merkmalen nennen. |
| S6 | 3.2 | „Vor der südöstlichen Zufahrtsseite … südwestlich der dortigen Begrenzung“: Bezug von „dortigen“ unklar. | Mit Pub. 131, 9.58 und Hafenplan konkretisieren. |

## Ausführlichkeit je Abschnitt

| Abschnitt | Ergebnis | Fehlt / vermutliche Quelle |
|---|---|---|
| 1.1 Fréjus und die südlich offene Reede | strecken | Port Fréjus und Port de Santa Lucia (zwei Becken, bis 23 m Länge), Port de Boulouris, Argens-Mündung mit Flugplatz, Kathedrale von Fréjus als Landmarke, Abwasserleitungen, Leuchtfeuer Le Lion de Mer. Quelle: Pub. 131, 9.52 bis 9.54; List of Lights; Betreiberseiten der Häfen. |
| 1.2 Saint-Raphaël | strecken | Funk, Voranmeldung, Größengrenzen (S1), Abwasserleitungen S und W des Hafens, Liegeplätze und Versorgung. Quelle: Pub. 131, 9.53; Hafenverwaltung. |
| 2.1 Dramont und Agay | strecken | Feuer Pointe de la Baumette (weißer Turm, 15 m), Bojen der Sportboote im Innern der Bucht, Abwasserleitung 0,7 sm SE, Fischerhafen NW des Kaps, Mornes Rouges als Landmarke. Quelle: Pub. 131, 9.54 und 9.55; List of Lights. |
| 2.2 Rote Kaps bis Théoule | strecken | Feuer und Bake bei Pointe des Vieilles, Esquillon und Galère (Leuchttonnen), Wrack 22 m, Mont du Cap Roux 457 m, Fernsehmast, Abwasserleitung bei Galère. Quelle: Pub. 131, 9.55, 9.56; List of Lights. |
| 3.1 Golfe de la Napoule | strecken | Hafenangaben: Théoule, Port de la Rague, Mandelieu-La Napoule (Tiefen 2 bis 10 m, Schiffe bis 50 m), Siagne-Marina mit Brücken (Durchfahrtshöhe 2,8 m), Felsen 6,7 m vor La Bocca, Wasserflugzeugfläche. Quelle: Pub. 131, 9.57. |
| 3.2 Cannes und Pierre Canto | strecken | Winde und Wetter (Pub. 131, 9.58), Heliport und Sperrfläche an der Pointe de la Croisette, Ankerbeschränkungen entlang der Südküste, Vieux Port (Tiefen, Gastliegeplätze, Gebühren), Versorgung. Quelle: Pub. 131, 9.58; Hafenverwaltung Cannes. |
| 4.1 Inseln auf felsiger Bank | ausreichend | Landmarken, Untiefen, Bank und Markierung sind vollständig; Leuchtfeuer fehlen (List of Lights). |
| 4.2 Zwischenraum und Kabel | ausreichend | Ankerplätze, Kabel, Geschwindigkeitsgrenze vorhanden. Ergänzbar: Ankerplatz östlich der Pointe de la Croisette bei Mistral (Pub. 131, 9.59) und die heutige Ankerzonierung (Hinweis im Text). |

Band insgesamt: keine Feuerkennung im Text. Für ein Hafenhandbuch (Stil „knapp und nüchtern“) sind Leuchtfeuer mit Kennung der übliche Kern; die List of Lights liefert sie. Bei „strecken“ gleich mit aufnehmen.

## Offene Autorenentscheidungen

Keine. S2 und S3 sind Richtungsfragen für Auftrag .4.

## Bandbeschreibung (Prüfpunkt, kein Haken)

`description` hat über 300 Zeichen, nennt keine internen Hinweise und stimmt mit den vier Kapiteln überein. `description_short` bricht mitten im Satz ab („Der Band begleitet die.“). Zu beheben in Auftrag .4 zusammen mit der Beschreibung; Haken im NACHARBEIT-Issue bleibt offen.
