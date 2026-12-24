"""Where a line runs in and out over the same track (a station off the main line, a wrong leg): line, how far, the nearest station and how many of its trains call there. Run: python3 tools/find_backtracks.py (key prefix in the script)"""
import json, math, sys
PRE = sys.argv[1] if len(sys.argv) > 1 else 'bo_'
V=json.load(open('viz_data.json'))['lines']
d=lambda a,b:math.hypot((a[0]-b[0])*.76,a[1]-b[1])*111195
for l in V:
  if not l['key'].startswith(PRE): continue
  R=l['route']; g={}; hit=[]
  for i,p in enumerate(R):
    k=(round(p[0]*1000),round(p[1]*1000))
    for x in(-1,0,1):
      for y in(-1,0,1):
        for j in g.get((k[0]+x,k[1]+y),()):
          if p[2]-R[j][2]>250 and d(p,R[j])<40: hit.append((R[j][2],p[2]))
    g.setdefault(k,[]).append(i)
  # clusters: turning point = middle
  out={}
  for a,b in hit:
    m=round((a+b)/2/800); out.setdefault(m,[]).append((b-a))
  for m,v in sorted(out.items()):
    if len(v)<2: continue
    c=m*800; s=min(l['stations'],key=lambda s:abs(s['chain']-c)); u=sum(any(l['stations'][x[0]]['gid']==s['gid'] for x in t['stops']) for t in l['trips'])
    print(l['key'],'doubles back',round(max(v)/2/1609,1),'mi near',s['name'],round((s['chain']-c)/1609,1),'served by',u,'of',len(l['trips']))
