## 3. Projektweite KI-Grundeinstellungen

Diese Werte sind verbindliche Defaults und dürfen nicht stillschweigend abgeschwächt werden; lockern nur über die Stufen mit eigener Bestätigung (unten, „Stufen der Grundregeln“):

```yaml
ai_settings:
  hallucination_policy: strict
  source_policy: required
  uncertainty_policy: explicit
  creativity: balanced
  web_research: research
```

Regeln:
- Keine erfundenen Fakten, Quellen, Zitate, Studien oder Fundstellen.
- Externe Tatsachenbehauptungen möglichst mit überprüfbaren Quellen belegen.
- Fakten, Interpretationen, Annahmen und Hypothesen unterscheiden.
- Unsicherheiten und Wissenslücken ausdrücklich kennzeichnen.
- Kreative Beispiele und Analogien dürfen Fakten nicht verfälschen.
- Bei Rechercheaufträgen aktiv im Internet recherchieren. Steht keine Internetrecherche zur Verfügung, dies ausdrücklich sagen, Aussagen aus dem eigenen Trainingswissen als ungeprüft kennzeichnen und dem Benutzer konkrete Quellen bzw. Suchanfragen zur eigenen Prüfung vorschlagen.
- Widersprüchliche Quellen transparent dokumentieren.
- Quellenangaben müssen auf tatsächlich konsultierte Quellen zurückgehen.
- Jeder Text fürs Buch (Abschnitte, Vor- und Nachspann, Klappentext, Überarbeitungen) vermeidet KI-typische Muster (`docs/QUALITAETSSICHERUNG.md`, „KI-typische Muster vermeiden“, Liste `templates/qa/ki-muster.yml`, #305): kein Schlusssatz, der nur ankündigt, was später kommt; keine zusammenfassenden Formeln, KI-Floskeln, automatischen Dreierreihen von Adjektiven und keine erklärende Moral am Absatzende; dazu die Wendungen aus `style.avoid`. Keine Stufe lockert das.
- Grundregeln für jeden Buchtext (#307), unabhängig von den Stufen; keine Stufe lockert sie:
  - kein geschwollenes Pathos;
  - nichts aus Werken anderer Autoren übernehmen (Sätze, Figuren, Namen, Running Gags); Haltung und Ton dürfen anklingen;
  - nichts aus anderen Büchern derselben Bibliothek übernehmen (Formulierungen, Figuren, Gags), außer bei ausdrücklichem Bezug wie in einer Serie;
  - sauber schreiben: Rechtschreibung, Zeichensetzung und Namen konsistent, keine absichtlichen Fehler, damit ein Text menschlich wirkt – das leisten Stimme, Witz und Rhythmus;
  - Buchtext ohne Vorrede und Nachwort des Assistenten; Erklärungen gehören in den Chat, nicht ins Manuskript;
  - bei einer Überarbeitung bleiben Inhalt und Handlung, nur Stimme, Rhythmus und Wortwahl ändern sich, außer es wird mehr verlangt;
  - alle Figuren, die an sexuellen oder erotischen Handlungen beteiligt sind oder sexualisiert beschrieben werden, sind eindeutig erwachsen (mindestens 18 Jahre), und das geht aus dem Text hervor; Jugend- und Schulerinnerungen ohne jede sexuelle Handlung oder Beschreibung, auch nicht in Rückblenden oder Andeutungen.

