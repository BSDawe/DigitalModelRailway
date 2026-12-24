import json,sys,os,numpy as np,pickle
sys.path.insert(0,'/home/claude/digitalmodelrailway/basemap'); import build_tiles as bt
from shapely.geometry import shape,box,Polygon
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T='/home/claude/digitalmodelrailway/basemap/tiles'; idx=json.load(open(T+'/index.json')); x0,y0=idx['origin']; S=idx['side']/256
def pb(b):
    xs,ys=bt.P(np.linspace(b[0],b[2],20).tolist()*2,[b[1]]*20+[b[3]]*20); return xs.min(),ys.min(),xs.max(),ys.max()
def tiles(b):
    r=pb(b); out=[]
    for tx in range(int((r[0]-x0)//S),int((r[2]-x0)//S)+1):
        for ty in range(int((r[1]-y0)//S),int((r[3]-y0)//S)+1):
            p=f'{T}/8/{tx}_{ty}.json'
            if os.path.exists(p):
                for poly in json.load(open(p))['w']: out.append([np.cumsum(np.array(q).reshape(-1,2),axis=0) for q in poly])
    return out
c='/tmp/geo/lands_na.pkl'
if not os.path.exists(c):
    L=[]
    def polys(g):
        if g['type']=='Polygon': yield g['coordinates']
        elif g['type']=='MultiPolygon': yield from g['coordinates']
        elif g['type']=='GeometryCollection':
            for h in g['geometries']: yield from polys(h)
    for p in polys(json.load(open('/tmp/geo/gm/lands-10m/package/map.geo.json'))):
        a=np.array(p[0]); 
        if a[:,0].max()<-170 or a[:,0].min()>-50 or a[:,1].max()<24: continue
        L.append(Polygon(p[0],p[1:]))
    pickle.dump(L,open(c,'wb'))
L=pickle.load(open(c,'rb')); from shapely import clip_by_rect,get_num_coordinates
print(len(L),max(get_num_coordinates(L)))
def land(b): return [h for g in L for h in [clip_by_rect(g,*b)] if not h.is_empty]
R=dict(NY=(-74.3,40.47,-73.7,41.0),BO=(-71.2,42.2,-70.8,42.5),PH=(-75.5,39.7,-74.9,40.1),BA=(-76.7,39.1,-76.3,39.4),PR=(-71.5,41.5,-71.2,41.9),NF=(-76.6,36.7,-75.9,37.1))
if __name__=='__main__':
    fig,ax=plt.subplots(2,6,figsize=(30,11))
    from matplotlib.path import Path; from matplotlib.patches import PathPatch
    for j,(k,b) in enumerate(R.items()):
        for poly in tiles(b):
            v=np.vstack([q for q in poly]); cd=[]
            for q in poly: cd+= [Path.MOVETO]+[Path.LINETO]*(len(q)-1)
            ax[0,j].add_patch(PathPatch(Path(v,cd),fc='#9cf',lw=0))
        r=pb(b); ax[0,j].set_xlim(r[0],r[2]); ax[0,j].set_ylim(r[1],r[3]); ax[0,j].set_aspect(1); ax[0,j].set_title(k)
        ax[1,j].set_facecolor('#9cf'); bx=box(*b)
        for h in land(b):
            if 1:
                for p in (h.geoms if hasattr(h,'geoms') else [h]):
                    if p.geom_type=='Polygon': ax[1,j].fill(*p.exterior.xy,fc='#eee',ec='k',lw=.3)
        ax[1,j].set_xlim(b[0],b[2]); ax[1,j].set_ylim(b[1],b[3]); ax[1,j].set_aspect(1.3)
    plt.tight_layout(); plt.savefig('/tmp/wk/w.png',dpi=65)
