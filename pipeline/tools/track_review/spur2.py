import json,math,statistics as st
V=json.load(open('viz_data.json'))['lines']; K={l['key']:l for l in V}
rows=json.load(open('tools/out/spur.json')); out=[]
for r,b,f,q in rows:
    e=[]
    for x in q:
        l=K[x['key']]; S=l['stations']; s=min(S,key=lambda s:abs(s['chain']-x['chain']))
        if abs(s['chain']-x['chain'])>90 or not isinstance(s.get('mile'),(int,float)): continue
        i=S.index(s); L=x['length']/1609.344
        for j in (i-1,i-2,i+1,i+2):
            if not 0<=j<len(S) or not isinstance(S[j].get('mile'),(int,float)): continue
            m=abs(S[j]['mile']-s['mile']); t=abs(S[j]['chain']-s['chain'])/1609.344
            if m<=0 or t<L*1.02 or not .6<t/m<2.2: continue
            e.append((abs(t-m)-abs(t-L-m),t-m,L,m))
    # score >0: better without the spur
    sc=st.median([a[0] for a in e]) if e else None; out.append((r,q,sc,e,f))
def show(R): 
    for r,q,sc,e,f in sorted(R,key=lambda x:-x[0]['length']): print(f"{r['label'][:16]}|{r['station'][:26]} off{r['off']}|L{r['length']}|{None if sc is None else round(sc,2)}|{[(round(a[1],2),round(a[1]-a[2],2)) for a in e][:5]}|twin{round(f)}|{r['call']}/{r['trips']}|{r['lat']},{r['lon']}|{','.join(sorted({x['key'] for x in q})[:3])}")
W=[x for x in out if x[2] is not None and x[2]>.08 and x[0]['length']>=160]; Rr=[x for x in out if x[2] is not None and x[2]<-.08 and x[0]['length']>=160]; U=[x for x in out if (x[2] is None or abs(x[2])<=.08) and x[0]['length']>=160]; sm=[x for x in out if x[0]['length']<160]
print('WRONG',len(W)); show(W); print('UNDECIDED',len(U)); show(U); print('RIGHT',len(Rr),'; '.join(x[0]['station']+' '+str(x[0]['length']) for x in sorted(Rr,key=lambda x:-x[0]['length']))); print('small',len(sm))
SC={(q[0]['key'],q[0]['chain']):sc for r,q,sc,e,f in out}
for r,q,sc,e,f in out:
    for x in q: x['sc']=sc
json.dump(dict(W=[(x[0],x[1]) for x in W],U=[(x[0],x[1]) for x in U],S=[(x[0],x[1]) for x in sm],R=[(x[0],x[1]) for x in Rr]),open('tools/out/spur2.json','w'))
