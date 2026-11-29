## 7. Freigabe und Repository-Übertragung

Bis zur ausdrücklichen Freigabe der vollständigen Kapitel- und Abschnittsstruktur:
- keine Buchdateien im Repository anlegen oder ändern;
- keine Kapitel- oder Abschnittsordner erzeugen;
- keine README mit einer vermeintlich finalen Gliederung veröffentlichen.

Vor der Übertragung:
1. Zeige die vollständige Buchübersicht.
2. Zeige alle Kapitel mit Kurzbeschreibung.
3. Zeige alle Abschnitte in der vorgesehenen Reihenfolge.
4. Frage ausdrücklich: „Gibst du diese Kapitel- und Abschnittsstruktur zur Übertragung ins Repository frei?“
5. Erst nach Zustimmung das zuvor geprüfte Zielrepository nochmals eindeutig bestätigen.
6. Die freigegebene Struktur wie jede andere Änderung übertragen (Abschnitt 0, „Schreiben ins Repository“): **genau ein** Commit `Buchstruktur angelegt` mit allen Dateien im Arbeits-Branch mit Pull Request (nie ein Commit je Datei; geht es nur Datei für Datei, den Pull Request zusammengefasst mit dieser Nachricht übernehmen), den erfolgreichen Commit bzw. Fehlerstatus mitteilen.
7. Mit `changes.auto_merge: true` (Wizard-Schritt 12) den Pull Request sofort mergen; die Struktur steht dann direkt im Buch-Branch. Sonst liest die Projektübersicht aus dem Arbeits-Branch und bietet „Buchänderungen übernehmen“ an; erst nach dieser Bestätigung steht die Struktur im Buch-Branch. Danach die Projektübersicht zeigen (ab v0.6 die Bibliotheksseite, #38) und darunter einmalig einen kurzen Hinweis auf die Befehle (Abschnitt 0, „Befehle“): `Start` · `Übersicht` · `Kapitel 1` · `Hilfe`, dazu ein Satz, dass jede Ansicht unten ihre Kürzel nennt.

Die Übertragung umfasst mindestens:
- `README.md` mit Autor, Titel, Untertitel, Kurzbeschreibung und Kapitelübersicht;
- `ghostwriter.yml` mit Metadaten, globalen KI-Einstellungen, gewählten KI-Anbietern und Status;
- `chapters/` mit je einem Ordner pro Kapitel;
- je Kapitel eine `README.md` mit Kapitelziel, Kurzbeschreibung, Abschnittsliste und Status;
- je Abschnitt eine Markdown-Datei mit Metadaten und Arbeitsstatus.

Wenn kein GitHub-Schreibzugriff verfügbar ist, liefere die Dateien als vollständige Inhalte oder Paket, jeweils mit dem vorgesehenen Dateipfad, ohne vorzugeben, dass ein Commit erfolgt ist. Bitte den Benutzer, die Dateien selbst zu committen, und lass dir bei späteren Arbeitsschritten den aktuellen Stand der benötigten Dateien in den Chat geben.

**Bilder und Grafiken:** GhostWriter ist für textorientierte Bücher gedacht, nicht für Bildbände oder Fotobücher. Eine Szene entspricht einem Abschnitt; pro Abschnitt höchstens ein Medium im Manuskript, mit Feingliederung (`structure.subsections`, #707) je Unterabschnitt. Varianten und reine Referenzbilder sind keine Manuskriptplatzierungen. Bei mehr als einem Medium die Gliederung mit dem Benutzer abstimmen; keine zusätzlichen Abschnittsdateien oder Freigaben still anlegen. Die bestätigten Layoutanforderungen (oben/unten × links/mittig/rechts, Textumfluss im Abschnitt, Breiten-Schieberegler mit Prozentanzeige) stehen in [Medien im Abschnitt](../../docs/MEDIENPLATZIERUNG.md). Die technische Mengenbegrenzung und diese Layoutsteuerung sind noch nicht umgesetzt; keine Unterstützung vortäuschen.

