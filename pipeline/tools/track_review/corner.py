import json,math,numpy as np
from collections import defaultdict
from scipy.spatial import cKDTree
V=json.load(open('viz_data.json'))['lines']; K={l['key']:l for l in V}; o=json.load(open('tools/out/track_scan.json')); Z=json.load(open('tools/out/spur3.json')); KY=111195.
def arr(l):
    R=np.array([p[:3] for p in l['route']],float); return R[np.r_[True,np.diff(R[:,2])>.05]]
AR={}
def at(k,c):
    if k not in AR: AR[k]=arr(K[k])
    R=AR[k]; return np.array([np.interp(c,R[:,2],R[:,0]),np.interp(c,R[:,2],R[:,1])])
# drawn+hidden track of main lines, 25 m
P=[];LI=[]
for i,l in enumerate(V):
    if l.get('water') or l['kind']=='v' or not l.get('mainline'): continue
    R=arr(l); 
    if len(R)<2: continue
    AR[l['key']]=R; c=np.arange(R[0,2],R[-1,2],25.); P.append(np.column_stack([np.interp(c,R[:,2],R[:,0]),np.interp(c,R[:,2],R[:,1])])); LI.append(np.full(len(c),i))
P=np.vstack(P); LI=np.concatenate(LI); a=np.radians(P); T=cKDTree(np.column_stack([np.cos(a[:,1])*np.cos(a[:,0]),np.cos(a[:,1])*np.sin(a[:,0]),np.sin(a[:,1])])*6371000)
def q(lon,lat,r):
    x=np.radians([lon,lat]); return T.query_ball_point(np.array([math.cos(x[1])*math.cos(x[0]),math.cos(x[1])*math.sin(x[0]),math.sin(x[1])])*6371000,r)
def bearing(k,p,c): z=at(k,c); return math.degrees(math.atan2((z[0]-p[0])*math.cos(math.radians(p[1])),z[1]-p[1]))%360
def arms(lon,lat,r1=170,r2=215):
    n=[P[i] for i in q(lon,lat,r2)]; B=[]
    for z in n:
        dx,dy=(z[0]-lon)*math.cos(math.radians(lat))*KY,(z[1]-lat)*KY; d=math.hypot(dx,dy)
        if d>r1: B.append(math.degrees(math.atan2(dx,dy))%360)
    B.sort(); g=[]
    for b in B:
        if g and b-g[-1][-1]<14: g[-1].append(b)
        else: g.append([b])
    if len(g)>1 and g[0][0]+360-g[-1][-1]<14: g[0]=[x-360 for x in g[-1]]+g[0]; g.pop()
    return [round((x[0]+x[-1])/2)%360 for x in g]
out=[]
for r in o['corner']:
    k,c=r['key'],r['chain']; p=(r['lon'],r['lat']); e=AR[k][-1,2]
    if c<260 or e-c<260: continue
    b1,b2=bearing(k,p,c-250),bearing(k,p,c+250); wide=180-abs((b1-b2+180)%360-180)   # 0 straight on
    out.append(dict(r,wide=round(wide),b1=round(b1),b2=round(b2),arms=arms(*p)))
g=[]
for r in out:
    for z in g:
        if math.hypot((z[0]['lon']-r['lon'])*math.cos(math.radians(r['lat'])),z[0]['lat']-r['lat'])*KY<250: z.append(r); break
    else: g.append([r])
json.dump(g,open('tools/out/corner.json','w'))
jog=[z for z in g if max(r['wide'] for r in z)<=35]; mid=[z for z in g if max(r['wide'] for r in z)>35]
j=[z for z in mid if len(z[0]['arms'])>=3]; kn=[z for z in mid if len(z[0]['arms'])<3]
print(len(g),'jogs',len(jog),'junction',len(j),'kink',len(kn))
def s(z): r=max(z,key=lambda r:r['wide']); return f"{r['station']}|{r['label'][:14]}|off{r['off']}|turn{r['turn']}/{r['wide']}|{r['arms']}|{r['lat']},{r['lon']}|{sum(x['trips'] for x in z)}t"
print('JUNCTION'); [print(s(z)) for z in sorted(j,key=lambda z:-sum(x['trips'] for x in z))]
print('KINK'); [print(s(z)) for z in sorted(kn,key=lambda z:-sum(x['trips'] for x in z))[:60]]
