"""Trains per day on every piece of track on the map, as a KML (Brendan, 31 Dec 2026): the whole-map form of tools/export_frequency.py (Canada, 11 Nov 2026).

  python3 tools/export_frequency_all.py OUT.kml        (needs shapely; about two minutes)

- Two folders: the railways (with their suburban trains), and the electric interurbans and rapid transit; in each a folder for each class of trains per day.
- A train counts once on each piece of track it runs over, on each day of the week it runs; trains per day is the week's total over seven. Each direction counts. Boats are left out.
- One network: as in export_frequency.py, a piece between two stations takes another file's track when that runs between the same stations at about the same length in the same place; the rest is cut into points
  STEP m apart and put on the nodes of track already placed (busiest first), within SNAP m, or SNAP_OWN m of the same owner's. So railways side by side within about 70 m are one line, with each one's trains named.
- Unlike there, a train that runs into a station and back out counts on the way in (once)."""
import json, csv, math, sys, os, re, heapq, collections
from xml.sax.saxutils import escape
from shapely.geometry import LineString
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from export_frequency import gd, xy, sub, R_E
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SNAP, SNAP_OWN, STEP, SIMPLIFY = 70.0, 120.0, 80.0, 10.0
RENAME = {'New York Central (Michigan Central)': 'New York Central', 'Lulu Island Line': 'B.C. Electric', 'Marpole–New Westminster': 'B.C. Electric'}
INTER_NAMES = [(r'Skokie Valley|Shore Line|Lake Bluff', 'Chicago North Shore & Milwaukee'), (r'CA&E', 'Chicago Aurora & Elgin'), (r'Texas Electric', 'Texas Electric'), (r'Portland Traction', 'Portland Traction'),
               (r'South Shore Line', 'South Shore Line'), (r'Baltimore & Annapolis', 'Baltimore & Annapolis'), (r'Liberty Bell', 'Lehigh Valley Transit'), (r'^(.*?) \((?:CN|CPR) electric\)', r'\1')]
CLASS = [(1, 'under 1', '7fd3e6', 1.4), (2, '1 to 2', '4fc08d', 1.7), (4, '2 to 4', 'b5de4b', 2.0), (8, '4 to 8', 'fde725', 2.5), (16, '8 to 16', 'fdae3a', 3.1), (32, '16 to 32', 'f4722b', 3.8), (64, '32 to 64', 'e0263c', 4.6), (1e9, '64 and over', 'c2188f', 5.6)]

def load():
    W = json.load(open(os.path.join(H, 'viz_data.json'))); T = open(os.path.join(H, 'page_template.html')).read()
    cal = {r['service_id']: sum(r[d] == '1' for d in ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')) for r in csv.DictReader(open(os.path.join(H, 'gtfs', 'calendar.txt')))}
    inter = set(re.findall(r"'(\w+)'", re.search(r'INTER_KIND = new Set\(\[(.*?)\]', T)[1])) | set('ecbln'); lines = [], []
    def add(k, L): lines[k].append(L)
    for L in W['lines']:
        if L.get('water') or L.get('kind') == 'v' or not L.get('trips'): continue
        n = L['label']; k = int(L['kind'] in inter)
        if k:
            for a, b in INTER_NAMES:
                m = re.search(a, n)
                if m: n = m.expand(b) if '\\' in b else b; break
        ts = [(t['svc'], t['stops'][0][0], t['stops'][-1][0], [q[0] for q in t['stops']]) for t in L['trips']]
        add(k, dict(rw=RENAME.get(n, n), own=L.get('owner') or L['key'], route=L['route'], st=[(s['chain'], s.get('gid')) for s in L['stations']], trips=[(cal.get(a, 1), s) for a, _, _, s in ts], miss=[a for a, *_ in ts if a not in cal]))
    S = [(s['chain'], s['id']) for s in W['stations']]                                     # the B.C. Electric's Chilliwack, Central Park and Burnaby Lake lines, kept apart in the data
    add(1, dict(rw='B.C. Electric', own='bcer', route=W['route'], st=S, miss=[], trips=[(cal[t['svc']], [q[0] for q in t['stops']]) for t in W['trips']]
                + [(cal[v] * len(d), [q[0] for q in W['cp']['pattern'][r]]) for v, by in W['cp']['deps'].items() for r, d in by.items()]))
    B = W['bl']; add(1, dict(rw='B.C. Electric', own='bcer', route=B['route'], st=[(s['chain'], s.get('shared')) for s in B['stations']], miss=[], trips=[(cal[t['svc']], [q[0] for q in t['stops']]) for t in B['trips']]))
    print('services without a calendar (counted one day):', collections.Counter(a for k in lines for L in k for a in L['miss'])); return lines

def network(lines):
    pieces, runs = [], collections.defaultdict(collections.Counter)                       # pieces: (points, owner, gid, gid); runs: a sequence of pieces -> railway -> trains a week
    for L in lines:
        st, route = L['st'], L['route']; cuts = sorted({c for c, _ in st}); at = {c: i for i, c in enumerate(cuts)}; gat = {}; pid = {}
        for c, g in st: gat.setdefault(c, g)
        for w, stops in L['trips']:
            seq = []
            for i, j in zip(stops, stops[1:]):
                a, b = at[st[i][0]], at[st[j][0]]
                for k in (range(a, b) if a < b else range(a - 1, b - 1, -1)):
                    if k not in pid:
                        p = sub(route, cuts[k], cuts[k + 1]); pid[k] = None
                        if len(p) > 1: pid[k] = len(pieces); pieces.append((p, L['own'], gat[cuts[k]], gat[cuts[k + 1]]))
                    if pid[k] is not None: seq.append(pid[k])
            if seq: runs[tuple(seq)][L['rw']] += w
    load = collections.Counter()
    for s, c in runs.items():
        for p in set(s): load[p] += sum(c.values())
    # the same track in two files
    plen = lambda p: sum(gd(*a, *b) for a, b in zip(p, p[1:])); G = collections.defaultdict(list); alias, canon = {}, []
    def find(a, b, lim):
        best, h, seen = {a: 0}, [(0, a, ())], set()
        while h:
            d, u, way = heapq.heappop(h)
            if u == b: return d, way
            if u in seen: continue
            seen.add(u)
            for v, q, l in G[u]:
                if d + l <= lim and d + l < best.get(v, 1e18): best[v] = d + l; heapq.heappush(h, (d + l, v, way + (q,)))
    def near(p, way):
        q = [x for k in way for x in pieces[k][0][::max(1, len(pieces[k][0]) // 200)]]
        return all(min(gd(*x, *y) for y in q) <= 1500 for x in (p[len(p) // 4], p[len(p) // 2], p[3 * len(p) // 4]))
    for p in sorted(range(len(pieces)), key=lambda p: -load[p]):
        c, own, a, b = pieces[p]
        if a and b and a != b:
            l = plen(c); tol = max(.04 * l, 1000); r = find(a, b, l + tol)
            if r and abs(r[0] - l) <= tol and near(c, r[1]): alias[p] = r[1]; continue
            G[a].append((b, p, l)); G[b].append((a, p, l))
        canon.append(p)
    runs2 = collections.defaultdict(collections.Counter)
    for s, c in runs.items(): runs2[frozenset(q for p in s for q in alias.get(p, (p,)))].update(c)
    load = collections.Counter()
    for s, c in runs2.items():
        for p in s: load[p] += sum(c.values())
    canon = sorted((p for p in canon if load[p]), key=lambda p: -load[p]); print(len(pieces), 'pieces,', len(alias), 'on another file\'s track', flush=True)
    # one set of nodes
    N, npiece, nown, grid, adj = [], [], [], collections.defaultdict(list), []; GM = SNAP_OWN / math.cos(math.radians(62)); C = math.cos; own_id = {}
    def cand(lon, lat, x, y, own, me):
        gx, gy, best, bd = int(x // GM), int(y // GM), None, 1e9; k = C(math.radians(lat))
        for i in (gx - 1, gx, gx + 1):
            for j in (gy - 1, gy, gy + 1):
                for n in grid.get((i, j), ()):
                    if npiece[n] == me: continue
                    d = math.hypot((N[n][0] - lon) * 111194.9 * k, (N[n][1] - lat) * 111194.9)
                    if d < bd and (d < SNAP or (d < SNAP_OWN and nown[n] == own)): best, bd = n, d
        return best, bd
    def keep(cs):
        ok = [c[0] is not None for c in cs]; i = 0
        while i < len(cs):
            if not ok[i]: i += 1; continue
            j = i
            while j < len(cs) and ok[j]: j += 1
            ds = sorted(c[1] for c in cs[i:j]); lim = max(SNAP, ds[len(ds) // 2] + 50); a, b = i, j - 1
            while a <= b and cs[a][1] > lim: ok[a] = False; a += 1
            while b >= a and cs[b][1] > lim: ok[b] = False; b -= 1
            if ds[0] >= SNAP and (j - i) * STEP < 1000:
                for k in range(i, j): ok[k] = False
            i = j
        return ok
    def way(m, n, depth=5):
        prev, fr = {m: None}, [m]
        for _ in range(depth):
            nf = []
            for u in fr:
                for v in adj[u]:
                    if v in prev: continue
                    prev[v] = u
                    if v == n:
                        out = [n]
                        while prev[out[-1]] is not None: out.append(prev[out[-1]])
                        return out[::-1][1:]
                    nf.append(v)
            fr = nf
    pn = {}
    for p in canon:
        c, own = pieces[p][0], own_id.setdefault(pieces[p][1], len(own_id)); dense = []
        for (x1, y1), (x2, y2) in zip(c, c[1:]):
            k = max(1, int(gd(x1, y1, x2, y2) // STEP)); dense += [(x1 + (x2 - x1) * f / k, y1 + (y2 - y1) * f / k) for f in range(k)]
        dense.append(tuple(c[-1])); m = [xy(*q) for q in dense]; cs = [cand(*q, *z, own, p) for q, z in zip(dense, m)]; seq = []
        for (lon, lat), (x, y), (n, _), k in zip(dense, m, cs, keep(cs)):
            if not k:
                n = len(N); N.append((lon, lat)); npiece.append(p); nown.append(own); adj.append([]); grid.setdefault((int(x // GM), int(y // GM)), []).append(n)
            if seq and n == seq[-1]: continue
            if seq and n not in adj[seq[-1]]:
                v = way(seq[-1], n)
                if v: seq += v; continue
                adj[seq[-1]].append(n); adj[n].append(seq[-1])
            seq.append(n)
        pn[p] = [(a, b) if a < b else (b, a) for a, b in zip(seq, seq[1:])]
    print(len(N), 'nodes', flush=True)
    # trains on each edge, as a number for each different set of (railway, trains)
    sig, ids, step = [()], {(): 0}, {}; edge = {}
    for s, c in runs2.items():
        es = {e for p in s for e in pn[p]}
        for rw, w in c.items():
            for e in es:
                o = edge.get(e, 0); k = (o, rw, w); t = step.get(k)
                if t is None:
                    d = dict(sig[o]); d[rw] = d.get(rw, 0) + w; z = tuple(sorted(d.items())); t = ids.get(z)
                    if t is None: t = ids[z] = len(sig); sig.append(z)
                    step[k] = t
                edge[e] = t
    key = lambda a, b: (a, b) if a < b else (b, a); used, out = set(), []; dist = lambda a, b: gd(*N[a], *N[b]); tot = [sum(v for _, v in z) for z in sig]
    # where two traces of one track weave, the lesser strand's trains go on the greater: an edge or a short run (to 1 km) with another way round between its ends, no longer than 1.15 times + 40 m and never more than SNAP_OWN from it
    g = collections.defaultdict(set)
    for a, b in edge: g[a].add(b); g[b].add(a)
    def merge(x, y):
        t = step.get((x, y, None))
        if t is None:
            d = dict(sig[x])
            for k, v in sig[y]: d[k] = d.get(k, 0) + v
            z = tuple(sorted(d.items())); t = ids.get(z)
            if t is None: t = ids[z] = len(sig); sig.append(z); tot.append(sum(v for _, v in z))
            step[(x, y, None)] = t
        return t
    def other(a, b, run, lim, most):
        """the shortest other way from a to b along edges with at least as many trains"""
        best, h, prev = {a: 0.0}, [(0.0, a)], {a: None}; no = set(run)
        while h:
            d, u = heapq.heappop(h)
            if u == b:
                w = [b]
                while prev[w[-1]] is not None: w.append(prev[w[-1]])
                return w[::-1]
            if d > best[u]: continue
            for v in g[u]:
                e = key(u, v)
                if e in no or tot[edge[e]] < most: continue
                n = d + dist(u, v)
                if n <= lim and n < best.get(v, 1e18): best[v] = n; prev[v] = u; heapq.heappush(h, (n, v))
    moved = 0
    for _ in range(4):
        done = 0
        for a in [n for n in g if len(g[n]) > 2]:
            for b in list(g[a]):
                if b not in g[a]: continue
                run, L = [a, b], dist(a, b); s0 = edge[key(a, b)]
                while len(g[run[-1]]) == 2 and L < 1000:
                    v = next(x for x in g[run[-1]] if x != run[-2])
                    if edge[key(run[-1], v)] != s0 or v == a: break
                    L += dist(run[-1], v); run.append(v)
                if len(g[run[-1]]) < 3 or L >= 1000: continue
                es = [key(x, y) for x, y in zip(run, run[1:])]; w = other(a, run[-1], es, 1.15 * L + 40, tot[s0])
                if not w or any(min(dist(x, y) for y in w) > SNAP_OWN for x in run[1:-1]) or any(min(dist(x, y) for y in run) > SNAP_OWN for x in w[1:-1]): continue
                for x, y in zip(run, run[1:]): del edge[key(x, y)]; g[x].discard(y); g[y].discard(x)
                for x, y in zip(w, w[1:]): edge[key(x, y)] = merge(edge[key(x, y)], s0)
                done += 1
        moved += done
        if not done: break
    # dead ends under 250 m hanging off a line (a stop set a little off the track, a sliver of another trace) go
    cut = 0
    for _ in range(3):
        for a in [n for n in g if len(g[n]) == 1]:
            if len(g[a]) != 1: continue
            run, L = [a, next(iter(g[a]))], 0.0; L = dist(*run)
            while len(g[run[-1]]) == 2 and L < 250: v = next(x for x in g[run[-1]] if x != run[-2]); L += dist(run[-1], v); run.append(v)
            if L >= 250 or len(g[run[-1]]) < 3: continue
            for x, y in zip(run, run[1:]): del edge[key(x, y)]; g[x].discard(y); g[y].discard(x)
            cut += 1
    print(cut, 'short dead ends dropped', flush=True)
    g = {n: list(v) for n, v in g.items() if v}; print(moved, 'strands folded in', flush=True)
    def walk(a, b):
        ln, s = [a, b], edge[key(a, b)]; used.add(key(a, b))
        while len(g[ln[-1]]) == 2:
            v = g[ln[-1]][0] if g[ln[-1]][0] != ln[-2] else g[ln[-1]][1]; e = key(ln[-1], v)
            if e in used or edge[e] != s: break
            used.add(e); ln.append(v)
        return ln
    for a in [n for n in g if len(g[n]) != 2 or edge[key(n, g[n][0])] != edge[key(n, g[n][1])]] + list(g):
        for b in g[a]:
            if key(a, b) in used: continue
            ln = walk(a, b); c = [N[n] for n in ln]; km = sum(gd(*p, *q) for p, q in zip(c, c[1:])) / 1000
            if len(c) > 2: c = [(math.degrees(x / R_E), math.degrees(2 * math.atan(math.exp(y / R_E)) - math.pi / 2)) for x, y in LineString([xy(*q) for q in c]).simplify(SIMPLIFY / C(math.radians(c[0][1]))).coords]
            out.append((dict(sig[edge[key(a, b)]]), c, km))
    return join(out)

def join(lines):
    """at a crossing each line keeps its own count: a piece under 500 m that carries the sum of the lines passing through it is shared out among them; then pieces with the same trains are joined end to end"""
    S = [tuple(sorted(c.items())) for c, _, _ in lines]; end = collections.defaultdict(list); new, split = [], 0
    for i, (_, p, _) in enumerate(lines):
        for e in (0, -1): end[tuple(p[e])].append(i)
    for i, (c, p, km) in enumerate(lines):
        if km < .5:
            sh = {S[j] for j in end[tuple(p[0])] if j != i} & {S[j] for j in end[tuple(p[-1])] if j != i}; tot = collections.Counter()
            for z in sh: tot.update(dict(z))
            if len(sh) > 1 and dict(tot) == c: new += [(z, list(map(tuple, p)), km) for z in sh]; split += 1; continue
        new.append((S[i], list(map(tuple, p)), km))
    at = collections.defaultdict(list)
    for i, (z, p, _) in enumerate(new):
        for e in (0, -1): at[(z, p[e])].append(i)
    done, out = set(), []
    def grow(p, z, km):
        while True:
            q = [j for j in at[(z, p[-1])] if j not in done]
            if len(at[(z, p[-1])]) != 2 or not q: return p, km
            j = q[0]; done.add(j); r = new[j][1]; p = p + (r[1:] if r[0] == p[-1] else r[::-1][1:]); km += new[j][2]
    for i in sorted(range(len(new)), key=lambda i: -new[i][2]):
        if i in done: continue
        done.add(i); z, p, km = new[i]; p, km = grow(p, z, km); p, km = grow(p[::-1], z, km); out.append((dict(z), p, km))
    print(split, 'crossings shared out;', len(lines), 'pieces joined into', len(out), flush=True); return out

def main(fn):
    names = ('Railways', 'Electric interurbans and rapid transit'); nets = [network(L) for L in load()]
    json.dump(nets, open(fn + '.json', 'w'))
    with open(fn, 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Trains per day, July 1948</name>\n<description>' + escape('Average trains per day, both directions, in the week of 5 - 11 July 1948, from the Digital Model Railway (Brendan Dawe). Boats left out. '
                'A train counts once on each piece of track on each day it runs. Track mostly from Mississippi Rails (Tony Howe and David Price), the National Railway Network, OpenStreetMap contributors and others: https://bsdawe.github.io/DigitalModelRailway/sources.html') + '</description>\n')
        for i, (_, _, col, w) in enumerate(CLASS): f.write(f'<Style id="c{i}"><LineStyle><color>ff{col[4:6]}{col[2:4]}{col[0:2]}</color><width>{w}</width></LineStyle></Style>\n')
        for name, net in zip(names, nets):
            f.write(f'<Folder><name>{name}</name>\n'); lo = 0
            for i, (hi, lab, _, _) in enumerate(CLASS):
                fs = [q for q in net if lo <= round(sum(q[0].values()) / 7, 1) < hi]; lo = hi
                if not fs: continue
                f.write(f'<Folder><name>{lab} a day</name>\n')
                for c, pts, km in sorted(fs, key=lambda q: -sum(q[0].values())):
                    wk = sum(c.values()); r = '; '.join(f'{k} {v / 7:.1f}' for k, v in sorted(c.items(), key=lambda q: -q[1]))
                    f.write(f'<Placemark><name>{wk / 7:.1f}</name><styleUrl>#c{i}</styleUrl><ExtendedData><Data name="trains_day"><value>{wk / 7:.1f}</value></Data><Data name="trains_wk"><value>{wk}</value></Data><Data name="railways"><value>{escape(r)}</value></Data></ExtendedData>'
                            f'<LineString><tessellate>1</tessellate><coordinates>{" ".join(f"{x:.5f},{y:.5f}" for x, y in pts)}</coordinates></LineString></Placemark>\n')
                f.write('</Folder>\n')
            f.write('</Folder>\n'); print(name, len(net), 'lines', round(sum(q[2] for q in net)), 'km, busiest', [(round(sum(q[0].values()) / 7, 1), q[1][0]) for q in sorted(net, key=lambda q: -sum(q[0].values()))[:3]])
        f.write('</Document></kml>\n')

if __name__ == '__main__': main(sys.argv[1])
