# Strukturlektorat Kapitel 2 – Strömung und Wasserstand

**Buch:** Das Revier im Überblick (Serie Adria, Band 1)
**Prüfart:** Strukturlektorat nach `docs/LEKTORAT.md`, einschließlich Ausführlichkeit je Abschnitt (`site/PORTOLAN-REVIERUEBERSICHTEN.md`, Abschnitt 8)
**Datum:** 11.12.2026
**Geprüfte Fassung:** Buchbranch `buch/das-revier-im-ueberblick`, Commit `67e05cf4328aab178a6179373bab3e4f8916f9d5`
**Umfang:** Abschnitte 2.1 und 2.2 (Manuskript, Ziel, Kurzbeschreibung) und Kapitel-README, vollständig gelesen.
**Gelesene Referenzen:** `ghostwriter.yml` (Projekt, `style`), `research/portolan-revieruebersichten-regeln.md`, `site/PORTOLAN-REVIERUEBERSICHTEN.md` (Abschnitt 8, Ausführlichkeit), `research/stroemung-wasserstand-quellenabgleich-2026-12-06.md`, Abschnitte 1.2 und 3.2 zum Abgleich von Doppelungen und Verweisen, die Ausgangsbände `buch/test-adria-ost-reviergrundlagen` (Commit `0895bdc`) und `buch/test-adria-west-reviergrundlagen` (Commit `25cb9d6`) für den verfügbaren Stoff, frühere Befunde in `editorial/*.yml`.
**Nicht geprüft:** Fakten, Zahlen und Quellen (Faktenabgleich gehört in den INITIAL-Issue #1304), Sprache und Rechtschreibung (eigene Prüfarten). Die Zahlen der Ausgangsbände („Stand 2011“) sind hier nur als verfügbarer Stoff genannt, nicht als bestätigte Werte.

## Gesamteinschätzung

Das Kapitel ist sachlich, im Präsens und in der Herausgeberstimme geschrieben. Es trägt die belastbare Kernaussage, dass der großräumige Umlauf keine Zusage für einen einzelnen Törn ist, und in 2.2 die Trennung von Pegelstand und Wassertiefe. Erhalten bleiben sollen der Abschnitt „Bedeutung für die Querung“ in 2.1, die Erklärung des Zero Mareografico di Punta della Salute und die Schlussfolgerung für Lagunenzufahrten bei fallendem Wasserstand.

Strukturell tragen nicht: das gleiche Leerziel in beiden Abschnitten; der Titel „regionale Unterschiede“ in 2.1, der nur Albanien und Otranto einlöst; die in 2.2 angekündigte, aber nie ausgeführte Strömungsstärke in den Zufahrten; die fast wörtliche Doppelung des Windstau-Mechanismus mit 1.2. Als Buchlücke steht offen, dass Seegang im ganzen Band nicht vorkommt.

## Ausführlichkeit (Vorprüfung)

`ausfuehrlichkeit.py`: 12 Abschnitte, Bandmedian 362 Wörter, zwei Hinweise im Band (1.3 Maestral, 2.1 Küstenströme).

| Abschnitt | Wörter | Ergebnis |
|---|---|---|
| 2.1 Küstenströme und regionale Unterschiede | 140 (38 % des Medians) | **strecken** – die Ausgangsbände beschreiben Dalmatien, den Kvarner, Istrien, die italienische Seite und Apulien mit Richtungen und örtlichen Werten; im Text stehen nur Albanien und Otranto |
| 2.2 Gezeiten, Windstau und Einfahrten | 360 | **strecken** – Tidenhub-Verlauf und Strömung in den Zufahrten fehlen, obwohl beide Ausgangsbände sie belegen |

## Befunde

| ID | Abschnitt | Schweregrad | Befund | Richtung |
|---|---|---|---|---|
| b-001 | 2.1 und 2.2, Ziel | mittel | Beide Abschnitte tragen dasselbe Leerziel („Die revierbezogenen Zusammenhänge eigenständig und mit intern nachvollziehbaren Belegen erklären.“). Derselbe Fehler war in Kapitel 1 b-002. | Je Abschnitt ein eigenes Ziel aus dem vorhandenen Inhalt. |
| b-002 | 2.1 | mittel | Der Titel verspricht regionale Unterschiede, der Text liefert Albanien und Otranto. Dalmatien, Kvarner, Istrien, die italienische Seite und Apulien fehlen; die Windnamen aus Kapitel 1 (Bora, Maestral, Scirocco) kommen nicht vor, obwohl sie Stärke und Richtung steuern. | Regionen ergänzen und den Windbezug herstellen. Ergänzen ist ein Schreibauftrag mit Faktenprüfung. |
| b-003 | 2.2, Einfahrten | mittel | Der Einleitungsabsatz kündigt an, wie stark die Strömung in einer Zufahrt ist („hängt auch von Form und Querschnitt der Zufahrt ab“), führt das aber nie aus. Der Teil „Einfahrten“ behandelt nur Tiefe, nicht den Gezeitenstrom. | Strömung in den Zufahrten ergänzen oder den Satz streichen. |
| b-004 | 1.2 und 2.2 | mittel | Der Windstau-Mechanismus steht fast wörtlich zweimal („anhaltender Scirocco drückt Wasser nach Norden, flaches, im Norden geschlossenes Becken“). | Autorenentscheidung, weil 1.2 freigegeben ist: Mechanismus in 2.2 lassen und 1.2 kürzen, oder 2.2 auf einen Verweis kürzen. |
| b-005 | Kapitel und Band | mittel | Seegang fehlt im ganzen Band, obwohl das Grundgerüst der Revierübersichten ihn vorsieht und schon die Kurzbeschreibung von 1.2 „Seegang im flachen Wasser“ nennt; der Ostband hat einen eigenen Seegang-Abschnitt, der Westband behandelt ihn im Windkapitel. | Autorenentscheidung: eigener Abschnitt 2.3 Seegang oder ausdrücklicher Ausschluss im Buchkonzept. |
| b-006 | 2.2, Gezeiten | gering | Der Tidenhub-Verlauf fehlt (im Süden kaum messbar, nach Norden zunehmend, im Golf von Triest am größten). Springtide wird nur abstrakt erklärt. | Mit belegten Werten ergänzen; Ergänzen ist ein Schreibauftrag mit Faktenprüfung. |
| b-007 | 2.1 | gering | Die Strömungsskizze steht vor dem ersten Absatz und wird im Text nicht aufgegriffen. | Nach dem Lead-Absatz stellen oder im Text auf die Skizze verweisen. |
| b-008 | Kapitel-README | gering | „Schreiben gemäß Wiederöffnungsregel gesperrt“ nennt eine Regel, die in der Programmdokumentation nicht vorkommt; der offene Rest ist nicht benannt, und der Absatz steht wortgleich in den READMEs von Kapitel 2, 3 und 4. | Ist-Stand und offene Punkte knapp benennen. |
| b-009 | 2.2, Seiche | gering | Die Seiche wird erklärt, aber ohne Beispiel; der Ostband nennt den Kanal Malog Stona bei Ston mit bis zu 2 m Wasserstandsänderung. | Beispiel aufnehmen oder bewusst weglassen. |

Befunddatei: `editorial/strukturlektorat-kapitel-2-2026-12-11.yml`.

## Ergebnis (erster Durchgang)

- 2.1: bestanden mit Hinweisen (b-001, b-002, b-007; Ausführlichkeit: strecken)
- 2.2: bestanden mit Hinweisen (b-001, b-003, b-006, b-009)
- Kapitel-README: bestanden mit Hinweisen (b-008)
- Buchlücke: b-005 (Seegang)

**Kapitel 2 gesamt: bestanden mit Hinweisen**, 9 offene Hinweise. Kein Befund blockiert den Abschluss. b-004 und b-005 sind Autorenentscheidungen und vor der Kapitelfreigabe zu klären.

## Grenzen

Der Bericht ist eine Strukturdiagnose. Er ändert kein Manuskript und setzt keine Freigabe. Die in b-002, b-003, b-006 und b-009 fehlenden Angaben stammen aus den beiden Ausgangsbänden („Stand 2011“) und sind vor einer Übernahme gegen die Originalquellen zu prüfen.
