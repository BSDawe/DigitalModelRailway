import json,sys,copy; sys.path.insert(0,'.'); import track_tidy as T
v=json.load(open('viz_data.json')); K={l['key']:l for l in v['lines']}; J=json.load(open('tools/out/junc.json')); X=[]
at=lambda R,c: min(((a[0]+(c-a[2])/(b[2]-a[2])*(b[0]-a[0]),a[1]+(c-a[2])/(b[2]-a[2])*(b[1]-a[1])) for a,b in zip(R,R[1:]) if a[2]<=c<=b[2] and b[2]>a[2]),default=None)
for o in J:
    for x in o['legs']:
        if not x.get('curve') or not 20<=x['inner']<=145: continue
        k,c1,c2=x['curve']; M=K[k]['route']; q1,p,q2=x['leg']; sg=1 if c2>c1 else -1
        for key in x['keys']:
            R=K[key]['route']; dp,cp=T.near(R,p); 
            if dp>40: print('far',key,o['name']); continue
            def meet(c,g):
                best=None
                for i in range(0,33):
                    z=at(M,c+g*10*i)
                    if not z: break
                    d,ch=T.near(R,z,cp,900)
                    d=T.D(z,at(R,ch)) if at(R,ch) else d
                    if best is None or d<best[0]-1: best=(d,c+g*10*i,ch,z)
                    if d<4: break
                return best
            A,B=meet(c1,-sg),meet(c2,sg)
            if A[0]>14 or B[0]>14: print('no meet',o['name'],key,round(A[0]),round(B[0])); continue
            lo,hi=sorted((A[1],B[1])); mid=[[round(q[0],6),round(q[1],6)] for q in M if lo<q[2]<hi]
            E=[A,B]
            if (A[1]>B[1]): mid=mid[::-1]
            # order along the line R
            if A[2]>B[2]: E=[B,A]; mid=mid[::-1]
            new=[E[0][3]]+mid+[E[1][3]]; ln=sum(T.D(a,b) for a,b in zip(new,new[1:])); old=E[1][2]-E[0][2]
            st=[(s['name'],round(T.near([[*q,i] for i,q in enumerate(new)],(s['lon'],s['lat']))[0])) for s in K[key]['stations'] if E[0][2]<s['chain']<E[1][2]]
            ok=old-ln<900 and all(d<70 for _,d in st) and ln<old+30
            print('OK' if ok else '--',o['name'],key,'by',k,round(old),'->',round(ln),st)
            if ok: X.append(dict(key=key,at=o['name'],why=f'the curve that {k} already takes',a=list(E[0][3]),b=list(E[1][3]),ha=round(E[0][2]),hb=round(E[1][2]),pts=mid,own='none'))
json.dump(X,open('tools/out/x2.json','w')); print(len(X))
w=copy.deepcopy(v)
for e in sorted(X,key=lambda e:-e['hb']):
    l=next(l for l in w['lines'] if l['key']==e['key']); assert T.relay(l,e['a'],e['b'],e['pts'],e['ha'],e['hb'],own='none'),e['at']
T.heal(w,[e['a'] for e in X]); json.dump(w,open('tools/out/tidy.json','w')); P={}
for e in X: P.setdefault(e['at'],(e['at'],*e['pts'][len(e['pts'])//2]) if e['pts'] else (e['at'],*e['a']))
json.dump(list(P.values())[:20],open('tools/out/p2.json','w'))
