import sys; sys.path.insert(0,'/tmp/wk')
from gshhs import read; import json,numpy as np
from shapely.geometry import shape,box,MultiLineString
from shapely.ops import unary_union
from scipy.spatial import cKDTree
f=lambda n:[shape(q['geometry']).buffer(0) for q in json.load(open('/tmp/geo/'+n))['features'] if q['geometry']]
US=unary_union([g for g in f('us_c.json') if g.intersects(box(-77.8,36.4,-66.5,45.4))])   # outline = coast + study border
def pts(g,b,step=0.001):
    o=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in [p.exterior]+list(p.interiors):
            c=np.array(r.coords)[:,:2]
            for a,d in zip(c[:-1],c[1:]):
                if max(a[0],d[0])<b[0] or min(a[0],d[0])>b[2] or max(a[1],d[1])<b[1] or min(a[1],d[1])>b[3]: continue
                n=max(1,int(np.hypot(*(d-a))/step)); t=np.arange(n)[:,None]/n; o.append(a+(d-a)*t)
    return np.vstack(o) if o else np.zeros((0,2))
def icp(G,T,lat,cap=700):
    k=np.array([111320*np.cos(np.radians(lat)),110600]); G=G*k; tr=cKDTree(T*k); s=np.zeros(2)
    TT=T*k
    for _ in range(25):
        d,i=tr.query(G+s); m=d<cap
        if m.sum()<30: return None
        s=s+np.median((TT[i]-G-s)[m],0)*1.3
    d,_=tr.query(G+s); return s.round(0),np.median(d[d<cap]).round(0),int(m.sum())
if __name__=='__main__':
    def gp(b): return np.vstack([a[(a[:,0]>b[0])&(a[:,0]<b[2])&(a[:,1]>b[1])&(a[:,1]<b[3])] for t,ar,a in read(b) if t==1] or [np.zeros((0,2))])
    for n,b in (('nyc_b.json',(-74.26,40.5,-73.75,40.8)),('b1.json',(-71.08,42.27,-70.92,42.4))):
        T=pts(unary_union(f(n)),b); G=gp(b); print(n,icp(G,T,b[1],300))
    for lat in np.arange(36.5,45,0.5):
        for lon in np.arange(-77.5,-66.5,0.5):
            b=(lon,lat,lon+.5,lat+.5); G=gp(b); T=pts(US,(lon-.05,lat-.05,lon+.55,lat+.55))
            if len(G)>150 and len(T)>100: print(b[:2],icp(G,T,lat),len(G))
