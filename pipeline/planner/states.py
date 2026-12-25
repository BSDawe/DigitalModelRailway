"""The state, province or country each station is in, for the journey planner ("Vancouver, B.C.", "Vancouver, Wash."). Worked out from the station's position by make_site.py at every
assembly, so a new railway's stations have theirs without being tagged. The tags in the station names are not used: many were given to a whole line at once and are wrong past the border.

boundaries.json: [abbreviation, full name, U / C / M / X (United States, Canada, Mexico, other), rings as differences of 1e-4 degree]. The U.S. from the Census Bureau's 1:500,000 file (it
keeps to the rivers), the rest from Natural Earth 1:10m; simplified to about 100 m. Newfoundland is with Labrador. states_by_hand.json: stations (by gid) on the wrong bank or side by that measure."""
import json, os
from collections import defaultdict
BIN = 0.05
HAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'states_by_hand.json')

class Places:
    def __init__(self):
        self.S = []
        for ab, full, kind, rings in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boundaries.json'))):
            bins = defaultdict(list); x0 = y0 = 1e9; x1 = y1 = -1e9
            for r in rings:
                x = y = 0; pts = []
                for i in range(0, len(r), 2): x += r[i]; y += r[i + 1]; pts.append((x / 1e4, y / 1e4))
                for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                    for b in range(int(min(ay, by) // BIN), int(max(ay, by) // BIN) + 1): bins[b].append((ax, ay, bx, by))
                x0 = min(x0, min(p[0] for p in pts)); x1 = max(x1, max(p[0] for p in pts)); y0 = min(y0, min(p[1] for p in pts)); y1 = max(y1, max(p[1] for p in pts))
            self.S.append((ab, full, bins, (x0, y0, x1, y1)))
        self.full = {s[0]: s[1] for s in self.S}; self.memo = {}
        self.hand = json.load(open(HAND))

    def at(self, lon, lat):
        k = (round(lon, 5), round(lat, 5))
        if k not in self.memo: self.memo[k] = self._inside(lon, lat) or self._nearest(lon, lat)
        return self.memo[k]

    def _inside(self, x, y):
        for ab, _, bins, (x0, y0, x1, y1) in self.S:                    # the U.S. first: its boundaries are the finer
            if not (x0 <= x <= x1 and y0 <= y <= y1): continue
            n = 0
            for ax, ay, bx, by in bins.get(int(y // BIN), ()):
                if (ay > y) != (by > y) and x < ax + (bx - ax) * (y - ay) / (by - ay): n += 1
            if n % 2: return ab
        return None

    def _nearest(self, x, y, reach=0.6):                                # a pier or an island the boundaries leave out; nothing out at sea
        best, bd = None, reach * reach; c = 0.7
        for ab, _, bins, (x0, y0, x1, y1) in self.S:
            if not (x0 - reach <= x <= x1 + reach and y0 - reach <= y <= y1 + reach): continue
            for b in range(int((y - reach) // BIN), int((y + reach) // BIN) + 1):
                for ax, ay, bx, by in bins.get(b, ()):
                    dx, dy = (bx - ax) * c, by - ay; L = dx * dx + dy * dy
                    t = max(0, min(1, (((x - ax) * c) * dx + (y - ay) * dy) / L)) if L else 0
                    d = ((ax - x) * c + t * dx) ** 2 + (ay - y + t * dy) ** 2
                    if d < bd: best, bd = ab, d
        return best

def table(viz):
    """{names: {abbreviation: full name}, lines: {line key: [[abbreviation, how many stations in a row], ...]}}, in the order of each line's stations"""
    P = Places(); out = {}; used = set()
    todo = [('main', viz['stations'])] + ([('bl', viz['bl']['stations'])] if 'bl' in viz else []) + [(L['key'], L['stations']) for L in viz.get('lines', [])]
    base = {s['id']: s for s in viz['stations']}
    for key, stations in todo:
        runs = []
        for s in stations:
            q = s if s.get('lon') is not None else base.get(s.get('shared'), s)
            ab = P.hand.get(s.get('gid') or '') or (P.at(q['lon'], q['lat']) if q.get('lon') is not None else None) or ''
            if s.get('name', '').startswith('At sea'): ab = ''
            used.add(ab)
            if runs and runs[-1][0] == ab: runs[-1][1] += 1
            else: runs.append([ab, 1])
        out[key] = runs
    return {'names': {a: P.full.get(a, a) for a in sorted(used) if a}, 'lines': out}
