#!/usr/bin/env python3
"""Brendan's traces of missing junction curves (traces/junctions/*.geojson, returned in the junction file) turned into relay entries for track_tidy: every line whose route passes both ends of a trace, but goes another way between them, is put on it.
python3 tools/junction_traces.py [--write]: --write puts the entries (marked 'jt') into tools/track_tidy_extra.json and track_tidy.json in place of the earlier ones from the same traces. Run it on a viz_data.json
assembled WITHOUT those entries (a line already on a trace is left out: 'already there')."""
import glob, json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H); os.chdir(H)
from track_tidy import D, real
V = json.load(open('viz_data.json')); KY = 111195.0
SKIP = {'J042 trace': ('cprr',), 'J271 trace': ('nycust065',), 'J269 trace': ('oncp068',), 'J012 trace': ()}                    # trace name: line keys left alone
ONLY = {'J146 trace': ('nycust017',), 'J455 Trace': ('oncn090', 'oncn143'), 'J266 trace': (), 'J374 trace': ()}
OWN = {'J568 trace': 'none'}            # drawn already, by its owner (the Wabash)                    # trace name: only these lines
REACH = {}                   # trace name: how far (m) a trace's end may be from the line (45)
# track already on the map that a line follows between the trace's end and its own route: (points before, points after)
EXT = {'J018 Trace': ([[-118.23186, 34.06163], [-118.23138, 34.06183]], []), 'J119 Trace': ([[-80.97234, 43.36436]], []), 'Missing TRRA connecting track': ([[-90.20141, 38.62248]], [])}
NO_TRAIN = {'J001 Trace South Wye'}      # no train in the tables goes round this side
def passes(R, p, reach):
    """every separate pass of the route by p: (metres off, chain, point)"""
    k = math.cos(math.radians(p[1])); out = []
    for a, b in zip(R, R[1:]):
        if min(a[1], b[1]) > p[1] + .002 or max(a[1], b[1]) < p[1] - .002 or min(a[0], b[0]) > p[0] + .003 or max(a[0], b[0]) < p[0] - .003: continue
        x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0., min(1., ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0.
        q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])); d = D(q, p)
        if d <= reach: out.append((d, a[2] + t * (b[2] - a[2]), q))
    G = []
    for o in sorted(out, key=lambda o: o[1]):
        if G and o[1] - G[-1][-1][1] < 60: G[-1].append(o)
        else: G.append([o])
    return [min(g) for g in G]
def off(p, L):
    k = math.cos(math.radians(p[1])); b = 9e9
    for u, v in zip(L, L[1:]):
        ax, ay, bx, by = (u[0] - p[0]) * k, u[1] - p[1], (v[0] - p[0]) * k, v[1] - p[1]; m = (bx - ax) ** 2 + (by - ay) ** 2; t = max(0., min(1., -(ax * (bx - ax) + ay * (by - ay)) / m)) if m else 0.
        b = min(b, math.hypot(ax + t * (bx - ax), ay + t * (by - ay)) * KY)
    return b
E = []
for fn in sorted(glob.glob('traces/junctions/*.geojson')):
    for f in json.load(open(fn))['features']:
        if f['geometry']['type'] != 'LineString' or 'through track' in f['properties']['name']: continue
        n = f['properties']['name']; x0, x1 = EXT.get(n, ([], [])); T = [tuple(p[:2]) for p in x0 + f['geometry']['coordinates'] + x1]; ln = sum(D(a, b) for a, b in zip(T, T[1:])); first = True; print(f'{n}: {ln:.0f} m')
        if n in NO_TRAIN: continue
        for L in V['lines']:
            if L.get('water') or not L.get('mainline') or L['key'] in SKIP.get(n, ()) or n in ONLY and L['key'] not in ONLY[n]: continue
            r = REACH.get(n, 45.); A, B = passes(L['route'], T[0], r), passes(L['route'], T[-1], r); c = []
            for a in A:
                for b in B:
                    lo, hi = min(a[1], b[1]), max(a[1], b[1])
                    if hi - lo < 30 or hi - lo > ln + 9000: continue
                    w = max(off(p, T) for p in [q for q in L['route'] if lo < q[2] < hi] or [((a[2][0] + b[2][0]) / 2, (a[2][1] + b[2][1]) / 2)])
                    c.append((hi - lo, w, a, b))
            if not c:
                if len(A) or len(B): print(f"    {L['key']}: only one end ({len(A)}, {len(B)})") if '-v' in sys.argv else None
                continue
            c.sort(key=lambda x: x[0]); s, w, a, b = c[0]; lo, hi = min(a[1], b[1]), max(a[1], b[1])
            st = [(i, S) for i, S in enumerate(L['stations']) if lo + 5 < S['chain'] < hi - 5]; calls = {S['name']: sum(any(x[0] == i for x in t['stops']) for t in L['trips']) for i, S in st}
            print(f"    {L['key']} {L['label']}: now {s:.0f} m, {w:.0f} m off the trace; ends {a[0]:.0f}, {b[0]:.0f} m; stations between {calls}; {len(L['trips'])} trains" + ('  (more passes)' if len(c) > 1 else ''))
            if w < 12: print('        already there'); continue
            fw = a[1] < b[1]; P = [list(p) for p in (T if fw else T[::-1])]; x, y = (a, b) if fw else (b, a)
            E.append(dict(key=L['key'], at=n, why="Brendan's trace, " + os.path.basename(fn), a=[round(v, 6) for v in x[2]], b=[round(v, 6) for v in y[2]], ha=round(lo), hb=round(hi), pts=P, own=OWN.get(n, (real(L, (lo + hi) / 2) or L['key'])) if first else 'none', jt=1)); first = False
# stations at Brendan's points (26 December 2026): Ghent on the main line; Summit Street, Toledo, a through station at the bridge; Brodie without backing
M = [[-73.61877, 42.32665], [-73.618718, 42.327011], [-73.61864, 42.32727], [-73.61834, 42.32796]]
for k in ('nycust087', 'nycust087r'):
    E.append(dict(key=k, at='Ghent, N.Y.', why='the station is on the main line (Brendan)', a=[-73.61879, 42.32605], b=[-73.61791, 42.32874], ha=200292, hb=205920, pts=M, own='nyc' if k == 'nycust087' else 'none', st=['NYC_GHENT_N_Y', [-73.618718, 42.327011]], jt=1))
E += [{'key': 'mer', 'at': 'Brodie, B.C.', 'why': 'no backing into the station: reachable from both tracks (Brendan)', 'a': [-120.94, 49.81388], 'b': [-120.94138, 49.81392], 'ha': 6318, 'hb': 6471, 'pts': [[-120.94064, 49.8138], [-120.94112, 49.81385]], 'own': 'none', 'jt': 1}, {'key': 'prr_089', 'at': 'Summit Street Station, Toledo', 'why': 'a through station coming off the bridge, no wye (Brendan); the curve by Claude', 'a': [-83.51791, 41.65995], 'b': [-83.52232, 41.65234], 'ha': 90497, 'hb': 92941, 'pts': [[-83.51915, 41.6595], [-83.52045, 41.65905], [-83.52125, 41.65876], [-83.521879, 41.658482], [-83.52238, 41.65808], [-83.52272, 41.65745], [-83.52283, 41.6567], [-83.52274, 41.6556]], 'own': 'prr', 'st': ['PRR_TOLEDO_SUMMIT_STREET_STATION_OH', [-83.521879, 41.658482]], 'jt': 1}]
E += [{'key': 'atsf_001', 'at': 'Los Angeles (Santa Fe)', 'why': 'the curve into Union Station beside the S.P. on its north side (Brendan)', 'a': [-118.23078, 34.06193], 'b': [-118.22513, 34.06794], 'ha': 863, 'hb': 1890, 'pts': [[-118.230582, 34.06195], [-118.229166, 34.062223], [-118.228699, 34.062255], [-118.228347, 34.062301], [-118.228106, 34.06237], [-118.227965, 34.062423], [-118.227834, 34.062486], [-118.227679, 34.062577], [-118.227519, 34.062701], [-118.227392, 34.06285], [-118.2273, 34.062992], [-118.227143, 34.063242], [-118.226949, 34.063659], [-118.226206, 34.065495]], 'own': 'atsf', 'jt': 1}, {'key': 'atsf_002', 'at': 'Los Angeles (Santa Fe)', 'why': 'the curve into Union Station beside the S.P. on its north side (Brendan)', 'a': [-118.23078, 34.06193], 'b': [-118.22513, 34.06794], 'ha': 863, 'hb': 1890, 'pts': [[-118.230582, 34.06195], [-118.229166, 34.062223], [-118.228699, 34.062255], [-118.228347, 34.062301], [-118.228106, 34.06237], [-118.227965, 34.062423], [-118.227834, 34.062486], [-118.227679, 34.062577], [-118.227519, 34.062701], [-118.227392, 34.06285], [-118.2273, 34.062992], [-118.227143, 34.063242], [-118.226949, 34.063659], [-118.226206, 34.065495]], 'own': 'none', 'jt': 1}, {'key': 'atsf_003', 'at': 'Los Angeles (Santa Fe)', 'why': 'the curve into Union Station beside the S.P. on its north side (Brendan)', 'a': [-118.23078, 34.06193], 'b': [-118.22513, 34.06794], 'ha': 863, 'hb': 1890, 'pts': [[-118.230582, 34.06195], [-118.229166, 34.062223], [-118.228699, 34.062255], [-118.228347, 34.062301], [-118.228106, 34.06237], [-118.227965, 34.062423], [-118.227834, 34.062486], [-118.227679, 34.062577], [-118.227519, 34.062701], [-118.227392, 34.06285], [-118.2273, 34.062992], [-118.227143, 34.063242], [-118.226949, 34.063659], [-118.226206, 34.065495]], 'own': 'none', 'jt': 1}, {'key': 'co_001', 'at': 'Summit Street, Toledo', 'why': 'the same curve as prr_089', 'a': [-83.52232, 41.65234], 'b': [-83.51791, 41.65995], 'ha': 1230413, 'hb': 1231480, 'pts': [[-83.52274, 41.6556], [-83.52283, 41.6567], [-83.52272, 41.65745], [-83.52238, 41.65808], [-83.521879, 41.658482], [-83.52125, 41.65876], [-83.52045, 41.65905], [-83.51915, 41.6595]], 'own': 'none', 'jt': 1}]      # Los Angeles, the C. & O. at Toledo
# Brendan's file of 28 December 2026 (Version 524's junctions, brendan_v524.geojson): what is more than a curve
K = {L['key']: L for L in V['lines']}; TR = {f['properties']['name']: [p[:2] for p in f['geometry']['coordinates']] for f in json.load(open('traces/junctions/brendan_v524.geojson'))['features'] if f['geometry']['type'] == 'LineString'}
from track_tidy import near
def cut(P, a, b):
    """the polyline P from its point nearest a to its point nearest b"""
    c = [0.]
    for u, v in zip(P, P[1:]): c.append(c[-1] + D(u, v))
    R = [[*p[:2], x] for p, x in zip(P, c)]; (_, x), (_, y) = near(R, a), near(R, b); at = lambda z: next([round(u[0] + (v[0] - u[0]) * (z - u[2]) / ((v[2] - u[2]) or 1), 6), round(u[1] + (v[1] - u[1]) * (z - u[2]) / ((v[2] - u[2]) or 1), 6)] for u, v in zip(R, R[1:]) if u[2] - .01 <= z <= v[2] + .01)
    lo, hi = min(x, y), max(x, y); q = [at(lo)] + [p[:2] for p in R if lo + .5 < p[2] < hi - .5] + [at(hi)]; return q if x <= y else q[::-1]
def rt(k): return [p[:2] for p in K[k]['route']]
def src(fn, name): return next([p[:2] for p in f['geometry']['coordinates']] for f in json.load(open(fn))['features'] if f['properties']['name'].startswith(name))
def rel(key, at, why, a, b, pts, own, ha=None, hb=None, **kw):
    L = K[key]; ca, cb = near(L['route'], a, ha)[1], near(L['route'], b, hb)[1]
    if ca > cb: a, b, ca, cb, pts = b, a, cb, ca, pts[::-1]
    E.append(dict(key=key, at=at, why=why, a=list(a), b=list(b), ha=round(ca), hb=round(cb), pts=pts, own=own, jt=1, **kw))
J = dict(ends=[], place=[], split=[], restop=[]); SY = TR['Syracuse-Retrace (New York Central']; st = lambda k, g: next(s for s in K[k]['stations'] if s['gid'] == g)
def end(key, side, at, h, pts, own, gid, was=(), p=None): J['ends'].append(dict(key=key, side=side, at=list(at), h=round(near(K[key]['route'], at, h)[1]), pts=pts, own=own, st=[gid, p or (pts[-1] if pts else list(at))], was=[list(w) for w in was]))
s = st('nycust057', next(x['gid'] for x in K['nycust057']['stations'])); G = s['gid']; P = (s['lon'], s['lat'])      # Syracuse: the 1947 alignment; the Oswego and Watertown trains come on to the main line and back in
end('nycust057', 'start', SY[0], 5200, cut(SY, SY[0], P)[1:], 'none', G)
for k, o in (('nycust062', 'nyc'), ('nycust069', 'none')): t = TR['j012 trace']; end(k, 'start', t[0], 4970, t[1:] + cut(SY, t[-1], P), 'none', G)
FR = [-84.315251, 39.579941]                                   # Franklin, Ohio: the station on the main line, no trains up the spur to the town (Brendan)
for k, h in (('nycust018', (59872, 65033)), ('nycust018r', None), ('nycust019', (59872, 60108))):
    L = K[k]; a, b = (-84.319817, 39.575029), (-84.318612, 39.57633); h = h or (near(L['route'], b, L['route'][-1][2] - 65033, 9000)[1], near(L['route'], a, L['route'][-1][2] - 59872, 9000)[1])
    if k == 'nycust018r': c = [p[2] for p in L['route'] if D(p, b) < 3]; e = [p[2] for p in L['route'] if D(p, a) < 3]; h = (max(e), min(c))
    rel(k, 'Franklin, Ohio', 'no trains into the downtown spur (Brendan)', a, b, [[-84.31938, 39.57549]], 'none' if k != 'nycust018' else 'nyc', *h)
J['place'].append(['NYC_FRANKLIN_OHIO', FR, 60])
HP, HO = [-77.726182, 39.644541], 'PRR_HAGERSTOWN_MD'; old = (st('prr_070', HO)['lon'], st('prr_070', HO)['lat']); up = cut(rt('prr_064'), old, HP); t = TR['J574 trace']      # Hagerstown: both stations at his points
end('nw_003', 'start', t[0], near(K['nw_003']['route'], t[0])[1], t[1:] + cut(rt('prr_070'), t[-1], old)[1:] + up[1:], 'none', HO)
end('prr_070', 'start', old, 0, up[1:], 'none', HO); end('prr_064', 'end', up[-1], K['prr_064']['route'][-1][2], [], 'none', HO, [old])
J['place'] += [['WM_HAGERSTOWN_MD', [-77.725741, 39.645608], 60]]
BU = [-79.816379, 43.336968]                                   # Burlington: the Canadian National's trains stay on the main line
for k in ('oncn079', 'oncn090', 'oncn090b'): a, b = (-79.80787, 43.342006), (-79.821482, 43.333634); rel(k, 'Burlington, Ont.', 'trains need not leave the main line (Brendan)', a, b, cut(rt('onthb056p'), a, b)[1:-1], 'none')
J['place'].append(['CN_BURLINGTON', BU, 60])
t1, t2, th = TR['J269 trace'], TR['J270 trace'], TR['j269-j270 through track']      # Guelph Junction: no through track north and south; in by the east leg, through the station, out by the west leg
rel('oncp068', 'Guelph Junction, Ont.', 'by the east and west tracks and the wye (Brendan)', t1[0], t2[-1], t1[1:] + th[::-1] + t2[:-1], 'cp', 0 or near(K['oncp068']['route'], t1[0])[1], near(K['oncp068']['route'], t2[-1])[1])
rel('oncp049w', 'Guelph Junction, Ont.', "Brendan's through track", th[0], th[-1], th[1:-1], 'cp')
J['place'] += [['CP_GUELPH_JUNCTION', cut(th, (st('oncp068', 'CP_GUELPH_JUNCTION')['lon'], st('oncp068', 'CP_GUELPH_JUNCTION')['lat']), th[0])[0], 60], [next(s['gid'] for s in K['nycust065']['stations'] if s['name'] == 'Philadelphia'), [-75.706284, 44.151203], 150]]
L = K['oncp023']; rel('oncp023', 'Foster, Que.', 'the straight way through the station (Brendan: track finding run again)', (-72.497952, 45.289423), (-72.494407, 45.288026), [], 'cp', 111164, 112873)
WM_ = src('traces/prr/prr.geojson', 'Sunbury PA to Whetham PA'); WP = 'PRR_WILLIAMSPORT_PA'; WS = cut(WM_, (-77.019469, 41.240998), WM_[-1])[0]      # Williamsport: through the downtown station on the north bank, not the freight line across the river
ab = lambda k: [q for q in (min((D(p, z), i) for i, p in enumerate(K[k]['route']))[1] for z in ((-77.115748, 41.22067), (-76.976678, 41.237961)))]
first = True
for k in ('prr_015', 'prr_016', 'prr_017'):
    a, b = (-77.115748, 41.22067), (-76.976678, 41.237961); rel(k, 'Williamsport, Pa.', 'by the station on the north side of the river (Brendan)', a, b, cut(WM_, a, b)[1:-1], 'prr' if first else 'none', st=[WP, WS]); first = False
w0 = (st('prr_046', WP)['lon'], st('prr_046', WP)['lat'])
end('prr_059', 'end', (-77.115748, 41.22067), K['prr_059']['route'][-1][2] - 9000, cut(WM_, (-77.115748, 41.22067), WS)[1:], 'none', WP, [w0]); end('prr_046', 'start', cut(WM_, (-77.0275, 41.2399), WS)[0], 6000, cut(WM_, (-77.0275, 41.2399), WS)[1:], 'none', WP, [w0])
CD = src('traces/bo/bo.geojson', 'Cincinnati OH to Dayton OH'); R13 = K['bo_013']['route']      # the B. & O.'s other Winton Place, on its Dayton line, and that line's own way toward Cincinnati
WE = src('traces/co/covington_brendan.geojson', 'Cincinnati, west side'); WE = WE if WE[0][1] < WE[-1][1] else WE[::-1]; b = (-84.515592, 39.168582); a = [-84.543304, 39.122421]; q = near(R13, WE[0], 211000, 6000)      # by the C. & O. of Indiana's way in from Brighton (his trace)
def pt(R, c): u, v = next((u, v) for u, v in zip(R, R[1:]) if u[2] <= c <= v[2]); f = (c - u[2]) / ((v[2] - u[2]) or 1); return [round(u[0] + f * (v[0] - u[0]), 6), round(u[1] + f * (v[1] - u[1]), 6)]
rel('bo_013', 'Winton Place, Cincinnati', "the B. & O.'s Dayton line, its own station (Brendan)", pt(R13, q[1]), b, WE + cut(CD, a, b)[:-1], 'bo', q[1], 218208)
J['restop'].append(dict(key='bo_013', old='NYC_WINTON_PLACE_OHIO', gid='BO_WINTON_PLACE_DAYTON_LINE_OH', name='Winton Place (Dayton line)', p=[-84.518658, 39.167491]))
t = TR['J091 trace']; L = K['asab']; D0 = (st('asab', 'ASAB_DOTHAN_ALA')['lon'], st('asab', 'ASAB_DOTHAN_ALA')['lat'])      # Dothan: the C. of Ga.'s trains by his curve and the A.&St.A.B. up to the station
end('cofg', 'start', t[-1], near(K['cofg']['route'], t[-1])[1], t[::-1][1:] + cut(rt('asab'), t[0], D0)[1:], 'none', 'ASAB_DOTHAN_ALA')
t = TR['J266 trace']; L = K['oncn075b']; PJ = [i for i, s in enumerate(L['stations']) if s['gid'] == st('oncn075b', next(s['gid'] for s in L['stations'] if s['name'] == 'Pembroke Junction'))['gid']]; gp = L['stations'][PJ[0]]['gid']      # Pembroke Junction: trains that do not go up to Pembroke straight through
e0, e1 = passes(L['route'], t[0], 45.), passes(L['route'], t[-1], 45.); lo, hi = min(x[1] for x in e0 + e1), max(x[1] for x in e0 + e1); f = min(e0)[1] < min(e1)[1]; T_ = t if f else t[::-1]
J['split'].append(dict(key='oncn075b', new='oncn075bx', **{'not': next(s['gid'] for s in L['stations'] if s['name'] == 'Pembroke (CN)')}, once=gp, a=T_[0], b=T_[-1], ha=round(lo), hb=round(hi), pts=T_[1:-1]))
PU = {f['properties']['name']: [p[:2] for p in f['geometry']['coordinates']] for f in json.load(open('traces/ppu/ppu.geojson'))['features']}; UP_, UG = [-89.596392, 40.685211], 'NYC_PEORIA_UNION_STATION_ILL'      # Peoria Union Station at Brendan's point, and every railway into it by the Peoria & Pekin Union (his Mississippi Rails file, 28 Dec 2026)
PM, BR = PU['Peoria'], PU['Bridge Jct to Wesley Jct']; US = cut(PM, UP_, PM[0])[0]; IN = BR[1:] + cut(PM, BR[-1], US)[1:]; EP = PU['East Peoria to Pekin']; WN = PU['Wesley Jct north wye']; pk = st('nycust024', 'NYC_PEKIN_ILL'); print('Peoria: station', round(D(UP_, US)), 'm from its track')
was = [(-89.5949, 40.68513), (-89.5925, 40.688), (-89.61, 40.651)]
at = pt(K['nycust024']['route'], near(K['nycust024']['route'], EP[0], pk['chain'])[1]); print('Pekin: the P. & P.U. begins', round(D(at, EP[0])), 'm from the P. & E.')
end('nycust024', 'start', at, pk['chain'], EP[:1] + cut(EP, EP[0], BR[0])[1:] + IN, 'union', UG, was, UP_)
end('nkp_003', 'end', EP[-1], 520000, cut(EP, EP[-1], WN[0])[1:] + WN[1:] + cut(BR, WN[-1], BR[-1])[1:] + cut(PM, BR[-1], US)[1:], 'union', UG, was, UP_)
for k in ('tpw_w', 'cbq_039'): end(k, 'start', US, 100, [], 'none', UG, was, UP_)
J['place'] += [[gp, cut(t, (-77.1138, 45.81), t[0])[0], 600], [next(s['gid'] for s in K['ict004b']['stations'] if s['name'] == 'Jasper (IC)'), cut(TR['J221 trace'], (-87.2737, 33.8279), TR['J221 trace'][0])[0], 700]]      # Jasper: on his trace (Claude's point)
print(len(E), 'entries;', {k: len(v) for k, v in J.items()})
if '--write' in sys.argv:
    for p, g in (('tools/track_tidy_extra.json', lambda j: j), ('track_tidy.json', lambda j: j['relay'])):
        j = json.load(open(p)); r = g(j); r[:] = [e for e in r if not e.get('jt')] + E; 
        if isinstance(j, dict): j['returns'] = J
        json.dump(j, open(p, 'w'), indent=0 if 'extra' in p else None, ensure_ascii=False)
