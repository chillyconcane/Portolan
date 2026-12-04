import pathlib,sys,json,math,hashlib,shutil,textwrap
R=pathlib.Path(__file__).parent;sys.path.insert(0,str(R));from spec import SPECS,LABELS
sys.path.insert(0,'/tmp/portolan-karten');from land import read_land,clip
import numpy as np
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image,ImageDraw
source=pathlib.Path('/tmp/portolan-medien-20261204/repo/site/portolan-media/render.py');ns={'__file__':str(source)}
# Reuse the established Portolan renderer, without its 21-book generation loop.
# Its imports resolve the existing media module, not this new specification.
sys.path.insert(0,str(source.parent));sys.modules.pop('spec',None)
exec(source.read_text().split('manifest=[]\n',1)[0],ns)
ns.update(R=R,SPECS=SPECS,DATA={k:[v[0]] for k,v in LABELS.items()},EXTRA={k:v[1:] for k,v in LABELS.items()})
books={b['key']:b for b in json.loads(pathlib.Path('/home/oe6pld/Dokumente/ChatGPT/Portolan/test-reihe-20261204/manifest.json').read_text())};lands=read_land();manifest=[]
for key,(bbox,marks) in SPECS.items():
 p=R/'source'/key;p.mkdir(parents=True,exist_ok=True);w,s,e,n=bbox;features=[]
 for num,rings,bb in lands:
  if bb[2]<w or bb[0]>e or bb[3]<s or bb[1]>n:continue
  clipped=[q.tolist() for ring in rings if (q:=clip(ring,bbox)) is not None]
  if clipped:features.append({'type':'Feature','properties':{'osm_coast_polygon':num},'geometry':{'type':'Polygon','coordinates':clipped}})
 (p/'kuestenlinien.geojson').write_text(json.dumps({'type':'FeatureCollection','bbox':bbox,'features':features},separators=(',',':')))
 folder=R/'assets'/key;folder.mkdir(parents=True,exist_ok=True);title=books[key]['title'];title=title.removeprefix('test – ');fig=plt.figure(figsize=(12,8),facecolor=ns['PAPER']);lines=textwrap.wrap(title,39,break_long_words=False);fs=40 if len(lines)==1 else 33
 for j,line in enumerate(lines):fig.text(.075,.86-j*.055,line,fontfamily='DejaVu Serif',fontstyle='italic',fontsize=fs,color='#38372e')
 fig.text(.077,.785-(len(lines)-1)*.055,'PORTOLAN · Gebiet des Revierbands',fontsize=10,color='#7b7869')
 ax=ns['mapdraw'](fig,[.07,.20,.86,.51-(len(lines)-1)*.035],{'slug':key});lat=(s+n)/2;span=(e-w)*111.195*math.cos(math.radians(lat))/1.852;scale=min([2,5,10,20,25,50,100],key=lambda v:abs(v-span*.15));length=scale*1.852/(111.195*math.cos(math.radians(lat)));fig.canvas.draw();a0=ax.transData.transform((w,s));a1=ax.transData.transform((w+length,s));width=(a1[0]-a0[0])/fig.bbox.width;end=.88;start=end-width;y=.145
 fig.add_artist(plt.Line2D([start,end],[y,y],transform=fig.transFigure,color='#676453',lw=1))
 for x in [start,end]:fig.add_artist(plt.Line2D([x,x],[y-.004,y+.004],transform=fig.transFigure,color='#676453',lw=.8))
 fig.text((start+end)/2,y+.012,f'ca. {scale} sm',ha='center',fontsize=8,color='#676453');fig.text(.075,.105,'Schematische Gebietsskizze · Norden oben · nicht zur Navigation',fontsize=9,color='#777366');fig.text(.075,.065,'© OpenStreetMap-Mitwirkende · ODbL 1.0 · Küsten 02.12.2026 · Orte 03./04.12.2026',fontsize=8,color='#777366');ns['save'](fig,folder,'gebietsskizze')
 (p/'README.md').write_text(f'# Gebietsskizze: {title}\n\nZielband: `{books[key]["branch"]}`\n\n## Für die Recherche verwendete Quellen\n\n- Küsten: OpenStreetMap land polygons, vereinfachter EPSG:3857-Datensatz, Stand 02.12.2026 23:00 UTC. Quelle https://osmdata.openstreetmap.de/data/land-polygons.html ; lokales Original SHA-256 `{hashlib.sha256(pathlib.Path("/tmp/portolan-karten/land.zip").read_bytes()).hexdigest()}`. Für diesen Ausschnitt geclippt, Masken vereinigt und zeichnerisch vereinfacht.\n- Orte: fünf belegte OSM-Objekte, IDs, Koordinaten und Abrufweg in `orte.json`; Overpass 03.12.2026 und ergänzend Nominatim 04.12.2026.\n- Lizenz: © OpenStreetMap-Mitwirkende, ODbL 1.0: https://www.openstreetmap.org/copyright\n- Ausschnitt: {bbox}; aus den Kapiteln des Zielbands abgeleitet. Sichtbarer Kontext außerhalb des Reviers ist keine Erweiterung des Buchumfangs.\n- Insel-/Gebietsnamen: schematische Textanker aus Kapitelbezeichnungen; keine Messpunkte.\n\nPNG und SVG mit editierbarer Beschriftung. Originalgeodaten, Ausschnitt und Render-Code bleiben erhalten. Bildentwurf, nicht freigegeben, nicht zur Navigation. Beim Golf von Tarent bestimmt nur der Kapitelname den Ausschnitt, der Quelltext ist noch ein Platzhalter.\n')
 manifest.append({'key':key,'branch':books[key]['branch'],'title':title,'bbox':bbox,'places':[m[0] for m in marks],'png_sha256':hashlib.sha256((folder/'gebietsskizze.png').read_bytes()).hexdigest(),'status':'stored'});print(key,'fertig',flush=True)
(R/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
