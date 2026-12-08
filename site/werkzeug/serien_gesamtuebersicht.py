#!/usr/bin/env python3
"""Gesamt-Issues der Serien („INITIAL <Serie> – Gesamtübersicht“) aus ihren Band-Issues nachziehen.

Eigenes Werkzeug der Bibliothek Portolan (kein GhostWriter-Programm): liegt unter site/, damit
ein Update es nie überschreibt; gestartet von .github/workflows/own-serien-gesamtuebersicht.yml.
Welche Serie welchen Gesamt-Issue und welche Band-Issues hat, steht in
site/werkzeug/serien-gesamtuebersicht.json (Adria zuerst; Archiv bekommt keinen).

Gezählt wird aus den Checkboxen, nicht aus der Zeile „Zusammenfassung“ der Band-Issues:
- Abschnitt „### Abschnitte“, Zeilen der obersten Ebene:
  - „- [x] 34 Abschnitte abgeschlossen (…): 1.1, 1.2, …“ zählt die aufgezählten Nummern
    (ohne Aufzählung die Zahl am Anfang),
  - jede andere abgehakte Zeile zählt 1 abgeschlossen, jede offene Zeile 1 offen.
- Initialisiert: offene Zeile „Initialisierungs-PR … anlegen“ unter „### Initialisierung“ → nein,
  abgehakte → ja; fehlt sie, entscheidet „nicht initialisiert“ in der Zusammenfassung.
  Pausiert: offene Zeile „Pause aufheben“; fehlt sie, „pausiert“ in der Zusammenfassung.
- Ein Band ist im Gesamt-Issue abgehakt, wenn sein Issue geschlossen ist oder keine offene
  Checkbox mehr hat.
Weicht die Zusammenfassung eines Band-Issues von der Zählung ab, nennt der Gesamt-Issue das.

Der erzeugte Teil steht zwischen <!-- auto:start --> und <!-- auto:end -->; Text außerhalb
bleibt erhalten. Geschrieben wird nur, wenn sich mehr als die Zeile „Stand“ ändert.

Aufruf: python site/werkzeug/serien_gesamtuebersicht.py [--repo owner/name] [--serie ID] [--issue N] [--dry-run]
  ohne --serie/--issue alle Serien; --issue N nur die Serie, zu der Issue N als Band gehört.
Braucht die GitHub-CLI `gh` mit Token (in Actions: GH_TOKEN=${{ github.token }}).
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = 'chillyconcane/Portolan'
CONFIG = Path(__file__).with_name('serien-gesamtuebersicht.json')
START, END = '<!-- auto:start -->', '<!-- auto:end -->'
OBSOLETE = 'Die Zahlen müssen bei jeder Änderung eines Band-Issues hier nachgezogen werden.'

BOX = re.compile(r'^- \[([ xX])\] (.*)$')
SUM = re.compile(r'(\d+) von (\d+) Abschnitten abgeschlossen')
MANY = re.compile(r'^(\d+) Abschnitte? abgeschlossen')
SECTION_NO = re.compile(r'\b\d+\.\d+\b')


def gh(*args, data=None):
    res = subprocess.run(['gh', 'api', *args], input=data, capture_output=True, text=True)
    if res.returncode:
        sys.exit(f'gh api {" ".join(args)}: {res.stderr.strip()}')
    return json.loads(res.stdout) if res.stdout.strip() else None


def sections(body):
    """{Überschrift: Text} der ###-Abschnitte."""
    out = {}
    for part in re.split(r'^### ', body or '', flags=re.M)[1:]:
        head, _, rest = part.partition('\n')
        out[head.strip()] = rest
    return out


def top_boxes(text):
    """[(abgehakt, Text)] der Checkboxen der obersten Ebene."""
    return [(m.group(1) != ' ', m.group(2)) for line in (text or '').splitlines()
            if (m := BOX.match(line))]


def count_sections(text):
    done = open_ = 0
    for checked, label in top_boxes(text):
        m = MANY.match(label)
        if m:
            listed = SECTION_NO.findall(label.rpartition(':')[2]) if ':' in label else []
            n = len(listed) or int(m.group(1))
        else:
            n = 1
        if checked:
            done += n
        else:
            open_ += n
    return done, open_


def summary_line(body):
    for line in (body or '').splitlines():
        if line.startswith('**Zusammenfassung:**'):
            return line
    return ''


def band_info(issue):
    body = issue.get('body') or ''
    m = re.search(r'Band (\d+)\s*[–-]\s*(.+)$', issue['title'])
    no, name = (int(m.group(1)), m.group(2).strip()) if m else (None, issue['title'])
    secs = sections(body)
    done, open_ = count_sections(secs.get('Abschnitte', ''))
    summ = summary_line(body)
    init_boxes = top_boxes(secs.get('Initialisierung', ''))

    init = None
    for checked, label in init_boxes:
        if label.startswith('Initialisierungs-PR') and 'anlegen' in label:
            init = checked
    if init is None:
        init = 'nicht initialisiert' not in summ.lower()
    paused = None
    for checked, label in init_boxes:
        if label.startswith('Pause aufheben'):
            paused = not checked
    if paused is None:
        paused = 'pausiert' in summ.lower()

    sm = SUM.search(summ)
    mismatch = bool(sm) and (int(sm.group(1)), int(sm.group(2))) != (done, done + open_)
    complete = issue.get('state') == 'closed' or '- [ ]' not in body
    return {'no': no, 'name': name, 'issue': issue['number'], 'done': done, 'total': done + open_,
            'init': init, 'paused': paused, 'complete': complete,
            'summary': (int(sm.group(1)), int(sm.group(2))) if sm else None, 'mismatch': mismatch}


def init_text(b):
    return ('ja' if b['init'] else 'nein') + (', pausiert' if b['paused'] else '')


def render(title, bands, now):
    done = sum(b['done'] for b in bands)
    total = sum(b['total'] for b in bands)
    inits = sum(1 for b in bands if b['init'])
    nos = sorted(b['issue'] for b in bands)
    refs = (f'#{nos[0]} bis #{nos[-1]}' if nos == list(range(nos[0], nos[-1] + 1))
            else ', '.join(f'#{n}' for n in nos))
    lines = [
        START,
        f'**Stand:** {now:%d.%m.%Y, %H:%M} Uhr · Serie {title} · automatisch aus den Checkboxen der '
        f'Band-Issues {refs} gezählt.',
        '',
        f'**Gesamt: {done} von {total} Abschnitten abgeschlossen ({total - done} offen) · '
        f'{inits} von {len(bands)} Bänden initialisiert.**',
        '',
        'Ein Band wird hier erst abgehakt, wenn sein Band-Issue komplett erledigt ist. '
        'Abschließen und Freigaben nur durch Peter.',
        '',
        '| Band | Name | Abschnitte abgeschlossen | Initialisiert | Band-Issue |',
        '|---|---|---|---|---|',
    ]
    for b in bands:
        lines.append(f"| {b['no']} | {b['name']} | {b['done']} von {b['total']} | {init_text(b)} | #{b['issue']} |")
    lines += ['', '### Bände']
    for b in bands:
        extra = '' if b['init'] else ', nicht initialisiert'
        extra += ', pausiert' if b['paused'] else ''
        box = 'x' if b['complete'] else ' '
        lines.append(f"- [{box}] Band {b['no']} – {b['name']} ({b['done']} von {b['total']}{extra}) #{b['issue']}")
    off = [b for b in bands if b['mismatch']]
    if off:
        lines += ['', 'Zusammenfassung im Band-Issue weicht von den Checkboxen ab (gezählt wird nach Checkboxen):']
        lines += [f"- Band {b['no']} (#{b['issue']}): Zusammenfassung {b['summary'][0]} von {b['summary'][1]}, "
                  f"Checkboxen {b['done']} von {b['total']}" for b in off]
    lines.append(END)
    return '\n'.join(lines)


def merge(old, auto):
    """Erzeugten Teil einsetzen; Text außerhalb der Marken bleibt."""
    if START in old and END in old:
        head, _, rest = old.partition(START)
        _, _, tail = rest.partition(END)
        return head + auto + tail
    # Erster Lauf: von Hand geschriebene Hinweise übernehmen, alles andere ersetzt der Automat.
    notes = [line.replace(OBSOLETE, '').rstrip() for line in old.splitlines() if line.startswith('Hinweis:')]
    footer = '\n\n---\n_Automatisch aktualisiert von `.github/workflows/own-serien-gesamtuebersicht.yml`._\n'
    return auto + ('\n\n' + '\n'.join(notes) if notes else '') + footer


def strip_stand(text):
    return re.sub(r'^\*\*Stand:\*\*.*$', '', text, flags=re.M)


def update(repo, serie, now, dry_run):
    total_no = serie['gesamt']
    bands = [band_info(gh(f'repos/{repo}/issues/{n}')) for n in serie['baende']]
    bands.sort(key=lambda b: (b['no'] is None, b['no'] or 0))
    old = (gh(f'repos/{repo}/issues/{total_no}').get('body') or '').replace('\r\n', '\n')
    new = merge(old, render(serie['titel'], bands, now))
    if dry_run:
        print(f'===== {serie["titel"]} → #{total_no}\n{new}')
        return
    if strip_stand(new) == strip_stand(old):
        print(f'{serie["titel"]}: #{total_no} ist aktuell, nichts zu tun.')
        return
    gh('-X', 'PATCH', f'repos/{repo}/issues/{total_no}', '--input', '-', data=json.dumps({'body': new}))
    print(f'{serie["titel"]}: #{total_no} aktualisiert, {sum(b["done"] for b in bands)} von '
          f'{sum(b["total"] for b in bands)} Abschnitten.')


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--repo', default=REPO)
    ap.add_argument('--config', default=str(CONFIG))
    ap.add_argument('--serie', help='nur diese Serie (ID oder Titel)')
    ap.add_argument('--issue', type=int, help='nur die Serie, zu der dieses Band-Issue gehört')
    ap.add_argument('--dry-run', action='store_true', help='nur ausgeben, nicht schreiben')
    args = ap.parse_args()

    series = json.loads(Path(args.config).read_text(encoding='utf-8'))['serien']
    if args.serie:
        series = [s for s in series if args.serie in (s['id'], s['titel'])]
    if args.issue:
        series = [s for s in series if args.issue in s['baende']]
    if not series:
        print('Keine passende Serie, nichts zu tun.')
        return
    try:
        from zoneinfo import ZoneInfo
        now = dt.datetime.now(ZoneInfo('Europe/Vienna'))
    except Exception:
        now = dt.datetime.now()
    for serie in series:
        update(args.repo, serie, now, args.dry_run)


if __name__ == '__main__':
    main()
