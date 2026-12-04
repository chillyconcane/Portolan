import sys,json,math,textwrap,hashlib,datetime
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.text import Text
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Rectangle
from matplotlib.offsetbox import OffsetImage,AnnotationBbox
from PIL import Image,ImageOps,ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spec import SPECS
from content import DATA,EXTRA,METHOD
R=Path(__file__).resolve().parent;OUT=R/'assets';OUT.mkdir(exist_ok=True)
BOOKS=json.loads((R/'inventory.json').read_text());LOGO=Image.open(R/'logo.png')
SHARD=int(sys.argv[1]) if len(sys.argv)>1 else 0
SHARDS=int(sys.argv[2]) if len(sys.argv)>2 else 1
BOOKS=[b for i,b in enumerate(BOOKS) if i%SHARDS==SHARD]
QA=[]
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
 ax=fig.add_axes(rect);ax.set_facecolor(PAPER);ax.set_xlim(west-dx*.035,east+dx*.035);ax.set_ylim(south-dy*.04,north+dy*.04);ax.set_aspect(1/math.cos(math.radians((north+south)/2)));ax.axis('off')
 geo=json.loads((R/'source'/key/'kuestenlinien.geojson').read_text())
 # Union the tiled land polygons in a local mask: tile edges must not become fictional coasts.
 from PIL import ImageDraw
 mw,mh=1300,1000;mask=Image.new('L',(mw,mh),0);draw=ImageDraw.Draw(mask)
 def px(ring):return [((x-west)/dx*(mw-1),(y-south)/dy*(mh-1)) for x,y in ring]
 for feat in geo['features']:
  rings=feat['geometry']['coordinates'];draw.polygon(px(rings[0]),fill=1)
  for ring in rings[1:]:draw.polygon(px(ring),fill=0)
 z=np.array(mask);xx=np.linspace(west,east,mw);yy=np.linspace(south,north,mh)
 fill=ax.contourf(xx,yy,z,levels=[.5,1.5],colors=['#e9e4d1'],hatches=['/'],zorder=2)
 fill.set_edgecolor('#bdb89f');fill.set_linewidth(0)
 coast=ax.contour(xx,yy,z,levels=[.5],colors=['#645f48'],linewidths=.85,zorder=3)
 segments=coast.allsegs[0];coast.remove()
 for segment in segments:
  # The clipping frame is not a coastline; never draw artificial border segments.
  edge=(np.abs(segment[:,0]-west)<dx/(mw-1)*1.5)|(np.abs(segment[:,0]-east)<dx/(mw-1)*1.5)|(np.abs(segment[:,1]-south)<dy/(mh-1)*1.5)|(np.abs(segment[:,1]-north)<dy/(mh-1)*1.5)
  cuts=np.where(np.diff(edge.astype(int))!=0)[0]+1
  for seg in np.split(segment,cuts):
   if len(seg)<8:continue
   if (abs(seg[0,0]-west)<dx/(mw-1)*1.5 or abs(seg[0,0]-east)<dx/(mw-1)*1.5 or abs(seg[0,1]-south)<dy/(mh-1)*1.5 or abs(seg[0,1]-north)<dy/(mh-1)*1.5):continue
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
   if not label:continue
   ax.text(x,y,label,ha='center',va='center',fontfamily='DejaVu Serif',fontstyle='italic',fontsize=11.2*factor,color='#5d5a48',zorder=5)
  fig.canvas.draw();renderer=fig.canvas.get_renderer();occupied=[t.get_window_extent(renderer).expanded(1.05,1.3) for t in ax.texts]
  for c in places:
   node=c['point'];x,y=node['lon'],node['lat'];ax.scatter([x],[y],s=22,color='#ad633f',edgecolors=PAPER,linewidth=.7,zorder=7)
   label=c['label'];label='Sant Francesc\nde Formentera' if label.startswith('Sant Francesc') else label
   original_label=label
   font=FontProperties(family='DejaVu Sans',size=8.5*factor)
   for width in range(len(original_label),3,-1):
    label='\n'.join(textwrap.wrap(original_label,width=width,break_long_words=True,break_on_hyphens=True))
    if max(renderer.get_text_width_height_descent(t,font,False)[0] for t in label.split('\n'))<ax.bbox.width-10:break
   for ox,oy in [(10,12),(-10,12),(12,-14),(-12,-14),(18,28),(-18,28),(22,-30),(-22,-30),(30,2),(-30,2),(4,40),(-4,-40)]:
    ann=ax.annotate(label,(x,y),xytext=(ox,oy),textcoords='offset points',ha='left' if ox>=0 else 'right',va='center',fontsize=8.5*factor,color='#3e4039',arrowprops=dict(arrowstyle='-',lw=.45,color='#8f8c7c'),zorder=8)
    fig.canvas.draw();box=Text.get_window_extent(ann,renderer)
    if ax.bbox.contains(box.x0-2,box.y0-2) and ax.bbox.contains(box.x1+2,box.y1+2) and not any(box.overlaps(q) for q in occupied):break
    ann.remove()
   else:
    ann=ax.annotate(label,(x,y),xytext=(-8 if x>(west+east)/2 else 8,8),textcoords='offset points',ha='right' if x>(west+east)/2 else 'left',fontsize=8*factor,color='#3e4039',zorder=8);fig.canvas.draw();box=Text.get_window_extent(ann,renderer)
   # Clamp final text box to the map panel; source coordinates stay fixed.
   for _ in range(3):
    box=Text.get_window_extent(ann,renderer); bounds=ax.bbox
    shiftx=max(bounds.x0+4-box.x0,0)+min(bounds.x1-4-box.x1,0)
    shifty=max(bounds.y0+4-box.y0,0)+min(bounds.y1-4-box.y1,0)
    if abs(shiftx)+abs(shifty)<.1:break
    tx,ty=ann.get_position();ann.set_position((tx+shiftx*72/fig.dpi,ty+shifty*72/fig.dpi));fig.canvas.draw()
   box=Text.get_window_extent(ann,renderer)
   assert ax.bbox.contains(box.x0,box.y0) and ax.bbox.contains(box.x1,box.y1),(key,label,box,ax.bbox)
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
 fig.text(.075,.065,'Küste © OpenStreetMap-Mitwirkende · ODbL 1.0 · 02.12.2026 · Orte: belegte nautische Quellen',fontsize=8,color='#777366');save(fig,folder,'gebietsskizze')
 # Front cover: editable SVG typography and geodata, raster only for logo reference elsewhere.
 fig=plt.figure(figsize=(6,9),facecolor=BG);fig.text(.085,.935,'Portolan',fontfamily='DejaVu Serif',fontsize=23,color=BLUE);fig.add_artist(plt.Line2D([.085,.915],[.905,.905],transform=fig.transFigure,color='#aeb5c2',lw=.6))
 fig.text(.085,.817,'REVIERFÜHRER MITTELMEER',fontsize=8.5,color=RED,fontweight='medium')
 lines=wrap(short,21);fs=40 if len(lines)==1 else 31 if len(lines)==2 else 26
 title_step=min(.062,.21/max(1,len(lines)-1))
 for j,ln in enumerate(lines):
  art=fig.text(.08,.724-j*title_step,ln,fontfamily='DejaVu Serif',fontstyle='italic',fontsize=fs,color=INK)
  fig.canvas.draw()
  while art.get_window_extent(fig.canvas.get_renderer()).x1>fig.bbox.width*.92:
   fs-=1;art.set_fontsize(fs);fig.canvas.draw()
 if subtitle:fig.text(.085,.67-(len(lines)-1)*.062,'\n'.join(wrap(subtitle,42)),fontsize=11,color=INK,va='top',linespacing=1.5)
 fig.add_artist(Rectangle((.07,.11),.86,.365,transform=fig.transFigure,facecolor=PAPER,edgecolor='none',zorder=0))
 cax=mapdraw(fig,[.085,.145,.83,.32],b,markers=True)
 cwest,csouth,ceast,cnorth=SPECS[key][0];clat=(csouth+cnorth)/2;cspan=(ceast-cwest)*111.195*math.cos(math.radians(clat))/1.852;cscale=min([1,2,5,10,20,25,50,100,150,200,300,500],key=lambda v:abs(v-cspan*.15));clength=cscale*1.852/(111.195*math.cos(math.radians(clat)));fig.canvas.draw();c0=cax.transData.transform((cwest,csouth));c1=cax.transData.transform((cwest+clength,csouth));cwidth=(c1[0]-c0[0])/fig.bbox.width;cend=.88;cstart=cend-cwidth;cy=.122
 fig.add_artist(plt.Line2D([cstart,cend],[cy,cy],transform=fig.transFigure,color='#676453',lw=.7))
 for cx in [cstart,cend]:fig.add_artist(plt.Line2D([cx,cx],[cy-.0025,cy+.0025],transform=fig.transFigure,color='#676453',lw=.7))
 fig.text((cstart+cend)/2,cy+.008,f'ca. {cscale} sm',ha='center',fontsize=5.8,color='#676453')
 fig.text(.085,.087,'Schematische Gebietsskizze · Norden oben · nicht zur Navigation',fontsize=5.6,color='#62665d')
 fig.text(.085,.067,'© OpenStreetMap-Mitwirkende · ODbL 1.0 · Ortsquellen dokumentiert',fontsize=5.6,color='#62665d');save(fig,folder,'front')
 # Back: three manuscript-derived paragraphs and one shared methods paragraph.
 paras=DATA[key][1].split('|')+[METHOD];assert len(paras)==4
 (folder/'rueckseitentext.md').write_text('\n\n'.join(paras)+'\n')
 fig=plt.figure(figsize=(6,9),facecolor=BG);y=.49
 from matplotlib.font_manager import FontProperties
 fig.canvas.draw();rr=fig.canvas.get_renderer()
 for size in [10.4,10.2,10,9.8,9.6,9.4,9.2,9,8.8,8.6,8.4,8.2]:
  font=FontProperties(family='DejaVu Sans',size=size);wrapped=[]
  for para in paras:
   ls=[];line=''
   for word in para.split():
    test=(line+' '+word).strip();width=rr.get_text_width_height_descent(test,font,False)[0]
    if width>fig.bbox.width*.82 and line:ls.append(line);line=word
    else:line=test
   if line:ls.append(line)
   wrapped.append(ls)
  lineheight=(size+2.0)/648
  if .49-sum(map(len,wrapped))*lineheight-len(paras)*.014>.108:break
 for ls in wrapped:
  for line in ls:fig.text(.09,y,line,fontsize=size,color=INK,va='top');y-=lineheight
  y-=.014
 QA.append({'slug':key,'back_font_pt':size,'back_bottom':y,'back_paragraphs':len(paras)})
 assert y>.105,(key,y)
 for yy in [.089,.079]:
  xs=np.linspace(.09,.27,80);ys=yy+.0045*np.sin(np.linspace(0,2*np.pi,80));fig.add_artist(plt.Line2D(xs,ys,transform=fig.transFigure,color=BLUE,lw=.9))
 fig.add_artist(plt.Line2D([.09,.12],[.063,.063],transform=fig.transFigure,color=RED,lw=1.1));fig.text(.09,.043,'REVIERFÜHRER MITTELMEER',fontsize=7.6,color=BLUE)
 fig.add_artist(plt.Line2D([.79,.91],[.063,.063],transform=fig.transFigure,color=RED,lw=1));fig.text(.91,.043,'Portolan',ha='right',fontfamily='DejaVu Serif',fontsize=12,color=BLUE);save(fig,folder,'back')
 QA[-1]['front_title_lines']=len(lines)
 QA[-1]['front_title_font_pt']=fs
 # Illustrative spine, explicitly not a measured printer spine.
 fig=plt.figure(figsize=(.9,9),facecolor=BG);axlogo=fig.add_axes([.09,.84,.82,.082]);axlogo.imshow(LOGO);axlogo.axis('off')
 spinefs=22;spinetext=short
 if len(short)>65:spinetext='\n'.join(wrap(short,55))
 spineart=fig.text(.6,.75,spinetext,rotation=270,rotation_mode='anchor',ha='left',va='center',fontfamily='DejaVu Serif',fontstyle='italic',fontsize=spinefs,color=INK,linespacing=1.15)
 fig.canvas.draw()
 while spineart.get_window_extent(fig.canvas.get_renderer()).y0<fig.bbox.height*.16 and spinefs>12:
  spinefs-=.5;spineart.set_fontsize(spinefs);fig.canvas.draw()
 assert spineart.get_window_extent(fig.canvas.get_renderer()).y0>=fig.bbox.height*.15,(key,'Rückentitel passt nicht')
 QA[-1]['spine_font_pt']=spinefs
 QA[-1]['spine_bottom_fraction']=spineart.get_window_extent(fig.canvas.get_renderer()).y0/fig.bbox.height
 (R/f'qa-{SHARD}.json').write_text(json.dumps(QA,ensure_ascii=False,indent=2))
 fig.add_artist(plt.Line2D([.16,.84],[.108,.108],transform=fig.transFigure,color=RED,lw=1));fig.text(.5,.077,'Portolan',ha='center',fontfamily='DejaVu Serif',fontsize=8.5,color=BLUE);save(fig,folder,'spine')
 imgs=[Image.open(folder/(x+'.png')).convert('RGB') for x in ['back','spine','front']];canvas=Image.new('RGB',(sum(i.width for i in imgs),imgs[0].height),'#F6F7FC');x=0
 for im in imgs:canvas.paste(im,(x,0));x+=im.width
 canvas.save(folder/'umschlag-vorschau.png')
 readme=f'''# {short}: Medienentwürfe\n\nBuchbranch `{b['branch']}`, dokumentierter Quellenstand des Buchbranchs `{b['sha']}`. Titel/Abdeckung: geprüfte Band-Zieldaten und Manuskriptspezifikation. Keine Behauptung eines hier neu abgerufenen GitHub-HEADs.\n\n- `gebietsskizze.svg` / `.png`: schematische Übersicht mit belegten nautischen Ortspositionen und Gebiets-/Inselnamen, ungefährer Maßstabsleiste.\n- `front`, `back`, `spine` jeweils `.svg` / `.png`: vollständiger Gestaltungsentwurf. SVG enthält editierbaren Text und Vektor-Küsten.\n- `umschlag-vorschau.png`: Rückseite – Rücken – Vorderseite.\n- `rueckseitentext.md`: drei individuelle Revierabsätze und ein Methodenabsatz.\n\n**Gestaltungsentwurf, nicht druckfertig.** Die Arbeitsfläche der Vorder-/Rückseite entspricht nur dem Seitenverhältnis der Stilreferenz, nicht einer Druckformatentscheidung. Die Rückenbreite ist eine illustrative Vorschau; endgültige Breite und Beschnitt erst aus Papier, Seitenzahl und Druckvorgaben bestimmen. Keine ISBN, Auflage oder Bildfreigabe erfunden.\n\n## Herkunft\n\nKüstengeometrie © OpenStreetMap-Mitwirkende, ODbL 1.0: https://www.openstreetmap.org/copyright. Küsten aus `simplified-land-polygons-complete-3857`, Datensatzstand 02.12.2026 23:00 UTC. Ortspositionen stammen ausschließlich aus den gelesenen nautischen Quellen der Manuskriptspezifikation; sie werden als `point` mit `source` und `locator` in `source/{key}/orte.json` dokumentiert und sind keine OSM-Ortsobjekte. Der individuelle Ausschnitt und die belegte Gebietsabdeckung stehen in `map-spec.json`. Kein Live-Datenstand behauptet.\n\nCoverstil und Logo: bestätigte Portolan-Referenzen in `site/COVERREGELWERK.md` und `site/logo.png` auf main. Schriften: DejaVu Serif / Sans (lokal verfügbar), als vergleichbare Gestaltungsschriften; für den endgültigen Satz gemäß Stilprofil abgleichen. Text und Geometrie werden deterministisch gesetzt, nicht als neues KI-Rasterbild generiert. Logo ist eingebettetes Raster, keine behauptete Vektor-Reinzeichnung.\n'''
 (folder/'README.md').write_text(readme)
 entry={'book_branch':b['branch'],'slug':key,'source_commit':b['sha'],'title':short,'status':'draft','scale_nm':scale,'files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.iterdir()) if p.is_file()}}
 manifest.append(entry);(R/f'rendered-{SHARD}.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2));print(key,'fertig',flush=True)
