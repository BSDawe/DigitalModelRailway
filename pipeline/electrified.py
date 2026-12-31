"""Electrified main-line track (Brendan, 29 Nov 2026): steam railways' electrified stretches, and the Butte, Anaconda & Pacific, are drawn solid at main-line width
(no white dashes) in the railway's own colour; one line in the colour guide. Interurbans (L&PS, Illinois Terminal and the rest) keep the interurban style.
Applied at assembly (build.finish): each stretch below gives a corridor (a slice of one line's route between two stations or points); every main-line route point within
TOL metres of a corridor is electric, so a stretch drawn by another line (owner 'none' elsewhere) or by a different owner is marked wherever it is drawn. The line's
segments are rewritten with 'elec': 1 on the electric parts (owners unchanged). OWNERS: railways electric throughout.
Limits (Brendan, 29 Nov 2026; Trains Magazine's list of electrifications as a check):
- CN Montreal: Central Station - Mount Royal Tunnel - St. Eustache (the Deux Montagnes line), Central - Montreal Nord, Central - Turcot (yard; Claude's approximate point),
  Central - Bridge Street.
- N.Y.C.: Grand Central - Harmon; Grand Central - North White Plains (Harlem); Linndale - Collinwood (Cleveland Union Terminal) (Brendan, 11 Dec 2026). New Haven: Grand Central - New Haven station (New Haven Union Station point, Claude's). Pennsylvania: the whole Hell Gate - Washington
  main line on the map (with the New Haven's New Rochelle - Hell Gate - Penn Station route).
- CN St. Clair Tunnel, Sarnia - Port Huron (4 route miles). Michigan Central Detroit River Tunnel, Detroit - Windsor (5 route miles; on to Windsor Towers 2 and 3:
  points wanted, the station meanwhile).
- GN Cascade Tunnel, Skykomish - Wenatchee (73 route miles). Milwaukee Road Coast Division, Othello - Seattle and the Tacoma line.
- Illinois Central suburban zone where the South Shore runs: Kensington - Randolph Street.
- B.C. Electric over the New Westminster bridge: the CN / GN track the Chilliwack line shares there, between the BCER junction points.
- B&O into Camden Station, Baltimore: the track the Baltimore & Annapolis interurban uses (Brendan, 1 Dec 2026; the Howard Street Tunnel to come with the B&O main line).
- Butte, Anaconda & Pacific: all its own track (owner bap; not the NP's Butte - Silver Bow track).
- Illinois Central electric suburban lines (icsub_build): the whole of each line, drawn on its own track beside the steam line (LINES)."""
import math
TOL = 30.0
_BR, _SU, _EX = 'NH_PHILADELPHIA_BROAD_STREET_STATION_PA', 'PRR_PHILADELPHIA_SUBURBAN_STATION_PA', 'PRR_JERSEY_CITY_EXCHANGE_PLACE_NJ'
NEW_HAVEN = (-72.9267, 41.2977)        # New Haven Union Station (Claude's point)
WAGO = (-76.6971, 40.0892)              # Wago Junction, Pa., where the line from York joins (the end of the Shocks Mills piece of Brendan's trace)
DELAIR, DELAIR_S = (-75.0619, 39.9778), (-75.0653, 39.9753)   # Delair, N.J.: the bridge line's east end, and where its south leg meets the Camden - Trenton line
TURCOT = (-73.5925, 45.4718)           # CN Turcot yard (Claude's approximate point, 29 Nov 2026)
COLLINWOOD = (-81.5695, 41.5585)       # N.Y.C. Collinwood engine terminal, the east end of the Cleveland electrification (Claude's approximate point, 11 Dec 2026)
STRETCHES = [
    ('ndm_*', 'NDM_ESPERANZA_PUE', 'NDM_PASO_DEL_MACHO_VER'),       # the Mexican Railway's wires, 103 km (Brendan, 28 Dec 2026)
      # (line key, from, to): a station gid or a (lon, lat) point; None = the line's end
    ('slr_*', 'SLR_MONMOUTH_IL', 'SLR_GALESBURG_IL'),       # the Rock Island Southern, electric on its eastern division only (Brendan, 30 Dec 2026)
    ('mp_*', 'MP_MCCARTY_AVENUE_TX', 'MP_BAYTOWN_TX'),       # the Houston North Shore, the Missouri Pacific's electric division (Table 69, V582)
    ('vgn_w', 'VGN_ROANOKE_VA', 'VGN_MULLENS_VA'),       # the Virginian, Roanoke - Mullens (Elmore Yard) (Brendan, 26 Dec 2026)
    ('oncn070', 'CN_MONTREAL_CENTRAL', 'CN_ST_EUSTACHE_SUR_LE_LAC'),
    ('oncn064m', 'CN_MONTREAL_CENTRAL', 'CN_MONTREAL_NORD'),
    ('cncart', 'CN_MONTREAL_CENTRAL', 'CN_CARTIERVILLE_QUE'),                 # the Cartierville spur (Brendan, 13 Dec 2026: electrified)
    ('oncn075a', 'CN_MONTREAL_CENTRAL', TURCOT),
    ('oncn001', 'CN_BRIDGE_STREET', 'CN_MONTREAL_CENTRAL'),
    ('onmc006', 'NYC_HARMON_N_Y', 'CN_NEW_YORK_GRAND_CENTRAL_N_Y'),
    ('nh_t009o', NEW_HAVEN, 'CN_NEW_YORK_GRAND_CENTRAL_N_Y'),
    ('nh_t009op', NEW_HAVEN, 'CN_NEW_YORK_PENNSYLVANIA_N_Y'),
    ('nh_t012o', 'NH_NORWALK_AND_SOUTH_NORWALK_CONN', 'NH_DANBURY_CONN'),      # the New Haven's Danbury and New Canaan branches (Claude, 21 Dec 2026)
    ('nh_t014o', 'NH_STAMFORD_CONN', 'NH_NEW_CANAAN_CONN'),
    ('oncn051v', 'CN_NEW_YORK_PENNSYLVANIA_N_Y', 'CN_WASHINGTON_UNION_D_C'),
    ('rfp', 'CN_WASHINGTON_UNION_D_C', (-77.047882, 38.822955)),                 # the Pennsylvania's wires on to Potomac Yard (Brendan, 23 Dec 2026; V561)
    ('dlw_t001wm', None, 'DLW_DOVER_N_J'),                            # D.L.&W. suburban electrification: Hoboken - Dover by Morristown (Brendan, 22 Dec 2026), Montclair and Gladstone
    ('dlw_t004w', None, None), ('dlw_t017w', None, None),
    ('oncn090s', 'CN_SARNIA', 'CN_PORT_HURON_TUNNEL_MICH'),
    ('onmc006', 'NYC_DETROIT_MICH', 'NYC_WINDSOR'),
    ('gn_main', 'GN_SKYKOMISH', 'GN_WENATCHEE'),
    ('milw_main', 'MILW_OTHELLO', None),
    ('milw_tac', None, None),
    ('milwmw2', 'MILW_HARLOWTON_MT', None),                         # the Rocky Mountain Division, Harlowton - Avery (Table 2 to Missoula, Table 3 on)
    ('milwmw3', None, 'MILW_AVERY_ID'),
    ('cssb', 'IC_RANDOLPH_STREET', 'NYC_KENSINGTON_ILL'),
    ('nycust089', 'CN_NEW_YORK_GRAND_CENTRAL_N_Y', None),            # N.Y.C. Harlem Division: Grand Central - North White Plains (Brendan, 11 Dec 2026)
    ('nycust005', 'NYC_LINNDALE_OHIO', COLLINWOOD),                   # N.Y.C. Cleveland Union Terminal electrification: Linndale - Collinwood (Brendan, 11 Dec 2026)
    # Pennsylvania (22 Dec 2026): New York - Washington (above, oncn051v), Philadelphia - Harrisburg (Paoli and beyond), Exchange Place, the Suburban Station lines (Chestnut Hill, White Marsh, West Chester, Wilmington,
    # Norristown), South Amboy
    # the Pennsylvania, the Seashore Lines (Camden - Millville, to 1949: Brendan) and the Long Island, by the stations at the ends: 'prefix*' = the line of that railway that joins the two by the shortest way (their line numbers change with the tables)
    *(('prr_*', a, b) for a, b in (('CN_NEW_YORK_PENNSYLVANIA_N_Y', 'CN_WASHINGTON_UNION_D_C'), ('CN_NEW_YORK_PENNSYLVANIA_N_Y', 'PRR_HARRISBURG_PA'), (_BR, 'PRR_HARRISBURG_PA'), (_BR, 'CN_NEW_YORK_PENNSYLVANIA_N_Y'), (_BR, 'CN_WASHINGTON_UNION_D_C'), (_BR, _EX),
      (_SU, 'CN_NEW_YORK_PENNSYLVANIA_N_Y'), (_SU, 'PRR_PAOLI_PA'), (_SU, 'PRR_WEST_CHESTER_PA'), (_SU, 'NH_WILMINGTON_DEL'), (_SU, 'PRR_HAWS_AVENUE_NORRISTOWN_PA'), (_SU, 'PRR_CHESTNUT_HILL_PA'), ('PRR_ALLEN_LANE_PA', 'PRR_WHITE_MARSH_PA'), (_EX, 'PRR_SOUTH_AMBOY_NJ'), ('PRR_PRINCETON_JUNCTION_NJ', 'PRR_PRINCETON_NJ'),
      # Brendan, 23 Dec 2026, from the Pennsylvania's map of its electrified lines, January 1, 1947: Monmouth Junction - Jamesburg - Perth Amboy, Lancaster - Columbia, and Harrisburg - Lemoyne - Wago Junction (the west bank, wired from Enola Yard)
      ('PRR_MONMOUTH_JUNCTION_NJ', 'PRR_PERTH_AMBOY_NJ'), ('PRR_LANCASTER_PA', 'PRR_COLUMBIA_PA'), ('PRR_HARRISBURG_PA', WAGO), (DELAIR_S, 'PRR_PAVONIA_NJ'))),
    ('prsl_*', 'PRR_FRANKFORD_JUNCTION_PA', DELAIR),                 # the Delair bridge (Brendan, 23 Dec 2026), and by the same map's inset on to Pavonia yard (above); not to Haddonfield
    *(('rdg_*', 'RDG_PHILADELPHIA_READING_TERMINAL_PA', f'RDG_{x}') for x in ('DOYLESTOWN_PA', 'HATBORO_PA', 'WEST_TRENTON_NJ', 'NORRISTOWN_ELM_STREET_PA', 'CHESTNUT_HILL_PA')),      # the Reading's suburban lines, electric 1931 - 1933 (V484)
    ('prsl_*', 'PRR_CAMDEN_FEDERAL_STREET_NJ', 'PRR_MILLVILLE_NJ'),
    *(('lirr_*', a, b) for a, b in (('CN_NEW_YORK_PENNSYLVANIA_N_Y', 'LIRR_JAMAICA_NY'), ('LIRR_OZONE_PARK_NY', 'LIRR_FAR_ROCKAWAY_NY'), ('LIRR_BROOKLYN_FLATBUSH_AVENUE_NY', 'LIRR_JAMAICA_NY'), ('CN_NEW_YORK_PENNSYLVANIA_N_Y', 'LIRR_PORT_WASHINGTON_NY'), ('CN_NEW_YORK_PENNSYLVANIA_N_Y', 'LIRR_ROCKAWAY_PARK_NY'), ('LIRR_BROOKLYN_FLATBUSH_AVENUE_NY', 'LIRR_ROCKAWAY_PARK_NY'),
      *(('LIRR_JAMAICA_NY', f'LIRR_{x}_NY') for x in ('BABYLON', 'HEMPSTEAD', 'LONG_BEACH', 'FAR_ROCKAWAY', 'WEST_HEMPSTEAD', 'EAST_WILLISTON_WILLISTON_PARK')))),
    ('bna', 'BNA_BALTIMORE_CAMDEN', (-76.6361666, 39.2709087)),       # the B&O track the B&A uses into Camden Station (Brendan, 1 Dec 2026), to where the B&A's own track begins
    ('bo_*', 'BNA_BALTIMORE_CAMDEN', (-76.601672, 39.318832)),       # the B. & O.'s Howard Street Tunnel wires: Camden Station - Mt. Royal - Waverly, 3.5 miles (queued by Brendan, 1 Dec 2026; the end point Claude's)
    # Norfolk & Western, the Bluefield Division wires (1915 - June 1950; Brendan, 24 Dec 2026): Bluefield - Iaeger over the Elkhorn Tunnel (52.4 miles), and about 17 miles of branches: Bluestone - Pocahontas, Bluestone - Montcalm and up
    # Crane Creek, Welch - Wilcoe up the Tug Fork Branch. The end on Crane Creek is not in the sources: Crystal, by the 17 miles (Claude)
    *(('nw_*', a, b) for a, b in (('NW_BLUEFIELD_WV', 'NW_IAEGER_WV'), ('NW_BLUESTONE_WV', 'NW_POCAHONTAS_VA'), ('NW_BLUESTONE_WV', 'NW_MONTCALM_WV'), ('NW_MONTCALM_WV', 'NW_CRYSTAL_WV'), ('NW_WELCH_WV', 'NW_WILCOE_WV'))),
]
OWNERS = {'bap'}
LINES = {'icsub01main', 'icsub02sc', 'icsub03bi'}   # lines electric throughout, without marking other railways' track near them: the IC electric suburban service (Brendan, 18 Dec 2026)
NEVER = {'np', 'cp', 'nkp'}       # railways with no electrification of their own in 1948 whose track runs beside a stretch (NP Black River - Seattle, CP at New Westminster, the Nickel Plate beside the Cleveland Union Terminal: electric only on the terminal's track; Brendan, 24 Dec 2026)
MIN_RUN = 300.0            # metres: shorter electric runs (crossings, a touch at a junction) are dropped
BCER_BOX = (-122.92, -122.87, 49.19, 49.23)   # the New Westminster bridge: main-line track within TOL of the BCER Chilliwack route here

def _m(lat): return 111320.0 * math.cos(math.radians(lat)), 110540.0
def _chain_of(L, ref):
    if ref is None: return None
    if isinstance(ref, str):
        for s in L['stations']:
            if s['gid'] == ref: return s['chain']
        raise KeyError(f"electrified: {ref} not on {L['key']}")
    kx, ky = _m(ref[1]); best = min(L['route'], key=lambda q: ((q[0] - ref[0]) * kx) ** 2 + ((q[1] - ref[1]) * ky) ** 2)
    return best[2]
def _at(L, p):
    """nearest point of the route to p: metres away, the segment, how far along it"""
    kx, ky = _m(p[1]); best = (9e9, 0, 0.0); R = L['route']
    for i, (a, b) in enumerate(zip(R, R[1:])):
        ax, ay, bx, by = (a[0] - p[0]) * kx, (a[1] - p[1]) * ky, (b[0] - p[0]) * kx, (b[1] - p[1]) * ky; dx, dy = bx - ax, by - ay; l = dx * dx + dy * dy
        t = 0 if l == 0 else max(0, min(1, -(ax * dx + ay * dy) / l)); d = math.hypot(ax + t * dx, ay + t * dy)
        if d < best[0]: best = (d, i, t)
    return best
def _by(L, p): return _at(L, p)[0] < TOL
def _mark(L, p):
    """put a point on the route at p, so that the wires can end there and not at the next bend"""
    d, i, t = _at(L, p)
    if d < TOL and 0.02 < t < 0.98: a, b = L['route'][i:i + 2]; L['route'].insert(i + 1, [round(a[0] + t * (b[0] - a[0]), 6), round(a[1] + t * (b[1] - a[1]), 6), round(a[2] + t * (b[2] - a[2]), 1)])
def _slice(L, a, b):
    R = L['route']; a = R[0][2] if a is None else a; b = R[-1][2] if b is None else b
    lo, hi = min(a, b), max(a, b)
    return [q for q in R if lo - 1 <= q[2] <= hi + 1]

class _Index:   # corridor segments in a coarse grid, for point-distance tests
    def __init__(self): self.g = {}
    def add(self, P):
        for p, q in zip(P, P[1:]):
            for cx in range(int(min(p[0], q[0]) * 100) - 1, int(max(p[0], q[0]) * 100) + 2):
                for cy in range(int(min(p[1], q[1]) * 100) - 1, int(max(p[1], q[1]) * 100) + 2): self.g.setdefault((cx, cy), []).append((p, q))
    def near(self, x, y):
        kx, ky = _m(y)
        for p, q in self.g.get((int(x * 100), int(y * 100)), ()):
            ax, ay = (p[0] - x) * kx, (p[1] - y) * ky; bx, by = (q[0] - x) * kx, (q[1] - y) * ky
            dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
            t = 0 if L2 == 0 else max(0, min(1, -(ax * dx + ay * dy) / L2))
            if (ax + t * dx) ** 2 + (ay + t * dy) ** 2 <= TOL * TOL: return True
        return False

def apply(viz):
    LK = {L['key']: L for L in viz['lines']}; ix = _Index(); missing = []
    for key, a, b in STRETCHES:
        if key.endswith('*'):
            for l in LK.values():
                if l['key'][:3] in ('prr', 'prs'): [_mark(l, x) for x in (a, b) if isinstance(x, tuple)]
            c = [(abs(_chain_of(l, a) - _chain_of(l, b)), k) for k, l in LK.items() if k.startswith(key[:-1]) and {x for x in (a, b) if isinstance(x, str)} <= {s.get('gid') for s in l['stations']} and all(_by(l, x) for x in (a, b) if not isinstance(x, str))]
            if not c: missing.append(f'{key} {a} - {b}'); continue
            key = min(c)[1]
        L = LK.get(key)
        if not L: missing.append(key); continue
        ix.add(_slice(L, _chain_of(L, a), _chain_of(L, b)))
    x0, x1, y0, y1 = BCER_BOX
    ix.add([q for q in viz.get('route', []) if x0 < q[0] < x1 and y0 < q[1] < y1])
    n = 0
    for L in viz['lines']:
        if not L.get('mainline') or L.get('water'): continue
        R = L['route']; segs = L.get('segments') or []
        def owner_est(d):
            s = next((s for s in segs if s['a'] <= d <= s['b']), None)
            return (s['owner'], bool(s.get('est'))) if s else (L.get('owner'), False)
        el = [ix.near(q[0], q[1]) for q in R]
        for i in range(len(R)):                                       # a short run (a crossing) is not an electrification
            if el[i] and (i == 0 or not el[i - 1]):
                j = i
                while j + 1 < len(R) and el[j + 1]: j += 1
                if R[j][2] - R[i][2] < MIN_RUN:
                    for k in range(i, j + 1): el[k] = False
        cuts = sorted({c for s in segs for c in (s['a'], s['b'])} | {q[2] for q in R})
        elec_iv = [(R[i][2], R[i + 1][2]) for i in range(len(R) - 1) if el[i] and el[i + 1]]
        allel = L['key'] in LINES
        if not elec_iv and not any(owner_est((R[i][2] + R[i + 1][2]) / 2)[0] in OWNERS for i in range(len(R) - 1)) and not allel: continue
        ev = set(); j = 0
        out = []
        for c0, c1 in zip(cuts, cuts[1:]):
            if c1 <= c0: continue
            mid = (c0 + c1) / 2; o, est = owner_est(mid)
            while j < len(elec_iv) and elec_iv[j][1] < mid: j += 1
            e = (j < len(elec_iv) and elec_iv[j][0] <= mid <= elec_iv[j][1]) or o in OWNERS or allel
            if est or o in NEVER: e = False
            if o == L.get('owner') and not est and not e: continue
            seg = dict(owner=o, a=c0, b=c1)
            if est: seg['est'] = 1
            if e: seg['elec'] = 1
            if out and out[-1]['owner'] == o and bool(out[-1].get('est')) == est and bool(out[-1].get('elec')) == e and abs(out[-1]['b'] - c0) < 1e-6: out[-1]['b'] = c1
            else: out.append(seg)
        if any(s.get('elec') for s in out): n += 1
        L['segments'] = out
    return n, missing
