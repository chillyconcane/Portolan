#!/usr/bin/env python3
"""OSM-Daten über die API 0.6 (map) kachelweise holen und auf das Nötige filtern.
Aufruf: fetch.py name lon0 lat0 lon1 lat1 [kachel]  -> /tmp/gw/osm/<name>.json (Overpass-ähnlich, mit geometry)"""
import sys, json, time, urllib.request, xml.etree.ElementTree as ET, os
name=sys.argv[1]; lon0,lat0,lon1,lat1=map(float,sys.argv[2:6]); step=float(sys.argv[6]) if len(sys.argv)>6 else 0.03
nodes={}; ways={}; keepn={}; allways={}; rels={}
def keep_way(t):
    return (t.get('natural') in ('coastline',) or t.get('man_made') in ('pier','breakwater','groyne','quay')
            or t.get('bridge') in ('yes','viaduct','movable','swing') or t.get('leisure')=='marina'
            or t.get('natural')=='water' or t.get('waterway') in ('river','riverbank') or t.get('water') in ('river','lake','lagoon','salt_pool')
            or t.get('landuse')=='salt_pond' or t.get('seamark:type') or t.get('historic') in ('fort','castle') or t.get('building')=='fortification')
def keep_node(t):
    return bool(t.get('seamark:type') or t.get('place') or t.get('leisure')=='marina' or t.get('natural') in ('cape','peak','bay','strait') or t.get('historic') in ('fort','castle'))
def get(b,depth=0):
    url='https://api.openstreetmap.org/api/0.6/map?bbox=%.5f,%.5f,%.5f,%.5f'%b
    for i in range(5):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'portolan-sketch/0.1'})
            return urllib.request.urlopen(req,timeout=180).read()
        except urllib.error.HTTPError as e:
            if e.code==400 and depth<4:
                x0,y0,x1,y1=b; xm=(x0+x1)/2; ym=(y0+y1)/2
                return [get(q,depth+1) for q in ((x0,y0,xm,ym),(xm,y0,x1,ym),(x0,ym,xm,y1),(xm,ym,x1,y1))]
            print('HTTP',e.code,b,file=sys.stderr); time.sleep(5)
        except Exception as e:
            print('ERR',e,b,file=sys.stderr); time.sleep(5)
    raise SystemExit('fail '+url)
def eat(data):
    if isinstance(data,list):
        for d in data: eat(d)
        return
    r=ET.fromstring(data)
    for n in r.iter('node'):
        t={x.get('k'):x.get('v') for x in n.iter('tag')}
        nodes[n.get('id')]=(float(n.get('lon')),float(n.get('lat')))
        if keep_node(t): keepn[n.get('id')]=t
    for w in r.iter('way'):
        t={x.get('k'):x.get('v') for x in w.iter('tag')}
        allways[w.get('id')]=[x.get('ref') for x in w.iter('nd')]
        if keep_way(t): ways[w.get('id')]=(t,[x.get('ref') for x in w.iter('nd')])
    for rl in r.iter('relation'):
        t={x.get('k'):x.get('v') for x in rl.iter('tag')}
        if t.get('natural')=='water' or t.get('water') in ('river','lake','lagoon'):
            rels.setdefault(rl.get('id'),(t,set()))[1].update((m.get('ref'),m.get('role')) for m in rl.iter('member') if m.get('type')=='way')
x=lon0
while x<lon1-1e-9:
    y=lat0
    while y<lat1-1e-9:
        b=(x,y,min(x+step,lon1),min(y+step,lat1)); eat(get(b)); print('ok',b,len(ways),file=sys.stderr); y+=step
    x+=step
out=[]
for i,t in keepn.items():
    lo,la=nodes[i]; out.append({'type':'node','id':int(i),'lon':lo,'lat':la,'tags':t})
for i,(t,refs) in ways.items():
    g=[{'lon':nodes[r][0],'lat':nodes[r][1]} for r in refs if r in nodes]
    out.append({'type':'way','id':int(i),'tags':t,'geometry':g})
for rid,(t,mem) in rels.items():
    for wid,role in mem:
        if wid in allways:
            g=[{'lon':nodes[r][0],'lat':nodes[r][1]} for r in allways[wid] if r in nodes]
            out.append({'type':'way','id':int(wid),'tags':{'water_rel':rid,'role':role or 'outer'},'geometry':g})
json.dump({'bbox':[lon0,lat0,lon1,lat1],'fetched':time.strftime('%Y-%m-%d'),'elements':out},open('/tmp/gw/osm/%s.json'%name,'w'))
print(name,'nodes',len(keepn),'ways',len(ways))
