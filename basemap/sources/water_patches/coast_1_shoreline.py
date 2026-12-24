import sys,json,pickle,numpy as np; sys.path.insert(0,'/tmp/wk')
from water_plot import tiles,bt,pb,x0,y0,S
from gshhs import read
from shapely.geometry import Polygon,box,shape,LineString,MultiLineString
from shapely.ops import unary_union
from shapely import clip_by_rect,buffer,STRtree
RG=(-74.6,39.3,-69.7,43.15)
# shifts (m east, m north) taken from the registration; the two harbours exactly, elsewhere a smooth field
CT=[(-74.0,40.65,10,-124,40),(-71.0,42.33,-101,32,40),(-73.5,40.75,5,-165,4),(-73.25,41.1,-57,-165,4),(-72.75,40.8,-20,-60,2),(-72.8,41.25,29,30,3),(-72.25,41.1,39,-13,4),(-71.75,41.35,20,40,3),(-71.3,41.7,46,-16,5),(-70.8,41.6,100,-30,3),(-70.3,41.6,200,-60,2),(-70.0,41.8,200,0,2),(-70.7,42.1,-59,-18,3),(-70.8,42.6,-57,47,5),(-70.8,43.1,30,-55,3),(-74.2,40.2,95,-120,3),(-74.3,39.7,100,-100,2),(-74.6,39.3,100,-50,2)]
C=np.array(CT)
def shift(a):
    k=np.cos(np.radians(41)); d2=((a[:,None,0]-C[None,:,0])*k)**2+(a[:,None,1]-C[None,:,1])**2; w=C[None,:,4]/(d2+0.02)**1.5
    e=(w*C[None,:,2]).sum(1)/w.sum(1); n=(w*C[None,:,3]).sum(1)/w.sum(1)
    return np.column_stack([a[:,0]+e/(111320*np.cos(np.radians(a[:,1]))),a[:,1]+n/110600])
E_=0.15; big=(RG[0]-E_,RG[1]-E_,RG[2]+E_,RG[3]+E_)
def pj(ring): return bt.proj_coords(shift(ring))
def densbox(b,n=60):
    t=np.linspace(0,1,n); a=lambda p,q:[(p[0]+(q[0]-p[0])*s,p[1]+(q[1]-p[1])*s) for s in t[:-1]]
    c=[(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])]; return Polygon(bt.proj_coords(sum((a(c[i],c[(i+1)%4]) for i in range(4)),[])))
CITYBOX=None
if __name__=='__main__':
    R=densbox(RG)
    L=[]
    for t,ar,a in read(big):
        if t!=1: continue
        g=clip_by_rect(Polygon(a),*big) if len(a)>3 else None
        if g is None or g.is_empty: continue
        for p in (g.geoms if hasattr(g,'geoms') else [g]):
            if p.geom_type=='Polygon' and len(p.exterior.coords)>3: L.append(Polygon(pj(np.array(p.exterior.coords))).buffer(0))
    G=unary_union(L)
    f=lambda n:unary_union([Polygon(bt.proj_coords(np.array(p.exterior.coords)[:,:2])).buffer(0) for q in json.load(open('/tmp/geo/'+n))['features'] if q['geometry'] for g in [shape(q['geometry'])] for p in (g.geoms if hasattr(g,'geoms') else [g])])
    NYC=f('nyc_b.json').simplify(4); BOS=f('b1.json').buffer(15).buffer(-15).simplify(4)
    land=G
    for city in (NYC,BOS):
        zone=city.buffer(3000); GW=zone-land
        land=(land-(city.buffer(260)&GW.buffer(320)))|city
    land=land-(NYC.buffer(420).buffer(-420)-NYC-densbox((-74.3,40.47,-74.06,40.66)))   # creeks and rivers between and inside the boroughs
    land=land.buffer(12).buffer(-12)           # hairline gaps closed
    E=unary_union([Polygon(q[0],q[1:]).buffer(0) for q in tiles(RG) if len(q[0])>=3]).buffer(3).buffer(-3)&R
    sea=(R-land)
    pickle.dump((R,land,E,sea,NYC,BOS),open('/tmp/wk/coast.pkl','wb'))
    print(E.area/1e6,sea.area/1e6)
    
