# Sprachlektorat – Band 2 Golf von Triest, Slowenien und Westistrien, Kapitel 4 „Piran und Portorož“

**Prüfart:** Sprachlektorat mit beauftragter Umsetzung eindeutiger Hinweise · **Datum:** 09.12.2026
**Fassung:** Buchbranch `buch/test-golf-von-triest-slowenien-und-westistrien`, Commit `b3e9cf4` (nach Merge von PR 1797)
**Umfang:** 4.1 Piranski zaliv, 4.2 Piran, 4.3 Portorož, jeweils Manuskript vollständig gelesen
**Referenzen gelesen:** `docs/LEKTORAT.md`, Stilprofil in `ghostwriter.yml` (`style`: Präsens, sachlich, knapp, unpersönliche Handlungsempfehlungen), `site/PORTOLAN-KURZREGEL-INITIALISIERUNG.md` (main), `templates/qa/ki-muster.yml`, Strukturbericht `editorial/strukturlektorat-kapitel-4-2026-12-09.md`, Ortseinträge Kapitel 4 in `story/places.yml`, Schreibweise der UKW-Kanäle im ganzen Band.
**Nicht Teil dieser Prüfung:** Faktenabgleich, Schlusskorrektur.

## Vorprüfung Struktur (unabhängig)

Die Struktur aus PR 1797 stimmt: Der Stadthafen Piran steht in 4.2 unter `#### Stadthafen`; Ankern, Sperr- und Schutzgebiete der Bucht stehen in 4.1 unter `#### Ankern, Sperr- und Schutzgebiete`, 4.2 und 4.3 verweisen darauf; Gliederung Ort `###`, Thema `####`. Keine Autorenanweisung, keine Bearbeitungsgeschichte im Lesetext. Einziger Grenzfall: „abgerufen 7. Dezember 2026“ in 4.3 war ein Belegvermerk statt einer Standangabe (L-08, umgesetzt). Keine Abweichung vom Strukturbericht.

## Stimme

Das Buchprofil dieses Bandes (`ghostwriter.yml` → `style.tense: Präsens`) geht dem Bibliotheksprofil (`assistant.yml`: Imperfekt) vor; der Text steht durchgehend im Präsens. Vergangenheitsformen nur für abgeschlossene Ereignisse (Schiedsspruch 2017, Klage 2018, Tonne Mai 2026); das ist gewollt. Keine Treffer aus der KI-Musterliste.

## Ergebnis

**Bestanden mit Hinweisen** (Sprachlektorat, 4.1 bis 4.3, Fassung nach Umsetzung). 14 Hinweise, davon 12 umgesetzt; 2 offen als Fragen (L-13, L-14). Zwei Faktenbeobachtungen (F-1, F-2) gehen an das INITIAL-Issue #1305 und sind kein Sprachbefund.

## Befunde

| Nr. | Abschnitt | Stelle (vorher) | Problem | Umsetzung |
|---|---|---|---|---|
| b-001 (L-01) | 4.1, 4.2, 4.3 | „stehen bei Piran (4.2)“, „stehen in 3.4“, „stehen in der Seekarte“ | Wiederkehrendes Muster: Verweis spricht über das Buch („stehen“) statt über den Inhalt. | „beschreibt 4.2/3.4“, „sind in der Seekarte eingetragen“ |
| b-002 (L-02) | 4.1 | „Gefahren vor Rt Madona, eine Abwasserleitung, ein Wrack und ein Naturschutzgebiet, stehen …“ | Aufzählung als Apposition zwischen Kommas, schwer lesbar. | Klammer |
| b-003 (L-03) | 4.1 | „Wie Bora, Jugo und Maestral in der Bucht stehen, ist nicht örtlich belegt“ | „stehen“ für Wind unklar; „belegt“ klingt nach Recherchestand. | „Wie sich … auswirken, ist örtlich nicht beschrieben“ |
| b-004 (L-04) | 4.1 | „Der Ständige Schiedshof in Den Haag sprach …“ | Terminologie: Entschieden hat ein Schiedsgericht, der Ständige Schiedshof führte das Sekretariat. | „Ein Schiedsgericht in Den Haag“ |
| b-005 (L-05) | 4.1 | „Für Angeln vom Boot ist … nicht eindeutig, wessen Erlaubnis gilt.“ | Satzbau holpert, Subjekt fehlt. | „Wer … vom Boot aus angelt, kann deshalb nicht sicher sein, welche Erlaubnis gilt.“ |
| b-006 (L-06) | 4.1, 4.2 | „ist nicht bestätigt“, „sind aktuell nicht bestätigt“ | Muster: „bestätigt“ setzt einen Prüfvorgang voraus, den der Leser nicht kennt (Arbeitsstand statt Leseraussage). Die Unsicherheit bleibt im Text. | „lässt sich nicht verlässlich sagen“, „ist nicht geklärt“, „aktuelle Angaben … fehlen“ |
| b-007 (L-07) | 4.1 | „auf 14 m, Schlick und Ton“, „eine davon, in 45°…, vorübergehend entfernt“ | Telegrammstil bzw. eingeschobene Position. | „auf 14 m Wassertiefe über Schlick und Ton“, Position in Klammern |
| b-008 (L-08) | 4.3 | „3,80 m (abgerufen 7. Dezember 2026); eine zugesicherte …“ | Belegvermerk im Lesetext, Dezimalstelle abweichend vom Band. | „3,8 m (Stand Dezember 2026). Eine zugesicherte …“ |
| b-009 (L-09) | 4.2 | „die Ruine … auf den Höhen … der hohe Kirchturm am Rand einer hohen Mauer“ | Wortwiederholung hoch/Höhen. | „der Kirchturm am Rand einer hohen Mauer“ |
| b-010 (L-10) | 4.2 | „liegt auf Rt Madona“ | Eine Stadt liegt nicht auf einem Kap. | „liegt auf der Halbinsel, die in Rt Madona ausläuft“ |
| b-011 (L-11) | 4.2 | „In ihrer Nähe sind Ankern und Fischen verboten.“; „NNW“; „außerhalb des Naturschutzgebiets“ vor dessen Einführung | Bezug unklar (Leitung oder Tonne); Abkürzung, sonst ausgeschrieben; Vorgriff. | „Entlang der Leitung“, „nordnordwestlich“, „(siehe unten)“ |
| b-012 (L-12) | 4.2, 4.3 | „Der Hafen … ist durch zwei Molen geschützt“; „Ob … möglich ist, ist vor der Ankunft … zu klären“; „Liegeplatz und eine zum Boot passende Zufahrt … vereinbaren“; „liegt … liegen ein Kai“ | „geschützt“ verspricht Schutz aus der Hafenform (Kurzregel); doppeltes „ist“ und „Ankunft“; eine Zufahrt lässt sich nicht vereinbaren; Wiederholung. | „wird von zwei Molen eingefasst“; „Wer von außerhalb des Schengen-Raums kommt, klärt vor dem Anlaufen …“; „die für das eigene Boot nötige Wassertiefe … abzustimmen“; „gibt es einen Kai“ |
| b-013 (L-13) | 4.3 | „Rt Sveti Bernard im Westen der Uvala Portorož“ | Frage: „Uvala“ und „Sveti“ sind kroatische Formen; slowenisch heißt der Ort Bernardin, die Bucht Portoroški zaliv (Profil: Landesschreibweise). Vermutlich aus Pub. 131/113 übernommen. | offen, Namensprüfung im Nachlauf oder in der Schlusskorrektur |
| b-014 (L-14) | 4.3 | erster Satz | Hinweis: 4.1 und 4.2 nennen die Position im ersten Satz, 4.3 nicht (in `story/places.yml` vorhanden: 45,512 N, 13,590 E). | offen, mit Positionsprüfung nachtragen |

## Faktenbeobachtungen (kein Sprachbefund, an INITIAL #1305)

- **F-1 · 4.1 Grenze:** Der Text nennt die slowenische Klage vor dem EuGH 2018, nicht deren Ausgang. Der Gerichtshof hat sich am 31. Januar 2020 für unzuständig erklärt (Rs. C-457/18). Ohne diesen Satz kann der Leser annehmen, das Verfahren laufe noch. Ergänzung mit Beleg im Nachlauf (b-005).
- **F-2 · 4.1 erster Satz:** „Rt Madona, 3 sm nordöstlich davon“: Nach den Feuerpositionen beider Kaps sind es eher knapp 4 sm nach ENE. Gegen Pub. 131 Abschn. 20.18 und Seekarte 02 prüfen.

## Korrekturen

Beauftragt (Hinweise umsetzen, Abschnitte öffnen; Freigabe Peter laut Koordinator 09.12.2026) und ausgeführt: L-01 bis L-12. Inhalt und Angaben unverändert; nur Wortlaut, Bezüge und Satzbau. Danach alle drei Abschnitte vollständig neu gelesen: keine neuen Befunde. Abschnitte geöffnet und nach bestandener Prüfung im vorherigen Zustand wieder abgeschlossen. Kein Status, keine Autorenfreigabe darüber hinaus geändert.
