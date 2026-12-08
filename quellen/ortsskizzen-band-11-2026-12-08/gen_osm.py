#!/usr/bin/env python3
"""Ortsskizze im Portolan-Stil direkt aus OSM-Daten (verallgemeinerte Fassung
des Koper-Generators, grafikauftraege/koper/marina/werkzeug/gen.py).

Aufruf: gen_osm.py ziel.svg cfg.json osm.json
osm.json: {"nodes": {id: [lat, lon, tags]}, "ways": {id: [[refs], tags]}}
cfg: bbox [lon0, lat0, lon1, lat1], title, line2, line3, scale_sm, scale_label,
     labels [[text, lon, lat, anchor, kind]], light_ids (optional Auswahl)
"""
import json, math, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ortsskizze import T, star, esc, INK, SEP, RED, PAP, LAND, SER
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import linemerge, unary_union, polygonize

out, cfgfn, osmfn = sys.argv[1:4]
cfg = json.load(open(cfgfn))
LON0, LAT0, LON1, LAT1 = cfg['bbox']
K = math.cos(math.radians((LAT0 + LAT1) / 2))
WM = (LON1 - LON0) * 111320 * K; HM = (LAT1 - LAT0) * 111195
W = 446.0; S = W / WM; H = HM * S; FOOT = 52.0
def P(lon, lat): return ((lon - LON0) * 111320 * K * S, (LAT1 - lat) * 111195 * S)

D = json.load(open(osmfn)); N = D['nodes']
coast, piers_poly, piers_line, lights = [], [], [], []
for wid, (refs, t) in D['ways'].items():
    g = [P(N[r][1], N[r][0]) for r in refs if r in N]
    if len(g) < 2: continue
    if t.get('natural') == 'coastline': coast.append(LineString(g))
    elif t.get('man_made') in ('pier', 'breakwater', 'groyne', 'quay'):
        if g[0] == g[-1] and len(g) > 3: piers_poly.append(Polygon(g).buffer(0))
        else: piers_line.append(LineString(g))
for wid in cfg.get('extra_piers', []):  # Molen ohne eigenes Tag (Teil einer Multipolygon-Relation)
    g = [P(N[r][1], N[r][0]) for r in D['ways'][wid][0] if r in N]
    if g[0] == g[-1] and len(g) > 3: piers_poly.append(Polygon(g).buffer(0))
    else: piers_line.append(LineString(g))
for nid, (la, lo, t) in N.items():
    if (t.get('seamark:type', '').startswith('light') or any(k.startswith('seamark:light') for k in t)) and nid not in cfg.get('drop_lights', []):
        lights.append((P(lo, la), t, nid))
frame = box(0, 0, W, H)
big = box(-5, -5, W + 5, H + 5)
_u = unary_union(coast)
cl = linemerge(_u) if _u.geom_type == 'MultiLineString' else _u
pieces = list(polygonize(unary_union([big.exterior, cl.intersection(big)])))
score = [0] * len(pieces)
for line in coast:
    cs = list(line.coords)
    for (x1, y1), (x2, y2) in zip(cs, cs[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        if L < 0.5: continue
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        lp = Point(mx - nx * 0.3, my - ny * 0.3); wp = Point(mx + nx * 0.3, my + ny * 0.3)
        for i, p in enumerate(pieces):
            if p.contains(lp): score[i] += 1
            if p.contains(wp): score[i] -= 1
water = []
for wid in cfg.get('water_ways', []):  # geschlossene OSM-Wasserflächen (Hafenkanäle, Flussmündungen)
    refs = D['ways'][wid][0]; g = [P(N[r][1], N[r][0]) for r in refs if r in N]
    if len(g) > 3: water.append(Polygon(g).buffer(0))
for fn in cfg.get('water_files', []):  # Multipolygon-Relationen als lon/lat-Ringe
    for ring in json.load(open(fn))['polygons']: water.append(Polygon([P(lo, la) for lo, la in ring]).buffer(0))
land = unary_union([p for p, s in zip(pieces, score) if s > 0] + piers_poly)
if water: land = land.difference(unary_union(water)).union(unary_union(piers_poly) if piers_poly else Polygon())
land = land.intersection(frame)
print('pieces', len(pieces), score, file=sys.stderr)

def ring_d(r):
    c = list(r.coords); return 'M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in c) + ' Z'
def poly_d(pg):
    polys = [pg] if pg.geom_type == 'Polygon' else [g for g in pg.geoms if g.geom_type == 'Polygon']
    return ' '.join(ring_d(p.exterior) + ' ' + ' '.join(ring_d(i) for i in p.interiors) for p in polys)
LD = poly_d(land)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4:.1f}" height="{(H+FOOT)*4:.1f}" viewBox="0 0 {W} {H+FOOT:.3f}">',
     '<defs>', f'<clipPath id="map"><rect x="0" y="0" width="{W}" height="{H:.3f}"/></clipPath>',
     '<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>',
     '<filter id="wob2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter>',
     '</defs>', f'<rect width="{W}" height="{H+FOOT:.3f}" fill="{PAP}"/>', '<g clip-path="url(#map)">',
     f'<path d="{LD}" fill="none" stroke="#3B2F25" stroke-width="0.35" opacity="0.45" filter="url(#wob2)" stroke-dasharray="6,3,2,4" transform="translate(-2.2,0.8)"/>',
     f'<path d="{LD}" fill="{LAND}" fill-rule="evenodd"/>',
     f'<path d="{LD}" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round" filter="url(#wob)"/>']
for ln in piers_line:
    c = list(ln.coords)
    o.append('<path d="M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in c) + f'" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" filter="url(#wob)"/>')
for d in cfg.get('dashed', []):  # gestrichelte Hilfslinien in geo-Koordinaten, z. B. Grenzen
    pts = [P(lo, la) for lo, la in d]
    o.append('<path d="M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in pts) + f'" fill="none" stroke="{SEP}" stroke-width="0.6" stroke-dasharray="3,2"/>')
o.append('</g>')
for (x, y), t, nid in lights:
    if 0 < x < W and 0 < y < H: o.append(star(x, y, 3.6, RED))
for lab in cfg['labels']:
    txt, lo, la, a, kind = lab[:5]
    x, y = (lo, la) if len(lab) > 5 and lab[5] == 'px' else P(lo, la)
    size, weight, col = {'main': (12.5, 'bold', INK), 'name': (7.8, 'normal', INK), 'small': (6.8, 'normal', INK),
                         'light': (6.6, 'normal', RED), 'sep': (6.8, 'normal', SEP), 'water': (8.6, 'normal', INK)}[kind]
    halo = kind != 'main' and not land.contains(Point(x, y - 2))
    o.append(T(x, y, txt, a, size, weight=weight, col=col, halo=halo))
nx, top, bot = W - 16, 14, 36
nx += cfg.get('north_dx', 0)
o.append(f'<g filter="url(#wob)" stroke="{INK}" fill="none" stroke-width="0.7"><line x1="{nx}" y1="{bot}" x2="{nx}" y2="{top}"/><path d="M {nx-2.6} {top+6} L {nx} {top} L {nx+2.6} {top+6}"/></g>')
o.append(T(nx, top - 4, 'N', 'middle', 8, halo=False))
sm = cfg.get('scale_sm', 0.1)
sl = sm * 1852 * S; sx0, sy = cfg.get('scale_xy', [14, H - 14])
o.append(f'<g filter="url(#wob)" stroke="{INK}"><line x1="{sx0}" y1="{sy}" x2="{sx0+sl:.2f}" y2="{sy}" stroke-width="0.7"/><line x1="{sx0}" y1="{sy-2.5}" x2="{sx0}" y2="{sy+0.5}" stroke-width="0.6"/><line x1="{sx0+sl:.2f}" y1="{sy-2.5}" x2="{sx0+sl:.2f}" y2="{sy+0.5}" stroke-width="0.6"/><line x1="{sx0+sl/2:.2f}" y1="{sy-1.5}" x2="{sx0+sl/2:.2f}" y2="{sy}" stroke-width="0.5"/></g>')
o.append(T(sx0 + sl / 2, sy - 4, cfg.get('scale_label', 'etwa %s Seemeilen' % str(sm).replace('.', ',')), 'middle', 6))
o.append(f'<g filter="url(#wob)"><rect x="1" y="1" width="{W-2}" height="{H-2:.3f}" fill="none" stroke="{INK}" stroke-width="0.7"/></g>')
o.append(T(6, H + 19, cfg['title'], 'start', 13.5, 'italic', 'bold', halo=False))
o.append(T(6, H + 31, cfg['line2'], 'start', 6, col=SEP, halo=False))
o.append(f'<text x="6" y="{H+42:.2f}" font-family="{SER}" font-size="5.4" fill="{SEP}">{esc(cfg["line3"])}</text>')
o.append('</svg>')
open(out, 'w').write('\n'.join(o))
print(json.dumps({'W': W, 'H': round(H, 2), 'lights': [(nid, round(x, 1), round(y, 1), t.get('seamark:name', ''), t.get('seamark:light:character'), t.get('seamark:light:colour'), t.get('seamark:light:period'), t.get('seamark:light:height'), t.get('seamark:light:range')) for (x, y), t, nid in lights if 0 < x < W and 0 < y < H]}, ensure_ascii=False))
