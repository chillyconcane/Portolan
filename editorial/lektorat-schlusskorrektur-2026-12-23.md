# Schlusskorrektur – Provence und Golfe du Lion Band 1 „Reviergrundlagen“ (23.12.2026)

**Buchbranch:** `buch/revier-provence-und-golfe-du-lion-grundlagen`, geprüfte Fassung `4eb6ecf` (nach Struktur, Strecken #2797, Sprache #2800, Fakten #2802 und Beschreibung #2804). **Prüfart:** Schlusskorrektur nach `docs/LEKTORAT.md`. **Stufe:** gering.
**Umfang:** ganzes Band, alle 31 Abschnitte (Manuskript vollständig gelesen), die sechs Kapitel-READMEs und die Bandbeschreibung in `ghostwriter.yml`. Keine Prüfung von Umbruch oder Layout (keine gerenderte Ausgabe). Feuerkennungen in 1.5 und 4.2 einheitlich geschrieben.

## Befunde (alle im selben PR behoben, Inhalt unverändert)
| Nr. | Stelle | Befund | Korrektur |
|---|---|---|---|
| S-01 | 1.2 | Pub. 140 wird in 2.1, 2.4, 2.5, 3.1, 4.4, 6.5, 6.7, 6.9 zitiert, in „Grundlage“ aber nicht genannt | Satz mit Titel, Auflage und Stand (wie `sources/sources.yml`) |
| S-02 | 1.2 / 3.3, 6.2, 6.4 | 1.2 nennt Pub. 131 „berichtigt bis 5. Juli 2025“, im Text steht „Pub. 131 (Stand 2026)“ | 1.2 nennt den Berichtigungsstand August 2026 für einzelne Angaben und den Vermerk „Stand 2026“ |
| S-03 | 1.2 | „Beide Werke“ nach Nennung von drei Werken | „Die drei Werke“ |
| S-04 | 1.1 | Bandtitel ohne Kennzeichnung („im Band Spaniens Ostküste der Serie Portolan Spanien und Gibraltar“) schwer lesbar | Titel in Anführungszeichen |
| S-05 | 2.2, 2.3 | Böen in km/h, sonst Wind in kn (Hinweis H3 aus dem Sprachlektorat) | km/h bleibt (Quellenwert), kn in Klammern: 43–54, 54, 81, 32 kn |
| S-06 | 3.3, 3.4 | „Port-La-Nouvelle“ neben „Port-la-Nouvelle“ (4.4) | einheitlich „Port-la-Nouvelle“ (amtliche Schreibweise) |
| S-07 | 6.5 / Kap. 4 | „CROSS MED“ (6.5), „CROSS Med“ (README und Kurzbeschreibungen Kap. 4) neben „CROSS Méditerranée“ (4.4) | einheitlich „CROSS Méditerranée“ (7 Dateien) |
| S-08 | 6.5 | „300 UMS“ ohne Erklärung | „300 UMS (Bruttoraumzahl)“ |
| S-09 | README Kap. 3 und Kurzbeschreibungen | „kurzer steiler Seegang“: Komma zwischen gleichrangigen Adjektiven fehlt (im Text „kurze, steile See“) | „kurzer, steiler Seegang“ (5 Dateien) |

## Hinweise, bewusst belassen
- H-01: Kurzbeschreibung Kap. 6 nennt „Industriehäfen von Fos“; der Text behandelt Fos nur in 6.9 (Löschflugzeuge) und 4.4. Beim Ausbau von 6.1 (b-002) angleichen.
- H-02: Kurzbeschreibung Kap. 3 nennt „Versandung“; 3.4 sagt, sie sei nicht ermittelt. Bleibt bis zur Recherche.
- H-03: 6.2 „Arrêté 45/2025“, sonst dreistellig („005/2022“, „099/2021“). Nur mit Quelle angleichen (Faktenpunkt).
- H-04: 3.4 „4,5 m vor Sète“ (Nov. 2007) ist aus dem Faktenschritt eingearbeitet; CANDHIS-Gegenprobe bleibt im Nachlauf.
- H-05: Abschnittstitel 5.1 „Was die Vorlage regelt“ (Struktur-H1, Sprach-H5) bleibt offen; eigener Auftrag.
- H-06: Rund 20 Vermerke „nicht ermittelt“ bleiben, bis die Fakten eingearbeitet sind (Nachlauf b-001 bis b-004).

## Ergebnis je Abschnitt
**Schlusskorrektur bestanden** (nach Korrektur): alle 31 Abschnitte 1.1–6.9. **Ergebnis Band:** bestanden mit Hinweisen (6 Hinweise, nicht blockierend). `validate_project.py` lokal grün.

## Abschließen
Nicht möglich, nichts geschlossen: Im INITIAL #1408 ist kein Abschnittspunkt erledigt (alle „Durchsicht und Abschluss offen“), der Fachabgleich ist offen, Nachlauf b-001 bis b-004 für 4.2, 6.1, 5.1, 4.4 steht aus. NACHARBEIT #1699 daher nicht abgehakt (wie bei Struktur und Sprache).
