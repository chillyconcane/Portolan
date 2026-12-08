import sys, time, urllib.request, json
import xml.etree.ElementTree as ET
# apifetch.py out.json lon0 lat0 lon1 lat1 [step]
out=sys.argv[1]; a,b,c,d=map(float,sys.argv[2:6]); st=float(sys.argv[6]) if len(sys.argv)>6 else 0.04
nodes={}; ways={}; fails=[]
def get(x0,y0,x1,y1,depth=0):
    bb=f"{x0:.5f},{y0:.5f},{x1:.5f},{y1:.5f}"
    for i in range(3):
        try:
            req=urllib.request.Request("https://api.openstreetmap.org/api/0.6/map?bbox="+bb,headers={'User-Agent':'sketch-client/0.1'})
            data=urllib.request.urlopen(req,timeout=120).read(); break
        except urllib.error.HTTPError as e:
            if e.code==400 and depth<4:
                mx,my=(x0+x1)/2,(y0+y1)/2
                for q in [(x0,y0,mx,my),(mx,y0,x1,my),(x0,my,mx,y1),(mx,my,x1,y1)]: get(*q,depth=depth+1)
                return
            print('err',bb,e,file=sys.stderr); time.sleep(5); data=None
        except Exception as e:
            print('retry',bb,e,file=sys.stderr); time.sleep(5); data=None
    if not data: fails.append(bb); return
    r=ET.fromstring(data)
    for e in r:
        tags={t.get('k'):t.get('v') for t in e.findall('tag')}
        if e.tag=='node': nodes[e.get('id')]=[float(e.get('lat')),float(e.get('lon')),tags]
        elif e.tag=='way':
            ways[e.get('id')]=[[n.get('ref') for n in e.findall('nd')],tags]
    time.sleep(0.5)
x=a
while x<c-1e-9:
    y=b
    while y<d-1e-9:
        get(x,y,min(x+st,c),min(y+st,d)); y+=st
    x+=st
# keep only relevant ways & nodes to stay small
keep={}
def rel(t): return t.get('natural') in ('coastline','water','cape','peak','bay') or t.get('man_made') in ('pier','breakwater','groyne','quay','lighthouse') or t.get('leisure')=='marina' or t.get('boundary') in ('protected_area','national_park','administrative') or t.get('place') or any(k.startswith('seamark') for k in t) or t.get('waterway')=='riverbank'
W={k:v for k,v in ways.items() if rel(v[1])}
need=set(n for v in W.values() for n in v[0])
N={k:v for k,v in nodes.items() if k in need or rel(v[2])}
json.dump({'nodes':N,'ways':W},open(out,'w'),ensure_ascii=False)
print(out,len(N),len(W),'fails',fails)
