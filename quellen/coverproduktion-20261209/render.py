import sys,json,math,textwrap,hashlib,datetime
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Rectangle
from matplotlib.offsetbox import OffsetImage,AnnotationBbox
from PIL import Image,ImageOps,ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parent))
from books import B
SPECS={k:(v['bbox'],[]) for k,v in B.items()}
DATA={k:(v['regions'][0],v['paras'][0]) for k,v in B.items()}
EXTRA={k:v['regions'][1:] for k,v in B.items()}
METHOD='Die Informationen werden aus nautischen Publikationen, amtlichen Angaben und ergänzenden Recherchen zusammengestellt. Quellen und ihr Stand werden dokumentiert; offene Fragen bleiben kenntlich.'
R=Path(__file__).resolve().parent;OUT=R/'assets';OUT.mkdir(exist_ok=True)
BOOKS=json.loads((R/'inventory.json').read_text())
ONLY=sys.argv[1:]
if ONLY:BOOKS=[b for b in BOOKS if b['slug'] in ONLY]
LOGO=Image.open(R/'logo.png')
plt.rcParams.update({'svg.fonttype':'none','font.family':'DejaVu Sans','savefig.dpi':180})
PAPER='#faf7ee';BLUE='#2449B5';RED='#B22E62';BG='#F6F7FC';INK='#20283B'
def simplify(points,tol):
 a=np.asarray(points);v=a[-1]-a[0];den=v@v;t=np.clip(((a-a[0])@v)/den,0,1) if den else np.zeros(len(a));d=((a-a[0]+0)-(a[0]+t[:,None]*v-a[0]))**2;dd=d.sum(axis=1);i=int(dd.argmax())
 if len(a)<4 or dd[i]<tol*tol:return a[[0,-1]] if len(a)>2 else a
 return np.vstack([simplify(a[:i+1],tol)[:-1],simplify(a[i:],tol)])
def save(fig,folder,name):
 fig.savefig(folder/(name+'.png'),facecolor=fig.get_facecolor());fig.savefig(folder/(name+'.svg'),facecolor=fig.get_facecolor());p=folder/(name+'.svg');p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n');plt.close(fig)
def wrap(s,width):return textwrap.wrap(s,width=width,break_long_words=False,break_on_hyphens=False)
def mapdraw(fig,rect,b,markers=True):
 key=b['slug'];west,south,east,north=SPECS[key][0];dx=east-west;dy=north-south
 ax=fig.add_axes(rect);ax.set_facecolor(PAPER);cosl=math.cos(math.radians((north+south)/2));dxv=dx*1.07;dyv=dy*1.08;ratio=(rect[2]*fig.get_figwidth()/(rect[3]*fig.get_figheight()))/cosl
 if dxv/dyv<ratio:dxv=dyv*ratio
 else:dyv=dxv/ratio
 cx=(west+east)/2;cy=(south+north)/2;ax.set_xlim(cx-dxv/2,cx+dxv/2);ax.set_ylim(cy-dyv/2,cy+dyv/2);ax.set_aspect(1/cosl);ax.axis('off')
 geo=json.loads((R/'source'/key/'kuestenlinien.geojson').read_text())
 # Union the tiled land polygons in a local mask: tile edges must not become fictional coasts.
 from PIL import ImageDraw
 W0=cx-dxv/2;E0=cx+dxv/2;S0=cy-dyv/2;N0=cy+dyv/2;mw,mh=1400,1100;mask=Image.new('L',(mw,mh),0);draw=ImageDraw.Draw(mask)
 def px(ring):return [((x-W0)/(E0-W0)*(mw-1),(y-S0)/(N0-S0)*(mh-1)) for x,y in ring]
 for feat in geo['features']:
  rings=feat['geometry']['coordinates'];draw.polygon(px(rings[0]),fill=1)
  for ring in rings[1:]:draw.polygon(px(ring),fill=0)
 z=np.array(mask);xx=np.linspace(W0,E0,mw);yy=np.linspace(S0,N0,mh)
 fill=ax.contourf(xx,yy,z,levels=[.5,1.5],colors=['#e9e4d1'],hatches=['/'],zorder=2)
 fill.set_edgecolor('#bdb89f');fill.set_linewidth(0)
 coast=ax.contour(xx,yy,z,levels=[.5],colors=['#645f48'],linewidths=.85,zorder=3)
 segments=coast.allsegs[0];coast.remove()
 for seg in segments:
  if len(seg)<12:continue
  pts=simplify(seg,min(dx,dy)*.0023)
  line,=ax.plot(pts[:,0],pts[:,1],color='#645f48',lw=.9,zorder=3)
  line.set_sketch_params(scale=.55,length=130,randomness=1.5)
 # A few quiet sea strokes, only where the stored land mask says water.
 for fx,fy in [(.22,.38),(.60,.54),(.43,.23)]:
  ix,iy=int(fx*(mw-1)),int(fy*(mh-1))
  if z[iy,ix]:continue
  wx=west+dx*fx;wy=south+dy*fy
  for row in range(2):
   xs=np.linspace(wx-dx*.035,wx+dx*.035,50);ys=wy+dy*row*.012+dy*.004*np.sin(np.linspace(0,2*np.pi,50));ax.plot(xs,ys,color='#9bb7b8',lw=.65,zorder=1)

 factor=(fig.get_figwidth()/12)**.65
 if markers:
  places=json.loads((R/'source'/key/'orte.json').read_text())['places'];occupied=[]
  # Place labels in screen space, avoiding labels, markers and region names.
  for label,x,y in [DATA[key][0]]+EXTRA.get(key,[]):
   ax.text(x,y,label,ha='center',va='center',fontfamily='DejaVu Serif',fontstyle='italic',fontsize=11.2*factor,color='#5d5a48',zorder=5)
  fig.canvas.draw();renderer=fig.canvas.get_renderer();occupied=[t.get_window_extent(renderer).expanded(1.05,1.3) for t in ax.texts]
  for c in places:
   node=c['osm'];x,y=node['lon'],node['lat'];ax.scatter([x],[y],s=22,color='#ad633f',edgecolors=PAPER,linewidth=.7,zorder=7)
   label=c['label'];label='Sant Francesc\nde Formentera' if label.startswith('Sant Francesc') else label
   for ox,oy in [(10,12),(-10,12),(12,-14),(-12,-14),(18,28),(-18,28),(22,-30),(-22,-30),(30,2),(-30,2),(4,40),(-4,-40)]:
    ann=ax.annotate(label,(x,y),xytext=(ox,oy),textcoords='offset points',ha='left' if ox>=0 else 'right',va='center',fontsize=8.5*factor,color='#3e4039',arrowprops=dict(arrowstyle='-',lw=.45,color='#8f8c7c'),zorder=8)
    fig.canvas.draw();box=ann.get_window_extent(renderer)
    if not any(box.overlaps(q) for q in occupied):break
    ann.remove()
   else:
    ann=ax.annotate(label,(x,y),xytext=(8,8),textcoords='offset points',fontsize=8*factor,color='#3e4039',zorder=8);fig.canvas.draw();box=ann.get_window_extent(renderer)
   occupied.append(box.expanded(1.05,1.25))
 return ax
manifest=[]
for bi,b in enumerate(BOOKS):
 key=b['slug'];folder=OUT/key;folder.mkdir(exist_ok=True);short=b['library']['title_short'];title=b['library']['title'];subtitle=title.split(' – ',1)[1] if ' – ' in title else title if title!=short else ''
 # Strip duplicate leading book name from a purely descriptive long title.
 if subtitle==title and subtitle.startswith(short):subtitle=subtitle[len(short):].strip(' –,')
 (folder/'buchdaten.json').write_text(json.dumps({'book_branch':b['branch'],'source_commit':b['sha'],'title':title,'title_short':short,'subtitle':subtitle,'source':'library.json and book ghostwriter.yml; project.title is empty in current book config'},ensure_ascii=False,indent=2)+'\n')
 fig=plt.figure(figsize=(12,8),facecolor=PAPER);name_lines=wrap(short,33)
 fs=42 if len(short)<25 else 34
 for j,ln in enumerate(name_lines):fig.text(.075,.86-j*.055,ln,fontfamily='DejaVu Serif',fontstyle='italic',fontsize=fs,color='#38372e')
 if subtitle:fig.text(.077,.79-(len(name_lines)-1)*.055,'\n'.join(wrap(subtitle,90)),fontfamily='DejaVu Serif',fontsize=11,color='#7b7869',va='top')
 ax=mapdraw(fig,[.07,.18,.86,.54-(len(name_lines)-1)*.04],b)
 west,south,east,north=SPECS[key][0];lat=(north+south)/2;span=(east-west)*111.195*math.cos(math.radians(lat))/1.852;target=span*.15
 scale=min([5,10,20,25,50,100,150,200,300,500],key=lambda v:abs(v-target));length=scale*1.852/(111.195*math.cos(math.radians(lat)));sx=east-length-(east-west)*.06;sy=south+(north-south)*.035
 fig.canvas.draw()
 a0=ax.transData.transform((sx,sy));a1=ax.transData.transform((sx+length,sy));barw=(a1[0]-a0[0])/fig.bbox.width
 end=.88;start=end-barw;bar_y=.148
 fig.add_artist(plt.Line2D([start,end],[bar_y,bar_y],transform=fig.transFigure,color='#676453',lw=1))
 for xx in [start,end]:fig.add_artist(plt.Line2D([xx,xx],[bar_y-.004,bar_y+.004],transform=fig.transFigure,color='#676453',lw=.8))
 fig.text((start+end)/2,bar_y+.012,f'ca. {scale} sm',ha='center',fontsize=8,color='#676453')
 fig.text(.075,.105,'Schematische Gebietsskizze · Norden oben · nicht zur Navigation',fontsize=9,color='#777366')
 fig.text(.075,.065,'© OpenStreetMap-Mitwirkende · ODbL 1.0 · Küsten 02.12.2026 · Orte 09.12.2026',fontsize=8,color='#777366');save(fig,folder,'gebietsskizze')
 # Front cover: editable SVG typography and geodata, raster only for logo reference elsewhere.
 fig=plt.figure(figsize=(6,9),facecolor=BG);fig.text(.085,.935,'Portolan',fontfamily='DejaVu Serif',fontsize=23,color=BLUE);fig.add_artist(plt.Line2D([.085,.915],[.905,.905],transform=fig.transFigure,color='#aeb5c2',lw=.6))
 fig.text(.085,.817,'REVIERFÜHRER MITTELMEER',fontsize=8.5,color=RED,fontweight='medium')
 lines=wrap(short,21);fs=40 if len(lines)==1 else 31 if len(lines)==2 else 26
 for j,ln in enumerate(lines):
  art=fig.text(.08,.724-j*.062,ln,fontfamily='DejaVu Serif',fontstyle='italic',fontsize=fs,color=INK)
  fig.canvas.draw()
  while art.get_window_extent(fig.canvas.get_renderer()).x1>fig.bbox.width*.92:
   fs-=1;art.set_fontsize(fs);fig.canvas.draw()
 if subtitle:fig.text(.085,.67-(len(lines)-1)*.062,'\n'.join(wrap(subtitle,42)),fontsize=11,color=INK,va='top',linespacing=1.5)
 fig.add_artist(Rectangle((.07,.11),.86,.465,transform=fig.transFigure,facecolor=PAPER,edgecolor='none',zorder=0))
 mapdraw(fig,[.085,.12,.83,.44],b,markers=True)
 fig.text(.085,.073,'© OpenStreetMap-Mitwirkende · ODbL 1.0',fontsize=6.5,color='#62665d');save(fig,folder,'front')
 # Back: no seal or watermark; four book-specific paragraphs, quiet footer.
 paras=DATA[key][1].split('|')+[METHOD];assert len(paras)==4
 (folder/'rueckseitentext.md').write_text('\n\n'.join(paras)+'\n')
 fig=plt.figure(figsize=(6,9),facecolor=BG);y=.49;size=10.4;lineheight=14.0/648
 for para in paras:
  ls=[];line=''
  for word in para.split():
   test=(line+' '+word).strip();art=fig.text(.09,y,test,fontsize=size)
   fig.canvas.draw();fits=art.get_window_extent(fig.canvas.get_renderer()).width<fig.bbox.width*.82;art.remove()
   if not fits and line:ls.append(line);line=word
   else:line=test
  if line:ls.append(line)
  for line in ls:fig.text(.09,y-lineheight*.78,line,fontsize=size,color=INK,va='baseline');y-=lineheight
  y-=.016
 assert y>.105,(key,y)
 for yy in [.089,.079]:
  xs=np.linspace(.09,.27,80);ys=yy+.0045*np.sin(np.linspace(0,2*np.pi,80));fig.add_artist(plt.Line2D(xs,ys,transform=fig.transFigure,color=BLUE,lw=.9))
 fig.add_artist(plt.Line2D([.09,.12],[.063,.063],transform=fig.transFigure,color=RED,lw=1.1));fig.text(.09,.043,'REVIERFÜHRER MITTELMEER',fontsize=7.6,color=BLUE)
 fig.add_artist(plt.Line2D([.79,.91],[.063,.063],transform=fig.transFigure,color=RED,lw=1));fig.text(.91,.043,'Portolan',ha='right',fontfamily='DejaVu Serif',fontsize=12,color=BLUE);save(fig,folder,'back')
 # Illustrative spine, explicitly not a measured printer spine.
 fig=plt.figure(figsize=(.9,9),facecolor=BG);axlogo=fig.add_axes([.09,.84,.82,.082]);axlogo.imshow(LOGO);axlogo.axis('off')
 spinefs=22;spinetext=short
 if len(short)>65:spinetext='\n'.join(wrap(short,55))
 spineart=fig.text(.6,.75,spinetext,rotation=270,rotation_mode='anchor',ha='left',va='center',fontfamily='DejaVu Serif',fontstyle='italic',fontsize=spinefs,color=INK,linespacing=1.15)
 fig.canvas.draw()
 while spineart.get_window_extent(fig.canvas.get_renderer()).y0<fig.bbox.height*.16 and spinefs>12:
  spinefs-=.5;spineart.set_fontsize(spinefs);fig.canvas.draw()
 assert spineart.get_window_extent(fig.canvas.get_renderer()).y0>=fig.bbox.height*.15,(key,'Rückentitel passt nicht')
 fig.add_artist(plt.Line2D([.16,.84],[.108,.108],transform=fig.transFigure,color=RED,lw=1));fig.text(.5,.077,'Portolan',ha='center',fontfamily='DejaVu Serif',fontsize=8.5,color=BLUE);save(fig,folder,'spine')
 imgs=[Image.open(folder/(x+'.png')).convert('RGB') for x in ['back','spine','front']];canvas=Image.new('RGB',(sum(i.width for i in imgs),imgs[0].height),'#F6F7FC');x=0
 for im in imgs:canvas.paste(im,(x,0));x+=im.width
 canvas.save(folder/'umschlag-vorschau.png')
 readme=f'''# {short}: Medienentwürfe\n\nBuchbranch `{b['branch']}`, geprüfter Buchstand `{b['sha']}`. Titel/Abdeckung: aktuelles `library.json` und Kapitelstruktur.\n\n- `gebietsskizze.svg` / `.png`: schematische Übersicht mit OSM-Orten und Gebiets-/Inselnamen, ungefährer Maßstabsleiste.\n- `front`, `back`, `spine` jeweils `.svg` / `.png`: vollständiger Gestaltungsentwurf. SVG enthält editierbaren Text und Vektor-Küsten.\n- `umschlag-vorschau.png`: Rückseite – Rücken – Vorderseite.\n- `rueckseitentext.md`: drei individuelle Revierabsätze und ein Methodenabsatz.\n\n**Gestaltungsentwurf, nicht druckfertig.** Die Arbeitsfläche der Vorder-/Rückseite entspricht nur dem Seitenverhältnis der Stilreferenz, nicht einer Druckformatentscheidung. Die Rückenbreite ist eine illustrative Vorschau; endgültige Breite und Beschnitt erst aus Papier, Seitenzahl und Druckvorgaben bestimmen. Keine ISBN, Auflage oder Bildfreigabe erfunden.\n\n## Herkunft\n\nKartendaten © OpenStreetMap-Mitwirkende, ODbL 1.0: https://www.openstreetmap.org/copyright. Küsten aus `simplified-land-polygons-complete-3857` (Stand der Datei 02.12.2026), auf den Bandausschnitt zugeschnitten; Ortskoordinaten als OSM-Ortsobjekte, abgerufen am 09.12.2026 (Overpass bzw. Nominatim). Ausschnitt und OSM-Objekte unter source/ dokumentiert; die Ortsliste der Bandplanung ist ungeprüft, die Marker sind nur Orientierung. Rohdaten sind im Buch erhalten. Kein Live-Datenstand behauptet.\n\nCoverstil und Logo: bestätigte Portolan-Referenzen in `site/COVERREGELWERK.md` und `site/logo.png` auf main. Schriften: DejaVu Serif / Sans (lokal verfügbar), als vergleichbare Gestaltungsschriften; für den endgültigen Satz gemäß Stilprofil abgleichen. Text und Geometrie werden deterministisch gesetzt, nicht als neues KI-Rasterbild generiert. Logo ist eingebettetes Raster, keine behauptete Vektor-Reinzeichnung.\n'''
 (folder/'README.md').write_text(readme)
 entry={'book_branch':b['branch'],'slug':key,'source_commit':b['sha'],'title':short,'status':'draft','scale_nm':scale,'files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.iterdir()) if p.is_file()}}
 manifest.append(entry);(R/'rendered.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2));print(key,'fertig',flush=True)
