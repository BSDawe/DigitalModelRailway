import numpy as np,math
from shapely.geometry import Polygon,LineString
from shapely import clip_by_rect
D='/tmp/geo/bdh/mpl_toolkits/basemap_data/'
def read(b,name='gshhs',res='f'):
    out=[]; f=open(D+f'{name}_{res}.dat','rb')
    for l in open(D+f'{name}meta_{res}.dat'):
        w=l.split(); typ,area,n,s,no,off,nb=int(w[0]),float(w[1]),int(w[2]),float(w[3]),float(w[4]),int(w[5]),int(w[6])
        if no<b[1] or s>b[3]: continue
        f.seek(off); a=np.frombuffer(f.read(nb),'<f4').reshape(-1,2).astype(float).copy()
        x=a[:,0]; 
        if x.max()>180 and x.min()>=0 : x=x-360; 
        elif x.min()<0 and x.max()>180: x=x-360
        a[:,0]=x
        if x.max()<b[0] or x.min()>b[2]: continue
        out.append((typ,area,a))
    return out
