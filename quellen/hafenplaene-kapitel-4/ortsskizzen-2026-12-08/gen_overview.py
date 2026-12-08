#!/usr/bin/env python3
"""Bandübersicht Norddalmatien als Gebietsskizze (site/PORTOLAN-STYLE.md, Gebietsskizzen; Referenz site/assets/balearen-stilstudie.svg).
Landflächen unverändert aus quellen/hafenplaene-kapitel-4/kapitel4-uebersicht.svg (vereinfachte OSM-Landflächen, 27.11.2026).
Aufruf: gen_overview.py quelle.svg ziel.svg"""
import re, sys, math, xml.etree.ElementTree as ET
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
S = '{http://www.w3.org/2000/svg}'
src, dst = sys.argv[1], sys.argv[2]
root = ET.parse(src).getroot()
def pts(d):
    t = re.findall(r'[MLz]|-?[\d.]+', d); out, cur, i = [], [], 0
    while i < len(t):
        if t[i] == 'M':
            if cur: out.append(cur)
            cur = [(float(t[i+1]), float(t[i+2]))]; i += 3
        elif t[i] == 'L': cur.append((float(t[i+1]), float(t[i+2]))); i += 3
        else:
            if cur: out.append(cur); cur = []
            i += 1
    if cur: out.append(cur)
    return out
land, holes = [], []
for p in root.iter(S + 'path'):
    st = p.get('style') or ''
    if 'fill: #ece6d6' in st: land += [Polygon(c).buffer(0) for c in pts(p.get('d')) if len(c) > 2]
    elif st.startswith('fill: #ffffff; stroke: #1a1a1a'): holes += [Polygon(c).buffer(0) for c in pts(p.get('d')) if len(c) > 2]
MW, MH = 446.4, 538.735319
L = unary_union(land).difference(unary_union(holes)).intersection(box(0, 0, MW, MH))
L = L.simplify(0.25, preserve_topology=True)
TOP, FOOT = 74.0, 44.0
W, H = MW, TOP + MH + FOOT
PAP, LAND, EDGE, HATCH, WAVE = '#faf7ee', '#e4dfc7', '#645f48', '#a5a080', '#9bb7b8'
DOT, LEAD, PLC, ISL, TIT, SUB, FT = '#ad633f', '#8f8c7c', '#3e4039', '#5d5a48', '#38372e', '#777366', '#8b877b'
SERIF = "'DejaVu Serif',Georgia,serif"; SANS = "'DejaVu Sans',Helvetica,Arial,sans-serif"
def ring(r): return 'M ' + ' L '.join(f'{x:.2f} {y+TOP:.2f}' for x, y in r.coords) + ' Z'
polys = [L] if L.geom_type == 'Polygon' else list(L.geoms)
D = ' '.join(ring(p.exterior) + ' ' + ' '.join(ring(i) for i in p.interiors) for p in polys if p.geom_type == 'Polygon' and p.area > 0.4)
# Projektion aus den Gradnetzangaben der Quelle (44°00' bei y 307,3; 44°30' bei 100,1; 15°00' bei x 134,8; 15°30' bei 283,6)
def P(lon, lat): return (134.81 + (lon - 15) * 297.6, 305.3 + (44 - lat) * 414.4 + TOP)
def esc(t): return t.replace('&', '&amp;')
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4:.0f}" height="{H*4:.0f}" viewBox="0 0 {W} {H:.2f}">',
     '<title>Norddalmatien – Gebietsskizze</title>',
     '<metadata>Schematische Gebietsskizze. Landflächen: vereinfachte OSM-Landflächen aus quellen/hafenplaene-kapitel-4/kapitel4-uebersicht.svg (abgerufen 27.11.2026). © OpenStreetMap-Mitwirkende, ODbL 1.0.</metadata>',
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
for x, y in [(40, 330), (95, 520), (230, 470), (20, 250)]: wave(x, y + TOP)
def T(x, y, t, size, a='start', fam=SANS, col=PLC, style='normal', ls=0, weight='normal'):
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{a}" font-family="{fam}" font-size="{size}" font-style="{style}" font-weight="{weight}" letter-spacing="{ls}" fill="{col}">{esc(t)}</text>')
# Inseln und Gebiete (Lage aus der Quelle übernommen)
for t, x, y, s in [('PAG', 108, 98, 8.4), ('DUGI OTOK', 66, 306, 8.4), ('UGLJAN', 175, 276, 6.6), ('PAŠMAN', 226, 322, 6.6),
                   ('KORNATI', 200, 420, 7.6), ('VELEBIT', 300, 100, 8.4), ('ŽIRJE', 322, 480, 6.0)]:
    T(x, y + TOP, t, s, 'middle', SERIF, ISL, 'italic', 0.6)
for t, x, y, s in [('Velebitski kanal', 224, 152, 6.4), ('Kvarnerić', 30, 76, 7.0), ('Adria', 80, 470, 9.5)]:
    T(x, y + TOP, t, s, 'middle', SERIF, SUB, 'italic', 0.4)
# Fünf Orte mit Punkt und Leitlinie
for name, lon, lat, dx, dy, a in [('Pag', 15.0545, 44.4438, 34, -6, 'start'), ('Zadar', 15.2310, 44.1150, 26, -16, 'start'),
                                   ('Biograd', 15.4440, 43.9380, 30, -12, 'start'), ('Šibenik', 15.8900, 43.7350, 10, -10, 'start'),
                                   ('Rogoznica', 15.9690, 43.5264, -30, -2, 'end')]:
    x, y = P(lon, lat); tx, ty = x + dx, y + dy
    o.append(f'<path d="M {x:.2f} {y:.2f} Q {(x+tx)/2:.2f} {y+(ty-y)*0.15:.2f} {tx - (2 if a=="start" else -2):.2f} {ty-2.2:.2f}" fill="none" stroke="{LEAD}" stroke-width="0.45"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.9" fill="{DOT}" stroke="{PAP}" stroke-width="0.5"/>')
    T(tx, ty, name, 6.6, a)
# Titelblock links oben (oberer Abstand verdoppelt)
T(22, 44, 'Norddalmatien', 26, 'start', SERIF, TIT, 'italic')
T(23, 60, 'Von Pag bis Rogoznica', 7.6, 'start', SERIF, SUB)
# Maßstab ca. 10 sm (10 sm = 10′ Breite)
sl = 10 / 60 * 414.4; sx, sy = W - 30 - sl, TOP + MH - 18
o.append(f'<path d="M {sx:.2f} {sy-2} L {sx:.2f} {sy} L {sx+sl:.2f} {sy} L {sx+sl:.2f} {sy-2}" fill="none" stroke="#676453" stroke-width="0.7"/>')
T(sx + sl / 2, sy - 5, 'ca. 10 sm', 6.2, 'middle', SANS, SUB)
# Nordpfeil
nx, ny = W - 22, TOP + 16
o.append(f'<path d="M {nx} {ny+16} L {nx} {ny} M {nx-2.6} {ny+5} L {nx} {ny} L {nx+2.6} {ny+5}" fill="none" stroke="#676453" stroke-width="0.7"/>')
T(nx, ny - 3, 'N', 7, 'middle', SERIF, SUB)
T(22, TOP + MH + 18, 'Schematische Gebietsskizze · Norden oben · nicht zur Navigation', 6.6, 'start', SANS, SUB)
T(22, TOP + MH + 30, 'OSM-Grundlage vereinfacht · © OpenStreetMap-Mitwirkende, ODbL 1.0', 5.4, 'start', SANS, FT)
o.append('</svg>')
open(dst, 'w').write('\n'.join(o))
