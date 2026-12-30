"""Small drawing fixes to the assembled lines, applied at assembly (build.finish), so the routing steps need not be re-run.
- Vancouver (CPR) (Brendan, 29 - 30 Nov 2026): the CP lines' track west of the station (a 150 m stub towards the pier) is pared: their routes start at the station.
- Burnaby Lake line (Brendan, 30 Nov 2026): the track from Sapperton to the New Westminster (Columbia Street) depot was out of use in 1948 (the cars ended at Sapperton,
  a bus on to New Westminster; no trip of the 1942 timetable goes beyond): the route ends at Sapperton, the rest goes to the background interurban track (ctx), and the
  New Westminster stop leaves the line.
- Butte - Silver Bow (Brendan, 27 and 30 Nov 2026): the NP's track is drawn as well as the BA&P's. The traces are one line there (Rocker - Silver Bow), so the NP is
  drawn 40 m to the north of the BA&P, tapering in and out over 300 m; the NP's own track Butte - Rocker (no longer drawn by the BA&P, which runs into the Milwaukee
  depot since V277) is drawn as NP.
- Duluth Union Depot (Brendan, 20 Dec 2026): the depot is reached over Northern Pacific track (trackage rights where necessary): the CN (DW&P) line's approach from the
  Missabe line junction (where the DM&IR trace starts) into the depot is drawn as NP (OWN_FIX: a segment put first, so it wins on the page)."""
TRIM_BEFORE = {'CP_VANCOUVER': ('cp', 'cpm', 'cpc', 'kv')}   # station gid: lines whose route is cut at that station (the part with smaller chain dropped)

OWN_FIX = [('skcn189', (-92.1317, 46.7563), 'CN_DULUTH', 'np'),
           ('upmw3a', (-116.87988, 34.862402), (-117.377305, 33.965667), 'atsf'),      # the Union Pacific over the Santa Fe, Daggett - Barstow - San Bernardino - Riverside: in the owner's colour now that the Santa Fe is in (Brendan, 2 and 24 Dec 2026)
           ('co_007', (-84.502724, 38.050376), (-85.53323, 38.262573), 'ln'),      # the Chesapeake & Ohio over the Louisville & Nashville, Lexington - Anchorage (V562)
           ('ict004b', (-87.629508, 34.220064), 'SOU_JASPER_AL', 'sou'),              # the Illinois Central by trackage rights over the Southern, Haleyville - Jasper, Ala. (Brendan, 28 Dec 2026)
           ('bo_003', (-87.6856, 41.86341), (-87.68311, 41.86324), 'bo')]   # line key, from point, to station gid or point, owner (the last: the east end of Brendan's wye at Western Avenue, Chicago, hidden as too near the other leg)

def own_fix(viz):
    import math
    n = 0
    for key, pt, gid, own in OWN_FIX:
        for L in viz['lines']:
            if L['key'] != key: continue
            st = next((s for s in L['stations'] if s['gid'] == gid), None) if isinstance(gid, str) else None
            if isinstance(gid, str) and not st: continue
            def chain(pt):                                                                      # the route's chain nearest the point (no shapely on the deploy machine)
                k = math.cos(math.radians(pt[1])); best = None
                for a, b in zip(L['route'], L['route'][1:]):
                    dx, dy = (b[0] - a[0]) * k, b[1] - a[1]; L2 = dx * dx + dy * dy
                    t = 0.0 if not L2 else max(0.0, min(1.0, ((pt[0] - a[0]) * k * dx + (pt[1] - a[1]) * dy) / L2))
                    d = ((a[0] + t * (b[0] - a[0]) - pt[0]) * k) ** 2 + (a[1] + t * (b[1] - a[1]) - pt[1]) ** 2
                    if best is None or d < best[0]: best = (d, a[2] + t * (b[2] - a[2]))
                return best[1]
            a, b = sorted((chain(pt), st['chain'] if st else chain(gid))); L['segments'] = [dict(owner=own, a=round(a, 1), b=round(b, 1))] + L.get('segments', []); n += 1
    return n

# the track between two points of a line's route, by hand: line key, from, to, the points between (Port McNicoll: the trace ran to and fro over loose yard tracks; Brendan, 24 Dec 2026)
REROUTE = [('acl_035', (-77.465287, 37.561566), (-77.466302, 37.568785), [(-77.465291, 37.561572), (-77.466825, 37.563502), (-77.46688, 37.56382), (-77.466847, 37.56422), (-77.466581, 37.564701), (-77.46576, 37.565951), (-77.46558, 37.566381), (-77.465418, 37.566725), (-77.465398, 37.56697), (-77.46544, 37.567443), (-77.465578, 37.567847)]),      # the Petersburg locals end at Broad Street Station, Richmond: out again by the west side of the loop, not round it
           ('ln_006', (-90.04353, 35.12665), (-90.0556, 35.13245), [(-90.050841, 35.126837), (-90.054906, 35.126942), (-90.056882, 35.126988), (-90.0590, 35.12704), (-90.057298, 35.127001), (-90.056459, 35.126989), (-90.056149, 35.127024), (-90.055894, 35.127164), (-90.055767, 35.127344), (-90.055684, 35.127725)]),      # the L. & N. and the N. C. & St. L. run past Union Station, Memphis, and back in (Brendan, 29 Dec 2026)
           ('nc_002', (-90.04353, 35.12665), (-90.0556, 35.13245), [(-90.050841, 35.126837), (-90.054906, 35.126942), (-90.056882, 35.126988), (-90.0590, 35.12704), (-90.057298, 35.127001), (-90.056459, 35.126989), (-90.056149, 35.127024), (-90.055894, 35.127164), (-90.055767, 35.127344), (-90.055684, 35.127725)]),      # the L. & N. runs past Union Station, Memphis, and backs in (Brendan, 29 Dec 2026)
           ('oncp058p', (-79.80467, 44.73554), (-79.80368, 44.74463), [(-79.80460, 44.73720), (-79.80451, 44.73840), (-79.80446, 44.73946), (-79.80436, 44.74002)]),
           # V507, by the printed miles: Don (twice up to the station), Brosseau (round its wye), Trenton Junction and Bedell (down a wye and back), Villeroy (a spur); small kinks at St. Prosper and McGregor Bay
           ('oncn122', (-79.35118, 43.65316), (-79.35275, 43.65596), [(-79.35099, 43.65357), (-79.35096, 43.65385), (-79.35100, 43.65412), (-79.35120, 43.65453), (-79.35157, 43.65492)]),
           ('oncn126b', (-79.35118, 43.65316), (-79.35275, 43.65596), [(-79.35099, 43.65357), (-79.35096, 43.65385), (-79.35100, 43.65412), (-79.35120, 43.65453), (-79.35157, 43.65492)]),
           ('oncn051a', (-73.45896, 45.43703), (-73.45695, 45.43449), [(-73.45765, 45.43542)]), ('oncn051vs', (-73.45896, 45.43703), (-73.45695, 45.43449), [(-73.45765, 45.43542)]),
           ('oncn072', (-73.45896, 45.43703), (-73.45695, 45.43449), [(-73.45929, 45.43617), (-73.45958, 45.43539), (-73.45929, 45.43617), (-73.45765, 45.43542)]),
           ('oncn082', (-77.59732, 44.11683), (-77.59955, 44.11435), [(-77.59831, 44.11579)]),
           ('oncp044a', (-75.63177, 44.99721), (-75.63117, 44.99488), [(-75.63149, 44.99613)]),
           ('oncn054', (-71.7667, 46.40534), (-71.88369, 46.39175), [(-71.87602, 46.38981)]),
           ('oncn064q', (-72.34555, 46.61810), (-72.33695, 46.62625), [(-72.33740, 46.62585)]), ('oncn064q', (-72.32630, 46.62875), (-72.3191, 46.63514), [(-72.32526, 46.62958)]),
           ('oncp070b', (-81.77039, 46.02015), (-81.77041, 46.01982), []), ('oncp070b', (-81.77490, 46.01645), (-81.78066, 46.01610), [(-81.77579, 46.01637)])]

def reroute(viz):
    import math
    D = lambda p, q: math.hypot((p[0] - q[0]) * math.cos(math.radians(p[1])), p[1] - q[1]) * 111195; n = 0
    for key, a, b, pts in REROUTE:
        for L in viz['lines']:
            if L['key'] != key: continue
            R = L['route']; i, j = (min(range(len(R)), key=lambda k: D(R[k], p)) for p in (a, b))
            if not i < j or D(R[i], a) > 30 or D(R[j], b) > 30: print('  !! track_fixes.REROUTE: no such place on', key); continue
            new = []; c = R[i][2]; q = R[i]
            for p in pts: c += D(q, p); q = p; new.append([p[0], p[1], round(c, 1)] + list(R[i][3:]))
            c0, c1 = R[i][2], R[j][2]; d = c + D(q, R[j]) - c1
            f = lambda x: x if x <= c0 else x + d if x >= c1 else c0 + (x - c0) * (c1 + d - c0) / (c1 - c0)      # chains beyond move; those between are stretched
            L['route'] = R[:i + 1] + new + [[p[0], p[1], round(p[2] + d, 1)] + list(p[3:]) for p in R[j:]]
            for s in L['stations']:
                if not c0 < s['chain'] < c1: s['chain'] = round(f(s['chain']), 1); continue
                k = math.cos(math.radians(s['lat'])); best = None                                                       # a station on the new piece: its nearest point there
                for p, u in zip(L['route'][i:], L['route'][i + 1:i + len(new) + 40]):
                    x, y = (u[0] - p[0]) * k, u[1] - p[1]; m = x * x + y * y; t = max(0, min(1, ((s['lon'] - p[0]) * k * x + (s['lat'] - p[1]) * y) / m)) if m else 0
                    e = math.hypot(p[0] + t * (u[0] - p[0]) - s['lon'], p[1] + t * (u[1] - p[1]) - s['lat'])
                    if best is None or e < best[0] - 1e-9: best = (e, p[2] + t * (u[2] - p[2]))
                s['chain'] = round(best[1], 1)
            for s in L.get('segments', []): s['a'], s['b'] = round(f(s['a']), 1), round(f(s['b']), 1)
            n += 1
    return n

def apply(viz):
    n = reroute(viz)
    for gid, keys in TRIM_BEFORE.items():
        for L in viz['lines']:
            if L['key'] not in keys: continue
            c = next((s['chain'] for s in L['stations'] if s['gid'] == gid), None)
            if c is None: continue
            R = L['route']; keep = [q for q in R if q[2] >= c - 0.5]
            if len(keep) == len(R): continue
            if len(keep) < len(R) and keep and keep[0][2] > c + 0.5:            # put a point exactly at the station
                i = len(R) - len(keep); a, b = R[i - 1], R[i]; t = (c - a[2]) / (b[2] - a[2])
                keep.insert(0, [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]), c] + list(a[3:]))
            L['route'] = keep; n += 1
    import philadelphia
    return n + trim_bl(viz) + np_butte(viz) + own_fix(viz) + philadelphia.apply(viz)

def trim_bl(viz):
    B = viz.get('bl')
    if not B or B['stations'][-1]['name'] != 'New Westminster' or B['stations'][-2]['name'] != 'Sapperton': return 0
    c = B['stations'][-2]['chain']; R = B['route']
    st = B['stations'][-2]; tail = [[st['lon'], st['lat'], c]] + [q for q in R if q[2] > c]; B['route'] = [q for q in R if q[2] < c] + [[st['lon'], st['lat'], c]]
    if len(tail) > 1: viz['ctx']['interurban'].append([v for q in tail for v in q[:2]])
    n = len(B['stations']) - 1; B['stations'] = B['stations'][:-1]
    B['pattern'] = {k: [s for s in v if s[0] != n] for k, v in B['pattern'].items()}
    for t in B['trips']: t['stops'] = [s for s in t['stops'] if s[0] != n]
    return 1

def np_butte(viz, key='npmw003', other='bapt001', upto=12500.0, off=40.0, taper=300.0):
    import math
    L = next((l for l in viz['lines'] if l['key'] == key), None); B = next((l for l in viz['lines'] if l['key'] == other), None)
    if not L or not B: return 0
    k = math.cos(math.radians(46.0)) * 111320.0
    bp = [(q[0] * k, q[1] * 111320.0) for q in B['route']]
    def dist(x, y):
        best = 1e18
        for (ax, ay), (bx, by) in zip(bp, bp[1:]):
            dx, dy = bx - ax, by - ay; t = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / ((dx * dx + dy * dy) or 1)))
            best = min(best, math.hypot(ax + t * dx - x, ay + t * dy - y))
        return best
    R = L['route']; idx = [i for i, q in enumerate(R) if q[2] <= upto]
    on = [i for i in idx if dist(R[i][0] * k, R[i][1] * 111320.0) < 15.0]
    if not on: return 0
    c0, c1 = R[on[0]][2], R[on[-1]][2]
    new = []
    for i, q in enumerate(R):
        c = q[2]
        if i in idx and c0 - taper < c < c1 + taper:
            w = 1.0 if c0 <= c <= c1 else max(0.0, 1 - (c0 - c) / taper if c < c0 else 1 - (c - c1) / taper)
            a, b = R[max(i - 1, 0)], R[min(i + 1, len(R) - 1)]
            dx, dy = (b[0] - a[0]) * k, (b[1] - a[1]) * 111320.0; h = math.hypot(dx, dy) or 1
            nx, ny = -dy / h, dx / h
            if ny < 0: nx, ny = -nx, -ny                                  # to the north
            q = [q[0] + nx * off * w / k, q[1] + ny * off * w / 111320.0] + list(q[2:])
        new.append(q)
    L['route'] = new
    L['segments'] = [s for s in L.get('segments', []) if not (s['owner'] == 'none' and s['a'] < upto)]
    return 1

# trips cut at a station, before real_ends (build.finish): the same train is in two lines' files
CUT_TRIPS = {'cprr': 'CPRR_RIPARIA'}   # UP Tables 56 / 62 (Nos. 74 / 73) and Camas Prairie Table 49 (M74 / M73) are one train Riparia - Lewiston (Brendan, 2 Dec 2026:
                                       # duplicated); the cprr line keeps Ayer - Riparia and joins the CPRR Table 49 train at Riparia by its number
def cut_trips(viz, gt=None):
    n = 0; cut = {}
    for L in viz['lines']:
        g = CUT_TRIPS.get(L['key'])
        if not g: continue
        idx = {i for i, s in enumerate(L['stations']) if s.get('gid') == g}
        for t in L.get('trips', []):
            s = t['stops']; k = next((j for j, x in enumerate(s) if x[0] in idx), None)
            if k is None: continue
            if t['dir'] == 0 and k < len(s) - 1: t['stops'] = s[:k + 1]; n += 1; cut[t['id']] = (g, 0)
            elif t['dir'] == 1 and k > 0: t['stops'] = s[k:]; n += 1; cut[t['id']] = (g, 1)
    if gt and 'stop_times.txt' in gt and cut:                          # the feed: the same cut, stops renumbered
        rows = gt['stop_times.txt']; head, out, by = rows[0], [rows[0]], {}
        for l in rows[1:]:
            tid = l.split(',', 1)[0]
            if tid in cut: by.setdefault(tid, []).append(l)
            else: out.append(l)
        for tid, ls in by.items():
            g, d = cut[tid]; ls.sort(key=lambda l: int(l.split(',')[4])); k = next(j for j, l in enumerate(ls) if l.split(',')[3] == g)
            keep = ls[:k + 1] if d == 0 else ls[k:]
            for q, l in enumerate(keep, 1):
                f = l.split(','); f[4] = str(q); out.append(','.join(f))
        gt['stop_times.txt'] = out
    return n
