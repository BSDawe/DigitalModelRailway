"""Philadelphia: one Pennsylvania track where there were three (Brendan, 24 Dec 2026: "lots of extra track"). An assembly pass, called by track_fixes.

The New York - Washington trains came in on three traces of the same railway (the Pennsylvania's, the New Haven's and the Central Vermont's), 20 to 50 m apart from Zoo through the lower level of
30th Street to Arsenal; and south of Arsenal the Pennsylvania's went out along the Media branch and cut back square across. LOWER is the one line now. Every railway's trains run on it, and each piece
of track is drawn by one line (DRAW): LOWER; the main line from the west by the upper level into Broad Street; Suburban Station's own approach; the two curves at Zoo; the leg from the upper level down
to Arsenal (the Suburban - Media / Wilmington trains); the Media branch. No shapely here (the deploy has none)."""
import math
LOWER = [(-75.18854, 39.97978), (-75.19438, 39.97603), (-75.19606, 39.97486), (-75.19721, 39.97391), (-75.19765, 39.97351), (-75.19791, 39.97320), (-75.19810, 39.97291), (-75.19827, 39.97257), (-75.19839, 39.97204), (-75.19834, 39.97144),
         (-75.19813, 39.97074), (-75.19797, 39.97045), (-75.19755, 39.96997), (-75.19726, 39.96973), (-75.19684, 39.96945), (-75.19531, 39.96857), (-75.19206, 39.96775), (-75.18938, 39.96696), (-75.18893, 39.96676), (-75.18849, 39.96657),
         (-75.18811, 39.96636), (-75.18778, 39.96613), (-75.18718, 39.96557), (-75.18472, 39.96301), (-75.18380, 39.96213), (-75.18157, 39.95967), (-75.18140, 39.95944), (-75.18114, 39.95887), (-75.18106, 39.95827), (-75.18109, 39.95797),
         (-75.18165, 39.95555), (-75.18215, 39.95336), (-75.18227, 39.95303), (-75.18260, 39.95238), (-75.18363, 39.95086), (-75.18408, 39.95035), (-75.18501, 39.94956), (-75.18550, 39.94929), (-75.19148, 39.94693), (-75.19348, 39.94611),
         (-75.19468, 39.94568), (-75.19567, 39.94544), (-75.19669, 39.94528), (-75.19770, 39.94520), (-75.19930, 39.94515),                                   # to Arsenal, the Pennsylvania's trace; on by the New Haven's
         (-75.20060, 39.94496), (-75.20159, 39.94481), (-75.20249, 39.94463), (-75.20327, 39.94441), (-75.20408, 39.94410), (-75.20519, 39.94353), (-75.20584, 39.94308), (-75.20683, 39.94224), (-75.20781, 39.94132), (-75.20835, 39.94086),
         (-75.21117, 39.93884), (-75.21348, 39.93729), (-75.21529, 39.93599)]
THROUGH = ('oncn051v', 'nh_t004e', 'nh_t004w', 'prr_014', 'prr_018', 'prr_042', 'prr_072', 'prr_074')
TO30TH = ('nh_t284e', 'nh_t284w'); STN = LOWER.index((-75.18165, 39.95555))                      # trains that end at 30th Street
UPPER = ('prr_025', 'prr_107', 'prr_026', 'prr_050', 'prr_068', 'prsl_004', 'prsl_006', 'nh_t004ep', 'nh_t004wp')
CURVE = [(-75.19684, 39.96945), (-75.19600, 39.96893), (-75.19500, 39.96842), (-75.19380, 39.96800)]      # from the New York line down to the main line at Zoo, without the square corner
SUBURBAN = ('prr_025', 'prr_107', 'prr_027', 'prr_034', 'prr_051', 'prr_060', 'prr_068')
SPLIT = [(-75.17885, 39.95593), (-75.17760, 39.95556), (-75.17620, 39.95538), (-75.17450, 39.95510), (-75.17337, 39.95491)]      # Suburban Station's own way from the east end of the river bridge (Brendan, 24 Dec 2026: further west)
SOUTH = ('prr_019', 'prr_020', 'prr_051'); S0 = LOWER.index((-75.19930, 39.94515))
BOX = (-75.2150, -75.1600, 39.9362, 39.9796)
DRAW = [('prr_018', LOWER[0], LOWER[-1]), ('prr_016', (-75.2150, 39.9738), (-75.165469, 39.953025)), ('prr_001', (-75.2080, 39.9718), (-75.1981, 39.97291)), ('prr_025', (-75.19684, 39.96945), (-75.1925, 39.9674)),
        ('prr_025', (-75.1780, 39.9557), (-75.1677, 39.9541)), ('prr_019', (-75.1862, 39.9568), (-75.1925, 39.9465)), ('prr_034', (-75.1950, 39.9456), (-75.2150, 39.9433))]
KIN = ('prr_', 'prsl_', 'nh_', 'oncn051v')

def near(R, p):
    """the route's nearest point: metres off, chain"""
    k = math.cos(math.radians(p[1])); best = (9e9, 0)
    for a, b in zip(R, R[1:]):
        x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0.0, min(1.0, ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0.0
        d = math.hypot((a[0] + t * (b[0] - a[0]) - p[0]) * k, a[1] + t * (b[1] - a[1]) - p[1]) * 111195
        if d < best[0] - 1e-6: best = (d, a[2] + t * (b[2] - a[2]))
    return best

def relay(L, pts):
    """put the line on pts between their two ends"""
    R = L['route']; (da, ca), (db, cb) = near(R, pts[0]), near(R, pts[-1])
    if max(da, db) > (50 if L['key'] in TO30TH else 30): print('  !! philadelphia:', L['key'], 'does not pass', pts[0], pts[-1], round(da), round(db)); return False
    if ca > cb: pts = pts[::-1]; ca, cb = cb, ca
    new = []; c = ca; q = None
    for p in pts:
        if q: c += math.hypot((p[0] - q[0]) * math.cos(math.radians(p[1])), p[1] - q[1]) * 111195
        q = p; new.append([p[0], p[1], round(c, 1)])
    d = c - cb; f = lambda x: x if x <= ca else x + d if x >= cb else ca + (x - ca) * (c - ca) / (cb - ca)
    L['route'] = [p for p in R if p[2] < ca - 1] + new + [[p[0], p[1], round(p[2] + d, 1)] + list(p[3:]) for p in R if p[2] > cb + 1]
    for s in L['stations']:
        inside = ca - 1 <= s['chain'] <= cb + 1; s['chain'] = round(near(new, (s['lon'], s['lat']))[1] if inside else f(s['chain']), 1)
        if inside and '30th Street' in s['name']: s['lon'], s['lat'] = LOWER[STN]
    for s in L.get('segments', []): s['a'], s['b'] = round(f(s['a']), 1), round(f(s['b']), 1)
    return True

def apply(viz):
    K = {L['key']: L for L in viz['lines']}; n = 0
    for ks, pts in ((THROUGH, LOWER), (SOUTH, LOWER[S0:]), (UPPER, CURVE), (TO30TH, LOWER[:STN + 1]), (SUBURBAN, SPLIT)):
        for k in ks: n += k in K and relay(K[k], pts)
    inside = lambda p: BOX[0] < p[0] < BOX[1] and BOX[2] < p[1] < BOX[3]
    for L in viz['lines']:                                               # nothing drawn here but what DRAW says
        if not L['key'].startswith(KIN) or L.get('water'): continue
        R = L['route']; run = []
        for a, b in zip(R, R[1:]):
            m = max(1, int((b[2] - a[2]) / 25)); c = [a[2] + (b[2] - a[2]) * j / m for j in range(m + 1) if inside((a[0] + (b[0] - a[0]) * j / m, a[1] + (b[1] - a[1]) * j / m))]
            if c: run = [min(run[0], c[0]), max(run[1], c[-1])] if run else [c[0], c[-1]]
        if run: L['segments'] = [dict(owner='none', a=round(max(R[0][2], run[0] - 80), 1), b=round(min(R[-1][2], run[1] + 80), 1))] + L.get('segments', [])
        if L['key'].startswith('nh_'):                                   # scraps of the New Haven's own colour on the Pennsylvania, west of the Hudson
            for s in L['segments']:
                m = next((p for p in R if p[2] >= (s['a'] + s['b']) / 2), R[-1])
                if s['owner'] == 'nh' and m[0] < -74.03: s['owner'] = 'prr'
    for k, a, b in DRAW:
        if k not in K: print('  !! philadelphia: no line', k); continue
        (da, ca), (db, cb) = near(K[k]['route'], a), near(K[k]['route'], b)
        if max(da, db) > 60: print('  !! philadelphia:', k, 'does not pass', a, b, round(da), round(db)); continue
        ca, cb = sorted((ca, cb)); K[k]['segments'] = [dict(owner='prr', a=round(max(0.0, ca - 90), 1), b=round(min(K[k]['route'][-1][2], cb + 90), 1))] + K[k]['segments']
    return n
