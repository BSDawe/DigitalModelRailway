"""Track no line draws: stretches marked owner 'none' (another line draws them) with no drawn segment within 250 m. python3 tools/check_undrawn.py [viz]"""
import json, sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from doubles import _points, _gaps
V = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'viz_data.json')); G = {}
cell = lambda p: (int(p[0] * 250), int(p[1] * 330))
for L in V['lines']:
    for s in _gaps(L, L['route'], L.get('segments', [])) + L.get('segments', []):
        if s['owner'] != 'none':
            for p in _points(L['route'], s['a'], s['b']): G.setdefault(cell(p), []).append(p)
tot = 0
for L in V['lines']:
    run = []
    for s in _gaps(L, L['route'], L.get('segments', [])) + L.get('segments', []):
        if s['owner'] != 'none' or s.get('idle'): continue
        for p in _points(L['route'], s['a'], s['b']):
            x, y = cell(p); k = math.cos(math.radians(p[1]))
            if not any(math.hypot((p[0] - q[0]) * k, p[1] - q[1]) * 111195 < 250 for i in (-1, 0, 1) for j in (-1, 0, 1) for q in G.get((x + i, y + j), ())): run.append(p)
    if len(run) >= 5: tot += len(run); print(f"{len(run) / 10:7.1f} km  {L['key']}  {run[0][0]:.3f},{run[0][1]:.3f} .. {run[-1][0]:.3f},{run[-1][1]:.3f}")
print(f'{tot / 10:.1f} km')
