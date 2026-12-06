import json, math, sys
sys.path.insert(0, '/tmp/gw')
from restyle_lageplan import star, text_el, esc, INK, SHADOW, SEP, RED, PAP, LAND, FONT
from shapely.geometry import LineString, Polygon, box, Point
from shapely.ops import split, unary_union
CFG = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
d = json.load(open('/home/user/Portolan/quellen/hafenplaene-kapitel-2/osm-novigrad-20261206.json'))
lat0, lon0 = 45.317, 13.56; k = math.cos(math.radians(lat0))
X0, X1, Y0, Y1 = CFG.get('frame', [-0.40, 0.30, -0.20, 0.46])
W = 446.4; S = W / (X1 - X0); mx, my = 0.0, 0.0; mw = W; mh = (Y1 - Y0) * S
def P(la, lo): return ((lo - lon0) * 60 * k, (la - lat0) * 60)
def T(x, y): return (mx + (x - X0) * S, my + (Y1 - y) * S)
ways = d['ways']; nodes = {n['id']: n for n in d['nodes']}
coast = [w for w in ways if w['tags'].get('natural') == 'coastline']
c1 = next(w for w in coast if w['id'] == 206637601); c2 = next(w for w in coast if w['id'] == 1192051834)
line = LineString([P(a, b) for a, b in c1['coords'] + c2['coords'][1:]])
frame = box(X0 - 0.01, Y0 - 0.01, X1 + 0.01, Y1 + 0.01)
pieces = split(frame, line)
land = []
coords = list(line.coords)
for g in pieces.geoms:
    p = g.representative_point()
    # nächstes Segment, Seite bestimmen (links = Land)
    best = None
    for i in range(len(coords) - 1):
        seg = LineString(coords[i:i+2]); dd = seg.distance(p)
        if best is None or dd < best[0]: best = (dd, i)
    (ax, ay), (bx, by) = coords[best[1]], coords[best[1] + 1]
    if (bx - ax) * (p.y - ay) - (by - ay) * (p.x - ax) > 0: land.append(g)
land = unary_union(land)
piers_area, piers_line, marina = [], [], None
for w in ways:
    t = w['tags']; pts = [P(a, b) for a, b in w['coords']]
    if t.get('leisure') == 'marina': marina = pts; continue
    if t.get('man_made') == 'pier' or t.get('seamark:type') == 'mooring':
        if len(pts) >= 4 and pts[0] == pts[-1]: piers_area.append(Polygon(pts).buffer(0))
        else: piers_line.append(pts)
def dpoly(geom):
    out = []
    gs = getattr(geom, 'geoms', [geom])
    for g in gs:
        for ring in [g.exterior] + list(g.interiors):
            out.append('M ' + ' L '.join('%.2f %.2f' % T(*c) for c in ring.coords) + ' z')
    return ' '.join(out)
def dline(pts): return 'M ' + ' L '.join('%.2f %.2f' % T(*c) for c in pts)
clipframe = box(X0, Y0, X1, Y1)
landc = land.intersection(clipframe)
coastclip = line.intersection(clipframe)
cl = [list(g.coords) for g in getattr(coastclip, 'geoms', [coastclip])]
NH = mh + 52
o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%.1f" height="%.1f" viewBox="0 0 %.1f %.3f">' % (W*4, NH*4, W, NH)]
o.append('<metadata>Hafenplan Novigrad im Portolan-Ortsskizzen-Stil (site/PORTOLAN-STYLE.md). Geometrie aus OpenStreetMap (quellen/hafenplaene-kapitel-2/osm-novigrad-20261206.json, ODbL), Kennungen nach List of Lights Pub. 113 (2011). Nicht zur Navigation.</metadata>')
o.append('<defs><clipPath id="map"><rect x="0" y="0" width="%.3f" height="%.3f"/></clipPath>' % (mw, mh))
o.append('<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.6"/></filter>')
o.append('<filter id="wob2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter></defs>')
o.append('<rect width="%.1f" height="%.3f" fill="%s"/>' % (W, NH, PAP))
o.append('<g clip-path="url(#map)">')
o.append('<g fill="none" stroke="%s" stroke-width="0.35" opacity="0.45" filter="url(#wob2)">' % SHADOW + ''.join('<path d="%s" stroke-dasharray="6,3,2,4" transform="translate(-2.2,0.8)"/>' % dline(c) for c in cl) + '</g>')
o.append('<path d="%s" fill="%s" fill-rule="evenodd"/>' % (dpoly(landc), LAND))
if marina:
    o.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.55" stroke-dasharray="1.8,1.2"/>' % (dline(marina), SEP))
o.append('<g fill="%s" stroke="%s" stroke-width="0.8" stroke-linejoin="round" filter="url(#wob)">' % (LAND, INK) + ''.join('<path d="%s"/>' % dpoly(p) for p in piers_area) + '</g>')
o.append('<g fill="none" stroke="%s" stroke-width="1.0" stroke-linecap="round" filter="url(#wob)">' % INK + ''.join('<path d="%s"/>' % dline(p) for p in piers_line) + '</g>')
o.append('<g fill="none" stroke="%s" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" filter="url(#wob)">' % INK + ''.join('<path d="%s"/>' % dline(c) for c in cl) + '</g>')
o.append('</g>')
# Kirchturm (seamark:landmark church tower)
lm = nodes[11022783962]; x, y = T(*P(lm['lat'], lm['lon']))
o.append('<g stroke="%s" stroke-width="0.7" fill="none"><circle cx="%.2f" cy="%.2f" r="2.2"/><line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f"/></g><circle cx="%.2f" cy="%.2f" r="0.8" fill="%s"/>' % (INK, x, y, x, y-2.2, x, y-6, x, y, INK))
lights = CFG.get('lights', {})
for nid, n in nodes.items():
    t = n['tags']
    if t.get('seamark:type') in ('light_minor',):
        x, y = T(*P(n['lat'], n['lon'])); o.append(star(x, y))
for lab in CFG.get('labels', []):
    x, y = T(lab['x'], lab['y']) if 'node' not in lab else T(*P(nodes[lab['node']]['lat'], nodes[lab['node']]['lon']))
    x += lab.get('dx', 0); y += lab.get('dy', 0)
    el = text_el(x, y, lab['t'], lab.get('size', 7.8), lab.get('anchor', 'start'), RED if lab.get('red') else INK, lab.get('bold', False), lab.get('halo', False))
    if lab.get('rot'): el = el.replace('<text ', '<text transform="rotate(%s %.1f %.1f)" ' % (lab['rot'], x, y))
    o.append(el)
# Nordpfeil, Maßstab, Rahmen
nx, ny = mw - 20, 16
o.append('<g filter="url(#wob)" stroke="%s" fill="none" stroke-width="0.7"><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f"/></g>' % (INK, nx, ny+30, nx, ny+5, nx-2.6, ny+10, nx, ny+4, nx+2.6, ny+10))
o.append(text_el(nx, ny, 'N', 8, 'middle'))
sl = CFG.get('scale', 0.2); x0 = 18; x1 = x0 + sl * S; yb = mh - 16; xm = (x0 + x1) / 2
o.append('<g filter="url(#wob)" stroke="%s"><line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke-width="0.7"/><line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke-width="0.6"/><line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke-width="0.6"/></g>' % (INK, x0, yb, x1, yb, x0, yb-2.5, x0, yb+0.5, x1, yb-2.5, x1, yb+0.5))
o.append(text_el(xm, yb - 4, CFG.get('scale_text', 'etwa 0,2 Seemeilen'), 6, 'middle', halo=True))
o.append('<g filter="url(#wob)"><rect x="1" y="1" width="%.1f" height="%.3f" fill="none" stroke="%s" stroke-width="0.7"/></g>' % (mw-2, mh-2, INK))
fy = mh
o.append(text_el(6, fy + 19, CFG.get('title', 'Novigrad'), 13.5, bold=True))
o.append(text_el(6, fy + 31, CFG.get('subtitle', ''), 6, color=SEP))
o.append('<text x="6" y="%.3f" font-family="%s" font-size="5.4" fill="%s">%s</text>' % (fy + 42, FONT, SEP, esc('Kartendaten © OpenStreetMap-Mitwirkende (ODbL) · Seezeichen nach OpenSeaMap, abgerufen 06.12.2026 · Kennungen nach List of Lights Pub. 113 (2011)')))
o.append('</svg>')
open(CFG.get('out', '/tmp/nov/novigrad.svg'), 'w').write('\n'.join(o))
print('mh', mh, 'S', S)
