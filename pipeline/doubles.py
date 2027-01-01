"""One train drawn twice (Brendan, 22 December 2026). The Guide prints many trains in more than one table: a section or connection repeats, in its own column, the times of the train that carries it. Such a stretch is
drawn once. A shared NUMBER is no evidence (the C.N. and the N.Y.C. used one number for unrelated trains in different parts of their systems); a rule goes in RULES only when the printed times agree at the
stations the two columns share (tools/find_doubles.py and tools/find_shadows.py find the candidates).
A rule: (cut trip, part, keep trip or list of them). part: None = the whole trip goes; ('end', X) = it now ends at X; ('start', X) = it now starts at X; ('gap', X, Y) = X to Y goes and the rest is two linked pieces.
Timed stops that only the cut column prints are given to the kept train (on the cut train's days). A 5th item 'conn' (the times beyond X are a connecting train's, only repeated): no stops are carried over.
Applied by build.py after real_ends; page and feed alike. Standard library only (the deploy has nothing else)."""
import copy, math, re

def _nyc():
    R = []
    a = lambda c, p, k, *x: R.append((c, p, k) + x)
    # Main line
    a('NYC-97-NYCUST009', None, 'NYC-63-NYCUST009'); a('NYC-97', None, 'NYC-63')                         # The Paul Revere: with The Water Level from Albany
    a('NYC-111-NYCUST009', None, 'NYC-11-NYCUST009'); a('NYC-111', None, 'NYC-11-NYCUST010')
    a('NYC-311', ('end', 'Toledo'), 'NYC-280'); a('NYC-301', ('end', 'Toledo'), 'NYC-52'); a('NYC-305', ('end', 'Toledo'), 'NYC-46'); a('NYC-76-NYCUST005', None, 'NYC-761')
    a('NYC-52', ('gap', 'Elkhart', 'Toledo'), 'NYC-52-NYCUST039')                                         # runs by the Old Road
    a('NYC-345-NYCUSMC028', None, 'NYC-345'); a('NYC-347-NYCUSMC028', None, 'NYC-347')
    # Big Four
    a('NYC-303', None, 'NYC-407'); a('NYC-405', None, 'NYC-407'); a('NYC-437', None, 'NYC-427'); a('NYC-443', None, 'NYC-431')
    a('NYC-307', None, 'NYC-307-NYCUST014R'); a('NYC-307-NYCUST014R', ('end', 'Indianapolis'), 'NYC-41-NYCUST015R')
    a('NYC-446-NYCUST014', ('end', 'Bellefontaine'), 'NYC-312'); a('NYC-434-NYCUST014', None, 'NYC-312'); a('NYC-434-NYCUST014-NYCUST014', None, 'NYC-312')
    a('NYC-35-NYCUST035', ('start', 'Toledo'), 'NYC-35-NYCUST010'); a('NYC-35-NYCUST035', None, 'NYC-312'); a('NYC-38-NYCUST014', ('end', 'Bellefontaine'), ['NYC-304-NYCUST014', 'NYC-304-NYCUST035'])
    a('NYC-24-NYCUST016', ('end', 'Indianapolis'), 'NYC-406'); a('NYC-12-NYCUST016', ('end', 'Indianapolis'), 'NYC-416')
    a('NYC-434-NYCUST016', ('end', 'Indianapolis'), 'NYC-410'); a('NYC-446-NYCUST016', ('end', 'Indianapolis'), 'NYC-410'); a('NYC-139', ('end', 'Anderson'), 'NYC-423')
    # Michigan Central, T.H. & B., Falls Road
    a('NYC-328', ('end', 'Jackson'), 'NYC-308'); a('NYC-17-NYCUSMC037', ('start', 'Jackson'), 'NYC-17')
    a('THB-73', ('start', 'Welland'), 'NYC-365'); a('THB-76', ('end', 'Welland'), 'NYC-366-ONMC006'); a('NYC-49-NYCUST058', ('end', 'Suspension'), 'NYC-246')
    # Niagara Falls lines of Tables 7 and 9: the Table 53 trains, repeated in the column of every main-line train they meet at Buffalo
    for k, cs in {'NYC-204': ('38-NYCUST007', '218-NYCUST007'), 'NYC-216': ('X56',), 'NYC-230': ('42', '52-NYCUST007'), 'NYC-246': ('46-NYCUST007', '6-NYCUST007'), 'NYC-248': ('16-NYCUST007',)}.items():
        for c in cs: a('NYC-' + c, ('start', 'Central Terminal'), k, 'conn')
    for k, cs in {'NYC-233': ('159', '43-NYCUST009'), 'NYC-257': ('399', '9-NYCUST009-NYCUST009', '55'), 'NYC-245': ('5-NYCUST009',), 'NYC-207': ('29',), 'NYC-211': ('81', '99')}.items():
        for c in cs: a('NYC-' + c, ('end', 'Central Terminal'), k, 'conn')
    # Montreal trains over the Hudson line: Table 7 prints one train for each pair (Nos. 62 and 144), Table 9 has no 7.30 p.m. train but No. 11
    a('DH-8', ('end', 'Union Station, Troy'), 'DH-10'); a('RUT-52', ('end', 'Union Station, Troy'), 'DH-10'); a('RUT-64', ('end', 'Union Station, Troy'), 'DH-34')
    a('RUT-65', None, 'NYC-55', 'conn'); a('DH-7', ('start', 'Union Station, Albany'), 'NYC-11-NYCUST009', 'conn')
    # West Shore and Catskill Mountain Branch
    for c, k in (('509', '9-NYCUST080'), ('509-NYCUST079', '17-NYCUST080'), ('501', '1-NYCUST080'), ('537', '37')): a('NYC-' + c, ('start', 'Kingston'), 'NYC-' + k)
    for c, k in (('528', '2-NYCUST080R'), ('528-NYCUST079', '22-NYCUST080R'), ('502', '2-NYCUST080R'), ('538', '38-NYCUST080R')): a('NYC-' + c, ('end', 'Kingston'), 'NYC-' + k)
    a('NYC-502-NYCUST079', ('end', 'Kingston'), ['NYC-22-NYCUST080R', 'NYC-2-NYCUST080R'])
    # Harlem, Lake Mahopac Branch (its New York times are the Harlem trains'), Putnam
    for c, k in (('1066', '66'), ('1042', '42'), ('1028', '28')): a('NYC-' + c, None, f'NYC-{k}-NYCUST087R')
    for c, k in (('503', '3-NYCUST087'), ('571', '71-NYCUST087'), ('533', '33-NYCUST087'), ('535', '335'), ('557', '357'), ('537-NYCUST088', '37-NYCUST087'), ('523', '23-NYCUST087'), ('545', '345-NYCUST087'),
                 ('549', '349'), ('509-NYCUST088', '809'), ('517', '817')): a('NYC-' + c, ('start', "Golden's Bridge"), 'NYC-' + k, 'conn')
    for c, k in (('506', '6-NYCUST087R'), ('508-NYCUST088', '8-NYCUST087R'), ('530', '30-NYCUST087R'), ('516', '16-NYCUST087R'), ('534', '18-NYCUST087R'), ('524', '24-NYCUST087R'), ('518', '818'), ('536', '836')):
        a('NYC-' + c, ('end', "Golden's Bridge"), 'NYC-' + k, 'conn')
    a('NYC-630', None, 'NYC-530'); a('NYC-545', ('end', 'Mahopac'), 'NYC-153-NYCUST090')
    # Boston & Albany: Pittsfield - Chatham, printed again among the main-line trains; Milford
    for c, k in (('3807', '38'), ('5417', '54'), ('7219', '72'), ('2211', '22'), ('1409', '14'), ('921', 'NoD'), ('4106', '41'), ('508', '5'), ('1314', '13'), ('1516', '15'), ('5918', '59')):
        a('NYC-' + c, None, 'NYC-NYCUST091-NoD' if k == 'NoD' else f'NYC-{k}-NYCUST091')
    a('NYC-401-NYCUST093', ('start', 'Framingham'), 'NYC-3-NYCUST012')
    return R

RULES = _nyc() + [
    # the Washingtonian over the Pittsburgh & Lake Erie (Baltimore - Cleveland): B. & O. Nos. 21, 22 (V493)
    ('NYC-23-NYCUST172', None, 'BO-21'), ('NYC-24-NYCUST172', None, 'BO-22'),
    # Union Pacific: Salt Lake City - Ogden - Pocatello; branch trains printed again on the main line
    ('UP-31', None, 'UP-11-UPMW5C'), ('UP-32', None, 'UP-12-UPMW5D'), ('UP-33', ('start', 'Pocatello'), 'UP-17-UPMW5C'), ('UP-34', ('end', 'Pocatello'), 'UP-18-UPMW5D'),
    ('UP-49-UPMW5C', None, 'UP-29'), ('UP-50-UPMW5D', None, 'UP-30'), ('UP-5-UPMW1B', ('end', 'Union Station, Ogden'), 'UP-30'), ('UP-6', ('start', 'Union Station, Ogden'), 'UP-11-UPMW5C'),
    ('UP-37', ('end', 'Union Station, Ogden'), 'UP-21-UPMW1B'), ('UP-M226', None, 'UP-M226-UPMW26'), ('UP-M225', None, 'UP-M225-UPMW26'), ('UP-537', None, 'UP-537-UPMW8A'), ('UP-538', None, 'UP-538-UPMW8A'),
    ('UP-547', None, 'UP-547-UPMW8'), ('UP-548', None, 'UP-548-UPMW8'), ('UP-531', None, 'UP-531-UPMW19'), ('UP-532', None, 'UP-532-UPMW19'), ('UP-93', None, 'UP-M93'), ('UP-94', None, 'UP-M94'),
    ('UP-53-UPMW1D', ('end', 'La Salle'), 'UP-53-UPMW23A'), ('UP-UPMW2F-C6', None, 'UP-52'),
    # Southern Pacific, Great Northern, Northern Pacific, Milwaukee
    ('SP-309', ('end', 'Kenedy'), 'SP-314'), ('SP-310', ('start', 'Kenedy'), 'SP-313'), ('SP-85', None, 'SP-17-SPSYS062B'), ('SP-86', None, 'SP-18-SPSYS062B'), ('SP-Train', None, 'SP-54'), ('SP-Train-SPSYS035Q', None, 'SP-53'),
    ('SP-SPSYS867CGLOBE-Out', None, 'SP-382'), ('SP-SPSYS867CGLOBE-Back', None, 'SP-381'), ('GN-105', None, 'GN-105-GNMWT011'), ('GN-106', None, 'GN-106-GNMWT011'), 
    ('MILW-9-MILWMW20', ('end', 'Union Depot'), 'DSSA-9'), ('MILW-2-MILWMW20', ('start', 'Union Depot'), 'DSSA-10'), ('MILW-M98-MILWMW11S', None, 'MILW-303'),
    # Canada
    ('CN-25-ONCN061', None, 'CN-25-ONCN082B'), ('CN-26-ONCN061', None, 'CN-26-ONCN082B'), ('CV-43', ('end', 'St. Johns'), 'CN-605'), ('CV-608', ('start', 'St. Johns'), 'CN-608'),
    ('RUT-65-b', ('end', 'St. Johns'), 'CV-45'), ('CN-100', None, 'CN-114'), ('CN-SKCN193A-AddCR1', None, 'CN-32'), ('CN-ONCN137C-No61C', ('start', 'Angus'), 'CN-61-ONCN137'),
    ('CP-23', None, 'CP-23-ONCP050O'), ('CP-24', None, 'CP-24-ONCP050O'), ('CP-33', None, 'CP-33-ONCP051O'), ('CP-34', None, 'CP-34-ONCP051O'), ('CN-193-MoutT', None, 'CP-M634'),
    ('CN-SKCN193A-AddRC2', None, 'CN-31'),
    # Guatemala: the Champerico trains from Las Cruces, printed again in the Ayutla line's table
    ('IRCA-IRCACHAMPERICO-T2', ('end', 'Las Cruces'), 'IRCA-IRCAAYUTLA-T9'), ('IRCA-IRCACHAMPERICO-T3', ('end', 'Las Cruces'), 'IRCA-IRCAAYUTLA-T7'),
    ('CRR-CRRA-i78', None, 'CRR-CRRA-i6'), ('CRR-CRRA-o78', None, 'CRR-CRRA-o6'),      # one Antilla train meets Nos. 6 and 78 at Alto Cedro
    # Illinois Central, Boston & Maine
    ('IC-13-ICT043A', None, 'IC-12-ICT040'), ('IC-14-ICT043A', None, 'IC-15-ICT040'),
    ('BM-717', ('end', 'Bellows Falls'), 'BM-5507'), ('BM-73', ('end', 'Bellows Falls'), 'BM-5503-T028'), ('BM-79', ('end', 'Bellows Falls'), 'BM-5511-T028'), ('BM-7059', ('end', 'Bellows Falls'), 'BM-5557-T028'),
    ('BM-5508-T028E', ('start', 'Bellows Falls'), 'BM-72-T016E'), ('BM-5504-T028E', ('start', 'Bellows Falls'), 'BM-78-T016E'), ('BM-5502-T028E-T028E', ('start', 'Bellows Falls'), 'BM-78-T016E'),
    # Pennsylvania: the Wabash's cars Fort Wayne - Chicago are Pennsylvania trains; sections of one train from Logansport and Bradford; the New York & Long Branch's repeated columns; the New Haven's through trains' more stops
    ('PRR-63', None, 'PRR-63-088'), ('PRR-7-088', None, 'PRR-7'), ('PRR-1-088', None, 'PRR-1'), ('PRR-8-088', None, 'PRR-8'), ('PRR-14-088', None, 'PRR-14'), ('PRR-200-088', None, 'PRR-200'),
    ('PRR-115-038', ('end', 'Logansport'), 'PRR-215-053'), ('PRR-315-047', ('end', 'Logansport'), 'PRR-215-053'), ('PRR-319-047', ('end', 'Logansport'), 'PRR-207-053'), ('PRR-116-102', None, 'PRR-216-038'),
    ('PRR-706', None, 'PRR-736'), ('PRR-704', None, 'PRR-732'), ('PRR-109-832x', None, 'PRR-781', 'conn'), ('PRR-109-835x', None, 'PRR-788', 'conn'),
    ('PRR-168', None, 'CV-21-b'), ('PRR-169', None, 'CV-20-b'), ('PRR-Adv.118', ('end', 'Philadelphia (30th'), 'SOU-118'), ('PRR-182', None, 'NH-182'), ('PRR-188', None, 'NH-188'), ('PRR-183', None, ['NH-183', 'NH-183-T004WP']), ('PRR-189', None, 'NH-189'),
    ('BM-78', None, 'BM-78-T016E'), ('BM-505', None, 'BM-5507'), ('BM-Train-T012W', None, 'BM-2207'),
    ('NP-Train-TAC', None, 'NP-1-TAC'), ('LNA-205', None, 'LNA-6'),        # one Tacoma section for Nos. 1 and 3 (the page prints the same times twice); the Shreveport - Hope table repeats No. 6 from Minden (31 Dec 2026)
]
LINK = [('NYC-97-NYCUST012', 'NYC-63-NYCUST009'), ('NYC-446-NYCUST014', 'NYC-446'), ('MILW-9-MILWMW20', 'DSSA-9'), ('DSSA-10', 'MILW-2-MILWMW20'), ('UP-53-UPMW1D', 'UP-53-UPMW23A'), ('UP-29', 'UP-49'),
        ('IRCA-IRCACHAMPERICO-T2', 'IRCA-IRCAAYUTLA-T9'), ('IRCA-IRCACHAMPERICO-T3', 'IRCA-IRCAAYUTLA-T7')]   # follow on (one way where the second already has its own first part)
NOTE = {'CRR-CRRA-i6': 'Also the connection with No. 78.', 'CRR-CRRA-o6': 'Also the connection with No. 78.', 'NP-1-TAC': 'Also the connection from No. 3, The Alaskan.'}
NUM = {'NYC-17-NYCUSMC037': '325'}                      # Table 37 heads the column "17-325": No. 325 from Jackson
DEP = {'CV-20-b': ('Pennsylvania Station, New York', 102900, 101400), 'CV-21-b': ('Pennsylvania Station, New York', None, 58800), 'DH-34': ('Union Station, Troy', 47400), 'NYC-41-NYCUST015R': ('Indianapolis', 103500), 'IRCA-IRCAAYUTLA-T7': ('Retalhuleu', None, 63000)}     # (station, leaves, arrives)         # N.Y.C. Table 7: No. 144 leaves Troy 4.10 p.m.
GID = {'Pennsylvania Station, New York': ('CN_NEW_YORK_PENNSYLVANIA_N_Y',), 'Union Station, Albany': ('DH_ALBANY_N_Y',), 'Union Station, Troy': ('DH_TROY_N_Y',), 'Union Depot': ('CP_CHAMPION_MICH',), 'Central Terminal': ('NYC_BUFFALO_CENTRAL_TERMINAL_N_Y',), 'Union Station, Ogden': ('UP_OGDEN_UT',)}      # stations are renamed only after this pass (station_names)
TOL = {'NYC-502-NYCUST079', 'UP-M225', 'NYC-307-NYCUST014R', 'BM-505', 'THB-76', 'NYC-49-NYCUST058', 'RUT-52', 'RUT-64', 'UP-531', 'UP-532', 'UP-94', 'IC-13-ICT043A', 'CN-SKCN193A-AddRC2', 'IRCA-IRCACHAMPERICO-T3', 'CRR-CRRA-o78'}      # printed a few minutes apart at a station; looked at one by one

DAYS = 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()
def _days(svc):
    m = re.match(r'^W_([01]{7})$', svc or ''); return {i for i, c in enumerate(m.group(1)) if c == '1'} if m else set(range(7))
def _svc(d): return 'W_' + ''.join('1' if i in d else '0' for i in range(7))
def _hm(t, sep=':'): return f'{t // 3600:02d}:{t // 60 % 60:02d}:{t % 60:02d}'

class _Feed:
    """the GTFS side: stop_times grouped by trip for the trips touched"""
    def __init__(s, gt): s.gt = gt; s.rows = {}; s.gone = set(); s.new = []; s.svc = {}
    def load(s, ids):
        if not s.gt or 'stop_times.txt' not in s.gt: return
        for l in s.gt['stop_times.txt'][1:]:
            t = l.split(',', 1)[0]
            if t in ids: s.rows.setdefault(t, []).append(l.split(','))
        for r in s.rows.values(): r.sort(key=lambda f: int(f[4]))
    def copy(s, old, new):
        if not s.gt or 'stop_times.txt' not in s.gt: return
        s.rows[new] = [[new] + f[1:] for f in (s.rows.get(old) or sorted((l.split(',') for l in s.gt['stop_times.txt'] if l.startswith(old + ',')), key=lambda f: int(f[4])))]
    def write(s):
        if not s.gt or 'stop_times.txt' not in s.gt: return
        st = s.gt['stop_times.txt']; out = [st[0]] + [l for l in st[1:] if l.split(',', 1)[0] not in s.rows and l.split(',', 1)[0] not in s.gone]
        for t, R in s.rows.items():
            if t in s.gone: continue
            for q, f in enumerate(R, 1): f = list(f); f[4] = str(q); out.append(','.join(f))
        s.gt['stop_times.txt'] = out
        tr = s.gt['trips.txt']; o2 = [tr[0]]; by = {}
        for l in tr[1:]:
            f = l.split(','); by[f[2]] = l
            if f[2] in s.gone: continue
            if f[2] in s.svc: f[1] = s.svc[f[2]]; l = ','.join(f)
            o2.append(l)
        for new, old, svc in s.new:
            f = by[old].split(','); f[1], f[2] = svc or f[1], new; o2.append(','.join(f))
        s.gt['trips.txt'] = o2
        if 'calendar.txt' in s.gt:
            cal = s.gt['calendar.txt']; have = {l.split(',')[0] for l in cal}; pat = next((l for l in cal if l.startswith('W_')), None)
            for v in {f.split(',')[1] for f in o2[1:]}:
                if v.startswith('W_') and v not in have and pat: cal.append(','.join([v] + list(v[2:]) + pat.split(',')[8:]))

def _near(R, lon, lat, lo, hi):
    """(distance in m, chainage) of the nearest point of the route between two chainages"""
    k = math.cos(math.radians(lat)); best = (9e9, None)
    for a, b in zip(R, R[1:]):
        if b[2] < lo or a[2] > hi: continue
        ax, ay, bx, by = (a[0] - lon) * k, a[1] - lat, (b[0] - lon) * k, b[1] - lat; dx, dy = bx - ax, by - ay
        f = min(max(-(ax * dx + ay * dy) / ((dx * dx + dy * dy) or 1e-18), 0), 1); d = math.hypot(ax + f * dx, ay + f * dy) * 111195
        c = a[2] + f * (b[2] - a[2])
        if d < best[0] and lo <= c <= hi: best = (d, c)
    return best

def _points(R, u, v, step=100.0):
    """points every 100 m along a route between two chainages, with the chainage"""
    out, c, i = [], u, 0
    while c <= v:
        while i < len(R) - 2 and R[i + 1][2] < c: i += 1
        a, b = R[i], R[i + 1]; f = min(max((c - a[2]) / ((b[2] - a[2]) or 1), 0), 1); out.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]), c)); c += step
    return out

def _gaps(L, R, S):
    """the stretches of a route no segment covers: the line draws them itself"""
    out, c = [], R[0][2]
    for a, b in sorted((x['a'], x['b']) for x in S):
        if a - c > 1: out.append({'owner': L.get('owner') or L['key'], 'a': c, 'b': a})
        c = max(c, b)
    if R[-1][2] - c > 1: out.append({'owner': L.get('owner') or L['key'], 'a': c, 'b': R[-1][2]})
    return out

def _hand_track(viz, lost, near=120.0):
    """Track on several lines is drawn by one of them (the others' segments there have owner 'none'). Where that line was cut, another line on the same track takes the drawing over."""
    if not lost: return 0, []
    cell = lambda p: (int(p[0] * 400), int(p[1] * 500)); G = {}
    for i, (p, sg) in enumerate(lost): G.setdefault(cell(p), []).append(i)
    open_ = set(range(len(lost))); took = 0
    def hit(p):
        k = math.cos(math.radians(p[1])); x, y = cell(p); best = (near, None)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for i in G.get((x + dx, y + dy), ()):
                    if i in open_:
                        q = lost[i][0]; d = math.hypot((p[0] - q[0]) * k, p[1] - q[1]) * 111195
                        if d < best[0]: best = (d, i)
        return best[1]
    def close(p):                                               # the lost points beside p are drawn again
        k = math.cos(math.radians(p[1])); x, y = cell(p)
        return {i for dx in (-1, 0, 1) for dy in (-1, 0, 1) for i in G.get((x + dx, y + dy), ()) if math.hypot((p[0] - lost[i][0][0]) * k, p[1] - lost[i][0][1]) * 111195 < near}
    B = [min(p[0] for p, _ in lost) - .01, min(p[1] for p, _ in lost) - .01, max(p[0] for p, _ in lost) + .01, max(p[1] for p, _ in lost) + .01]
    for M in viz['lines']:
        if not open_: break
        if M.get('water') or not any((int(q[0] * 400) + dx, int(q[1] * 500) + dy) in G for q in M['route'] for dx in (-1, 0, 1) for dy in (-1, 0, 1) if B[0] < q[0] < B[2] and B[1] < q[1] < B[3]): continue
        done, new = set(), []
        for sg in _gaps(M, M['route'], M.get('segments', [])):
            for p in _points(M['route'], sg['a'], sg['b']): done |= close(p)
        for sg in M.get('segments', []):
            if sg['owner'] != 'none':
                for p in _points(M['route'], sg['a'], sg['b']): done |= close(p)      # (drawn there already)
                new.append(sg); continue
            P = _points(M['route'], sg['a'], sg['b']); H = [hit(p) for p in P]; at = sg['a']; i = 0
            while i < len(P):
                if H[i] is None: i += 1; continue
                own = lost[H[i]][1]; j = i
                while j + 1 < len(P) and any(H[m] is not None and lost[H[m]][1]['owner'] == own['owner'] and lost[H[m]][1].get('elec') == own.get('elec') for m in range(j + 1, min(j + 4, len(P)))): j += 1
                u, v = max(P[i][2] - 50, at), min(P[j][2] + 100, sg['b'])
                if u > at: new.append(dict(sg, a=at, b=u))
                new.append(dict({k: w for k, w in own.items() if k not in ('a', 'b')}, a=u, b=v)); took += j - i + 1; at = v
                for p in P[i:j + 1]: done |= close(p)
                i = j + 1
            if at < sg['b']: new.append(dict(sg, a=at))
        M['segments'] = new; open_ -= done
    return took, [lost[i] for i in sorted(open_)]

def _trim(L):
    st = L['stations']; used = sorted({x[0] for t in L['trips'] for x in t['stops']})
    lo, hi = min(st[i]['chain'] for i in used), max(st[i]['chain'] for i in used)
    keep = [i for i, s in enumerate(st) if i in used or lo <= s['chain'] <= hi]
    if len(keep) < len(st):
        idx = {o: n for n, o in enumerate(keep)}; L['stations'] = [st[i] for i in keep]
        for t in L['trips']: t['stops'] = [[idx[x[0]]] + list(x[1:]) for x in t['stops']]
    R = L['route']
    if R[0][2] < lo - 1 or R[-1][2] > hi + 1:
        def at(c):
            for a, b in zip(R, R[1:]):
                if a[2] <= c <= b[2]: f = (c - a[2]) / ((b[2] - a[2]) or 1); return [a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]), c]
        a0, a1 = at(lo), at(hi)
        L['route'] = ([a0] if a0 else []) + [q for q in R if lo < q[2] < hi] + ([a1] if a1 else [])
        L['segments'] = [dict(sg, a=max(sg['a'], lo), b=min(sg['b'], hi)) for sg in L.get('segments', []) if sg['b'] > lo and sg['a'] < hi]

def apply(viz, gt=None, verbose=True):
    T = {t['id']: (L, t) for L in viz['lines'] for t in L.get('trips', [])}; rep = []; feed = _Feed(gt); touched = set(); say = lambda *a: rep.append(' '.join(map(str, a)))
    ks = lambda k: [k] if isinstance(k, str) else list(k)
    feed.load({r[0] for r in RULES} | {k for r in RULES for k in ks(r[2])} | set(DEP))
    nm = lambda L, x: L['stations'][x[0]]['name']; gid = lambda L, x: L['stations'][x[0]].get('gid')
    title = lambda t: ('No. ' + t['num'] if t.get('num') and t['num'] not in ('Train', 'Mixed') else 'the train') + (f", {t['name']}," if t.get('name') and t['name'] not in ('Mixed', 'Motor train') else '')
    short = lambda n: n.split(',')[0] if not n.startswith(('Union', 'Central', 'Michigan', 'Grand', 'North Station', 'South Station', 'Windsor Station', 'Bonaventure', 'La Salle')) else n
    n_cut = n_gone = n_add = 0
    def give(kid, L, removed, days):
        """timed stops of the removed stretch that the kept train lacks"""
        nonlocal n_add
        M, k = T[kid]; ks_ = k['stops']; have = {gid(M, x) for x in ks_}; shared = [x for x in removed if gid(L, x) in have]
        if len(shared) < 2: return 0
        off = {(next(y for y in ks_ if gid(M, y) == gid(L, x))[1] - x[1] + 43200) // 86400 for x in shared}; off = max(off) * 86400
        # longer halts printed in the cut column (inside the stretch only)
        add = [x for x in removed if gid(L, x) not in have and not any(x[1] + off == y[1] and x[2] + off == y[2] for y in ks_)]; t0, t1 = ks_[0][2], ks_[-1][1]
        wait = []
        for x in removed[1:-1]:
            y = next((y for y in ks_[1:-1] if gid(M, y) == gid(L, x)), None)
            if y and x[2] + off > x[1] + off and (x[1] + off < y[1] or x[2] + off > y[2]) and abs(x[1] + off - y[1]) < 1800 and abs(x[2] + off - y[2]) < 1800: wait.append((x, y))
        kd = {(d + off // 86400) % 7 for d in days} if off else set(days)
        kd = {(d - off // 86400) % 7 for d in days}
        if (add or wait) and _days(k['svc']) - kd:             # the kept train runs on more days: the extra stops only on the cut train's
            nid = kid + '-x'
            if nid not in T:
                u = copy.deepcopy(k); u['id'] = nid; u['svc'] = _svc(_days(k['svc']) & kd); rest = _days(k['svc']) - kd; feed.new.append((nid, kid, u['svc'])); k['svc'] = feed.svc[kid] = _svc(rest)
                M['trips'].append(u); T[nid] = (M, u); full = _days(u['svc']) | rest
                if kid in feed.rows: feed.rows[nid] = [[nid] + f[1:] for f in feed.rows[kid]]
                for q, back in (('next', 'prev'), ('prev', 'next')):      # its other pieces are split the same way, so that each day's pieces stay together
                    w, cur, base = u, k, kid
                    while cur.get(q) in T:
                        P, p = T[cur[q]]; pid = p['id']
                        if p.get(back) != cur['id'] or _days(p['svc']) != full: say(f'  {kid}: its other piece {pid} is not split'); break
                        v = copy.deepcopy(p); v['id'] = pid + '-x'; v['svc'] = u['svc']; feed.new.append((v['id'], pid, v['svc'])); p['svc'] = feed.svc[pid] = k['svc']
                        P['trips'].append(v); T[v['id']] = (P, v); feed.copy(pid, v['id']); w[q] = v['id']; v[back] = w['id']; w, cur = v, p
                say(f'  {kid} split by days for {len(add)} stops')
            k = T[nid][1]; ks_ = k['stops']; kid = nid; have = {gid(M, x) for x in ks_}
        for x, _ in wait:
            y = next(y for y in ks_ if gid(M, y) == gid(L, x)); y[1], y[2] = min(y[1], x[1] + off), max(y[2], x[2] + off)
            for f in feed.rows.get(kid, []):
                if f[3] == gid(L, x): f[1], f[2] = _hm(y[1]), _hm(y[2])
        c = 0
        for x in add:
            a, d = x[1] + off, x[2] + off; s = L['stations'][x[0]]
            if any(a == y[1] and d == y[2] for y in ks_): say(f'  {kid}: {s["name"]} not added, another stop at that minute'); continue
            j = next((j for j in range(len(ks_) - 1) if ks_[j][2] <= a and d <= ks_[j + 1][1]), None)
            if j is None: say(f'  {kid}: {s["name"]} does not fit in time'); continue
            c0, c1 = (M['stations'][ks_[q][0]]['chain'] for q in (j, j + 1)); lo, hi = min(c0, c1), max(c0, c1)
            i = next((i for i, z in enumerate(M['stations']) if z.get('gid') == s.get('gid') and lo - 1 <= z['chain'] <= hi + 1), None)
            if i is None:
                dist, ch = _near(M['route'], s['lon'], s['lat'], lo, hi)
                if dist > 1500: say(f'  {kid}: {s["name"]} is {dist:.0f} m off its track, not added'); continue
                i = next((i for i, z in enumerate(M['stations']) if z['chain'] > ch), len(M['stations']))
                z = dict(s, chain=round(ch, 1)); m0, m1 = (M['stations'][ks_[q][0]].get('mile') for q in (j, j + 1))
                if m0 is not None and m1 is not None: z['mile'] = round(m0 + (m1 - m0) * (ch - c0) / ((c1 - c0) or 1), 1)
                M['stations'].insert(i, z)
                for t in M['trips']:
                    for y in t['stops']:
                        if y[0] >= i: y[0] += 1
            ks_.insert(j + 1, [i, a, d] + list(x[3:])); c += 1
            R = feed.rows.get(kid)
            if R:
                q = next((q for q, f in enumerate(R) if f[3] == gid(M, ks_[j])), None)
                if q is not None and q + 1 < len(R):
                    e0, e1 = float(R[q][5] or 0), float(R[q + 1][5] or 0); ch = M['stations'][i]['chain']; f = (ch - c0) / ((c1 - c0) or 1)
                    R.insert(q + 1, [kid, _hm(a), _hm(d), s['gid'], '0', f'{e0 + f * (e1 - e0):.1f}'] + R[q][6:])
        n_add += c; return c
    for rule in RULES:
        cid, part, keep = rule[:3]; conn = 'conn' in rule[3:]
        if cid not in T or any(k not in T for k in ks(keep)): say('  NO SUCH TRIP:', cid if cid not in T else [k for k in ks(keep) if k not in T]); continue
        L, t = T[cid]; s = t['stops']; find = lambda X: next((i for i, x in enumerate(s) if gid(L, x) in GID.get(X, ())), None) if X in GID else next((i for i, x in enumerate(s) if nm(L, x).startswith(X)), None)
        if part is None: lo, hi = 0, len(s) - 1
        elif part[0] == 'end': lo, hi = find(part[1]), len(s) - 1
        elif part[0] == 'start': lo, hi = 0, find(part[1])
        else: lo, hi = find(part[1]), find(part[2])
        if lo is None or hi is None or lo >= hi: say('  STATION NOT FOUND:', cid, part); continue
        removed = [list(x) for x in s[lo:hi + 1]]; days = _days(t['svc'])
        kd, k0 = set(), None
        for kid in ks(keep):                                    # the printed times must agree where both stop
            M, k = T[kid]; at = {gid(M, y): y for y in k['stops']}; bad = []; sh = 0; o = 0
            for x in removed:
                y = at.get(gid(L, x))
                if not y: continue
                sh += 1; o = round((y[1] - x[1]) / 86400); dif = min(abs(u - v - o * 86400) for u in y[1:3] for v in x[1:3])
                if dif > 60: bad.append((nm(L, x), dif // 60))
            if (sh < 2 and not conn) or (bad and cid not in TOL and not conn): say(f'  CHECK {cid} / {kid}: {sh} shared stations, differing {bad}')
            kd |= {(d + o) % 7 for d in _days(k['svc'])}
            x_ = T.get(kid + '-x')
            if x_: kd |= {(d + o) % 7 for d in _days(x_[1]['svc'])}
            k0 = k0 or k
        if days - kd and not conn:                              # on the other days it is a train of its own there
            v = copy.deepcopy(t); v['id'] = cid + '-d'; v['svc'] = _svc(days - kd); days &= kd; t['svc'] = feed.svc[cid] = _svc(days); feed.new.append((v['id'], cid, v['svc'])); feed.copy(cid, v['id'])
            L['trips'].append(v); T[v['id']] = (L, v); say(f"  {cid}: whole on {', '.join(DAYS[d] for d in sorted(_days(v['svc'])))}")
        elif days - kd: say(f'  DAYS {cid} runs {sorted(DAYS[d][:3] for d in days - kd)} without {keep}')
        a, b = short(nm(L, removed[0])), short(nm(L, removed[-1]))
        if not conn:
            for kid in ks(keep): give(kid, L, removed, days)
        s = t['stops']; k = k0; nt = title(k); touched.add(L['key'])
        if part is None:
            L['trips'].remove(t); feed.gone.add(cid); n_gone += 1; del T[cid]
            for q, back in (('next', 'prev'), ('prev', 'next')):
                p = T.get(t.get(q), (None, None))[1]
                if p is not None and p.get(back) == cid: p.pop(back)
            if t.get('name') and not k.get('name'): k['name'] = t['name']
            if t.get('num') and t['num'] not in ('Train', 'Mixed') and t['num'] != k.get('num'):
                x = f"Also printed as No. {t['num']}" + (f", {t['name']}," if t.get('name') and t['name'] not in (k.get('name'), 'Motor train', 'Mixed') else '') + f" {a} - {b}."
                for z in [k] + ([T[k['id'] + '-x'][1]] if k['id'] + '-x' in T else []):
                    if x not in (z.get('note') or ''): z['note'] = (x + ' ' + (z.get('note') or '')).strip()
            continue
        n_cut += 1; f = feed.rows.get(cid)
        gs = [x for x in removed]
        def rows(keepstops): g = {(gid(L, x)) for x in keepstops}; return [r for r in f if r[3] in g]
        if part[0] == 'end':
            t['stops'] = s[:lo + 1]; t['stops'][-1][2] = t['stops'][-1][1]
            say_ = f"{a} - {b}: {'the connecting train is' if conn else 'one train with'} {nt}".rstrip(',') + ' (drawn once).'
        elif part[0] == 'start':
            t['stops'] = s[hi:]; t['stops'][0][1] = t['stops'][0][2]
            say_ = f"{a} - {b}: {'the connecting train is' if conn else 'one train with'} {nt}".rstrip(',') + ' (drawn once).'
        else:
            u = copy.deepcopy(t); u['id'] = cid + '-T'; u['stops'] = [list(x) for x in s[hi:]]; t['stops'] = s[:lo + 1]; L['trips'].append(u); T[u['id']] = (L, u); feed.new.append((u['id'], cid, None))
            if f: feed.rows[u['id']] = [[u['id']] + r[1:] for r in rows(u['stops'])]
            say_ = f"{a} - {b}: by the Old Road (Table 39)."; first, last = nm(L, s[0]), nm(L, u['stops'][-1])
            t['next'] = k['id']; k['prev'] = cid; k['next'] = u['id']; u['prev'] = k['id']
            for z in (t, k, u): z['from'], z['to'] = short(nm(L, t['stops'][0])), short(last)
        if f: feed.rows[cid] = rows(t['stops'])
        if part[0] != 'gap':
            q, go, x = ('to', 'prev', t['stops'][-1]) if part[0] == 'end' else ('from', 'next', t['stops'][0])
            old = t.get(q); new = short(nm(L, x))
            if conn and old:                                    # the train itself starts (ends) here: so do its other pieces
                z = t
                while z is not None and z.get(q) == old: z[q] = new; z = T.get(z.get(go), (None, None))[1]
            elif not conn and not old: t[q] = short(nm(L, removed[-1] if part[0] == 'end' else removed[0]))
        t['note'] = (say_ + ' ' + (t.get('note') or '')).strip()
        if part[0] == 'start':
            p = T.get(t.pop('prev', None), (None, None))[1]
            if p is not None and p.get('next') == cid: p.pop('next')
            if t['stops'][0][1] >= 86400:                       # now starts after midnight: the next day's train
                for x in t['stops']: x[1] -= 86400; x[2] -= 86400
                t['svc'] = feed.svc[cid] = _svc({(d + 1) % 7 for d in days})
                for r in feed.rows.get(cid, []):
                    for q in (1, 2): h, r_ = r[q].split(':', 1); r[q] = f'{int(h) - 24:02d}:{r_}'
        if part[0] == 'end':
            p = T.get(t.pop('next', None), (None, None))[1]
            if p is not None and p.get('prev') == cid: p.pop('prev')
        if cid in feed.rows:                                    # first and last calls have one time
            r = feed.rows[cid]; r[0][1] = r[0][2]; r[-1][2] = r[-1][1]
    for a, b in LINK:
        if a in T and b in T:
            T[a][1]['next'] = b
            if not T[b][1].get('prev'): T[b][1]['prev'] = a
        else: say('  NO SUCH TRIP (link):', a, b)
    for i, n in NOTE.items():
        if i in T and n not in (T[i][1].get('note') or ''): T[i][1]['note'] = ((T[i][1].get('note') or '') + ' ' + n).strip()
    for i, n in NUM.items():
        if i in T: T[i][1]['num'] = n
    for i, (X, *w) in DEP.items():
        if i not in T: say('  NO SUCH TRIP (DEP):', i); continue
        L, t = T[i]
        for x in t['stops']:
            if gid(L, x) in GID.get(X, ()) or nm(L, x).startswith(X):
                if w[0] is not None: x[2] = w[0]
                if len(w) > 1: x[1] = w[1]
                for f in feed.rows.get(i, []):
                    if f[3] == gid(L, x): f[1], f[2] = _hm(x[1]), _hm(x[2])
    lost = []
    for L in list(viz['lines']):
        if L['key'] not in touched: continue
        R, S = L['route'], L.get('segments', [])
        if not L['trips']: viz['lines'].remove(L); say('  line emptied:', L['key']); lo, hi = 1, 0
        else: _trim(L); lo, hi = L['route'][0][2], L['route'][-1][2]
        for sg in _gaps(L, R, S) + S:                           # track this line drew for all the lines on it (where no segment is given it draws its own)
            if sg['owner'] == 'none': continue
            for u, v in ([(sg['a'], sg['b'])] if lo > hi else [(sg['a'], min(sg['b'], lo)), (max(sg['a'], hi), sg['b'])]):
                if v - u > 1: lost += [(p, sg) for p in _points(R, u, v)]
    n, left = _hand_track(viz, lost)
    say(f'  track: {len(lost) / 10:.0f} km was drawn by lines now cut; {n / 10:.0f} km given to other lines there; {len(left) / 10:.1f} km is no longer drawn', sorted({f'{p[0]:.3f},{p[1]:.3f}' for p, _ in left})[:12])
    feed.write()
    print(f'  doubles: {n_gone} trains drawn twice taken out, {n_cut} cut where they ran as part of another, {n_add} stops carried over'); 
    for r in rep: print(r)
    return n_gone, n_cut
if __name__ == '__main__':
    import json, os, sys
    V = json.load(open('viz_data.json')); G = {f: open('gtfs/' + f).read().rstrip('\n').split('\n') for f in ('trips.txt', 'stop_times.txt', 'calendar.txt')}
    apply(V, G); json.dump(V, open('/tmp/nh/v2.json', 'w'))
