# Sprachlektorat – Nordägäis Band 1 (Reviergrundlagen)

Stand 23.12.2026 · Buchbranch `buch/revier-nordaegaeis-grundlagen` (geprüft an c62e8e9, nach Merge von Struktur #2769 und Strecken #2773) · PR #2776 (gemergt, validate grün) · Welle 3, Sprache Nordägäis · Stufe gering
Grundlage: `docs/LEKTORAT.md` (Sprachlektorat), Startnachricht F, Kurzregel Buchtext (`site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md`: sachliches Präsens, keine Quellenreferate, keine belehrenden Schlussabsätze, BRZ ausschreiben), `templates/qa/feuerkennungen.yml` (#1102). `ghostwriter.yml` hat kein `style`-Profil; Maßstab wie Ionisch Band 1.
Gelesen: Manuskript aller 40 Abschnitte (7 Kapitel), Strukturbericht und Strecken-Belege (Hinweise für die Sprache). Keine Quellen nachgelesen (Sprachprüfung, kein Faktenabgleich).

## Ergebnis kurz

- Sprachlich überwiegend sauber: Präsens, sachlicher Ton, keine Werbeformeln, keine ankündigenden Schlusssätze.
- 24 Sprachbefunde (L1–L24), alle im PR #2776 behoben. Inhalt und Angaben unverändert. validate lokal ✓.
- Ergebnis: **bestanden mit Hinweisen** (H1–H4 offen, nicht blockierend).
- NACHARBEIT #1688 **nicht abgehakt**: Im INITIAL #1386 ist kein Abschnittspunkt erledigt (Startnachricht F). Kein Abschnitt kann geschlossen werden.

## Befunde und Behebung

| Nr | Abschnitt | Befund | Behebung (PR) |
|---|---|---|---|
| L1 | 1.2 | „die offenen Punkte führt der Band als Befunde“ (intern, S14). | Halbsatz gestrichen. |
| L2 | 1.2 | „aus amtlichen Stellen … ergänzt“ (Bezug schief). | „nach Angaben amtlicher Stellen …“ |
| L3 | 1.3 | „Das gilt in ähnlicher Form …“ (Bezug unklar). | „Ähnliches gilt …“ |
| L4 | 2.1 | „fällt er als heftige Bö herab“. | „in heftigen Böen“. |
| L5 | 2.2 | „Etesien“ im Lauftext, sonst Meltemi (2.1 führt Etesien als alten Namen ein). | „Meltemi“. |
| L6 | 2.2 | „in Chalkidiki“. | „auf der Chalkidiki“. |
| L7 | 2.2 | „Von der türkischen Küste … sind einige Einzelheiten bekannt“ (referierend). | „An der türkischen Küste gegenüber gibt es örtliche Besonderheiten.“ |
| L8 | 2.2, 5.3 | „Izmir“ neben „İzmir“ (1.2) und „İzmit“. | „İzmir“. |
| L9 | 2.4 | Belehrender Schlusssatz „Unter all diesen Küsten gilt: …“. | Sachlich: „Im Lee dieser Inseln und Halbinseln ist der Wind stärker …; früh reffen und Abstand vom Ufer halten.“ |
| L10 | 3.1 | „unangenehme Überraschungen“ (Floskel), „rauheres“. | „gibt es … gelegentlich Gewitter (siehe 3.5)“, „raueres“. |
| L11 | 3.3 | „fallen … die Winde“, „berichtet der Band“. | „fällt der Wind“, „beschreibt der Band“. |
| L12 | 3.5 | „im Sommer“ doppelt im ersten Satz. | Satz gestrafft. |
| L13 | 3.6 | Aufzählung mit Kommas im Subjekt; „Saisonzeiten … liegen nicht vor“. | Gedankenstriche; „Zu den Saisonzeiten … liegen keine Angaben vor“. |
| L14 | 4.5 | „diese Seite … erhält besser großen Abstand“; „Ein Revierführer von 2026 beschreibt …“ (referierend, S14). | „rundet man besser mit großem Abstand“; „Ähnlich ist es in der Durchfahrt …: Dort läuft …“ |
| L15 | 5.1 | „dagegen nur über Leuchtfeuer … gekennzeichnet“. | „nur durch Leuchtfeuer“. |
| L16 | 5.2 | Feuerkennungen `Fl(3) W 30 s`, `Fl W 10 s`, `15s` statt Buchform (#1102). | 19 Kennungen auf `Fl(3)W 30 s`, `Fl.W 10 s`, `LFl(3)W 20 s`, `Fl.G 2 s`, `Fl.R 3 s`. |
| L17 | 5.4 | „in Griechisch und Englisch“. | „auf Griechisch und Englisch“. |
| L18 | 5.5 | „ist hier noch nicht ausgewertet“ (intern); „Hinweise zur Seegrenze in Abschnitt 6.7“. | „Mit einer amtlichen Gesamtliste sind die Kanäle nicht abgeglichen.“; „Zur Seegrenze siehe 6.7.“ |
| L19 | 6.4–6.8, 7.4, 7.5 | Prüfvermerk „ist hier noch nicht beschrieben“ / „noch zu prüfen“ (8 Stellen; Hinweis aus Struktur und Strecken). | Leserform „ist nicht gesichert belegt“ / „liegen keine gesicherten Angaben vor“ / „liegt nicht vor“; Ivira „ohne eigene Hafenbeschreibung“. 7.4 „Die Anlagen sind also in Betrieb“ (zusammenfassend) gestrichen. |
| L20 | 6.1 | „Einreise der Besatzung mit den Häfen … und den Fahrten“ (Bezug). | Aufzählung „die Einreise der Besatzung, die Häfen …, die Fahrten …“. |
| L21 | 6.3 | Steuer im Text nicht benannt; „und zwar vor der Ankunft“ gegen „spätestens am Tag …“; „Weniger als einen Monat gibt es nicht“; „kommen 20 Prozent hinzu“ (mehrdeutig). | „die Kreuzfahrtsteuer TEPAI“; Halbsatz gestrichen (6.6 angeglichen: „spätestens bei der Ankunft“); „Kürzere Zeiträume …“; „weitere 20 Prozent Ermäßigung“ (Recherche-Block: Zusatzrabatt). |
| L22 | 6.4, 6.5 | „Seit 2025 wird es …“ (Bezug); „300 BRZ“ beim ersten Auftreten. | „das Transit Log“; „300 BRZ (Bruttoraumzahl)“. |
| L23 | 6.6, 6.7 | „Grenzübergangsstelle“ neben „Grenzkontrollstelle“; „Port of Entry“ ohne Erklärung; „Transitlog“; „Alexandroupoli“; „als Alternative wird Chios genannt“ (referierend); Verweis „Band „Türkische Ägäis““ ungenau; „DEKPA und Abschluss“. | Grenzkontrollstelle (Listenname bleibt „Grenzübergangsstellen“); „Port of Entry (Hafen mit Grenzkontrollstelle)“; „türkische Transit Log“; „Alexandroupolis“; „Ausweichhafen ist Chios“; „„Türkische Ägäis – Reviergrundlagen“, Kapitel 5“; „Abschluss der Abfertigung“; Doppelsatz „nennt 6.6“ zusammengezogen. |
| L24 | 7.2, 7.3, 7.5 | 7.2 wiederholt die Regeln von Piperi, Psathoura, Kyra Panagia als Stand August 2026, „seither“ stand hinter dem Ticket-Satz; 7.3 „nach demselben Bericht“ ohne Bezug (S14); „mit Hilfe“. | 7.2 „Die Regeln für Piperi, Psathoura und Kyra Panagia galten im August 2026 unverändert; ob … seither …“; 7.3 Bezug gestrichen; „mithilfe“. |

## Hinweise (offen, nicht blockierend)

- **H1 Namensformen und Eindeutschung:** 1.4 („Eingeführte deutsche Namen … werden verwendet“) Autorentscheidung wie Ionisch; Funkrufnamen und EU-Liste in Originalform.
- **H2 1.1:** Skyros erscheint unter „Nördliche Sporaden nördlich von Euböa“; Skyros liegt östlich von Euböa und wird oft getrennt geführt – Faktenfrage, kein Sprachbefund.
- **H3 Für die Schlusskorrektur:** Maßstäbe „1: 250.000“ (5.3, Leerzeichen), Uhrzeiten „01.50“ (5.4) neben „10 Uhr“ (2.2).
- **H4 Struktur (schon im Strukturbericht):** 6.1 Meldepflicht Handelsschiffe, 7.2 Abs. 3 Inselbeschreibung Gioura/Piperi; nicht sprachlich zu lösen.

## Grenzen

Nur Manuskripttext geprüft; Kopf, Ziel und Kurzbeschreibung waren Teil des Strukturlektorats. Kein Abschnitt hat `approvals.writing: true` oder `section: true`.
