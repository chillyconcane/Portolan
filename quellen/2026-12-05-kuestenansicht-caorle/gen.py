import math
# --- Daten ---
CAMP=(45.59913,12.8894)            # Wikidata Q38298051, Campanile del Duomo
CAMP_H=42                          # m, Wikidata
CH_CAMP=(45.6000,12.893056)        # Wikidata Q55606573, Campanile Madonna dell'Angelo
CH_H=26                            # m, Wikidata
LIGHT=(45.6000,12.895)             # List of Lights Nr. 11568: 45°36,0'N 12°53,7'E
LIGHT_H=12                         # m, List of Lights
PSM=(45+35/60,12+52/60)            # Porto Santa Margherita, NGA 19.12
BRG,DIST=5.0,1.6*1852              # NGA Pub. 131, Bild PDF-S. 461
R=6371000
def offs(p,q):
    dn=(q[0]-p[0])*math.pi/180*R; de=(q[1]-p[1])*math.pi/180*R*math.cos(math.radians(p[0])); return de,dn
lat0=CAMP[0]-DIST*math.cos(math.radians(BRG))/(math.pi/180*R)
lon0=CAMP[1]-DIST*math.sin(math.radians(BRG))/(math.pi/180*R*math.cos(math.radians(CAMP[0])))
V=(lat0,lon0)
def bd(q):
    de,dn=offs(V,q); return (math.degrees(math.atan2(de,dn))%360, math.hypot(de,dn))
data={k:bd(v) for k,v in dict(camp=CAMP,church=CH_CAMP,light=LIGHT,psm=PSM).items()}
for k,v in data.items(): print(k,round(v[0],1),round(v[1]))
print('viewer',round(lat0,5),round(lon0,5))
# --- Zeichnung ---
W,H=446.4,176.0
B0,B1=345.0,25.0
X0,X1=13.4,433.0
k=(X1-X0)/((B1-B0)%360)
EX=6
def X(b): return X0+((b-B0)%360)*k
def hy(h,d): return math.degrees(math.atan2(h,d))*k*EX
WL=98.0
INK='#2E241B'; SEP='#6E5B47'; RED='#A3262F'; PAP='#FBF8F1'; LAND='#CFC9C1'
SER="'Bitstream Charter', Charter, Georgia, serif"
o=[]
a=o.append
a(f'<?xml version="1.0" encoding="utf-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W*4:.1f}" height="{H*4:.1f}" viewBox="0 0 {W} {H}" version="1.1">')
a('<metadata>Küstenansicht im Portolan-Stil (site/PORTOLAN-STYLE.md, Ortsskizzen, Entscheidung 5.12.2026), neu gezeichnet am 05.12.2026. Rohgrafik: NGA Pub. 131, 19. Aufl. 2025, PDF-S. 461 / Druck-S. 456, „Campanile di Caorle, bearing 005°, 1.6 miles“ (research/graphics/venedig/SKIZZE-campanile-di-caorle-sec-05-03-caorle-pub131-pdf461.png). Standort aus Peilung 005° und 1,6 sm berechnet; Turmpositionen und -höhen nach Wikidata (Q38298051, Q55606573), Feuer nach List of Lights Nr. 11568 (2011), Küstenverlauf OSM (quellen/gebietsskizze-revier-20261204/kuestenlinien.geojson). Keine Bildfreigabe.</metadata>')
a('<defs><filter id="wob" filterUnits="userSpaceOnUse" x="-20" y="-20" width="500" height="260"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="1.3"/></filter></defs>')
a(f'<rect width="{W}" height="{H}" fill="{PAP}"/>')
def T(x,y,s,size=6.2,anchor='middle',fill=INK,style='italic',weight='normal',halo=False):
    st=f'font-family:{SER};font-size:{size}px;font-style:{style};font-weight:{weight};fill:{fill};text-anchor:{anchor}'
    if halo: a(f'<text x="{x:.2f}" y="{y:.2f}" style="{st};stroke:{PAP};stroke-width:2;stroke-linejoin:round">{s}</text>')
    a(f'<text x="{x:.2f}" y="{y:.2f}" style="{st}">{s}</text>')
# Land: flaches Band (schematisch), Küste durchgehend 300°–030° (OSM)
LB=4.5
a(f'<path filter="url(#wob)" d="M{X0},{WL} L{X0},{WL-LB} L{X1},{WL-LB} L{X1},{WL} Z" style="fill:{LAND};stroke:{INK};stroke-width:1.0;stroke-linejoin:round"/>')
# Bebauung Caorle schematisch gestrichelt (Altstadt etwa 000°–015°)
bc,dc=data['camp']; bl,dl=data['light']
town=[(357.5,3.2),(359.5,4.4),(1.5,3.6),(3.2,4.8),(6.8,4.0),(8.5,5.0),(10.2,3.4),(12.0,4.2),(14.5,3.0)]
d=f'M{X(356.0):.2f},{WL-LB}'
for b,h in town:
    d+=f' L{X(b-0.6):.2f},{WL-LB-h:.2f} L{X(b+0.6):.2f},{WL-LB-h:.2f}'
d+=f' L{X(16.0):.2f},{WL-LB}'
a(f'<path d="{d}" style="fill:{PAP};stroke:{INK};stroke-width:0.6;stroke-dasharray:1.4,1.2"/>')
# Campanile del Duomo (rund, Kegeldach)
cx=X(bc); th=hy(CAMP_H,dc); w=1.6
top=WL-th
a(f'<path filter="url(#wob)" d="M{cx-w:.2f},{WL-LB} L{cx-w:.2f},{top+5.5:.2f} L{cx:.2f},{top:.2f} L{cx+w:.2f},{top+5.5:.2f} L{cx+w:.2f},{WL-LB} Z" style="fill:{LAND};stroke:{INK};stroke-width:1.0;stroke-linejoin:round"/>')
a(f'<line x1="{cx:.2f}" y1="{top-3:.2f}" x2="{cx:.2f}" y2="{top-22:.2f}" style="stroke:{SEP};stroke-width:0.45;stroke-dasharray:1.2,1.6"/>')
T(cx,top-31,'Campanile del Duomo',6.6)
T(cx,top-24,f'005° · {CAMP_H} m',6.2)
# Kirche Madonna dell'Angelo mit Campanile und Feuer
bh,dh=data['church']
chx=X(bh); chh=hy(CH_H,dh)
# Kirchenschiff schematisch gestrichelt, rechts vom Turm
lx=chx
a(f'<path d="M{chx-0.4:.2f},{WL-LB} L{chx-0.4:.2f},{WL-LB-5:.2f} L{chx+14:.2f},{WL-LB-5:.2f} L{chx+14:.2f},{WL-LB}" style="fill:{PAP};stroke:{INK};stroke-width:0.6;stroke-dasharray:1.4,1.2"/>')
w2=1.4; top2=WL-chh
a(f'<path filter="url(#wob)" d="M{chx-w2:.2f},{WL-LB} L{chx-w2:.2f},{top2+3.5:.2f} L{chx:.2f},{top2:.2f} L{chx+w2:.2f},{top2+3.5:.2f} L{chx+w2:.2f},{WL-LB} Z" style="fill:{LAND};stroke:{INK};stroke-width:1.0;stroke-linejoin:round"/>')
# Feuer (Stern) in 12 m Höhe nach LoL-Position
ly=WL-hy(LIGHT_H,dl)
def star(x,y,r=3.4):
    pts=[]
    for i in range(10):
        ang=math.radians(-90+i*36); rr=r if i%2==0 else r*0.42
        pts.append(f'{x+rr*math.cos(ang):.2f},{y+rr*math.sin(ang):.2f}')
    a(f'<polygon points="{" ".join(pts)}" style="fill:{RED};stroke:none"/>')
star(lx,ly)
a(f'<line x1="{chx:.2f}" y1="{top2-3:.2f}" x2="{chx:.2f}" y2="{top2-15:.2f}" style="stroke:{SEP};stroke-width:0.45;stroke-dasharray:1.2,1.6"/>')
T(chx+2,top2-31,'Madonna dell’Angelo',6.6,anchor='start')
T(chx+2,top2-24,f'Kirche mit Campanile {CH_H} m',6.2,anchor='start')
T(lx+4,ly-6,'Fl(2) 6 s 12 m',5.8,anchor='start',fill=RED,halo=True)
# Wasserlinie mit Strichen
for i,(dy,sw) in enumerate([(0,1.1),(2.2,0.5),(3.8,0.4),(5.2,0.3)]):
    a(f'<line filter="url(#wob)" x1="{X0}" y1="{WL+dy:.2f}" x2="{X1}" y2="{WL+dy:.2f}" style="stroke:{INK};stroke-width:{sw}"/>')
# Peilungsskala
for b in range(345,386,5):
    bb=b%360; x=X(bb)
    T(x,WL+13,f'{bb:03d}°',5.4,fill=SEP)
# Porto Santa Margherita unten
T((X(356)+X(16))/2,WL+25,'Caorle',9,weight='bold')
# Fußzeilen
T(X0,149,'Caorle, Küstenansicht von See',13.5,anchor='start',weight='bold')
T(X0,160.5,'Vom Standort 1,6 sm S des Campanile (Peilung 005°) · Turmhöhen nach Wikidata, Feuer nach List of Lights, sonst schematisch (gestrichelt), 6-fach überhöht · Skizze, nicht zur Navigation',5.2,anchor='start',fill=SEP)
T(X0,170,'Kartendaten © OpenStreetMap-Mitwirkende (ODbL) · Feuer nach NGA List of Lights Nr. 11568 (am Kirchturm) · Turmdaten nach Wikidata (CC0) · Seitenlage über Peilungen berechnet',5.0,anchor='start',fill=SEP,style='normal')
a('</svg>')
import sys
open(sys.argv[1] if len(sys.argv)>1 else 'ansicht.svg','w').write('\n'.join(o))
