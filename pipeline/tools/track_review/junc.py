import json,math,numpy as np,re
from collections import defaultdict
from scipy.spatial import cKDTree
V=json.load(open('viz_data.json'))['lines']; K={l['key']:l for l in V}; KY=111195.
INT=re.compile(r'^(pe|lvt|cnsm|cae|cssb|it_|it$|itsd|ter|ptc|pw|ongrr|onlps|hm_|key|msc|onmsc|ccw|crandic|wcfn|cp_?cp|bl$|chi|cta|lwv|fddm|dmci|sirt|bam|hcr|icsub|onqrl|onnst|on_?nst)')
C=json.load(open('tools/out/corner.json')); Z=json.load(open('tools/out/spur3.json'))
def dwell(l,i):
    o=[]
    for t in l['trips']:
        for r in t['stops']:
            if r[0]==i: o.append((r[2]-r[1])/60 if r[1] is not None and r[2] is not None else 0)
    return o
def near_calls(l,c,w=450):
    n=0;s0=None;D=[]
    for i,s in enumerate(l['stations']):
        if abs(s['chain']-c)<=w:
            d=dwell(l,i)
            if len(d)>n: n=len(d);s0=s['name'];D=d
    return n,s0,D
R=[]
for z in C:
    for r in z:
        if INT.match(r['key']) or r['wide']<=35 or len(r['arms'])<3: continue
        R.append(dict(r,t='corner'))
for x in Z:
    if INT.match(x['key']) or x['ang'] is None or x['ang']<45: continue
    R.append(dict(x,t='back'))
# spurs per line, to tie base corners to their tip
SP=defaultdict(list)
for x in Z: SP[x['key']].append(x)
for r in R:
    l=K[r['key']]
    if r['t']=='corner':
        s=[x for x in SP[r['key']] if abs(x['chain']-r['chain'])<=x['L']+300 and x['L']>90]
        r['spur']=(max(s,key=lambda x:x['L']) if s else None)
g=[]
for r in sorted(R,key=lambda r:-r['trips']):
    for z in g:
        if math.hypot((z[0]['lon']-r['lon'])*math.cos(math.radians(r['lat'])),z[0]['lat']-r['lat'])*KY<350: z.append(r); break
    else: g.append([r])
print(len(g),'places')
raw=np.load('tools/out/raw.npz'); N=json.load(open('tools/out/raw_names.json')); Pw=raw['P']; Fw=raw['F']
ctr=np.array([[z[0]['lon'],z[0]['lat']] for z in g]); 
def xyz(P): a=np.radians(P); return np.column_stack([np.cos(a[:,1])*np.cos(a[:,0]),np.cos(a[:,1])*np.sin(a[:,0]),np.sin(a[:,1])])*6371000
T=cKDTree(xyz(ctr)); loc=defaultdict(list)
for s in range(0,len(Pw),2000000):
    d,i=T.query(xyz(Pw[s:s+2000000]),distance_upper_bound=700)
    m=np.flatnonzero(np.isfinite(d))
    for j in m: loc[int(i[j])].append(s+j)
def at(R_,c): return np.array([np.interp(c,R_[:,2],R_[:,0]),np.interp(c,R_[:,2],R_[:,1])])
AR={}
def arr(k):
    if k not in AR:
        a=np.array([p[:3] for p in K[k]['route']],float); AR[k]=a[np.r_[True,np.diff(a[:,2])>.05]]
    return AR[k]
out=[]
W='N NE E SE S SW W NW'.split(); cw=lambda b:W[int(((b+22.5)%360)//45)]
for gi,z in enumerate(g):
    legs={}
    for r in z:
        A=arr(r['key']); L=r.get('L',0) if r['t']=='back' else 0
        # turn seen from outside: arms 250 m beyond the retrace
        c=r['chain']; e=A[-1,2]
        if c-L-260<0 or c+L+260>e: continue
        p=at(A,c-L) if L else np.array([r['lon'],r['lat']]); k=math.cos(math.radians(p[1]))
        q1,q2=at(A,c-L-250),at(A,c+L+250); b=[math.degrees(math.atan2((q[0]-p[0])*k,q[1]-p[1]))%360 for q in (q1,q2)]
        inner=abs((b[0]-b[1]+180)%360-180)
        if inner>145: continue
        n,sn,D=near_calls(K[r['key']],c,450+L); key=tuple(sorted(round(x/20)%18 for x in b))
        x=legs.setdefault(key,dict(b=sorted(b),p=[round(float(p[0]),5),round(float(p[1]),5)],inner=round(inner),keys=set(),labels=set(),trips=0,calls=0,nums=[],L=0,cat=None,dw=[],leg=[[round(float(v),5) for v in q] for q in (q1,p,q2)]))
        x['keys'].add(r['key']); x['labels'].add(r['label']); 
        if r['key'] not in x.setdefault('seen',set()): x['trips']+=r['trips']; x['calls']+=min(n,r['trips']); x['nums']+=[t.get('num') or t.get('name') or 'Train' for t in K[r['key']]['trips']][:4]; x['seen'].add(r['key'])
        x['st']=sn or x.get('st'); x['dw']+=[d for d in D if d>0]
        sp=r if r['t']=='back' else r.get('spur')
        if sp and sp['L']>=x['L']: x['L']=sp['L']; x['cat']=sp['cat']; x['tip']=[sp['lon'],sp['lat'],sp['station']]
    if not legs: continue
    # leg on file?
    ii=np.array(loc.get(gi,[]),int)
    for x in legs.values():
        x['file']=None
        if len(ii):
            p=np.array(x['p']); k=math.cos(math.radians(p[1])); v=(Pw[ii]-p)*[k*KY,KY]; d=np.hypot(*v.T); br=np.degrees(np.arctan2(v[:,0],v[:,1]))%360
            b1,b2=x['b']; 
            if (b2-b1)%360>180: b1,b2=b2,b1
            w=(b2-b1)%360; rel=(br-b1)%360; m=(rel>w*.25)&(rel<w*.75)&(d>35)&(d<450)
            # perpendicular distance to both arms > 25 m
            off=np.minimum(d*np.sin(np.radians(np.clip(rel,0,90))),d*np.sin(np.radians(np.clip(w-rel,0,90)))); m&=off>25
            if m.sum()>=2:
                f=Fw[ii][m]; u,n=np.unique(f,return_counts=True); x['file']=[(N[a],int(c),round(float(d[m][f==a].min()))) for a,c in zip(u,n) if c>=2][:4] or None
    out.append(dict(name=z[0]['station'],off=z[0]['off'],legs=[dict(x,keys=sorted(x['keys']),labels=sorted(x['labels']),seen=None,dirs=[cw(b) for b in x['b']]) for x in legs.values()]))
json.dump(out,open('tools/out/junc.json','w'),default=float)
L=[(o,x) for o in out for x in o['legs']]
print(len(out),'places',len(L),'turns; on file',sum(bool(x['file']) for o,x in L),'; no call',sum(x['calls']==0 for o,x in L),'some pass',sum(0<x['calls']<x['trips'] for o,x in L),'all call',sum(x['calls']>=x['trips'] for o,x in L))
for o,x in sorted(L,key=lambda q:-q[1]['trips'])[:70]: print(o['name'],o['off'],x['labels'],x['dirs'],'inner',x['inner'],'t',x['trips'],'calls',x['calls'],x.get('st'),'L',x['L'],x['cat'],'dw',round(np.median(x['dw'])) if x['dw'] else 0,x['p'],x['file'])
