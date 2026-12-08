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
PRUEFARTEN = ('Strukturlektorat bestanden', 'Sprachlektorat bestanden', 'Schlusskorrektur bestanden')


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
    lines += ['', '---',
              '_Abschnittsliste aus dem Buchbranch (`chapters/*/sections/*.md`), erzeugt mit '
              '`site/werkzeug/nacharbeit_issue.py`. Generated by [Claude Code](https://claude.ai/code)_']
    return '\n'.join(lines) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--repo', default=REPO)
    ap.add_argument('--branch', required=True, help='Buchbranch, z. B. buch/test-kvarner')
    ap.add_argument('--ref', help='Git-Ref zum Lesen (Vorgabe origin/<branch>)')
    ap.add_argument('--band', required=True, type=int)
    ap.add_argument('--name', required=True)
    ap.add_argument('--serie', required=True)
    ap.add_argument('--initial', required=True, type=int, help='Nummer des INITIAL-Issues')
    ap.add_argument('--serie-im-titel', action='store_true',
                    help='Titel „NACHARBEIT <Serie> Band N – Name“ wie die INITIAL-Issues der übrigen Serien')
    ap.add_argument('--anlegen', action='store_true', help='Issue anlegen statt nur ausgeben')
    args = ap.parse_args()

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
