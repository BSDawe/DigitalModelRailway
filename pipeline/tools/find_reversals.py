"""Places where a line turns back on itself at a station (Brendan, 23 Dec 2026: Frankford Junction stood on the branch, so main-line trains ran in and out). Usage: python3 tools/find_reversals.py [key-regex]. A terminal where trains really reverse (Broad Street) shows too."""
import json, math, os, re, sys
V = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'viz_data.json'))); pat = re.compile(sys.argv[1] if len(sys.argv) > 1 else '.'); out = {}
for L in V['lines']:
    if L.get('water') or not pat.match(L['key']): continue
    R = L['route']
    def at(d):
        import bisect
        i = min(max(bisect.bisect_left(C, d), 1), len(R) - 1); a, b = R[i - 1], R[i]; u = (d - a[2]) / ((b[2] - a[2]) or 1); u = max(0, min(1, u))
        return ((a[0] + u * (b[0] - a[0])) * 111320 * math.cos(math.radians(a[1])), (a[1] + u * (b[1] - a[1])) * 110540)
    C = [p[2] for p in R]
    for s in L['stations']:
        for off in range(-200, 201, 20):
            c = s['chain'] + off
            if c - 300 < C[0] or c + 300 > C[-1]: continue
            p, q, r = at(c - 250), at(c), at(c + 250)
            if math.dist(p, r) < 170 and math.dist(p, q) > 180: out.setdefault((s['name'], s['gid']), set()).add(L['key']); break
for (n, g), k in sorted(out.items(), key=lambda x: -len(x[1])): print(n, g, sorted(k)[:8])
