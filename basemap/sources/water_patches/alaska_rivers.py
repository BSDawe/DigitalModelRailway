import sys,json,pickle,numpy as np; sys.path.insert(0,'/tmp/wk')
from gshhs import read
import patch as pt; bt=pt.bt
from shapely.geometry import LineString,Polygon,box; from shapely.ops import unary_union
N={}
for n in ('ne_10m_rivers_lake_centerlines','ne_10m_rivers_north_america'):
    for f in json.load(open(f'/tmp/geo/{n}.geojson'))['features']:
        nm=f['properties'].get('name'); g=f['geometry']
        if nm in('Yukon','Tanana','Nenana') and g:
            for q in (g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]):
                q=[x for x in q if x[0]<-140.9 or nm!='Yukon']
                if nm=='Tanana': q=[x for x in q if x[0]<-149.04]
                if len(q)>1: N.setdefault(nm,[]).append(LineString(bt.proj_coords(q)))
W=dict(Yukon=330,Tanana=190,Nenana=95); out=[]
for nm,ls in N.items():
    Z=unary_union(ls).buffer(9000); g=[]
    for t,ar,a in read((-166,61,-140.9,67.5),'rivers'):
        a=a[(a[:,0]<-140.9)&~((a[:,0]<-163.1)&(a[:,1]<61.98))]
        if len(a)<2: continue
        l=LineString(bt.proj_coords(a)); k=l.intersection(Z)
        if k.length>(.85 if nm!='Nenana' else .3)*l.length or (k.length>60000): 
            for h in (k.geoms if hasattr(k,'geoms') else [k]):
                if h.geom_type=='LineString' and h.length>3000: g.append(h)
    u=unary_union([l.buffer(W[nm]) for l in g]); 
    if nm=='Yukon': u=u.buffer(700).buffer(-700)
    print(nm,len(g),sum(l.length for l in g)/1e3,sum(l.length for l in ls)/1e3); out.append(u)
pickle.dump(out,open('/tmp/wk/ak_parts.pkl','wb')); AK=unary_union(out).simplify(15); pickle.dump(AK,open('/tmp/wk/ak.pkl','wb')); print(AK.area/1e6,len(bt.polys(AK)))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,a=plt.subplots(figsize=(24,14))
for p in bt.polys(AK):
    a.fill(*p.exterior.xy,fc='#48c',lw=0)
    for h in p.interiors: a.fill(*h.xy,fc='w',lw=0)
v=json.load(open('/home/claude/digitalmodelrailway/pipeline/viz_data.json'))
for L in v['lines']:
    if L['key'] in('arr_fai','byk'): q=bt.proj_coords([p[:2] for p in L['route']]); a.plot(q[:,0],q[:,1],'k',lw=.8)
import water_plot as wp
for q in wp.tiles((-142,64.2,-139,65.2)): a.fill(q[0][:,0],q[0][:,1],fc='r')
a.set_aspect(1); a.invert_yaxis() if False else None; plt.tight_layout(); plt.savefig('/tmp/wk/ak2.png',dpi=55)
