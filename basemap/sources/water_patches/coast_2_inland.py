import pickle,numpy as np,sys; sys.path.insert(0,'/tmp/wk')
from shapely.geometry import LineString,Polygon,box; from shapely.ops import unary_union; from shapely import STRtree,make_valid
import water_plot as wp; bt=wp.bt
R,land,E,sea,NYC,BOS=pickle.load(open('/tmp/wk/coast.pkl','rb'))
P=lambda g:[p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>400]
Es=E.simplify(1.0)
co=[]
for p in P(Es):
    for r in [p.exterior,*p.interiors]:
        c=np.array(r.coords); d=np.hypot(*(c[1:]-c[:-1]).T)
        for i in np.where(d>330)[0]: co.append(LineString([c[i],c[i+1]]))
co=[l for l in co if l.distance(R.exterior)>200]
print(len(co))
ov=(E&land)
T=STRtree(co)
# coarse overshoot: the part of the old water on the new land that lies within reach of a coarse edge
cz=unary_union([l.buffer(min(600,60+l.length*0.3)) for l in co if l.distance(sea)<6000])
from coast import densbox,CITYBOX
B_=lambda *b: densbox(b)
ln=lambda *q: LineString(bt.proj_coords(q))
PROV=ln((-71.383,41.755),(-71.386,41.785),(-71.394,41.80),(-71.397,41.817)).buffer(330,cap_style=2)|ln((-71.39,41.815),(-71.377,41.83),(-71.381,41.85),(-71.378,41.875)).buffer(140)|B_(-71.40,41.88,-71.36,41.95)
TAUN=ln((-71.157,41.715),(-71.147,41.745),(-71.122,41.765),(-71.118,41.81)).buffer(190,cap_style=2)|B_(-71.13,41.808,-71.0,41.95)
RAR=ln((-74.285,40.499),(-74.312,40.501),(-74.335,40.490),(-74.352,40.480)).buffer(230,cap_style=2)|B_(-74.6,40.3,-74.35,40.55)
corr=unary_union([Polygon(bt.proj_coords([(-74.02,40.762),(-73.955,40.762),(-73.895,40.92),(-73.6,43.1),(-74.3,43.1)])),B_(-72.9,41.33,-72.33,43),B_(-72.3,41.33,-72.2,41.8),B_(-72.15,41.38,-72.03,41.62),
  B_(-74.3,40.712,-74.032,41.0),PROV,TAUN,B_(-71.2,42.34,-71.057,42.40),B_(-71.11,42.38,-71.06,42.43),B_(-71.07,42.2,-71.0,42.29),B_(-71.0,42.2,-70.9,42.262),
  B_(-73.2,41.215,-73.0,41.5),B_(-72.93,41.29,-72.8,41.5),B_(-71.35,42.7,-70.86,42.9),B_(-70.9,42.72,-70.8,42.84),RAR,B_(-70.66,41.73,-70.5,41.79)])
main=[p for p in P(land) if p.area>4.5e7]; isl=unary_union([p for p in P(land) if p.area<=4.5e7])
keep=[]; ov=ov-isl
for p in P(ov):
    q=p&corr
    for z in P(q):
        if z.area>4000: keep.append(z)
    q=p-corr-cz
    for z in P(q):
        near=z.distance(sea)<80
        if near and (z.area/z.length>120 or z.area<60000): continue
        if z.area>8000 and (z.area/z.length>12): keep.append(z)
inland=unary_union([k.buffer(3) for k in keep])&R; inland=unary_union([p for p in P(inland) if not p.intersects(NYC.buffer(-30))]+[p-NYC for p in P(inland) if p.intersects(NYC.buffer(-30))])
new=unary_union([sea,inland.buffer(1)]).buffer(0)
pickle.dump((new,inland),open('/tmp/wk/coast_new.pkl','wb'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch
import json
def pp(a,g,**k):
    for p in P(g):
        v=[];c=[]
        for r in [p.exterior,*p.interiors]:
            q=np.array(r.coords); v.append(q); c+=[Path.MOVETO]+[Path.LINETO]*(len(q)-1)
        a.add_patch(PathPatch(Path(np.vstack(v),c),**k))
V=dict(NY=(-74.3,40.47,-73.7,41.0),BO=(-71.2,42.2,-70.8,42.55),RI=(-71.6,41.3,-70.9,41.9),CT=(-73.3,41.0,-72.3,41.5),LI=(-73.6,40.5,-72.5,41.0),CC=(-70.8,41.3,-69.9,42.1))
fig,ax=plt.subplots(2,3,figsize=(30,24))
for a,(n,b) in zip(ax.flat,V.items()):
    r=wp.pb(b); bx=box(*r); pp(a,E&bx,fc='#fbb',lw=0); pp(a,sea&bx,fc='#9cf',ec='b',lw=.3); pp(a,inland&bx,fc='#4a4',lw=0)
    a.set_xlim(r[0],r[2]); a.set_ylim(r[1],r[3]); a.set_aspect(1); a.set_title(n)
plt.tight_layout(); plt.savefig('/tmp/wk/c2.png',dpi=62)
