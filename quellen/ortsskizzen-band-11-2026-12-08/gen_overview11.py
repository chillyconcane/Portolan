#!/usr/bin/env python3
"""Bandübersicht „Vom Gargano bis zum Po-Delta“ als Gebietsskizze (site/PORTOLAN-STYLE.md, Gebietsskizzen;
Vorbild Band 4, quellen/hafenplaene-kapitel-4/ortsskizzen-2026-12-08/gen_overview.py).
Landflächen: quellen/gebietsskizze-revier-20261204/kuestenlinien.geojson (vereinfachte OSM-Landpolygone, Stand 02.12.2026).
Aufruf: gen_overview11.py kuestenlinien.geojson ziel.svg"""
import json, sys, math
from shapely.geometry import shape, box
from shapely.ops import unary_union, transform
src, dst = sys.argv[1], sys.argv[2]
LON0, LAT0, LON1, LAT1 = 12.05, 41.60, 16.40, 44.80
K = math.cos(math.radians((LAT0 + LAT1) / 2))
MW = 446.0; S = MW / ((LON1 - LON0) * K); MH = (LAT1 - LAT0) * S
def P(lon, lat): return ((lon - LON0) * K * S, (LAT1 - lat) * S + TOP)
TOP, FOOT = 74.0, 44.0
W, H = MW, TOP + MH + FOOT
g = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open(src))['features']]).intersection(box(LON0 - .1, LAT0 - .1, LON1 + .1, LAT1 + .1))
L = transform(lambda x, y, z=None: ((x - LON0) * K * S, (LAT1 - y) * S), g).intersection(box(-2, -2, MW + 2, MH + 2)).simplify(0.2, preserve_topology=True)
PAP, LAND, EDGE, HATCH, WAVE = '#faf7ee', '#e4dfc7', '#645f48', '#a5a080', '#9bb7b8'
DOT, LEAD, PLC, ISL, TIT, SUB, FT = '#ad633f', '#8f8c7c', '#3e4039', '#5d5a48', '#38372e', '#777366', '#8b877b'
SERIF = "'DejaVu Serif',Georgia,serif"; SANS = "'DejaVu Sans',Helvetica,Arial,sans-serif"
def ring(r): return 'M ' + ' L '.join(f'{x:.2f} {y+TOP:.2f}' for x, y in r.coords) + ' Z'
polys = [L] if L.geom_type == 'Polygon' else [p for p in L.geoms if p.geom_type == 'Polygon']
D = ' '.join(ring(p.exterior) + ' ' + ' '.join(ring(i) for i in p.interiors) for p in polys if p.area > 0.15)
def esc(t): return t.replace('&', '&amp;')
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4:.0f}" height="{H*4:.0f}" viewBox="0 0 {W} {H:.2f}">',
     '<title>Vom Gargano bis zum Po-Delta – Gebietsskizze</title>',
     '<metadata>Schematische Gebietsskizze. Landflächen: vereinfachte OSM-Landpolygone (osmdata.openstreetmap.de, Stand 02.12.2026) aus quellen/gebietsskizze-revier-20261204/kuestenlinien.geojson. © OpenStreetMap-Mitwirkende, ODbL 1.0.</metadata>',
     '<defs><pattern id="hatch" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(62)">'
     f'<line x1="0" y1="0" x2="0" y2="5" stroke="{HATCH}" stroke-opacity="0.38" stroke-width="0.45"/></pattern>'
     f'<clipPath id="m"><rect x="0" y="{TOP}" width="{W}" height="{MH:.2f}"/></clipPath></defs>',
     f'<rect width="{W}" height="{H:.2f}" fill="{PAP}"/>',
     f'<g clip-path="url(#m)"><path d="{D}" fill="{LAND}" fill-rule="evenodd"/>',
     f'<path d="{D}" fill="url(#hatch)" fill-rule="evenodd"/>',
     f'<path d="{D}" fill="none" stroke="{EDGE}" stroke-width="0.75" stroke-linejoin="round"/></g>']
def wave(x, y, w=26):
    for dy in (0, 3.2):
        seg = ' '.join(f'{x+i*w/12:.2f},{y+dy+math.sin(i/12*4*math.pi)*1.0:.2f}' for i in range(13))
        o.append(f'<polyline points="{seg}" fill="none" stroke="{WAVE}" stroke-opacity="0.7" stroke-width="0.6"/>')
def T(x, y, t, size, a='start', fam=SANS, col=PLC, style='normal', ls=0, weight='normal'):
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{a}" font-family="{fam}" font-size="{size}" font-style="{style}" font-weight="{weight}" letter-spacing="{ls}" fill="{col}">{esc(t)}</text>')
for lon, lat in [(13.3, 44.3), (14.6, 43.2), (15.3, 42.75), (12.7, 44.6)]: wave(*P(lon, lat))
# Gebiete und Inseln: Textanker nach Kapiteln, keine Messpunkte
for t, lon, lat, s in [('GARGANO', 15.85, 41.72, 8.4), ('ABRUZZEN', 14.05, 42.20, 7.4), ('MARKEN', 13.15, 43.15, 7.4),
                       ('ROMAGNA', 12.42, 43.86, 7.4), ('Isole Tremiti', 15.50, 42.19, 6.4), ('Palagruža', 16.12, 42.45, 6.0),
                       ('Monte Conero', 13.40, 43.47, 6.0)]:
    x, y = P(lon, lat); T(x, y, t, s, 'middle', SERIF, ISL, 'italic', 0.6 if t.isupper() else 0.2)
for t, lon, lat, s in [('Adria', 14.35, 43.55, 11)]:
    x, y = P(lon, lat); T(x, y, t, s, 'middle', SERIF, SUB, 'italic', 0.4)
for name, lon, lat, dx, dy, a in [('Vieste', 16.1833, 41.8833, -14, -16, 'end'), ('Termoli', 15.0, 42.0, 20, 12, 'start'),
                                   ('Pescara', 14.2167, 42.4667, 26, -6, 'start'), ('Ancona', 13.5, 43.6167, 26, -10, 'start'),
                                   ('Rimini', 12.5717, 44.0756, 24, -8, 'start'), ('Ravenna', 12.2833, 44.4917, 24, -6, 'start')]:
    x, y = P(lon, lat); tx, ty = x + dx, y + dy
    o.append(f'<path d="M {x:.2f} {y:.2f} Q {(x+tx)/2:.2f} {y+(ty-y)*0.15:.2f} {tx - (2 if a=="start" else -2):.2f} {ty-2.2:.2f}" fill="none" stroke="{LEAD}" stroke-width="0.45"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.9" fill="{DOT}" stroke="{PAP}" stroke-width="0.5"/>')
    T(tx, ty, name, 6.6, a)
x, y = P(15.75, 42.2167)
o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.1" fill="{LAND}" stroke="{EDGE}" stroke-width="0.6"/>')
T(x, y - 5, 'Pianosa', 6.0, 'middle', SERIF, ISL, 'italic', 0.2)
T(22, 44, 'Vom Gargano bis zum Po-Delta', 22, 'start', SERIF, TIT, 'italic')
T(23, 60, 'Italiens Adriaküste von Vieste bis Porto Garibaldi', 7.6, 'start', SERIF, SUB)
sl = 20 / 60 * S; sx, sy = P(14.75, 43.05)
o.append(f'<path d="M {sx:.2f} {sy-2} L {sx:.2f} {sy} L {sx+sl:.2f} {sy} L {sx+sl:.2f} {sy-2}" fill="none" stroke="#676453" stroke-width="0.7"/>')
T(sx + sl / 2, sy - 5, 'ca. 20 sm', 6.2, 'middle', SANS, SUB)
nx, ny = W - 22, TOP + 16
o.append(f'<path d="M {nx} {ny+16} L {nx} {ny} M {nx-2.6} {ny+5} L {nx} {ny} L {nx+2.6} {ny+5}" fill="none" stroke="#676453" stroke-width="0.7"/>')
T(nx, ny - 3, 'N', 7, 'middle', SERIF, SUB)
T(22, TOP + MH + 18, 'Schematische Gebietsskizze · Norden oben · nicht zur Navigation', 6.6, 'start', SANS, SUB)
T(22, TOP + MH + 30, 'OSM-Grundlage vereinfacht · © OpenStreetMap-Mitwirkende, ODbL 1.0', 5.4, 'start', SANS, FT)
o.append('</svg>')
open(dst, 'w').write('\n'.join(o))
