#!/usr/bin/env python3
"""Text eines NACHARBEIT-Issues (Lektorate je Abschnitt) aus dem Buchbranch eines Bandes erzeugen.

Eigenes Werkzeug der Bibliothek Portolan (kein GhostWriter-Programm), liegt unter site/ und wird
deshalb bei keinem Update überschrieben.

Ablauf eines Bandes: INITIAL (1. Lauf und Nachlauf) → NACHARBEIT (Lektorate je Abschnitt) → Veröffentlichung.
Je Abschnitt, der im Buchbranch vorhanden ist (chapters/*/sections/*.md), stehen drei Checkboxen:
Strukturlektorat, Sprachlektorat und Schlusskorrektur bestanden. Die Gesamtübersicht der Serie
(serien_gesamtuebersicht.py) zählt einen Abschnitt als nachgearbeitet, wenn alle drei abgehakt sind.

Aufruf (im Checkout von Portolan, Buchbranch vorher holen):
  git fetch origin buch/<slug>:refs/remotes/origin/buch/<slug>
  python3 site/werkzeug/nacharbeit_issue.py --branch buch/<slug> --band 3 --name Kvarner \
      --serie Adria --initial 1306 [--anlegen]
Am Ende steht der Teil „Buch (Schlusslektorat)“ mit Prüfpunkten für das ganze Buch (Bandbeschreibung).
Das Strukturlektorat je Abschnitt schließt den Prüfpunkt „Ausführlichkeit“ ein (Checkbox
„Strukturlektorat bestanden (mit Ausführlichkeit)“, Erklärung unter „So wird ein Lektorat angestoßen“).
Vorhandene Issues bekommen beides (offene Checkboxen werden umbenannt, abgehakte bleiben) mit:
  python3 site/werkzeug/nacharbeit_issue.py --nachtragen 1628 1629 … [--dry-run]
Ohne --anlegen wird nur der Text ausgegeben. Mit --anlegen legt `gh api` den Issue
„NACHARBEIT Band <N> – <Name>“ an (mit --serie-im-titel „NACHARBEIT <Serie> Band <N> – <Name>“,
passend zu den INITIAL-Issues der übrigen Serien) und gibt Nummer und Link aus.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys

REPO = 'chillyconcane/Portolan'
LEKTORAT = 'https://github.com/ploeffler/GhostWriter/blob/main/docs/LEKTORAT.md'
# Zeile 100 der Revierregeln: Lektorate, Faktenabgleich und technische Prüfung getrennt halten.
REGEL = ('https://github.com/chillyconcane/Portolan/blob/5369851b7bffd03f11e6f76d1a5163b64d3be685/'
         'site/PORTOLAN-REVIERUEBERSICHTEN.md?plain=1#L100')
# Strukturlektorat mit Prüfpunkt Ausführlichkeit (Festlegung Peter 09.12.2026).
STRUKTUR_ALT = 'Strukturlektorat bestanden'
PRUEFARTEN = ('Strukturlektorat bestanden (mit Ausführlichkeit)', 'Sprachlektorat bestanden',
              'Schlusskorrektur bestanden')
AUSF_MARKE = 'Ausführlichkeit gehört zum Strukturlektorat'
AUSF_PUNKT = (
    f'- {AUSF_MARKE} (Revierübersichten, Abschnitt 8, „Ausführlichkeit je Abschnitt“, '
    '`site/PORTOLAN-REVIERUEBERSICHTEN.md`): Ist der Abschnitt im Verhältnis zu seinem Gegenstand und zu den '
    'verfügbaren Quellen (Pub. 131/132, List of Lights, OSM, amtliche Quellen, Bandauszug) ausreichend '
    'ausgearbeitet, sind die für den Typ üblichen Inhalte da (Ansteuerung, Liegeplätze, Wetterschutz, '
    'Versorgung, Gefahren, Formalitäten), oder ist er nur eine Aufzählung? Ergebnis je Abschnitt: '
    '„ausreichend“, „strecken“ (Befund, Ergänzen ist ein eigener Schreibauftrag mit Recherche) oder „knapp, '
    'Quellen ausgeschöpft“ (hindert das Bestehen nicht). Hinweise liefert die Zeile „Ausführlichkeit '
    '(Vorprüfung)“ im Prüfbericht (`ausfuehrlichkeit.py`). Strecken heißt belegbare Angaben ergänzen, nie '
    'Fülltext. Vor dem 09.12.2026 abgehakte Strukturlektorate tragen die alte Bezeichnung und enthalten '
    'diese Prüfung noch nicht.'
)
AUSF_VOR = '- Vorhandene Automatik ist kein Lektorat:'
# Schlusslektorat für das ganze Buch (Festlegung Peter 09.12.2026): Bandbeschreibung, nicht je Abschnitt.
BUCH_KOPF = '### Buch (Schlusslektorat)'
BUCH_PUNKTE = (
    'Bandbeschreibung geprüft (`project.description` und `description_short` in `ghostwriter.yml`): '
    'ausformuliert, ohne Platzhalter und ohne interne Hinweise (Branches, Issues, PRs, Quellband, '
    'Arbeitsstand), mindestens 300 Zeichen, Fakten stimmen mit dem fertigen Buch überein '
    '(Prüfbericht der Initialisierung, Zeile „Beschreibung“, ohne Befund)',
)


def buch_teil():
    return [BUCH_KOPF] + [f'- [ ] {p}' for p in BUCH_PUNKTE]


def nachtragen(text):
    """Vorhandenen NACHARBEIT-Text auf den Stand des Skripts bringen; None, wenn nichts fehlt.

    - Teil „Buch (Schlusslektorat)“ vor der Fußzeile einsetzen
    - Punkt „Ausführlichkeit“ unter „So wird ein Lektorat angestoßen“ einsetzen
    - offene Checkboxen „Strukturlektorat bestanden“ in „… (mit Ausführlichkeit)“ umbenennen; abgehakte
      bleiben unverändert (sie wurden ohne diesen Prüfpunkt bestanden)
    """
    alt = text
    if BUCH_KOPF not in text:
        teil = '\n'.join(buch_teil())
        fuss = text.rfind('\n---\n')
        if fuss == -1:
            text = text.rstrip('\n') + '\n\n' + teil + '\n'
        else:
            text = text[:fuss].rstrip('\n') + '\n\n' + teil + '\n' + text[fuss:]
    if AUSF_MARKE not in text:
        i = text.find(AUSF_VOR)
        if i == -1:
            i = text.find('### Abschnitte')
            text = text[:i] + AUSF_PUNKT + '\n\n' + text[i:] if i != -1 else text
        else:
            text = text[:i] + AUSF_PUNKT + '\n' + text[i:]
    text = re.sub(rf'^(\s*- \[ \] ){re.escape(STRUKTUR_ALT)}[ \t]*$', rf'\g<1>{PRUEFARTEN[0]}', text, flags=re.M)
    return None if text == alt else text


def git(*args):
    res = subprocess.run(['git', *args], capture_output=True, text=True)
    if res.returncode:
        sys.exit(f'git {" ".join(args)}: {res.stderr.strip()}')
    return res.stdout


def front(text, key):
    if not text.startswith('---'):
        return ''
    m = re.search(rf'^{key}:\s*(.*)$', text.split('---', 2)[1], re.M)
    return m.group(1).strip().strip('\'"') if m else ''


def sections(ref):
    """[(Kapitelüberschrift, [(Nummer, Titel)])] in Buchreihenfolge."""
    files = [f for f in git('ls-tree', '-r', '--name-only', ref).splitlines()
             if re.match(r'chapters/[^/]+/sections/[^/]+\.md$', f)]
    secs = []
    heads = {}
    for f in files:
        text = git('show', f'{ref}:{f}')
        no, title = front(text, 'number'), front(text, 'title')
        if not re.match(r'^\d+\.\d+$', no):
            continue
        chap = f.split('/')[1]
        if chap not in heads:
            first = git('show', f'{ref}:chapters/{chap}/README.md').splitlines()
            heads[chap] = first[0].lstrip('# ').strip() if first else chap
        secs.append((tuple(int(x) for x in no.split('.')), chap, no, title))
    secs.sort()
    out = []
    for _, chap, no, title in secs:
        if not out or out[-1][0] != heads[chap]:
            out.append((heads[chap], []))
        out[-1][1].append((no, title))
    return out


def body(branch, band, name, serie, initial, chapters, today):
    n = sum(len(s) for _, s in chapters)
    first = chapters[0][1][0][0] if chapters else '1.1'
    lines = [
        f'**Stand:** {today:%d.%m.%Y} · Buchbranch `{branch}` · Serie {serie}, Band {band} · '
        f'Vorstufe: INITIAL-Issue #{initial}',
        '',
        f'**Zusammenfassung:** 0 von {n} Abschnitten haben alle drei Lektorate bestanden.',
        '',
        f'Ablauf des Bandes: INITIAL (1. Lauf und Nachlauf, #{initial}) → NACHARBEIT (dieser Issue) → '
        'Veröffentlichung. Legende: [x] bestanden, [ ] offen. Abschnittsfreigaben und Veröffentlichung '
        'nur durch Peter.',
        '',
        '### So wird ein Lektorat angestoßen',
        f'- Gezielter Prüfauftrag in einem eigenen Thread, je Prüfart und Kapitel oder Abschnitt, Titel etwa '
        f'„{name}: Strukturlektorat Kapitel 1“. Startnachricht zum Beispiel: „Band {band} {name}, Buchbranch '
        f'`{branch}`: Strukturlektorat für Kapitel 1 nach docs/LEKTORAT.md, Ergebnis im NACHARBEIT-Issue '
        f'abhaken.“ Ebenso „Sprachlektorat für Abschnitt {first}“ oder „Schlusskorrektur für Kapitel 1“. '
        'Eine „Rundumprüfung Kapitel 1“ bündelt alle drei.',
        '- Reihenfolge je Abschnitt: Struktur, dann Sprache, dann Schlusskorrektur. Ein Lektorat beginnt, wenn '
        f'der Punkt des Abschnitts im INITIAL-Issue #{initial} erledigt ist (Nachlauf eingearbeitet).',
        f'- Anleitung: [docs/LEKTORAT.md]({LEKTORAT}) (Prüfarten, Bericht, Ergebnis). Portolan-Regel: '
        f'[Revierübersichten, Abschnitt 8]({REGEL}): Strukturlektorat, Sprachlektorat, Schlusskorrektur, '
        'Faktenabgleich und technische Prüfung getrennt halten; ein technischer Erfolg bestätigt keine '
        'fachliche Richtigkeit. Der Faktenabgleich gehört in den INITIAL-Issue, nicht hierher.',
        AUSF_PUNKT,
        '- Vorhandene Automatik ist kein Lektorat: `validate` prüft nur Technik. Als Vorlauf zur '
        'Schlusskorrektur kann „Analyse im Hintergrund“ mit `language` (LanguageTool, kostenlos) für das '
        'Kapitel laufen; das Ergebnis ersetzt die Schlusskorrektur nicht.',
        '- Ein Prüfauftrag liest nur und liefert eine Diagnose. Befunde beheben ist ein eigener Schreibauftrag '
        'am Abschnitt (nie zwei schreibende Threads am selben Abschnitt); danach dieselbe Prüfart wiederholen.',
        '- Abhaken, wenn die Prüfart nach der Korrekturschleife keinen offenen Befund mehr hat; Bericht unter '
        '`editorial/` oder PR in der Zeile verlinken. Ändert sich der Text danach inhaltlich, die betroffenen '
        'Haken wieder entfernen.',
        '',
        '### Abschnitte',
    ]
    for head, secs in chapters:
        lines += ['', f'#### {head}']
        for no, title in secs:
            lines.append(f'- {no} {title}')
            lines += [f'  - [ ] {p}' for p in PRUEFARTEN]
    lines += [''] + buch_teil()
    lines += ['', '---',
              '_Abschnittsliste aus dem Buchbranch (`chapters/*/sections/*.md`), erzeugt mit '
              '`site/werkzeug/nacharbeit_issue.py`. Generated by [Claude Code](https://claude.ai/code)_']
    return '\n'.join(lines) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--repo', default=REPO)
    ap.add_argument('--nachtragen', nargs='+', type=int, metavar='ISSUE',
                    help='vorhandene NACHARBEIT-Issues nachziehen (Buch-Teil, Ausführlichkeit)')
    ap.add_argument('--dry-run', action='store_true', help='mit --nachtragen: nur anzeigen')
    ap.add_argument('--branch', help='Buchbranch, z. B. buch/test-kvarner')
    ap.add_argument('--ref', help='Git-Ref zum Lesen (Vorgabe origin/<branch>)')
    ap.add_argument('--band', type=int)
    ap.add_argument('--name')
    ap.add_argument('--serie')
    ap.add_argument('--initial', type=int, help='Nummer des INITIAL-Issues')
    ap.add_argument('--serie-im-titel', action='store_true',
                    help='Titel „NACHARBEIT <Serie> Band N – Name“ wie die INITIAL-Issues der übrigen Serien')
    ap.add_argument('--anlegen', action='store_true', help='Issue anlegen statt nur ausgeben')
    args = ap.parse_args()
    if args.nachtragen:
        for nr in args.nachtragen:
            res = subprocess.run(['gh', 'api', f'repos/{args.repo}/issues/{nr}'], capture_output=True, text=True)
            if res.returncode:
                print(f'#{nr}: nicht lesbar ({res.stderr.strip()[:120]})'); continue
            issue = json.loads(res.stdout)
            if not issue['title'].startswith('NACHARBEIT'):
                print(f'#{nr}: kein NACHARBEIT-Issue, übersprungen'); continue
            neu = nachtragen((issue.get('body') or '').replace('\r\n', '\n'))
            if neu is None:
                print(f'#{nr}: schon vorhanden'); continue
            if args.dry_run:
                print(f'#{nr}: würde ergänzt'); continue
            res = subprocess.run(['gh', 'api', '-X', 'PATCH', f'repos/{args.repo}/issues/{nr}', '--input', '-'],
                                 input=json.dumps({'body': neu}), capture_output=True, text=True)
            print(f'#{nr}: ' + ('ergänzt' if not res.returncode else f'Fehler {res.stderr.strip()[:120]}'))
        return
    for name in ('branch', 'band', 'name', 'serie', 'initial'):
        if getattr(args, name) is None:
            ap.error(f'--{name} fehlt')

    chapters = sections(args.ref or f'origin/{args.branch}')
    if not chapters:
        sys.exit('Keine Abschnitte im Buchbranch gefunden.')
    text = body(args.branch, args.band, args.name, args.serie, args.initial, chapters, dt.date.today())
    serie = f'{args.serie} ' if args.serie_im_titel else ''
    title = f'NACHARBEIT {serie}Band {args.band} – {args.name}'
    if not args.anlegen:
        print(f'# {title}\n\n{text}')
        return
    res = subprocess.run(['gh', 'api', '-X', 'POST', f'repos/{args.repo}/issues', '--input', '-'],
                         input=json.dumps({'title': title, 'body': text}), capture_output=True, text=True)
    if res.returncode:
        sys.exit(f'gh api: {res.stderr.strip()}')
    issue = json.loads(res.stdout)
    print(issue['number'], issue['html_url'])


if __name__ == '__main__':
    main()
