import json,sys,copy; sys.path.insert(0,'.'); import track_tidy as T
from collections import defaultdict
v=json.load(open('viz_data.json')); K={l['key']:l for l in v['lines']}; J=json.load(open('track_tidy.json')); byg=defaultdict(set)
for l in v['lines']:
    if not l.get('water'):
        for s in l['stations']: byg[s['gid']].add(l['key'])
gr=defaultdict(list)
for e in J['relay']:
    if e['why'].startswith('run'): gr[e['st'][0] if 'st' in e else e['key']+e['at']].append(e)
def miles(l):
    S=[s for s in l['stations'] if isinstance(s.get('mile'),(int,float))]; return [(abs(b['mile']-a['mile']),abs(b['chain']-a['chain'])/1609.344) for a,b in zip(S,S[1:])]
drop=[];bad=set()
for g,E in gr.items():
    ks={e['key'] for e in E}|(byg.get(g,set())); sub=dict(lines=[copy.deepcopy(dict(key=k,route=K[k]['route'],stations=K[k]['stations'],segments=K[k].get('segments',[]),owner=K[k].get('owner'))) for k in ks])
    b={l['key']:miles(l) for l in sub['lines']}; M={l['key']:l for l in sub['lines']}
    for e in sorted(E,key=lambda e:-e['hb']):
        l=M[e['key']]; old=next(((s['lon'],s['lat']) for s in l['stations'] if e.get('st') and s['gid']==e['st'][0] and e['ha']-60<=s['chain']<=e['hb']+60),None)
        if T.relay(l,e['a'],e['b'],e['pts'],e['ha'],e['hb'],station=e.get('st')) and old: T.restation(sub,e['st'][0],old,e['st'][1],e['key'])
    net=0; order=all([s['chain'] for s in l['stations']]==sorted(s['chain'] for s in l['stations']) or l['key'] in('cn','cpc') for l in sub['lines'])
    for k in ks: net+=sum(abs(y[1]-y[0])-abs(x[1]-x[0]) for x,y in zip(b[k],miles(M[k])) if abs(x[1]-y[1])>.005 and x[0]>0)
    split=[l['key'] for l in sub['lines'] for s in l['stations'] if E[0].get('st') and s['gid']==g and T.D((s['lon'],s['lat']),E[0]['st'][1])>120 and any(T.D((s['lon'],s['lat']),(o['lon'],o['lat']))<80 for o in K[E[0]['key']]['stations'] if o['gid']==g)]
    big=max(e['hb']-e['ha'] for e in E)
    if net>.05 or not order or (split and big>200): drop.append((E[0]['at'],round(net,2),'split' if split else '','order' if not order else '',round(big/2))); bad.add(g)
J['relay']=[e for e in J['relay'] if not (e['why'].startswith('run') and (e['st'][0] if 'st' in e else e['key']+e['at']) in bad)]
json.dump(J,open('track_tidy.json','w'),indent=0); print(len(drop),'places left alone:',drop); print(len(J['relay']),'entries;',len({e['at'] for e in J['relay'] if e['why'].startswith('run')}),'spur places')
json.dump(drop,open('tools/out/dropped.json','w'))
