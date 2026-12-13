#!/usr/bin/env python3
"""Zeitgesteuerter Automatiklauf für Portolan: nächste Schritte bestimmen, PRs prüfen und mergen.

Eigenes Werkzeug der Bibliothek Portolan (kein GhostWriter-Programm); liegt unter site/, damit ein
Update es nie überschreibt. Aufgerufen vom gleichbleibenden Prompt site/automatisierung/openhands-lauf.md.

Der Stand wird bei JEDEM Aufruf neu aus GitHub ermittelt, nie aus einer gespeicherten Liste:
INITIAL- und NACHARBEIT-Issues (Checkboxen), ihre Kommentare (CLAIM/FERTIG/FREI/AUTO-FEHLER) und
offene Pull Requests. Welche Issues zu welcher Serie gehören, steht in
site/werkzeug/serien-gesamtuebersicht.json (Archiv ist dort nicht enthalten und bleibt außen vor).

Ein Schritt = ein Band, der um genau eine Stufe weiterkommt. Je Band höchstens ein Schritt je Lauf.
Stufen je Band, die erste passende gilt:
  fortsetzen      eigener CLAIM (Name „openhands“) ohne FERTIG/FREI: denselben Schritt zu Ende führen
  mergen          offener Automatik-PR (Head ghostwriter/auto/…): validate abwarten, grün → mergen
  korrektur       LEKTORAT-FERTIG mit Befunden ohne späteres KORREKTUR-FERTIG: Befunde beheben
  lektorat        NACHARBEIT-Issue hat offene Prüfungen an freigegebenen Abschnitten: ein Kapitel, eine Prüfart
  nachlauf        offene, automatisch bearbeitbare Punkte unter „### Nachlauf“ (höchstens 3 je Schritt)
  initialisierung Band nicht initialisiert, Vorbereitung fertig (INIT-VOR-FERTIG): 1. Lauf
  vorbereitung    Band nicht initialisiert, ohne INIT-VOR-FERTIG
Nicht automatisch (nur Bericht): pausiert, gesperrt (2 AUTO-FEHLER ohne späteren Erfolg), fremder
CLAIM jünger als 48 h, roter Automatik-PR, „wartet auf Peter“ (Abschnitte schließen, Auflage).

Reihenfolge: zuerst die Stufen nahe an der Auflage (fortsetzen, mergen, korrektur, lektorat,
nachlauf, initialisierung, vorbereitung), innerhalb einer Stufe Serienfolge der Konfiguration und
Bandfolge. So kommen fast fertige Bände zuerst zur Auflagenreife.

Aufrufe:
  python3 site/automatisierung/automatik.py plan [--max 40] [--json]
  python3 site/automatisierung/automatik.py merge <PR> [--warten 1800]
  python3 site/automatisierung/automatik.py protokoll <datei>     # Laufbericht als Kommentar
Token: GITHUB_TOKEN oder GH_TOKEN (REST); ohne Token über die GitHub-CLI `gh api`.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = os.environ.get('PORTOLAN_REPO', 'chillyconcane/Portolan')
HERE = Path(__file__).resolve().parent
CONFIG = HERE.parent / 'werkzeug' / 'serien-gesamtuebersicht.json'
NAME = 'openhands'                       # Name in CLAIM-Kommentaren dieses Automaten
AUTO_HEAD = 'ghostwriter/auto/'          # Head-Branches der Automatik-PRs
PROTOKOLL_TITEL = 'AUTOMATIK – OpenHands-Läufe (Protokoll)'
VALIDATE_PATH = '.github/workflows/validate.yml'
FREMD_CLAIM_STUNDEN = 48
SPERRE_NACH_FEHLERN = 2
NACHLAUF_JE_SCHRITT = 3
ZURUECKGESTELLT = 'Automatik: zurückgestellt'   # Marker an Nachlauf-Zeilen, die nur im Browser gehen
VERBOTEN = (re.compile(r'(^|/)approvals\.ya?ml$'), re.compile(r'^\.github/'), re.compile(r'^scripts/'),
            re.compile(r'^templates/'), re.compile(r'^ghostwriter-manifest\.yml$'), re.compile(r'^schemas/'))

STUFEN = ['fortsetzen', 'mergen', 'korrektur', 'lektorat', 'nachlauf', 'initialisierung', 'vorbereitung']
ROLLE = {
    'vorbereitung': 'INIT-VORBEREITUNG.md',
    'initialisierung': 'INITIALISIERUNG.md',
    'nachlauf': 'NACHLAUF.md',
    'lektorat': 'LEKTORAT.md',
    'korrektur': 'site/automatisierung/KORREKTUR.md',
    'mergen': 'site/automatisierung/openhands-lauf.md',
}
PRAEFIX = {'vorbereitung': 'INIT-VOR', 'initialisierung': 'INIT', 'nachlauf': 'NACHLAUF',
           'lektorat': 'LEKTORAT', 'korrektur': 'KORREKTUR'}
ARTEN = ['struktur', 'sprache', 'schluss']

BOX = re.compile(r'^- \[([ xX])\] (.*)$')
NUM = re.compile(r'\b(\d+\.\d+)\b')
NA_SECTION = re.compile(r'^- (\d+\.\d+)\b\s*(.*)$')
NA_BOX = re.compile(r'^\s+- \[([ xX])\] ')
MARKE = re.compile(r'^\s*`?([A-Z][A-Z-]*?)-(CLAIM|FERTIG|FREI|FEHLER):\s*([^|`\s]+)\s*(?:\|\s*([^`]*))?', re.M)
BRANCH = re.compile(r'Buchbranch `(buch/[^`]+)`')


# ---------------------------------------------------------------- GitHub

def api(path, method='GET', data=None):
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if token and not os.environ.get('AUTOMATIK_NUR_GH'):
        req = urllib.request.Request(
            f'https://api.github.com/{path.lstrip("/")}', method=method,
            data=json.dumps(data).encode() if data is not None else None,
            headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                     'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'portolan-automatik'})
        try:
            with urllib.request.urlopen(req, timeout=60) as res:
                body = res.read()
        except urllib.error.HTTPError as e:
            raise SystemExit(f'GitHub {method} {path}: {e.code} {e.read()[:300]!r}')
        return json.loads(body) if body.strip() else None
    args = ['gh', 'api', '-X', method, path]
    if data is not None:
        args += ['--input', '-']
    res = subprocess.run(args, input=json.dumps(data) if data is not None else None,
                         capture_output=True, text=True)
    if res.returncode:
        raise SystemExit(f'gh api {method} {path}: {res.stderr.strip()}')
    return json.loads(res.stdout) if res.stdout.strip() else None


def graphql(query, variables):
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if not token:
        raise SystemExit('GraphQL braucht GITHUB_TOKEN')
    req = urllib.request.Request('https://api.github.com/graphql', method='POST',
                                 data=json.dumps({'query': query, 'variables': variables}).encode(),
                                 headers={'Authorization': f'Bearer {token}', 'User-Agent': 'portolan-automatik'})
    with urllib.request.urlopen(req, timeout=60) as res:
        out = json.loads(res.read())
    if out.get('errors'):
        raise SystemExit(f'GraphQL: {out["errors"]}')
    return out.get('data')


def alle(path):
    out, page = [], 1
    sep = '&' if '?' in path else '?'
    while True:
        chunk = api(f'{path}{sep}per_page=100&page={page}') or []
        out += chunk
        if len(chunk) < 100:
            return out
        page += 1


def kommentare(issue):
    return alle(f'repos/{REPO}/issues/{issue["number"]}/comments') if issue.get('comments') else []


# ---------------------------------------------------------------- Auswertung der Issues

def abschnitte(body):
    out = {}
    for part in re.split(r'^### ', (body or '').replace('\r\n', '\n'), flags=re.M)[1:]:
        head, _, rest = part.partition('\n')
        out[head.strip()] = rest
    return out


def boxen(text):
    return [(m.group(1) != ' ', m.group(2)) for line in (text or '').splitlines() if (m := BOX.match(line))]


def initial_info(issue):
    """Stand eines INITIAL-Issues, gleiche Regeln wie serien_gesamtuebersicht.py."""
    body = issue.get('body') or ''
    secs = abschnitte(body)
    summ = next((l for l in body.splitlines() if l.startswith('**Zusammenfassung:**')), '')
    init = None
    paused = None
    for checked, label in boxen(secs.get('Initialisierung', '')):
        if label.startswith('Initialisierungs-PR') and 'anlegen' in label:
            init = checked
        if label.startswith('Pause aufheben'):
            paused = not checked
    if init is None:
        init = 'nicht initialisiert' not in summ.lower()
    if paused is None:
        paused = 'pausiert' in summ.lower()
    fertig, blockiert, offen = set(), set(), set()
    for checked, label in boxen(secs.get('Abschnitte', '')):
        nums = NUM.findall(label.split(' – ')[0] if not checked else label)
        if checked:
            fertig.update(nums)
        else:
            (blockiert if 'blockierend' in label else offen).update(nums[:1])
    nachlauf = [label for checked, label in boxen(secs.get('Nachlauf', '')) if not checked]
    auto_nachlauf = [l for l in nachlauf if ZURUECKGESTELLT not in l]
    m = re.search(r'Band (\d+)\s*[–-]\s*(.+)$', issue['title'])
    b = BRANCH.search(body)
    return {'issue': issue['number'], 'titel': issue['title'], 'band': int(m.group(1)) if m else None,
            'name': m.group(2).strip() if m else issue['title'], 'branch': b.group(1) if b else None,
            'init': init, 'paused': paused, 'state': issue.get('state'), 'fertig': fertig,
            'blockiert': blockiert, 'offen': offen, 'nachlauf_offen': len(nachlauf),
            'nachlauf_auto': auto_nachlauf, 'nachlauf_vorhanden': 'Nachlauf' in secs,
            'abschnitte_offen': len(blockiert) + len(offen)}


def nacharbeit_info(issue):
    body = (issue.get('body') or '').replace('\r\n', '\n')
    out, cur = {}, None
    for line in abschnitte(body).get('Abschnitte', '').splitlines():
        if (m := NA_SECTION.match(line)):
            cur = m.group(1)
            out[cur] = {'titel': m.group(2).strip(), 'boxen': []}
        elif cur and (m := NA_BOX.match(line)):
            out[cur]['boxen'].append(m.group(1) != ' ')
    return {'issue': issue['number'], 'state': issue.get('state'), 'abschnitte': out}


def marken(comments):
    """[(zeit, präfix, art, id, rest, autor)] aus den Kommentaren, älteste zuerst."""
    out = []
    for c in comments:
        for m in MARKE.finditer(c.get('body') or ''):
            out.append((c['created_at'], m.group(1), m.group(2), m.group(3), (m.group(4) or '').strip(),
                        (c.get('user') or {}).get('login', '')))
    return sorted(out)


def offene_claims(mk):
    """{(präfix, id): (zeit, name)} für CLAIMs ohne späteres FERTIG/FREI derselben ID."""
    offen = {}
    for zeit, pre, art, ident, rest, _ in mk:
        key = (pre, ident)
        if art == 'CLAIM':
            offen[key] = (zeit, rest.split('|')[0].strip().lower())
        elif art in ('FERTIG', 'FREI'):
            offen.pop(key, None)
    return offen


def fehlerserie(mk):
    """AUTO-FEHLER des Bandes (INITIAL- und NACHARBEIT-Issue) seit dem letzten FERTIG."""
    n = 0
    for _, pre, art, *_ in mk:
        if pre == 'AUTO' and art == 'FEHLER':
            n += 1
        elif art == 'FERTIG':
            n = 0
    return n


def offene_korrektur(mk):
    """LEKTORAT-FERTIG mit Befunden (>0) ohne späteres KORREKTUR-FERTIG derselben ID."""
    offen = {}
    for _, pre, art, ident, rest, _ in mk:
        if pre == 'LEKTORAT' and art == 'FERTIG':
            teile = [t.strip() for t in rest.split('|')]
            befunde = teile[1] if len(teile) > 1 else ''
            m = re.match(r'(\d+)', befunde)
            if m and int(m.group(1)) > 0:
                offen[ident] = {'art': teile[0] if teile else '', 'befunde': befunde,
                                'bericht': teile[2] if len(teile) > 2 else ''}
            else:
                offen.pop(ident, None)
        elif pre == 'KORREKTUR' and art == 'FERTIG':
            offen.pop(ident.replace('korrektur-', 'lektorat-', 1), None)
    return offen


def lektorat_auftrag(ini, na):
    """Erstes Kapitel mit offener Prüfung an freigegebenen Abschnitten; eine Prüfart."""
    if not na:
        return None
    frei_alle = ini['init'] and not ini['nachlauf_auto']
    kapitel = {}
    for num, a in na['abschnitte'].items():
        if len(a['boxen']) < 3 or all(a['boxen']):
            continue
        if num in ini['fertig'] or (frei_alle and num not in ini['blockiert']):
            art = a['boxen'].index(False)
            kapitel.setdefault(int(num.split('.')[0]), []).append((num, art))
    if not kapitel:
        return None
    kap = min(kapitel)
    art = min(a for _, a in kapitel[kap])
    nums = sorted((n for n, a in kapitel[kap] if a == art), key=lambda s: tuple(map(int, s.split('.'))))
    return {'kapitel': kap, 'art': ARTEN[art], 'abschnitte': nums}


# ---------------------------------------------------------------- Plan

def jetzt():
    return dt.datetime.now(dt.timezone.utc)


def alter_stunden(zeit):
    return (jetzt() - dt.datetime.fromisoformat(zeit.replace('Z', '+00:00'))).total_seconds() / 3600


def band_schritt(serie, ini, na, mk, prs):
    """(stufe, details) oder (None, grund) für einen Band."""
    slug = (ini['branch'] or '').removeprefix('buch/')
    if ini['state'] == 'closed':
        return None, 'INITIAL-Issue geschlossen'
    if ini['paused']:
        return None, 'pausiert'
    if not ini['branch']:
        return None, 'kein Buchbranch im INITIAL-Issue'
    if fehlerserie(mk) >= SPERRE_NACH_FEHLERN:
        return None, f'gesperrt nach {SPERRE_NACH_FEHLERN} AUTO-FEHLER (Peter: AUTO-FERTIG-Kommentar hebt auf)'
    claims = offene_claims(mk)
    for (pre, ident), (zeit, name) in claims.items():
        if name == NAME:
            stufe = next((s for s, p in PRAEFIX.items() if p == pre), None)
            if stufe:
                return 'fortsetzen', {'rolle_von': stufe, 'id': ident, 'seit': zeit}
    for (pre, ident), (zeit, name) in claims.items():
        if alter_stunden(zeit) < FREMD_CLAIM_STUNDEN:
            return None, f'in Arbeit bei {name} ({pre}-CLAIM {ident})'
    eigene = [p for p in prs if p['base']['ref'] == ini['branch'] and p['head']['ref'].startswith(AUTO_HEAD)]
    rot = [p['number'] for p in eigene if p.get('_validate') not in (None, 'success')]
    if rot:
        return None, 'wartet auf Peter: Automatik-PR ' + ', '.join(f'#{n}' for n in rot) + ' mit rotem validate'
    if eigene:
        return 'mergen', {'prs': [p['number'] for p in eigene]}
    fremde = [p['number'] for p in prs if p['base']['ref'] == ini['branch']
              and not p['head']['ref'].startswith(AUTO_HEAD)]
    basis = {'fremde_prs': fremde, 'slug': slug}
    korr = offene_korrektur(mk)
    if korr:
        ident, d = next(iter(korr.items()))
        return 'korrektur', {**basis, 'id': ident.replace('lektorat-', 'korrektur-', 1), 'lektorat_id': ident, **d}
    la = lektorat_auftrag(ini, na)
    if la:
        ident = f'lektorat-{na["issue"]}-kap-{la["kapitel"]:02d}-{la["art"]}'
        return 'lektorat', {**basis, 'id': ident, **la}
    if ini['init'] and ini['nachlauf_auto']:
        return 'nachlauf', {**basis, 'id': f'nachlauf-{ini["issue"]}',
                            'punkte': [p[:160] for p in ini['nachlauf_auto'][:NACHLAUF_JE_SCHRITT]]}
    if not ini['init']:
        vor_fertig = any(pre == 'INIT-VOR' and art == 'FERTIG' for _, pre, art, *_ in mk)
        if vor_fertig:
            return 'initialisierung', {**basis, 'id': f'initial-{ini["issue"]}'}
        return 'vorbereitung', {**basis, 'id': f'initial-{ini["issue"]}'}
    gruende = []
    if ini['abschnitte_offen']:
        gruende.append(f'{ini["abschnitte_offen"]} Abschnitte im INITIAL-Issue offen')
    if ini['nachlauf_offen']:
        gruende.append(f'{ini["nachlauf_offen"]} Nachlauf-Punkte nur im Browser')
    if na is None:
        gruende.append('kein NACHARBEIT-Issue')
    return None, 'wartet auf Peter: ' + ('; '.join(gruende) or 'Abschnitte schließen, Auflage erzeugen')


def plan(maximum, ohne=()):
    cfg = json.loads(CONFIG.read_text(encoding='utf-8'))['serien']
    prs = alle(f'repos/{REPO}/pulls?state=open')
    for p in prs:
        if p['head']['ref'].startswith(AUTO_HEAD):
            status, ergebnis = validate_status(p['head']['sha'])
            p['_validate'] = ergebnis if status == 'completed' else None
    kandidaten, nicht = [], []
    for s_idx, serie in enumerate(cfg):
        nas = serie.get('nacharbeit', [])
        for b_idx, nr in enumerate(serie['baende']):
            issue = api(f'repos/{REPO}/issues/{nr}')
            ini = initial_info(issue)
            mk = marken(kommentare(issue))
            na = None
            na_nr = nas[b_idx] if b_idx < len(nas) else 0
            if na_nr:
                na_issue = api(f'repos/{REPO}/issues/{na_nr}')
                na = nacharbeit_info(na_issue)
                mk = sorted(mk + marken(kommentare(na_issue)))
            stufe, d = band_schritt(serie, ini, na, mk, prs)
            eintrag = {'serie': serie['titel'], 'band': ini['band'], 'name': ini['name'],
                       'initial': nr, 'nacharbeit': na_nr or None, 'buchbranch': ini['branch']}
            if stufe and (stufe in ohne or (stufe == 'fortsetzen' and d['rolle_von'] in ohne)):
                nicht.append({**eintrag, 'grund': f'Stufe {stufe} in diesem Lauf ausgeschlossen'})
            elif stufe:
                kandidaten.append(((STUFEN.index(stufe), s_idx, b_idx), {**eintrag, 'stufe': stufe, **d}))
            else:
                nicht.append({**eintrag, 'grund': d})
    kandidaten.sort(key=lambda k: k[0])
    schritte = []
    for i, (_, k) in enumerate(kandidaten[:maximum], 1):
        stufe = k['stufe'] if k['stufe'] != 'fortsetzen' else k['rolle_von']
        k['nr'] = i
        k['rolle'] = ROLLE.get(stufe)
        if k.get('slug'):
            k['arbeitsbranch'] = f'{AUTO_HEAD}{k["slug"]}/{k["id"]}'
        schritte.append(k)
    return {'erstellt': jetzt().isoformat(timespec='seconds'), 'repo': REPO, 'max': maximum,
            'schritte': schritte, 'weitere_kandidaten': max(0, len(kandidaten) - maximum),
            'nicht_automatisch': nicht}


def plan_text(p):
    z = [f'# Automatik-Plan {p["erstellt"]}', '',
         f'{len(p["schritte"])} Schritte (höchstens {p["max"]}), danach noch {p["weitere_kandidaten"]} Kandidaten.', '']
    for s in p['schritte']:
        extra = ''
        if s['stufe'] == 'lektorat':
            extra = f' · Kapitel {s["kapitel"]} {s["art"]}: {", ".join(s["abschnitte"])}'
        elif s['stufe'] == 'mergen':
            extra = ' · PR ' + ', '.join(f'#{n}' for n in s['prs'])
        elif s['stufe'] == 'nachlauf':
            extra = f' · {len(s["punkte"])} Punkte'
        elif s['stufe'] == 'fortsetzen':
            extra = f' · {s["rolle_von"]} {s["id"]}'
        z.append(f'{s["nr"]:>2}. {s["stufe"]:<15} {s["serie"]} Band {s["band"]} – {s["name"]} '
                 f'(#{s["initial"]}){extra}')
    z += ['', '## Nicht automatisch', '']
    for n in p['nicht_automatisch']:
        z.append(f'- {n["serie"]} Band {n["band"]} – {n["name"]} (#{n["initial"]}): {n["grund"]}')
    return '\n'.join(z)


# ---------------------------------------------------------------- Mergen

def validate_status(sha):
    """(status, conclusion) des jüngsten validate-Laufs eines PR-Kopfs, sonst (None, None)."""
    runs = api(f'repos/{REPO}/actions/runs?head_sha={sha}&per_page=50').get('workflow_runs', [])
    runs = [r for r in runs if r.get('path', '').startswith(VALIDATE_PATH) and r.get('event') == 'pull_request']
    if not runs:
        return None, None
    r = max(runs, key=lambda r: r['created_at'])
    return r['status'], r.get('conclusion')


def merge(pr_nr, warten):
    pr = api(f'repos/{REPO}/pulls/{pr_nr}')
    base, head = pr['base']['ref'], pr['head']['ref']
    if pr['state'] != 'open':
        return f'PR #{pr_nr}: nicht offen ({pr["state"]}), nichts zu tun.', 0
    if not base.startswith('buch/'):
        return f'PR #{pr_nr}: Ziel {base} ist kein Buchbranch, nicht gemergt.', 2
    if not head.startswith(AUTO_HEAD):
        return f'PR #{pr_nr}: kein Automatik-PR ({head}), nicht gemergt.', 2
    dateien = [f['filename'] for f in alle(f'repos/{REPO}/pulls/{pr_nr}/files')]
    verboten = [f for f in dateien if any(r.search(f) for r in VERBOTEN)]
    if verboten:
        return f'PR #{pr_nr}: ändert geschützte Dateien ({", ".join(verboten[:5])}), nicht gemergt.', 2
    sha = pr['head']['sha']
    ende = time.time() + warten
    ergebnis = None
    while True:
        status, ergebnis = validate_status(sha)
        if status == 'completed':
            break
        if time.time() > ende:
            return f'PR #{pr_nr}: validate nach {warten // 60} min nicht fertig, PR bleibt offen.', 1
        time.sleep(30)
    if ergebnis != 'success':
        return f'PR #{pr_nr}: validate {ergebnis}, PR bleibt offen.', 1
    if pr.get('draft'):
        try:
            graphql('mutation($id:ID!){markPullRequestReadyForReview(input:{pullRequestId:$id}){clientMutationId}}',
                    {'id': pr['node_id']})
        except SystemExit:
            pass
        if api(f'repos/{REPO}/pulls/{pr_nr}').get('draft'):
            return (f'PR #{pr_nr}: validate grün, aber noch Entwurf und nicht auf „bereit“ zu setzen; '
                    'PR bleibt offen. Automatik-PRs nicht als Entwurf anlegen.'), 1
    res = api(f'repos/{REPO}/pulls/{pr_nr}/merge', method='PUT',
              data={'merge_method': 'merge', 'sha': sha,
                    'commit_title': f'Merge #{pr_nr} (Automatik, validate grün)'})
    if not (res or {}).get('merged'):
        return f'PR #{pr_nr}: Merge abgelehnt: {res}', 1
    return f'PR #{pr_nr}: validate grün, gemergt in {base}.', 0


# ---------------------------------------------------------------- Protokoll

def protokoll(datei):
    text = Path(datei).read_text(encoding='utf-8')
    suche = api(f'search/issues?q={urllib.parse.quote(PROTOKOLL_TITEL)}+repo:{REPO}+is:issue+in:title')
    treffer = [i for i in (suche or {}).get('items', []) if i['title'] == PROTOKOLL_TITEL]
    if treffer:
        nr = min(i['number'] for i in treffer)
    else:
        nr = api(f'repos/{REPO}/issues', method='POST', data={
            'title': PROTOKOLL_TITEL,
            'body': 'Je Lauf des zeitgesteuerten Automaten (`site/automatisierung/openhands-lauf.md`) ein '
                    'Kommentar mit Plan, Ergebnis je Schritt und offenen PRs. Nicht schließen.'})['number']
    api(f'repos/{REPO}/issues/{nr}/comments', method='POST', data={'body': text})
    return nr


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('plan', help='nächste Schritte aus dem aktuellen Stand bestimmen')
    p.add_argument('--max', type=int, default=40)
    p.add_argument('--json', action='store_true')
    p.add_argument('--ohne', default='', help='Stufen auslassen, kommagetrennt (z. B. vorbereitung,initialisierung)')
    m = sub.add_parser('merge', help='Automatik-PR prüfen und bei grünem validate mergen')
    m.add_argument('pr', type=int)
    m.add_argument('--warten', type=int, default=1800, help='Sekunden auf validate warten')
    k = sub.add_parser('protokoll', help='Laufbericht als Kommentar ins Protokoll-Issue')
    k.add_argument('datei')
    a = ap.parse_args()
    if a.cmd == 'plan':
        p = plan(a.max, tuple(x.strip() for x in a.ohne.split(',') if x.strip()))
        print(json.dumps(p, ensure_ascii=False, indent=1, default=sorted) if a.json else plan_text(p))
    elif a.cmd == 'merge':
        text, code = merge(a.pr, a.warten)
        print(text)
        sys.exit(code)
    else:
        print(f'Protokoll in #{protokoll(a.datei)}')


if __name__ == '__main__':
    main()
