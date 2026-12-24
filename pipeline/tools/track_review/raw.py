import json,glob,math,re,os,numpy as np,pickle
P=[];F=[];names=[]
def add(c,fi):
    c=np.array([p[:2] for p in c],float)
    if len(c)<2: return
    if abs(c[:,0]).max()>180 or c[:,1].max()>75: return
    k=math.cos(math.radians(c[0,1])); d=np.hypot(np.diff(c[:,0])*k,np.diff(c[:,1]))*111195; s=np.r_[0,np.cumsum(d)]
    if s[-1]<20: return
    t=np.arange(0,s[-1],25.); P.append(np.column_stack([np.interp(t,s,c[:,0]),np.interp(t,s,c[:,1])]).astype(np.float64)); F.append(np.full(len(t),fi,np.int32))
def walk(o,fi):
    if isinstance(o,dict):
        if o.get('type')=='LineString': add(o['coordinates'],fi); return
        if o.get('type')=='MultiLineString': [add(c,fi) for c in o['coordinates']]; return
        for v in o.values(): walk(v,fi)
    elif isinstance(o,list):
        if len(o)>1 and all(isinstance(p,(list,tuple)) and len(p)>=2 and all(isinstance(x,(int,float)) for x in p[:2]) for p in o): add(o,fi); return
        for v in o: 
            if isinstance(v,(list,dict)): walk(v,fi)
fs=sorted(glob.glob('traces/**/*.geojson',recursive=True)+glob.glob('traces/**/*.json',recursive=True)+glob.glob('nrwn/*.json')+glob.glob('traces/**/*.kml',recursive=True)+glob.glob('*.kml'))
for f in fs:
    fi=len(names); names.append(f)
    try:
        if f.endswith('.kml'):
            for m in re.findall(r'<LineString>.*?<coordinates>(.*?)</coordinates>',open(f,encoding='utf8',errors='replace').read(),re.S): add([[float(v) for v in x.split(',')[:2]] for x in m.split()],fi)
        else: walk(json.load(open(f)),fi)
    except Exception as e: print(f,repr(e)[:80])
P=np.vstack(P); F=np.concatenate(F); print(len(P),len(names)); np.savez('tools/out/raw.npz',P=P,F=F); json.dump(names,open('tools/out/raw_names.json','w'))
from collections import Counter
print([(names[k],n) for k,n in Counter(F.tolist()).most_common(12)])
