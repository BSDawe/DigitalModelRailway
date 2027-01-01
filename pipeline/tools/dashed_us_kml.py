"""What is still dashed in the United States, longest first: a KML to trace over and a list. python3 tools/dashed_us_kml.py OUT.kml (Brendan, 31 Dec 2026)"""
import json, math, sys
from xml.sax.saxutils import escape
W = json.load(open('viz_data.json')); D = lambda p, q: math.hypot((p[0] - q[0]) * math.cos(math.radians(p[1])), p[1] - q[1]) * 69.09
NOT_US = ('ndm_', 'irca', 'onnfr', 'ononr', 'nrcr'); KEEP = ('ndm_004',); R = []
for L in W['lines']:
    S = L.get('segments', [])
    if L.get('water') or not any(s.get('est') for s in S) or (L['key'].startswith(NOT_US) and L['key'] not in KEEP): continue
    ed = sorted({s[k] for s in S for k in ('a', 'b')}); runs = []
    for a, b in zip(ed, ed[1:]):
        f = next((s for s in S if s['a'] <= (a + b) / 2 <= s['b']), None)          # the first piece that covers a place is the one drawn
        if b - a < 1 or not f or not f.get('est'): continue
        if runs and a - runs[-1][1] < 3: runs[-1][1] = b
        else: runs.append([a, b])
    def at(c):
        for p, q in zip(L['route'], L['route'][1:]):
            if p[2] <= c <= q[2]: t = (c - p[2]) / ((q[2] - p[2]) or 1); return [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]
        return list(L['route'][0 if c < 1 else -1][:2])
    for a, b in runs:
        if b - a < 90: continue
        P = [at(a)] + [p[:2] for p in L['route'] if a + 1 < p[2] < b - 1] + [at(b)]
        if L['key'] == 'ndm_004' and min(p[1] for p in P) < 31.7: continue
        if D(P[0], P[-1]) < .01: P = P[:1 + max(range(len(P)), key=lambda i: D(P[i], P[0]))]     # in to a station and out again: once
        if any(abs(r['P'][0][0] - P[0][0]) < .0005 and abs(r['P'][-1][1] - P[-1][1]) < .0005 for r in R): continue
        st = L['stations']; x = [s['name'] for s in st if s['chain'] <= a + 60][-1:]; y = [s['name'] for s in st if s['chain'] >= b - 60][:1]
        R.append(dict(rr=L['label'], ends=' - '.join(x + y), mi=sum(D(p, q) for p, q in zip(P, P[1:])), P=P))
R.sort(key=lambda r: -r['mi']); k = ['<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Still dashed in the United States</name><Style id="d"><LineStyle><color>ffff00ff</color><width>4</width></LineStyle><IconStyle><scale>0.8</scale></IconStyle></Style>']
for i, r in enumerate(R, 1):
    a, b = r['P'][0], r['P'][-1]; n = f"{i:02d} {r['rr']}: {r['ends']} ({r['mi']:.1f} mi)"; d = f"from {a[1]:.5f}, {a[0]:.5f} to {b[1]:.5f}, {b[0]:.5f}"
    k.append(f'<Placemark><name>{escape(n)}</name><description>{d}</description><styleUrl>#d</styleUrl><MultiGeometry><Point><coordinates>{a[0]:.6f},{a[1]:.6f},0</coordinates></Point><LineString><tessellate>1</tessellate><coordinates>' + ' '.join(f'{p[0]:.6f},{p[1]:.6f},0' for p in r['P']) + '</coordinates></LineString></MultiGeometry></Placemark>'); print(n, '|', d)
k.append('</Document></kml>'); open(sys.argv[1], 'w').write('\n'.join(k)); print(len(R), 'pieces', round(sum(r['mi'] for r in R), 1), 'miles')
