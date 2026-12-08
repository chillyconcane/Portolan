#!/usr/bin/env python3
"""Stellt eine Matplotlib-Lageplan-SVG (alter technischer Stil) auf den
Portolan-Ortsskizzen-Stil um (site/PORTOLAN-STYLE.md, Referenz Rovinj).

Geometrie wird unverändert übernommen; nichts Neues wird eingezeichnet.
Aufruf: ortsskizze.py quelle.svg ziel.svg [overrides.json]
overrides: {"main": ["Rijeka"], "move": {"Label": [dx, dy]}, "anchor": {"Label": "start"},
            "drop": ["Label"], "line2": "...", "line3": "...", "title": "...", "metadata": "..."}
"""
import json, math, re, sys
import xml.etree.ElementTree as ET
from matplotlib.path import Path

NS = {'s': 'http://www.w3.org/2000/svg', 'x': 'http://www.w3.org/1999/xlink'}
INK, SEP, RED, PAP, LAND = '#2E241B', '#6E5B47', '#A3262F', '#FBF8F1', '#CFC9C1'
SER = "'Bitstream Charter',Charter,Georgia,serif"
LIGHT_FILLS = ('#c8102e', '#1a8a3a', '#f4d03f')
LIGHT_RE = re.compile(r'^(Al\.?\s|Fl|LFl|Iso|Oc|Q|VQ|F\s|F$|Mo|Dir)')
FOOT = 52.0


def style(el):
    d = {}
    for part in (el.get('style') or '').split(';'):
        if ':' in part:
            k, v = part.split(':', 1)
            d[k.strip()] = v.strip()
    return d


def norm_d(d):
    return ' '.join(d.split())


def path_pts(d):
    toks = re.findall(r'[MLQCZz]|-?[\d.]+(?:e-?\d+)?', d)
    polys, cur, i, cmd = [], [], 0, None
    while i < len(toks):
        t = toks[i]
        if t in 'MLQCZz':
            cmd = t; i += 1
            if t in 'Zz':
                if cur: polys.append(cur); cur = []
                continue
            if t == 'M' and cur:
                polys.append(cur); cur = []
            continue
        n = {'M': 2, 'L': 2, 'Q': 4, 'C': 6}.get(cmd, 2)
        vals = [float(v) for v in toks[i:i + n]]; i += n
        cur.append((vals[-2], vals[-1]))
    if cur: polys.append(cur)
    return polys


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def T(x, y, t, a, size, style='italic', weight='normal', col=INK, halo=True, extra=''):
    h = f' stroke="{PAP}" stroke-width="1.8" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{a}" font-family="{SER}" font-size="{size}" '
            f'font-style="{style}" font-weight="{weight}" fill="{col}"{h}{extra}>{esc(t)}</text>')


def star(x, y, r, fill):
    p = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        p.append(f'{x + rr * math.cos(a):.2f},{y + rr * math.sin(a):.2f}')
    return f'<polygon points="{" ".join(p)}" fill="{fill}"/>'


def text_width(t, size):
    # grobe Breite für Charter Italic
    return sum(0.30 if c in 'iljrtf.,;:I ' else 0.62 if c.isupper() else 0.48 for c in t) * size


def convert(src, dst, ov=None):
    ov = ov or {}
    tree = ET.parse(src); root = tree.getroot()
    W = float(root.get('viewBox').split()[2])
    # Kartenhöhe aus Achsenhintergrund (patch_2)
    H = None
    for g in root.iter('{%s}g' % NS['s']):
        if g.get('id') == 'patch_2':
            p = g.find('s:path', NS); ys = [pt[1] for poly in path_pts(p.get('d')) for pt in poly]; H = max(ys)
    land, cut, moles, thin, dashed, dots, lights, texts = [], [], [], [], [], [], [], []
    scale_x, scale_lbl, north = [], None, None
    defs = {}
    for el in root.iter('{%s}path' % NS['s']):
        if el.get('id'): defs[el.get('id')] = el
    # Elemente in Dokumentreihenfolge
    for g in root.iter('{%s}g' % NS['s']):
        gid = g.get('id') or ''
        for el in list(g):
            tag = el.tag.split('}')[1]
            st = style(el)
            if tag == 'path' and not el.get('id'):
                d = el.get('d'); fill = st.get('fill'); stroke = st.get('stroke'); sw = float(st.get('stroke-width', '1'))
                if gid in ('patch_1', 'patch_2'):
                    continue
                if fill == '#ece6d6':
                    land.append(norm_d(d)); continue
                if fill == '#ffffff' and st.get('stroke-linejoin') == 'miter' and sw == 0.5 or (fill == '#1a1a1a' and sw == 0.5 and st.get('stroke-linejoin') == 'miter'):
                    xs = [pt[0] for poly in path_pts(d) for pt in poly]; scale_x += xs; scale_y = [pt[1] for poly in path_pts(d) for pt in poly]; continue
                if fill == '#ffffff' and sw == 0.45:
                    cut.append(norm_d(d)); continue
                if fill == 'none' and stroke == '#1a1a1a' and st.get('stroke-linejoin') == 'miter' and sw == 0.8:
                    continue  # Rahmen
                if gid.startswith('patch') and stroke == '#1a1a1a' and ('Q' in d or st.get('stroke-linecap') == 'round'):
                    north = north or []
                    north += [pt for poly in path_pts(d) for pt in poly]; continue
                if 'stroke-dasharray' in st:
                    if stroke == '#6b6a66' and ov.get('graticule', True):
                        # Gradnetz entfällt (Stilregel: kein Gradnetz)
                        if all(len(poly) == 2 for poly in path_pts(d)):
                            pts = path_pts(d)[0]
                            if abs(pts[0][0] - pts[1][0]) < 0.01 or abs(pts[0][1] - pts[1][1]) < 0.01:
                                continue
                    dashed.append((norm_d(d), stroke)); continue
                if fill == 'none' and stroke and stroke != '#1a1a1a':
                    continue  # Matplotlib-Hilfslinien (Einzelpunkte)
                if fill == 'none' and stroke == '#1a1a1a':
                    pts = [pt for poly in path_pts(d) for pt in poly]
                    if len(set((round(a, 2), round(b, 2)) for a, b in pts)) < 2:
                        continue
                    if sw >= 1.5: moles.append((norm_d(d), sw))
                    else: thin.append((norm_d(d), sw))
                    continue
                if fill == '#1a1a1a':
                    thin.append((norm_d(d), 0.6)); continue
            if tag == 'g':
                for u in el.iter('{%s}use' % NS['s']):
                    us = style(u); x, y = float(u.get('x')), float(u.get('y'))
                    if us.get('fill') in LIGHT_FILLS: lights.append((x, y))
                    elif us.get('fill') == '#1a1a1a': dots.append((x, y))
            if tag == 'text':
                t = (el.text or '').strip()
                x = el.get('x'); y = el.get('y')
                if x is None:
                    m = re.search(r'translate\(([-\d.]+)[ ,]+([-\d.]+)\)', el.get('transform', ''))
                    x, y = m.group(1), m.group(2)
                texts.append(dict(t=t, x=float(x), y=float(y), a=st.get('text-anchor', 'start'),
                                  fs=float(st.get('font-size', '6px').rstrip('px')), it=st.get('font-style') == 'italic',
                                  grey=st.get('fill') == '#6b6a66'))
    # use-Elemente direkt unter Gruppen (falls nicht über g erfasst)
    lights = sorted(set(lights)); dots = sorted(set(dots))
    # Texte einordnen
    foot = [t for t in texts if t['y'] > H]
    maptx = [t for t in texts if t['y'] <= H]
    scale_lbl = next((t for t in maptx if re.match(r'^[\d.]+ sm$', t['t'])), None)
    maptx = [t for t in maptx if t is not scale_lbl and not (t['t'] == '0' and scale_lbl and abs(t['y'] - scale_lbl['y']) < 1)]
    ntext = next((t for t in maptx if t['t'] == 'N' and t['fs'] == 8), None)
    maptx = [t for t in maptx if t is not ntext]
    maptx = [t for t in maptx if not re.match(r"^\d+°\d+′ [NE]$", t['t'])]
    for name in ov.get('drop', []):
        maptx = [t for t in maptx if t['t'] != name]
    landpaths = []
    for d in land:
        for poly in path_pts(d):
            if len(poly) > 2: landpaths.append(Path(poly))
    cutpaths = [Path(poly) for d in cut for poly in path_pts(d) if len(poly) > 2]

    def on_land(x, y):
        inside = sum(p.contains_point((x, y)) for p in landpaths) % 2 == 1
        if inside and any(p.contains_point((x, y)) for p in cutpaths):
            inside = False
        return inside
    main = set(ov.get('main', []))
    # Hauptort automatisch: größte nicht-kursive Schrift ≥ 7.5 in Hafenplänen
    if not main and 'main' not in ov:
        cand = [t for t in maptx if not t['it'] and t['fs'] >= 7.5 and not t['t'].isupper()]
        if cand: main = {max(cand, key=lambda t: t['fs'])['t']}
    LP = ''.join(f'<path d="{d}"/>' for d in land)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * 4:.1f}" height="{(H + FOOT) * 4:.1f}" viewBox="0 0 {W} {H + FOOT:.3f}">',
         f'<metadata>{esc(ov.get("metadata", ""))}</metadata>', '<defs>',
         f'<clipPath id="map"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath>',
         f'<clipPath id="landclip">{LP}</clipPath>',
         '<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>',
         '<filter id="wob2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter>',
         '</defs>', f'<rect width="{W}" height="{H + FOOT:.3f}" fill="{PAP}"/>', '<g clip-path="url(#map)">',
         f'<g fill="none" stroke="#3B2F25" stroke-width="0.35" opacity="0.45" filter="url(#wob2)">' + ''.join(f'<path d="{d}" stroke-dasharray="6,3,2,4" transform="translate(-2.2,0.8)"/>' for d in land) + '</g>',
         f'<rect width="{W}" height="{H}" fill="{LAND}" clip-path="url(#landclip)"/>',
         f'<g fill="none" stroke="{INK}" stroke-width="{ov.get("coast", 1.5)}" stroke-linejoin="round" stroke-linecap="round" filter="url(#wob)">{LP}</g>']
    if cut:
        o.append(f'<g fill="{PAP}" stroke="{INK}" stroke-width="0.8" stroke-linejoin="round" filter="url(#wob)">' + ''.join(f'<path d="{d}"/>' for d in cut) + '</g>')
    for d, sw in moles:
        o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{min(sw, 2.0)}" stroke-linecap="round" stroke-linejoin="round" filter="url(#wob)"/>')
    for d, sw in thin:
        o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{max(sw * 0.8, 0.5):.2f}" stroke-linecap="round" filter="url(#wob)"/>')
    for d, c in dashed:
        o.append(f'<path d="{d}" fill="none" stroke="{SEP}" stroke-width="0.6" stroke-dasharray="1.6,1.6" stroke-linecap="round"/>')
    o.append('</g>')
    for x, y in dots:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.3" fill="{INK}"/>')
    for x, y in lights:
        o.append(star(x, y, 3.6, RED))
    boxes = []
    mv = ov.get('move', {}); anc = ov.get('anchor', {})
    for t in maptx:
        txt = t['t']; x, y = t['x'], t['y']
        if txt in mv: x += mv[txt][0]; y += mv[txt][1]
        a = anc.get(txt, t['a'])
        is_light = bool(LIGHT_RE.match(txt))
        if is_light:
            size, weight, col = 6.6, 'normal', RED
            if a == 'start' and txt not in mv: x += 1.5
        elif txt in main:
            size, weight, col = 11.5, 'bold', INK
        elif txt.isupper() or txt.replace(' ', '').isupper():
            size, weight, col = 6.8, 'normal', SEP
        elif txt == 'A d r i a':
            size, weight, col = 10, 'normal', SEP
        else:
            size = max(7.8, round(t['fs'] * 1.15, 1)) if t['fs'] < 7.5 else round(t['fs'] * 1.2, 1)
            weight, col = 'normal', INK
        if t['grey']: col = SEP
        w = text_width(txt, size)
        x0 = x if a == 'start' else x - w / 2 if a == 'middle' else x - w
        cx, cy = x0 + w / 2, y - size * 0.35
        halo = not on_land(cx, cy)
        extra = ' letter-spacing="1.2"' if txt.isupper() and len(txt) > 3 else ''
        o.append(T(x, y, txt, a, size, weight=weight, col=col, halo=halo, extra=extra))
        boxes.append((txt, x0, y - size * 0.8, x0 + w, y + size * 0.22))
    # Nordpfeil
    if north:
        xs = [p[0] for p in north]; ys = [p[1] for p in north]
        nx = sum(xs) / len(xs); top, bot = min(ys), max(ys)
        o.append(f'<g filter="url(#wob)" stroke="{INK}" fill="none" stroke-width="0.7"><line x1="{nx:.2f}" y1="{bot:.2f}" x2="{nx:.2f}" y2="{top:.2f}"/><path d="M {nx - 2.6:.2f} {top + 6:.2f} L {nx:.2f} {top:.2f} L {nx + 2.6:.2f} {top + 6:.2f}"/></g>')
        o.append(T(nx, top - 5, 'N', 'middle', 8, halo=False))
        boxes.append(('[Nordpfeil]', nx - 4, top - 13, nx + 4, bot))
    # Maßstab
    if scale_x and scale_lbl:
        sx0, sx1 = min(scale_x), max(scale_x); sy = H - 16
        if 'scale_y' in ov: sy = ov['scale_y']
        val = scale_lbl['t'].split()[0].replace('.', ',')
        unit = 'Seemeile' if val == '1' else 'Seemeilen'
        w = sx1 - sx0
        o.append(f'<g filter="url(#wob)" stroke="{INK}"><line x1="{sx0:.2f}" y1="{sy:.2f}" x2="{sx1:.2f}" y2="{sy:.2f}" stroke-width="0.7"/><line x1="{sx0:.2f}" y1="{sy - 2.5:.2f}" x2="{sx0:.2f}" y2="{sy + 0.5:.2f}" stroke-width="0.6"/><line x1="{sx1:.2f}" y1="{sy - 2.5:.2f}" x2="{sx1:.2f}" y2="{sy + 0.5:.2f}" stroke-width="0.6"/><line x1="{sx0 + w / 2:.2f}" y1="{sy - 1.5:.2f}" x2="{sx0 + w / 2:.2f}" y2="{sy:.2f}" stroke-width="0.5"/></g>')
        lab = f'etwa {val} {unit}'
        halo = True
        o.append(T(sx0 + w / 2, sy - 4, lab, 'middle', 6, halo=halo))
        boxes.append(('[Maßstab]', min(sx0, sx0 + w / 2 - text_width(lab, 6) / 2), sy - 10, max(sx1, sx0 + w / 2 + text_width(lab, 6) / 2), sy + 1))
    for note in ov.get('notes', []):
        o.append(T(note[0], note[1], note[2], 'start', 6.2, col=SEP))
    o.append(f'<g filter="url(#wob)"><rect x="1" y="1" width="{W - 2}" height="{H - 2:.3f}" fill="none" stroke="{INK}" stroke-width="0.7"/></g>')
    # Fußzeilen
    ft = sorted(foot, key=lambda t: t['y'])
    title = ov.get('title', ft[0]['t'] if ft else '')
    line2 = ov.get('line2')
    if line2 is None and len(ft) > 1:
        line2 = ft[1]['t'].split(' · Stand')[0] + ' · Skizze, Norden oben, nicht zur Navigation'
    line3 = ov.get('line3', 'Kartendaten © OpenStreetMap-Mitwirkende (ODbL) · Seezeichen nach OpenSeaMap, abgerufen 27.11.2026')
    o.append(T(6, H + 19, title, 'start', 13.5, 'italic', 'bold', halo=False))
    o.append(T(6, H + 31, line2, 'start', 6, col=SEP, halo=False))
    o.append(f'<text x="6" y="{H + 42:.2f}" font-family="{SER}" font-size="5.4" fill="{SEP}">{esc(line3)}</text>')
    o.append('</svg>')
    open(dst, 'w').write('\n'.join(o))
    # Prüfung: Überlappungen und Ränder
    warn = []
    seg_pts = []
    for d, _ in moles + thin + dashed:
        for poly in path_pts(d):
            for (x1, y1), (x2, y2) in zip(poly, poly[1:]):
                n = max(2, int(math.hypot(x2 - x1, y2 - y1) / 0.8))
                seg_pts += [(x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n) for k in range(n + 1)]
    marks = lights + dots
    for b in boxes:
        if b[0].startswith('['): continue
        xs = [b[1] + (b[3] - b[1]) * i / 8 for i in range(9)]; ys = [b[2] + (b[4] - b[2]) * j / 3 for j in range(4)]
        st_ = {on_land(x, y) for x in xs for y in ys}
        if len(st_) > 1: warn.append(f'Küste: {b[0]}')
        if any(b[1] < x < b[3] and b[2] < y < b[4] for x, y in seg_pts): warn.append(f'Linie: {b[0]}')
        if any(b[1] - 1.5 < x < b[3] + 1.5 and b[2] - 1.5 < y < b[4] + 1.5 for x, y in marks): warn.append(f'Zeichen: {b[0]}')
    for i, b in enumerate(boxes):
        if b[1] < 2 or b[3] > W - 2 or b[2] < 2 or b[4] > H - 1:
            warn.append(f'Rand: {b[0]}')
        for c in boxes[i + 1:]:
            if b[1] < c[3] and c[1] < b[3] and b[2] < c[4] and c[2] < b[4]:
                warn.append(f'Überlappung: {b[0]} / {c[0]}')
    return dict(H=H, land=len(land), lights=len(lights), dots=len(dots), moles=len(moles), labels=len(maptx), warn=warn,
                boxes=boxes)


if __name__ == '__main__':
    ov = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    r = convert(sys.argv[1], sys.argv[2], ov)
    r.pop('boxes')
    print(json.dumps(r, ensure_ascii=False))
