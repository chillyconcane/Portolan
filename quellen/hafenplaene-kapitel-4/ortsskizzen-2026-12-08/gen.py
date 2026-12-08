#!/usr/bin/env python3
"""Ortsskizze im Portolan-Stil (site/PORTOLAN-STYLE.md, Entscheidung 5.12.2026) aus OSM-Daten.
Aufruf: gen.py osm.json cfg.json ziel.svg
Küste, Molen, Brücken und Seezeichen aus OSM/OpenSeaMap; Beschriftung von Hand in cfg (Länge/Breite)."""
import json, math, sys
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import linemerge, unary_union, polygonize

INK, SEP, RED, PAP, LAND = '#2E241B', '#6E5B47', '#A3262F', '#FBF8F1', '#CFC9C1'
SER = "'Bitstream Charter',Charter,Georgia,serif"
def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def T(x, y, t, a, size, style='italic', weight='normal', col=INK, halo=True):
    h = f' stroke="{PAP}" stroke-width="1.8" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{a}" font-family="{SER}" font-size="{size}" '
            f'font-style="{style}" font-weight="{weight}" fill="{col}"{h}>{esc(t)}</text>')
def star(x, y, r, fill):
    p = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        p.append(f'{x + rr * math.cos(a):.2f},{y + rr * math.sin(a):.2f}')
    return f'<polygon points="{" ".join(p)}" fill="{fill}"/>'
def tw(t, size): return sum(0.30 if c in 'iljrtf.,;:I ()' else 0.62 if c.isupper() else 0.48 for c in t) * size

osm, cfg = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
LON0, LAT0, LON1, LAT1 = cfg['view']
K = math.cos(math.radians((LAT0 + LAT1) / 2))
W = 446.0; S = W / ((LON1 - LON0) * 111320 * K); H = (LAT1 - LAT0) * 111195 * S; FOOT = 52.0
def P(lon, lat): return ((lon - LON0) * 111320 * K * S, (LAT1 - lat) * 111195 * S)
simp = cfg.get('simplify', 0.15)
coast, piers_poly, piers_line, bridges, waters, lights = [], [], [], [], [], []
relw = {}
skip = set(cfg.get('skip_ways', []))
for e in osm['elements']:
    t = e.get('tags', {})
    if e['type'] == 'way' and len(e.get('geometry', [])) > 1 and e['id'] not in skip:
        g = [P(p['lon'], p['lat']) for p in e['geometry']]
        if t.get('natural') == 'coastline': coast.append(LineString(g))
        elif t.get('man_made') in ('pier', 'breakwater', 'groyne'):
            if g[0] == g[-1] and len(g) > 3: piers_poly.append(Polygon(g).buffer(0))
            else: piers_line.append(LineString(g))
        elif t.get('bridge') and t.get('highway') and cfg.get('bridges', True):
            bridges.append((LineString(g), t))
        elif (t.get('natural') == 'water' or t.get('landuse') == 'salt_pond') and g[0] == g[-1] and len(g) > 3 and cfg.get('inland_water', True):
            waters.append(Polygon(g).buffer(0))
    if e['type'] == 'way' and 'water_rel' in t and t['role'] == 'outer' and len(e.get('geometry', [])) > 1:
        relw.setdefault(t['water_rel'], []).append(LineString([P(p['lon'], p['lat']) for p in e['geometry']]))
    if e['type'] == 'node' and 'seamark:light:character' in t or (e['type'] == 'node' and t.get('seamark:type', '').startswith('light') and any(k.startswith('seamark:light:') for k in t)):
        lights.append((P(e['lon'], e['lat']), t, e['id']))
frame = box(0, 0, W, H)
for rid, ls in relw.items():
    waters.extend(polygonize(unary_union(ls)))
big = box(-5, -5, W + 5, H + 5)
cl = unary_union(coast)
pieces = list(polygonize(unary_union([big.exterior, cl.intersection(big)])))
score = [0] * len(pieces)
for line in coast:
    cs = list(line.coords)
    for (x1, y1), (x2, y2) in zip(cs, cs[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        if L < 0.05: continue
        if not (-5 < (x1 + x2) / 2 < W + 5 and -5 < (y1 + y2) / 2 < H + 5): continue
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        lp, wp = Point(mx - nx * 0.02, my - ny * 0.02), Point(mx + nx * 0.02, my + ny * 0.02)
        for i, p in enumerate(pieces):
            if p.contains(lp): score[i] += 1
            if p.contains(wp): score[i] -= 1
land = unary_union([p for p, s in zip(pieces, score) if s > 0] + piers_poly).intersection(frame)
if waters:
    land = land.difference(unary_union(waters).intersection(frame))
land = land.simplify(simp, preserve_topology=True)
def ring_d(r): c = list(r.coords); return 'M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in c) + ' Z'
def polys(g): return [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
LD = ' '.join(ring_d(p.exterior) + ' ' + ' '.join(ring_d(i) for i in p.interiors) for p in polys(land) if p.area > cfg.get('min_area', 0.05))
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4:.1f}" height="{(H+FOOT)*4:.1f}" viewBox="0 0 {W} {H+FOOT:.3f}">',
     f'<title>{esc(cfg["title"])}</title>',
     f'<metadata>{esc(cfg.get("metadata", ""))}</metadata>',
     '<defs>', f'<clipPath id="map"><rect x="0" y="0" width="{W}" height="{H:.3f}"/></clipPath>',
     '<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>',
     '<filter id="wob2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter>',
     '</defs>', f'<rect width="{W}" height="{H+FOOT:.3f}" fill="{PAP}"/>', '<g clip-path="url(#map)">',
     f'<path d="{LD}" fill="none" stroke="#3B2F25" stroke-width="0.35" opacity="0.45" filter="url(#wob2)" stroke-dasharray="6,3,2,4" transform="translate(-1.6,0.6)"/>',
     f'<path d="{LD}" fill="{LAND}" fill-rule="evenodd"/>',
     f'<path d="{LD}" fill="none" stroke="{INK}" stroke-width="{cfg.get("coast_w", 1.3)}" stroke-linejoin="round" stroke-linecap="round" filter="url(#wob)"/>']
def line_d(ln): return 'M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in ln.coords)
for ln in piers_line:
    if land.buffer(-0.4).contains(ln): continue
    o.append(f'<path d="{line_d(ln)}" fill="none" stroke="{INK}" stroke-width="{cfg.get("pier_w", 1.2)}" stroke-linecap="round" stroke-linejoin="round" filter="url(#wob)"/>')
water = frame.difference(land)
nb = 0
for ln, t in bridges:
    seg = ln.intersection(water.buffer(-0.3))
    if seg.is_empty or seg.length < cfg.get('bridge_min', 3): continue
    nb += 1
    ext = ln
    o.append(f'<path d="{line_d(ext)}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="butt" filter="url(#wob)"/>')
    o.append(f'<path d="{line_d(ext)}" fill="none" stroke="{PAP}" stroke-width="1.2" stroke-linecap="butt"/>')
o.append('</g>')
for z in cfg.get('zones', []):
    pts = [P(a, b) for a, b in z['ring']]
    o.append(f'<path d="M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in pts) + f' Z" fill="none" stroke="{SEP}" stroke-width="0.6" stroke-dasharray="2.5,1.8" filter="url(#wob)"/>')
for a, b in cfg.get('extra_lights', []):
    x, y = P(a, b); o.append(star(x, y, cfg.get('star', 3.6), RED))
drop = set(cfg.get('drop_lights', []))
for (x, y), t, i in lights:
    if 0 < x < W and 0 < y < H and i not in drop:
        small = t.get('seamark:type', '').startswith(('buoy', 'beacon'))
        if small and cfg.get('no_buoys'): continue
        o.append(star(x, y, cfg.get('star', 3.6) * (0.65 if small else 1), RED))
boxes = []
for lab in cfg['labels']:
    txt, lo, la, a, kind = lab[:5]
    x, y = P(lo, la)
    size, weight, col = {'main': (12.5, 'bold', INK), 'name': (7.8, 'normal', INK), 'small': (6.8, 'normal', INK),
                         'light': (6.6, 'normal', RED), 'sep': (6.8, 'normal', SEP), 'sea': (8.6, 'normal', SEP)}[kind]
    halo = kind != 'main' and not land.contains(Point(x, y - 2))
    o.append(T(x, y, txt, a, size, weight=weight, col=col, halo=halo))
    w = tw(txt, size) * (1.1 if weight == 'bold' else 1)
    x0 = x - (w if a == 'end' else w / 2 if a == 'middle' else 0)
    boxes.append((txt, box(x0, y - size * 0.72, x0 + w, y + size * 0.2), kind))
nx, top, bot = W - 16, 14, 36
o.append(f'<rect x="{nx-7}" y="{top-13}" width="14" height="{bot-top+16}" fill="{PAP}" opacity="0.85"/>')
o.append(f'<g filter="url(#wob)" stroke="{INK}" fill="none" stroke-width="0.7"><line x1="{nx}" y1="{bot}" x2="{nx}" y2="{top}"/><path d="M {nx-2.6} {top+6} L {nx} {top} L {nx+2.6} {top+6}"/></g>')
o.append(T(nx, top - 4, 'N', 'middle', 8, halo=False))
nm = cfg.get('scale_nm')
if not nm:
    target = W * 0.22 / S / 1852
    nm = min([0.1, 0.2, 0.25, 0.5, 1, 2, 3, 5], key=lambda v: abs(math.log(v / target)))
sl = nm * 1852 * S; sx0, sy = cfg.get('scale_pos', [14, H - 14])
o.append(f'<rect x="{sx0-4}" y="{sy-12}" width="{sl+8:.2f}" height="16" fill="{PAP}" opacity="0.85"/>')
o.append(f'<g filter="url(#wob)" stroke="{INK}"><line x1="{sx0}" y1="{sy}" x2="{sx0+sl:.2f}" y2="{sy}" stroke-width="0.7"/><line x1="{sx0}" y1="{sy-2.5}" x2="{sx0}" y2="{sy+0.5}" stroke-width="0.6"/><line x1="{sx0+sl:.2f}" y1="{sy-2.5}" x2="{sx0+sl:.2f}" y2="{sy+0.5}" stroke-width="0.6"/><line x1="{sx0+sl/2:.2f}" y1="{sy-1.5}" x2="{sx0+sl/2:.2f}" y2="{sy}" stroke-width="0.5"/></g>')
nms = ('%g' % nm).replace('.', ',')
o.append(T(sx0 + sl / 2, sy - 4, f'etwa {nms} Seemeile' + ('' if nm == 1 else 'n'), 'middle', 6, halo=False))
o.append(f'<g filter="url(#wob)"><rect x="1" y="1" width="{W-2}" height="{H-2:.3f}" fill="none" stroke="{INK}" stroke-width="0.7"/></g>')
o.append(T(6, H + 19, cfg['title'], 'start', 13.5, 'italic', 'bold', halo=False))
o.append(T(6, H + 31, cfg['line2'], 'start', 6, col=SEP, halo=False))
line3 = cfg.get('line3', f'Kartendaten © OpenStreetMap-Mitwirkende (ODbL) · Seezeichen nach OpenSeaMap, abgerufen {osm.get("fetched", "")}')
o.append(f'<text x="6" y="{H+42:.2f}" font-family="{SER}" font-size="5.4" fill="{SEP}">{esc(line3)}</text>')
o.append('</svg>')
open(sys.argv[3], 'w').write('\n'.join(o))
# Prüfbericht
coastline = land.boundary
rep = []
for txt, b, kind in boxes:
    if kind != 'main' and b.intersects(coastline): rep.append(f'auf Küste: {txt}')
    if not frame.buffer(-2).contains(b): rep.append(f'am Rand: {txt}')
for i in range(len(boxes)):
    for j in range(i + 1, len(boxes)):
        if boxes[i][1].intersects(boxes[j][1]): rep.append(f'Überlappung: {boxes[i][0]} / {boxes[j][0]}')
L = []
for (x, y), t, i in lights:
    if 0 < x < W and 0 < y < H:
        lo = (x / S / 111320 / K) + LON0; la = LAT1 - y / S / 111195
        L.append(f"{i} {la:.5f} {lo:.5f} {t.get('seamark:name','') or t.get('name','')} | {t.get('seamark:light:character','')} {t.get('seamark:light:colour','')} {t.get('seamark:light:period','')}s | {t.get('seamark:type','')}")
print(json.dumps({'W': W, 'H': round(H, 1), 'scale_nm': nm, 'bridges': nb, 'report': rep}, ensure_ascii=False))
print('\n'.join(L))
