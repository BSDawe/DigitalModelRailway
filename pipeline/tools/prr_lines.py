"""The Pennsylvania's trains put together from its tables: the columns with the same number that meet at a station within 75 minutes are one train; the trains are then laid on as few lines as possible
(a train goes on a line when the line's track between its stations is its own shortest track). Reads timetables_prr/src (and places.json, lines.json: tools/prr_places.py); writes timetables_prr/prr_*.csv and
timetables_prr/specs.json for prr_build.py. Tables 1 - 20 and 284 are condensed: only for the names. Run: python3 -W ignore tools/prr_lines.py [-v]"""
import collections, csv, glob, json, math, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]
import networkx as nx
import prr_places as PP
from prr_places import PT, CITY, strip, snap, path, NODES, TREE, fwd, inv, MI, G
from shapely.geometry import LineString
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; V = '-v' in sys.argv
def dset(s):
    if s in ('daily', 'z'): return frozenset(range(7))
    if s == 'exSun': return frozenset(range(6))
    if s.startswith('ex'): return frozenset(range(7)) - {DAYS.index(x) for x in re.findall('[A-Z][a-z][a-z]', s)}
    return frozenset(DAYS.index(x) for x in s.split(','))
T = PP.tables(); ED = PP.ED; PL = json.load(open(os.path.join(H, 'timetables_' + PP.SYS, 'places.json')))
SKIPSTN = {('022', 'Jersey City (Exchange Place)')}
# the southern railways' trains New York - Washington (Table 20): by the Richmond station they use (Main Street the Seaboard, Broad Street the Coast Line); no Richmond time: the Southern. Brendan's rule: they bear that railway's colour
ROAD = {n: r for r, v in (('sal', '127 197 113 114 196 2d176'), ('acl', '195 105 133 104 194 106 110 122'), ('sou', '149 157 139 118 148')) for n in v.split()}
# trains of the New Haven (its Table 4) and the Central Vermont (the Montrealer / Washingtonian), on the map from those railways' tables all the way to Washington: left out here (182, 183, 188, 189 have more stops here: doubles.py gives them to the New Haven's)
THEIRS = {'170', '171', '172', '173', '174', '175', '176', '177', '186', '187'}
ONLY20 = set(ROAD) | {'103'}
SOU_ = PP.SYS == 'sou'
UNLINK = {'t01s_a', 't01n_a', 't11e_a', 't11w_a', 't14e', 't14w', 't25e_b', 't25w_b', 't27s_a', 't27n_a', 'c01e', 'c01w', 'z01s', 'z01n', 'z02s', 'z02n', 'a01e', 'a01w'} if PP.SYS == 'ndm' else {'t74s', 't74n', 't90w', 't90e'} if PP.SYS == 'cbq' else {'t192v', 't192w', 't192h', 't192i'} if PP.SYS != 'ri' else {'t19w', 't19e', 't02w_c', 't02e_c'}                     # the Northern Arrow's sections: trains of their own (the Rock Island: the motor trains 19 and 20 beyond Cedar Rapids, the Rocky Mountain Rocket's Colorado Springs section)
base_of = {}
for b, B in ED.items():
    for k in B['tables']: base_of.setdefault(k, []).append(b)
T = {k: t for k, t in T.items() if not (k[0] == 'l' and k not in base_of)} | {k: t for k, t in T.items() if k[0] == 'l'}
# tables that are condensed but the only ones with some trains' times (Brendan, 22 Dec 2026: the Broadway Limited runs from New York): Table 13 has the expresses New York - Philadelphia, Table 19 Nos. 108 and 161. Their other columns only for the names
base_of['t013e'] = ['013']
FILL = {'t013w': None, 't013e': None, 't019s': {'161'}, 't019n': {'108', 'Adv.118'}}
NOFILL = {'33-47', '35-51', '37-51', '16-604', '207-19', '46-186'}      # printed as another column of the table, or another train beyond the junction
ONLY = {k: set(ED[b]['only']) for k, b in (('t013w', '013'), ('t013e', '013')) if PP.SYS == 'prr'}
AUX = [k for k in T if k not in base_of and k[0] != 'l']
# ------------------------------------------------ stations: a name in one place is one station
pos = collections.defaultdict(list)
for b, R in PL.items():
    for n, m, p, a in R: pos[n].append((tuple(p), a, b))
km = lambda p, q: math.dist(fwd(*p), fwd(*q)) / 1000
STN = {}                                                          # (base, name) -> station id
INFO = {}
AB = {'CH': 'Chih.', 'SI': 'Sin.', 'IA': 'Iowa', 'KS': 'Kan.', 'CO': 'Colo.', 'NM': 'N. Mex.', 'AZ': 'Ariz.', 'CA': 'Calif.', 'OK': 'Okla.', 'TX': 'Tex.', 'NE': 'Nebr.', 'LA': 'La.', **({'MN': 'Minn.', 'SD': 'S. Dak.', 'AR': 'Ark.', 'TN': 'Tenn.'} if PP.SYS == 'ri' else {})} if PP.SYS in ('atsf', 'ri') else {}
AB |= {'IA': 'Iowa', 'KS': 'Kan.', 'CO': 'Colo.', 'NM': 'N. Mex.', 'TX': 'Tex.', 'NE': 'Nebr.', 'MN': 'Minn.', 'SD': 'S. Dak.', 'WI': 'Wis.', 'WY': 'Wyo.', 'MT': 'Mont.', 'MO': 'Mo.', 'IL': 'Ill.'} if PP.SYS == 'cbq' else {}
AB |= {'LA': 'La.', 'GA': 'Ga.', 'SC': 'S.C.', 'AL': 'Ala.', 'MS': 'Miss.', 'FL': 'Fla.', 'TN': 'Tenn.'} if PP.SYS in ('sou', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl') else {}; AB['TX'] = 'Tex.'
if PP.SYS in ('slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl'): AB |= {'KS': 'Kan.', 'OK': 'Okla.', 'AR': 'Ark.', 'MO': 'Mo.', **({'NE': 'Nebr.', 'IL': 'Ill.', 'CO': 'Colo.', 'IN': 'Ind.'} if PP.SYS in ('mp', 'tp', 'cei') else {})}
AB |= {'MI': 'Mich.', 'IL': 'Ill.', 'MT': 'Mont.', 'ID': 'Idaho', 'AZ': 'Ariz.', 'OK': 'Okla.', 'AR': 'Ark.', 'IA': 'Iowa', 'MN': 'Minn.', 'SD': 'S. Dak.', 'MO': 'Mo.', 'KS': 'Kan.', 'NE': 'Nebr.', 'WI': 'Wis.', 'SIN': 'Sin.'} if PP.SYS in ('slr', 'cgw', 'mstl') else {}
AB |= {'IA': 'Iowa', 'WI': 'Wis.', 'IL': 'Ill.', 'MN': 'Minn.', 'MI': 'Mich.', 'SD': 'S. Dak.', 'ND': 'N. Dak.', 'NE': 'Nebr.', 'WY': 'Wyo.'} if PP.SYS == 'cnw' else {}
AB |= dict(AGU='Ags.', CAM='Camp.', CHP='Chis.', CHH='Chih.', COA='Coah.', COL='Col.', DIF='D.F.', DUR='Dgo.', GUA='Gto.', GRO='Gro.', HID='Hgo.', JAL='Jal.', MEX='Mex.', MIC='Mich.', MOR='Mor.', NAY='Nay.', NLE='N.L.', OAX='Oax.', PUE='Pue.', QUE='Qro.', SLP='S.L.P.', SIN='Sin.', SON='Son.', TAB='Tab.', TAM='Tamps.', TLA='Tlax.', VER='Ver.', ZAC='Zac.', TX='Tex.') if PP.SYS == 'ndm' else {}
AB |= {'NC': 'N.C.', 'PA': 'Pa.', 'NJ': 'N.J.', 'NY': 'N.Y.', 'DE': 'Del.', 'MD': 'Md.', 'VA': 'Va.', 'WV': 'W. Va.', 'DC': 'D.C.', 'OH': 'Ohio', 'IN': 'Ind.', 'IL': 'Ill.', 'MI': 'Mich.', 'KY': 'Ky.', 'MO': 'Mo.'}
ALLC = [(p[0], p[1], p[2]) for v in CITY.values() for p in v if p[2] in AB]
def state(p):
    if PP.SYS == 'cnj': return 'NJ' if p[0] > -75.203 else 'PA'
    if PP.SYS == 'rdg': return 'NJ' if p[0] > -74.83 else 'PA'    # the Delaware
    return min(ALLC, key=lambda c: (c[0] - p[0]) ** 2 * .59 + (c[1] - p[1]) ** 2)[2]
HANDBO = {'Newark': 'DE', 'South Chicago': 'IL', 'Oakley': 'OH', 'Cherry Run': 'WV', 'Hoard': 'WV', 'Parkersburg (6th Street)': 'WV', 'Louisville': 'KY', 'Bellaire': 'OH', 'Briggs': 'OH', 'Ridgeley': 'WV'}
HANDST = {'New York (Penna. Station)': 'NY', 'Louisville (10th and Broadway)': 'KY', 'St. Louis': 'MO', 'Camden': 'NJ', 'Broadway (Camden)': 'NJ', 'Trenton': 'NJ', 'Phillipsburg': 'NJ', 'East St. Louis': 'IL', 'Norwood (Cincinnati)': 'OH', 'Winton Place (Cincinnati)': 'OH'}
HANDST.update({n: 'PA' for n in ('Frankford', 'Frankford Junction', 'Bridesburg', 'Tacony', 'Holmesburg Junction', 'Torresdale', 'Cornwells Heights', 'Bristol', 'Morrisville', 'Andalusia', 'Eddington', 'Croydon', 'Edgely', 'Tullytown', 'Wissinoming', 'North Penn', 'North Philadelphia', 'Philadelphia (30th St.)', 'Philadelphia (Broad St.)', 'Philadelphia (Broad St. Suburban Station)')})
GID = {'Brownsville': 'NYC_BROWNSVILLE_PA', 'Delaware': 'DLW_DELAWARE_N_J', 'New York (Penna. Station)': 'CN_NEW_YORK_PENNSYLVANIA_N_Y', 'Newark': 'PRR_NEWARK_N_J', 'Trenton': 'NH_TRENTON_N_J', 'North Philadelphia': 'NH_NORTH_PHILADELPHIA_PA', 'Philadelphia (30th St.)': 'NH_PHILADELPHIA_30TH_STREET_STATION_PA', 'Philadelphia (Broad St.)': 'NH_PHILADELPHIA_BROAD_STREET_STATION_PA',
       'Wilmington': 'NH_WILMINGTON_DEL', 'Baltimore (Penna. Station)': 'NH_BALTIMORE_PENNSYLVANIA_STATION_MD', 'Washington (Union Station)': 'CN_WASHINGTON_UNION_D_C', 'Fort Wayne': 'WAB_FORT_WAYNE_IN', 'Englewood': 'NYC_ENGLEWOOD_ILL', 'Chicago (Union Station)': 'GN_CHICAGO_IL', 'Broadway (Gary)': 'PRR_GARY_IN',
       'Columbus': 'NYC_COLUMBUS_UNION_STATION_OHIO', 'Dayton': 'NYC_DAYTON_OHIO', 'Indianapolis': 'NYC_INDIANAPOLIS_UNION_STATION_IND', 'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'East St. Louis': 'IC_EAST_ST_LOUIS_RELAY_DEPOT_IL', 'Cincinnati (Union Terminal)': 'NYC_CINCINNATI_UNION_TERMINAL_OHIO',
       'Buffalo (Central Terminal)': 'NYC_BUFFALO_CENTRAL_TERMINAL_N_Y', 'Erie': 'NYC_ERIE_PA', 'Detroit (Fort Street Station)': 'WAB_DETROIT_MI', 'Mackinaw City': 'NYC_MACKINAW_CITY_MICH', 'Sunbury': 'DLW_SUNBURY_PA', 'Northumberland': 'DLW_NORTHUMBERLAND_PA'}
NAMEFIX = {'Newark': 'Newark (Pennsylvania Station)', 'New York (Penna. Station)': 'New York (Pennsylvania Station)', 'Philadelphia (Broad St.)': 'Philadelphia (Broad Street Station)', 'Philadelphia (30th St.)': 'Philadelphia (30th Street Station)', 'Philadelphia (Broad St. Suburban Station)': 'Philadelphia (Suburban Station)',
           'Baltimore (Penna. Station)': 'Baltimore (Pennsylvania Station)', 'Pittsburgh (Penna. Station)': 'Pittsburgh (Pennsylvania Station)', 'Cleveland (Penna. Station)': 'Cleveland (Pennsylvania Station)', 'Newark (Delaware)': 'Newark', 'Newark, O. (Granville)': 'Newark (Granville)', 'Dennison, O. (Uhrichsville)': 'Dennison (Uhrichsville)', 'Trenton (Clinton St.)': 'Trenton',
           'Camden': 'Camden (Federal Street)', 'Washington, Pa. (Main Street)': 'Washington (Main Street)', 'Washington, Pa. (Chestnut Street)': 'Washington (Chestnut Street)', 'Milesburg (to Bellefonte)': 'Milesburg', 'East St. Louis': 'East St. Louis (Relay Depot)'}
if PP.SYS == 'rdg': GID, NAMEFIX = {'Bethlehem': 'LV_BETHLEHEM_PA', 'Jersey City': 'CNJ_COMMUNIPAW_NJ', **{x: 'CNJ_' + x.upper().replace(' ', '_') + '_NJ' for x in ('Elizabeth', 'Plainfield', 'Bound Brook')}}, {'Jersey City': 'Communipaw'}
if PP.SYS == 'cnj':                                               # the New York & Long Branch's stations are the Pennsylvania's on the map too
    _N = {'Laurence Harbor': 'Morgan (Laurence Harbor)', 'Little Silver': 'Little Silver-Oceanport', 'West End - West Long Branch': 'West End-West Long Branch', 'Elberon': 'Elberon-Oakhurst', 'Asbury Park and Ocean Grove': 'Asbury Park-Ocean Grove', 'Avon-by-the-Sea (Neptune City)': 'Avon-by-the-Sea', 'Spring Lake - Spring Lake Heights': 'Spring Lake'}
    _P = json.load(open(os.path.join(H, 'timetables_prr', 'specs.json')))['stations']; NYLB = {}
    for s, v in _P.items():
        n = v['name'].rsplit(', ', 1)[0]
        if s[:4] == 'PRR_' and s[-3:] == '_NJ' and n in ('Perth Amboy', 'South Amboy', 'Matawan', 'Middletown', 'Red Bank', 'Branchport', 'Long Branch', 'Deal', 'Allenhurst', 'North Asbury Park', 'Bradley Beach', 'Belmar', 'Sea Girt', 'Manasquan', 'Point Pleasant', 'Bay Head Junction', 'Hazlet', 'Cliffwood', *_N): NYLB[_N.get(n, n)] = (s, n, tuple(v['p']))
    GID, NAMEFIX = {'Jersey City': 'CNJ_COMMUNIPAW_NJ', 'Allentown': 'RDG_ALLENTOWN_PA', 'Bethlehem (Reading Sta.)': 'LV_BETHLEHEM_PA', **{k: v[0] for k, v in NYLB.items()}}, {'Jersey City': 'Communipaw', 'Bethlehem (Reading Sta.)': 'Bethlehem', 'Fanwood-Scotch Plains': 'Fanwood', 'Roselle-Roselle Park': 'Roselle', **{k: v[1] for k, v in NYLB.items()}}
if PP.SYS == 'bo':                                                # the stations it shares with railways already on the map
    GID = {'Philadelphia (24th and Chestnut)': 'RDG_PHILADELPHIA_24TH_AND_CHESTNUT_STREETS_PA', 'Baltimore (Camden)': 'BNA_BALTIMORE_CAMDEN', 'Washington': 'CN_WASHINGTON_UNION_D_C', 'Pittsburgh (P. & L. E. Station)': 'NYC_PITTSBURGH_PA', 'Braddock (P. & L. E.)': 'NYC_BRADDOCK_PA',
           'Youngstown (P. & L. E.)': 'NYC_YOUNGSTOWN_OHIO', 'Cincinnati': 'NYC_CINCINNATI_UNION_TERMINAL_OHIO', 'Winton Place': 'NYC_WINTON_PLACE_OHIO', 'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'East St. Louis': 'IC_EAST_ST_LOUIS_RELAY_DEPOT_IL', 'Columbus': 'NYC_COLUMBUS_UNION_STATION_OHIO',
           'Cleveland (Union Terminal)': 'NYC_CLEVELAND_UNION_TERMINAL_OHIO', 'Toledo': 'NYC_TOLEDO_OHIO', 'Detroit (Michigan Central Station)': 'NYC_DETROIT_MICH', 'Monroe': 'NYC_MONROE_MICH', 'Indianapolis': 'NYC_INDIANAPOLIS_UNION_STATION_IND', 'Chicago (Grand Central Station)': 'CP_CHICAGO_GRAND_CENTRAL_ILL', 'Akron (Union Station)': 'PRR_AKRON_OH',
           'Louisville': 'IC_LOUISVILLE_KY', 'Dayton': 'NYC_DAYTON_OHIO', 'Buffalo (D. L. & W. Station)': 'PORT_BUFFALO_LACKAWANNA_DEPOT'}
    NAMEFIX = {'New Castle (B. & O.)': 'New Castle (B&O)', 'Charleston (B. & O.)': 'Charleston (B&O)', 'Parkersburg': 'Parkersburg (Ann Street)', 'Pittsburgh (B. & O. Station)': 'Pittsburgh (B. & O. Station)', 'Braddock (B. & O.)': 'Braddock (B. & O. Station)', 'Pittsburgh (P. & L. E. Station)': 'Pittsburgh (P. & L. E. Station)'}
if PP.SYS == 'erie':                                              # stations it shares with railways already on the map
    GID = {'Jersey City': 'ERIE_JERSEY_CITY_N_J', 'Susquehanna Transfer': 'NYSW_SUSQUEHANNA_TRANSFER_N_J', 'Elmira': 'PRR_ELMIRA_NY', 'Buffalo (Lehigh Valley Terminal)': 'CN_BUFFALO_LEHIGH_VALLEY_N_Y', 'Youngstown': 'NYC_YOUNGSTOWN_OHIO', 'Cleveland': 'BO_CLEVELAND_ERIE_STATION_OH',
           'East 93d Street': 'BO_CLEVELAND_93D_STREET_OH', 'Akron': 'PRR_AKRON_OH', 'Marion': 'NYC_MARION_OHIO', 'Englewood': 'WAB_ENGLEWOOD_63D_ST_IL', 'Chicago (Dearborn Station)': 'CN_CHICAGO_DEARBORN_ILL'}
    NAMEFIX = {'Jersey City': 'Pavonia Terminal', 'Cleveland': 'Erie Station, Cleveland', 'East 93d Street': '93d Street, Cleveland', 'East 55th Street': '55th Street, Cleveland', 'Hohokus': 'Ho-Ho-Kus', 'Youngstown': 'Youngstown', 'Buffalo (Lehigh Valley Terminal)': 'Buffalo', 'Portage-Letchworth Park': 'Portage'}
if PP.SYS in ('nw', 'nkp', 'atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl'):                                       # the newer railways keep their own in lines.json: _gid (shared stations), _names, _st (a station's state)
    _X = json.load(open(os.path.join(H, 'timetables_' + PP.SYS, 'lines.json'))); GID, NAMEFIX, HANDX = _X.get('_gid', {}), _X.get('_names', {}), _X.get('_st', {})
def station(b, n):
    if (b, n) in STN: return STN[b, n]
    here = next(((p, a) for p, a, x in pos.get(n, []) if x == b), None)
    if here is None:                                              # a station left out of the base's own miles (another terminal): its known point
        p = PT.get(n)
        if p is None: return None
        here = (p, True)
    for s, I in INFO.items():
        if I['raw'] == n and km(I['p'], here[0]) < 6: STN[b, n] = s; return s
    if n in PT and km(PT[n], here[0]) < 6: here = (PT[n], True)
    else:
        best = max(((len(PL[x]), p) for p, a, x in pos.get(n, []) if km(p, here[0]) < 6), default=(0, None))[1]
        if best: here = (best, True)
    st = HANDST.get(n) if PP.SYS == 'prr' and n in HANDST and not (n == 'Frankford' and here[0][1] < 39) and not (n == 'Trenton' and km(here[0], PT['Trenton']) > 6) else None
    if PP.SYS in ('nw', 'nkp', 'atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl'): ok = set(ED[b]['states'].split()); st = HANDX.get(n) or ([*ok][0] if len(ok) == 1 else None) or min((c for c in ALLC if c[2] in ok), key=lambda c: (c[0] - here[0][0]) ** 2 * .59 + (c[1] - here[0][1]) ** 2)[2]
    if PP.SYS in ('bo', 'erie'):                                  # only the states the table runs through; the Ohio River lines by the bank
        ok = set(ED[b]['states'].split()); st = (HANDBO if PP.SYS == 'bo' else {'Sharon': 'PA', 'Sparrowbush': 'NY', 'Mill Rift': 'PA', 'Shohola': 'PA', 'Pond Eddy': 'PA', 'Westcolang Park': 'PA', 'Skinners': 'NY', 'Cochecton': 'NY', 'Lordville': 'NY', 'Gulf Summit': 'NY', 'Sparkill': 'NY', 'Pearl River': 'NY', 'Northvale': 'NJ'}).get(n) or min((c for c in ALLC if not ok or c[2] in ok), key=lambda c: (c[0] - here[0][0]) ** 2 * .59 + (c[1] - here[0][1]) ** 2)[2]
    st = st or state(here[0]); nm = NAMEFIX.get(n, n); nm = re.sub(r', (Pa|O|Ohio|Ind|Ill|Mich|W\. Va|Md|Del|N\. Y)\.?$', '', nm)
    near_pt = n in PT and km(PT[n], here[0]) < 6
    if n == 'Trenton (Clinton St.)': s = 'NH_TRENTON_N_J'
    elif n in GID and (near_pt or PP.SYS in ('cnj', 'bo', 'erie', 'nw', 'nkp', 'atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl') or n in ('East St. Louis', 'Delaware')): s = GID[n]
    elif n == 'Broadway (Gary)': s = 'PRR_GARY_IN'
    else: s = ('RDG_' if PP.SYS == 'rdg' else 'CNJ_' if PP.SYS == 'cnj' else 'BO_' if PP.SYS == 'bo' else 'ERIE_' if PP.SYS == 'erie' else 'KCMO_' if st in ('CH', 'SI') else PP.SYS.upper() + '_' if PP.SYS in ('nw', 'nkp', 'atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl') else 'LIRR_' if b[0] == 'l' else 'PRR_') + re.sub(r'\W+', '_', nm.replace("'", '').upper()).strip('_') + '_' + st
    node = NODES[TREE.query(fwd(*here[0]))[1]]
    if s in INFO and km(INFO[s]['p'], here[0]) > 6: s += '_2'
    if s not in INFO: INFO[s] = dict(raw=n, name=nm + ', ' + AB[st], p=tuple(round(x, 6) for x in inv(*node)), node=node)
    STN[b, n] = s; return s
_D = {}
def dist(a, b):
    if a == b: return 0.0
    k = (a, b) if a < b else (b, a)
    if k not in _D:
        p = path(INFO[k[0]]['node'], INFO[k[1]]['node']); _D[k] = (LineString(p).length / MI if len(p) > 1 else 0.0) if p else 9999.0
    return _D[k]
# ------------------------------------------------ the columns
C = []
FIX = {('t102e', '550', 'York'): -10, ('t038n', '720', 'South Amboy'): 5, ('t073n', '162', 'Otter Point'): -1}      # printed York 6.22, Hellam 6.26 a.m. (7 miles): 6.12 taken; Table 38 has 720 at South Amboy 3 minutes after Matawan (5 miles): 5 more; 162 Otter Point - Perryman 3.5 miles in 2 minutes: 3
for k, t in T.items():
    if k[0] == 'l': continue                                       # the Long Island: tools/lirr_lines.py
    aux = k in AUX
    for i, num in enumerate(t['cols']):
        if k in ('t020s', 't020n') and num not in ONLY20: continue
        calls = []; miles = {}
        aux = k in AUX or (k in FILL and (num in NOFILL if FILL[k] is None else num not in FILL[k]))
        idx = [j for j, r in enumerate(t['rows']) if isinstance(r['cells'][i], tuple)]
        if not idx: continue
        nb = base_of.get(k, ['aux'])
        if len(nb) > 1:                                             # a table with two routes: the base that has the most of the column's stations
            names = [strip(t['rows'][j]['st']) for j in idx]; nb = [max(nb, key=lambda b: (sum(n in {x[0] for x in PL.get(b, [])} for n in names), -nb.index(b)))]
        b = nb[0]
        for j in range(idx[0], idx[-1] + 1):
            r = t['rows'][j]; c = r['cells'][i]; n = strip(r['st'])
            if c is None or (not aux and k in ONLY and n not in ONLY[k]): continue
            if k[:4] == 't107' and n == 'Huntingdon': continue             # Huntingdon - Mt. Dallas is the Huntingdon & Broad Top Mountain's (shortlines_build), joined in real_ends.py
            if aux: s = n
            else:
                s = station(b, n)
                if s is None:
                    if isinstance(c, tuple) and 'Liberty Street' not in n and 'Chambers Street' not in n and k not in ('t020s', 't020n', 't024n', 't024s') and 'Wharf' not in n and num not in ('912', '913') and num[:2] != '10': print('no place', k, num, n)
                    continue
                if c == '-' and (n in ED[b].get('drop', ()) or (b, n) in SKIPSTN): continue
            if (k, num, n) in FIX and isinstance(c, tuple): c = (c[0], c[1] + FIX[k, num, n], c[2] + FIX[k, num, n])
            if isinstance(c, tuple): x = dict(s=s, a=c[2], d=c[2], sg=c[0], lv=r['st'].endswith(' lv'), ar=r['st'].endswith(' ar'), m=r['mile'])
            else: x = dict(s=s, a=None, d=None, sg='', m=r['mile'])
            if calls and calls[-1]['s'] == s:
                q = calls[-1]
                if x['a'] is not None: q.update(a=x['a'] if q['a'] is None else min(q['a'], x['a']), d=x['d'] if q['d'] is None else max(q['d'], x['d']), sg=q['sg'] or x['sg'])
                continue
            calls.append(x)
        if sum(x['a'] is not None for x in calls) < 2: continue
        z0 = next(x['a'] for x in calls if x['a'] is not None) // 1440      # printed in Central time after 11 p.m. (Mountain 10, Pacific 9): already the next day on the Eastern clock the CSVs keep, so its days move on by one (V514)
        C.append(dict(t=k, b=b, col=num, num=num, days=frozenset((d + z0) % 7 for d in dset(t['days'][i])), calls=calls, aux=aux, name=t['names'].get(num, ''), ends=[station(b, strip(t['rows'][j]['st'])) for j in (0, -1)] if PP.SYS == 'bo' else None))
# ------------------------------------------------ the same number meeting at a station: one train
by = collections.defaultdict(list)
if PP.SYS == 'acl': UNLINK = {k for k in T if k[:2] in ('t5', 't6')}      # the short lines' own numbers
if PP.SYS == 'mkt': UNLINK = {f't{n}' for n in ('72s', '72n', '80s', '80n', '81s', '81n', '82e', '82w', '83s', '83n')}
if PP.SYS == 'mp': UNLINK = {k for k in T if k[:3] in ('t33', 't36', 't46', 't48', 't20') or k[:4] == 't201'}
if PP.SYS == 'slsf': UNLINK = {'t60w', 't60e'}
if PP.SYS == 'cga': UNLINK = {k for k in T if k[:2] in ('t6', 't7')}
if PP.SYS == 'gmo': UNLINK = {'t60s', 't60n'}
if PP.SYS == 'sal': UNLINK = {k for k in T if k[:2] == 't6' or k[:3] == 't70'}
for c in C: by[(c['num'] + '|' + c['t'] if c['t'] in UNLINK else c['num'] if PP.SYS != 'prr' else c['num'].split('-')[0]) if not c['aux'] else c['num'].split('-')[0]].append(c)
LOG0 = []
def meet(x, y):
    """shift in minutes (whole days) that puts y on x's clock, if they meet"""
    A = {}
    for c in x['calls']:
        if c['a'] is not None: A.setdefault(c['s'], c)
    best = None
    for c in y['calls']:
        if c['a'] is None or c['s'] not in A: continue
        q = A[c['s']]
        for sh in (-1440, 0, 1440):
            e = min(abs(c['a'] + sh - q['d']), abs(c['d'] + sh - q['a']), abs(c['a'] + sh - q['a']))
            if e <= (95 if PP.SYS == 'bo' else 270 if PP.SYS == 'ln' else 125 if PP.SYS == 'acl' else 75) and (best is None or e < best[0]): best = (e, sh)      # the L. & N.'s Nos. 21 - 24 wait up to 4 h 15 at Corbin, No. 7 nearly three hours at Nashville
    if best is None and PP.SYS == 'bo':                            # neither prints a time at the station where one table ends and the other begins (Nos. 1, 5 at Cumberland): the clock and the miles over it
        for p, q, w in ((x, y, 1), (y, x, -1)):
            i = max(k for k, c in enumerate(p['calls']) if c['a'] is not None); j = min(k for k, c in enumerate(q['calls']) if c['a'] is not None); u, v = p['calls'][i], q['calls'][j]
            J = p['ends'][1]
            if J is None or J != q['ends'][0]: continue
            g = (v['a'] - u['d']) % 1440; D = dist(u['s'], v['s'])
            if D * 60 / 68 <= g <= D * 60 / 22 + 15: best = (0, u['d'] + g - v['a'] if w == 1 else v['a'] - g - u['d']); p['calls'].append(dict(s=J, a=None, d=None, sg='', m=None)) if p['calls'][-1]['s'] != J else 0; q['calls'].insert(0, dict(s=J, a=None, d=None, sg='', m=None)) if q['calls'][0]['s'] != J else 0; LOG0.append(f"{x['num'] if 'num' in x else ''} joined over {D:.0f} mi in {g} min: {u['s']} - {v['s']}"); break
    return best
TR = []; names = {}
def split_name(nm, prsl=False):
    """a heading as transcribed -> (the train's name, the remark after it): only the name is a name (24 Dec 2026: 'from No. 47 ...' and 'psi: bus ...' stood as train names on the page). prsl: a name or remark
    of a Pennsylvania train of the same number is not the Seashore Lines train's"""
    nm = nm.replace('"', "'").strip()
    if prsl and re.search(r'Wind|No\. |except|daily', nm): return '', ''
    m = re.match(r'(from |to |psi: |\d)', nm)
    if m: name, rem = '', re.sub(r'^psi: ', '', nm)
    else:
        q = re.search(r'; | \((?=from |to )', nm); name, rem = (nm[:q.start()], nm[q.end():].rstrip(')') if '(' in q.group() else nm[q.end():]) if q else (nm, '')
    rem = re.sub(r' \(New Castle row left out\)', '', rem).strip()
    rem = re.sub(r' \(double dagger[^)]*\)', '', rem)
    return name.strip(), (rem[0].upper() + rem[1:].rstrip('.') + '.') if rem else ''
DIFF13 = []
for num, cs in by.items():
    det = [c for c in cs if not c['aux']]; left = list(range(len(det)))
    for c in [c for c in cs if c['aux'] and c['name'] and not c['t'].startswith('t284')]: names.setdefault(num, c['name'])
    while left:
        grp = [(left.pop(0), 0)]; k = 0
        while k < len(grp):
            i, sh = grp[k]; k += 1
            for j in list(left):
                if det[i]['t'] == det[j]['t'] or any(det[g]['t'] == det[j]['t'] for g, _ in grp): continue
                m = meet(det[i], det[j])
                if m: grp.append((j, sh + m[1])); left.remove(j)
        t0 = min(next(c['a'] for c in det[i]['calls'] if c['a'] is not None) + sh for i, sh in grp); base = (t0 // 1440) * 1440
        TR.append(dict(num=num.split('|')[0], parts=[(det[i], sh - base) for i, sh in grp]))
for tr in TR:                                                     # Tables 13 and 19 only fill in: where a detailed table has the train at the station, its time stands
    for c, sh in tr['parts']:
        if c['t'] not in FILL: continue
        for x in c['calls']:
            ys = [(y, so) for o, so in tr['parts'] if o['t'] not in FILL for y in o['calls'] if x['a'] is not None and y['a'] is not None and y['s'] == x['s']]
            if ys:
                e = min(abs((p - y[q] + 720) % 1440 - 720) for y, _ in ys for p in (x['a'], x['d']) for q in 'ad')
                if e: DIFF13.append((tr['num'], c['t'], x['s'], f"{x['a'] % 1440 // 60}.{x['a'] % 60:02}", '/'.join(f"{y['a'] % 1440 // 60}.{y['a'] % 60:02}" for y, _ in ys)))
                if x['s'].startswith('NH_PHILADELPHIA'): x['a'] = x['d'] = None
                else: x['a'], x['d'] = min(y['a'] + so - sh for y, so in ys), max(y['d'] + so - sh for y, so in ys)
    tr['parts'] = [(c, sh) for c, sh in tr['parts'] if any(x['a'] is not None for x in c['calls'])]
def segs(tr): return sorted(tr['parts'], key=lambda p: next(c['a'] for c in p[0]['calls'] if c['a'] is not None) + p[1])
def plen(X): return sum(dist(a['s'], b['s']) for a, b in zip(X, X[1:]))
def join(parts, log, extra):
    """one list of calls from the parts in time order; a part that goes another way after (or comes another way before) the stations they share: that piece to extra, a train of its own"""
    M = []
    for c, sh in parts:
        L = [dict(x, a=None if x['a'] is None else x['a'] + sh, d=None if x['d'] is None else x['d'] + sh) for x in c['calls']]
        if not M: M = [dict(x, b=c['b']) for x in L]; continue
        at = {x['s']: i for i, x in enumerate(M)}; com = [i for i, x in enumerate(L) if x['s'] in at]
        if not com: log.append('no common station'); continue
        ia, il = at[L[com[-1]]['s']], com[-1]; tm, tl = M[ia:], L[il:]
        if any(x['a'] is not None for x in tm[1:]) and any(x['a'] is not None for x in tl[1:]):
            z = sorted([x for x in tm + tl[1:] if x['a'] is not None], key=lambda x: x['a'])
            if plen(z) > 1.3 * max(plen(tm), plen(tl)) + 6: extra.append([dict(x, b=c['b']) for x in tl]); log.append(f"divides at {L[il]['s']}"); L = L[:il] + [dict(L[il], a=None, d=None)]
        ia, il = at[L[com[0]]['s']], com[0]; tm, tl = M[:ia + 1], L[:il + 1]
        if any(x['a'] is not None for x in tm[:-1]) and any(x['a'] is not None for x in tl[:-1]):
            z = sorted([x for x in tm + tl[:-1] if x['a'] is not None], key=lambda x: x['a'])
            if plen(z) > 1.3 * max(plen(tm), plen(tl)) + 6: extra.append([dict(x, b=c['b']) for x in tl]); log.append(f"joins at {L[il]['s']}"); L = [dict(L[il], a=None, d=None)] + L[il + 1:]
        com = [i for i, x in enumerate(L) if x['s'] in at]
        out = []; last = 0
        # walk: the stations of L between two common ones go between them in M (by time)
        i0 = com[0]; out = M[:at[L[i0]['s']]]; pre = L[:i0]
        if pre and (not out): out = [dict(x, b=c['b']) for x in pre]
        elif pre:                                                    # both have something before the first common station: by the clock
            tm = [x for x in pre if x['a'] is not None]
            if tm:
                A = [x for x in out]; ks = []
                for x in pre:
                    if x['a'] is None: continue
                    k = next((k for k, y in enumerate(A) if y['a'] is not None and y['a'] > x['a']), len(A)); A.insert(k, dict(x, b=c['b']))
                out = A
        mi = at[L[i0]['s']]; li = i0
        while True:
            q, x = dict(M[mi]), L[li]
            if x['a'] is not None: q.update(a=x['a'] if q['a'] is None else min(q['a'], x['a']), d=x['d'] if q['d'] is None else max(q['d'], x['d']), sg=q['sg'] or x['sg'])
            out.append(q)
            nx_ = next((i for i in com if i > li and at[L[i]['s']] > mi), None)
            e1 = M[mi + 1:at[L[nx_]['s']]] if nx_ is not None else M[mi + 1:]; e2 = L[li + 1:nx_] if nx_ is not None else L[li + 1:]
            if e1 and e2:                                             # detail in both: the one with more timed calls, the other's timed calls by the clock
                p, r = (e1, e2) if sum(x['a'] is not None for x in e1) >= sum(x['a'] is not None for x in e2) else (e2, e1); p = [dict(x, b=x.get('b', c['b'])) for x in p]
                for x in r:
                    if x['a'] is None: continue
                    k = next((k for k, y in enumerate(p) if y['a'] is not None and y['a'] > x['a']), len(p)); p.insert(k, dict(x, b=x.get('b', c['b'])))
                out += p
            else: out += [dict(x, b=x.get('b', c['b'])) for x in (e1 or e2)]
            if nx_ is None: break
            mi, li = at[L[nx_]['s']], nx_
        M = out
    prev = None
    for x in M:
        if x['a'] is None: continue
        if prev is not None and x['a'] < prev[1]: log.append(f"time back at {x['s']} {PP.load and x['a'] % 1440} after {prev[0]}")
        prev = (x['s'], x['d'])
    return M
RUN = []; LOG = []
for tr in TR:
    ps = segs(tr); ds = {}
    for c, sh in ps:
        s1 = next(x['a'] for x in c['calls'] if x['a'] is not None) + sh; off = s1 // 1440      # days after the train's own start
        ds[c['t']] = (c['days'], frozenset((d - off) % 7 for d in c['days']), off)
    sets = {v[0] for v in ds.values()}; alt = {v[1] for v in ds.values()}
    if len(sets) == 1: day = {t: v[0] for t, v in ds.items()}
    elif len(alt) == 1: day = {t: v[1] for t, v in ds.items()}
    elif tr['num'] == '161': day = {t: frozenset((0, 6)) for t in ds}
    else:
        day = {t: v[0] if len(v[0]) == 7 or not v[2] else v[1] for t, v in ds.items()}
        LOG.append(f"{tr['num']}: days differ " + '; '.join(f"{t} {''.join(str(d + 1) for d in sorted(v[0]))}{'+' + str(v[2]) if v[2] else ''}" for t, v in ds.items()))
    var = collections.defaultdict(set)
    for d in range(7):
        act = tuple(c['t'] for c, _ in ps if d in day[c['t']])
        if act: var[act].add(d)
    for act, dd in var.items():
        lg = []; EX = []; M = join([(c, sh) for c, sh in ps if c['t'] in act], lg, EX)
        while M and M[0]['a'] is None: M.pop(0)
        while M and M[-1]['a'] is None: M.pop()
        for l in lg: LOG.append(f"{tr['num']} ({' '.join(act)}): {l}")
        nm = next((c['name'] for c, _ in ps if c['name']), '') or names.get(tr['num'], '')
        RUN.append(dict(num=tr['num'], days=dd, M=M, name=nm, tabs=act, bases=[c['b'] for c, _ in ps if c['t'] in act]))
        for X in EX:
            while X and X[0]['a'] is None: X.pop(0)
            while X and X[-1]['a'] is None: X.pop()
            if sum(x['a'] is not None for x in X) > 1: RUN.append(dict(num=tr['num'], days=dd, M=X, name=nm, tabs=act, bases=sorted({x['b'] for x in X})))


# the New York - Atlantic City trains: Table 33 as far as Burlington, the Seashore Lines' Table 2 from Haddonfield: one train
for a in list(RUN):
    for b in list(RUN):
        if a is b or a not in RUN or b not in RUN or a['num'] != b['num'] or a['days'] != b['days'] or not re.match(r'10\d\d$', a['num']): continue
        x, y = a['M'][-1], b['M'][0]
        if {x['s'], y['s']} == {'PRR_BURLINGTON_NJ', 'PRR_HADDONFIELD_NJ'} and 0 < y['a'] - x['d'] < 60:
            a['M'] += b['M']; a['bases'] = a['bases'] + b['bases']; a['tabs'] += b['tabs']; a['name'] = a['name'] or b['name']; RUN.remove(b); LOG.append(f"{a['num']}: Burlington - Haddonfield joined, {dist(x['s'], y['s']):.1f} mi in {y['a'] - x['d']} min")
# ------------------------------------------------ 30th Street has two levels (Brendan, 22 Dec 2026): a train that calls at Broad Street or Suburban Station uses the upper one
LOW30 = 'NH_PHILADELPHIA_30TH_STREET_STATION_PA'; UP30 = LOW30 + '~U'
if LOW30 in INFO:
    _n = NODES[TREE.query(fwd(-75.1802, 39.9564))[1]]; INFO[UP30] = dict(INFO[LOW30], node=_n, p=tuple(round(x, 6) for x in inv(*_n)))
    _C = {s for (b, n), s in STN.items() if n in ('Philadelphia (Broad St.)', 'Philadelphia (Broad St. Suburban Station)')}
    for r in RUN:
        if any(x['s'] in _C for x in r['M']):
            for x in r['M']:
                if x['s'] == LOW30: x['s'] = UP30
# ------------------------------------------------ passed places that are off the train's way (Penna. Station for a train into Exchange Place), and Chestnut Hill trains at North Philadelphia, on their own platforms round the curve
_NP = 'NH_NORTH_PHILADELPHIA_PA'
if _NP in INFO:
    _n = NODES[TREE.query(fwd(-75.1564, 39.9983))[1]]; INFO[_NP + '~U'] = dict(INFO[_NP], node=_n, p=tuple(round(x, 6) for x in inv(*_n)))
for r in RUN:
    i = 1
    while i < len(r['M']) - 1:
        a, b, c = r['M'][i - 1:i + 2]
        if b['a'] is None and b['s'] != 'CBQ_PLATTSMOUTH_NE' and dist(a['s'], b['s']) + dist(b['s'], c['s']) - dist(a['s'], c['s']) > 3: r['M'].pop(i); LOG.append(f"{r['num']}: passes {b['s']} no more, off its way")
        else: i += 1
    if any(x['s'] == 'PRR_WESTMORELAND_PA' for x in r['M']):
        for x in r['M']:
            if x['s'] == _NP: x['s'] = _NP + '~U'
# ------------------------------------------------ lines
SUB = {'022p', '023', '026m', '026p', '069', '071', '077', '094', '095'}          # electric suburban tables: motor trains
ELEC = {'020', '022p', '022', '022j', '023', '026m', '026p', '034', '069', '071', '073', '075', '076', '077', '093', '094', '095'}
_MV = [next((s for s, I in INFO.items() if I['raw'] == n and s.endswith('_NJ')), None) for n in ('Camden', 'Millville')]
def motor(r):
    if set(r['bases']) <= {'p8', 'p9'} and all(_MV):              # Camden - Glassboro - Millville: electric until 1949 (Brendan, 22 Dec 2026)
        return all(dist(_MV[0], x['s']) + dist(x['s'], _MV[1]) < dist(*_MV) + 1.2 for x in r['M'] if x['a'] is not None)
    b = set(r['bases']); n = r['num']
    if not b <= ELEC: return False
    if '034' in b: return True                                      # by Jamesburg, wired throughout (Brendan, 23 Dec 2026); 805, 812, 822, 832, 835 go on to Long Branch behind steam (Table 39)
    if b & SUB: return not r['name']
    if '075' in b: return re.fullmatch(r'9\d\d', n) is not None
    if b == {'093'}: return n in ('605', '609', '617', '619', '621', '610', '618', '622')
    k = [x for x in r['M'] if x['a'] is not None]
    if b == {'076'} or b == {'022'} or b == {'022j'}: return not r['name'] and len(k) >= 9
    return False
def road(r):
    if any(b[0] == 'p' for b in r['bases']): return 'prsl'          # the New York - Atlantic City trains too: the railway they go on to
    return ROAD.get(r['num'], 'prr') if set(r['bases']) & {'020', '022', '073'} else 'prr'
def lays(M, S):
    """S (station ids in order) laid on M: the indices in M, or None. Neighbours in S must be as far apart on M as by their own shortest track"""
    out = []; i = 0
    for k, s in enumerate(S):
        best = None
        for j in range(i, len(M['s'])):
            if M['s'][j] == s:
                if k and abs((M['c'][j] - M['c'][out[-1]]) - dist(S[k - 1], s)) > .35: continue
                best = j; break
        if best is None: return None
        out.append(best); i = best + 1
    return out
def grow(M, S):
    """M with S's stations added (between, or beyond an end), or None when S goes another way"""
    m = list(M['s']); pos = [m.index(s) if s in m else None for s in S]; kn = [p for p in pos if p is not None]
    if len(kn) < 2 or kn != sorted(kn) or len(set(m)) != len(m) or len(set(S)) != len(S): return None
    first, last = next(i for i, p in enumerate(pos) if p is not None), max(i for i, p in enumerate(pos) if p is not None)
    if first and pos[first] != 0: return None
    if last < len(S) - 1 and pos[last] != len(m) - 1: return None
    out = m[:]
    for k in range(first + 1, last):
        if pos[k] is not None: continue
        a = S[k - 1]; i = out.index(a); nxt = next(S[j] for j in range(k + 1, last + 1) if pos[j] is not None); e = out.index(nxt); s = S[k]; ok = False
        while i < e:
            x, y = out[i], out[i + 1]
            if dist(x, s) + dist(s, y) <= dist(x, y) + .3: out.insert(i + 1, s); ok = True; break
            i += 1
        if not ok: return None
    if first: out = list(S[:first]) + out
    if last < len(S) - 1: out = out + list(S[last + 1:])
    c = [0.0]
    for a, b in zip(out, out[1:]): c.append(c[-1] + dist(a, b))
    N = dict(s=out, c=c)
    return N if lays(N, S) else None
def build_lines(runs):
    L = []
    for r in sorted(runs, key=lambda r: -len(r['M'])):
        S = [x['s'] for x in r['M']]; done = False; rd = road(r)
        for step in (0, 1):
            for l in L:
                if l['road'] != rd: continue
                for Q, dr in ((S, 'down'), (S[::-1], 'up')):
                    if step == 0:
                        ix = lays(l, Q)
                        if ix is None: continue
                    else:
                        N = grow(l, Q)
                        if N is None or any(lays(N, q if d == 'down' else q[::-1]) is None for q, d in l['had']): continue
                        l['s'], l['c'] = N['s'], N['c']
                    l['had'].append((S, dr)); l['runs'].append((r, dr)); done = True; break
                if done: break
            if done: break
        if not done:
            c = [0.0]
            for a, b in zip(S, S[1:]): c.append(c[-1] + dist(a, b))
            L.append(dict(road=rd, s=S, c=c, had=[(S, 'down')], runs=[(r, 'down')]))
    return L
# printed miles between neighbours, where one table has both
PM = {}
for b, R in PL.items():
    for (n1, m1, *_), (n2, m2, *_) in ((x, y) for i, x in enumerate(R) for y in R[i + 1:i + 40]):
        a, c = STN.get((b, n1)), STN.get((b, n2))
        if a and c and a != c: PM.setdefault((a, c), abs(m2 - m1)); PM.setdefault((c, a), abs(m2 - m1))
for (a, c), v in list(PM.items()):
    if LOW30 in (a, c): PM.setdefault((UP30 if a == LOW30 else a, UP30 if c == LOW30 else c), v)
for (a, c), v in list(PM.items()):
    if 'NH_NORTH_PHILADELPHIA_PA' in (a, c): PM.setdefault(tuple(q + '~U' if q == 'NH_NORTH_PHILADELPHIA_PA' else q for q in (a, c)), v)
BIG = (set(PT) - {'Bowie', 'Woodbine Junction', 'Allen Lane', 'Monmouth Junction', 'Frankford Junction', 'Philadelphia (Broad St. Suburban Station)', 'Princeton Junction', 'Trenton (Clinton St.)', 'Broadway (Camden)', 'Broadway (Gary)', 'Northumberland'}) | set('''Haddonfield Hammonton Newfield Vineland Woodbury Pottstown Phoenixville Norristown_(Bridgeport) Coatesville Downingtown Carlisle Chambersburg Hanover Montandon Lock_Haven Renovo Kane Warren Corry Olean Titusville Mayville_(Chautauqua_Lake)
    Canton Youngstown Akron Ravenna Mansfield Lima Massillon Orrville Mt._Vernon Steubenville Coshocton Newark,_O._(Granville) Xenia Richmond Terre_Haute Effingham Vandalia Logansport Marion Kokomo Anderson Hamilton Seymour Columbus,_Ind. Grand_Rapids Petoskey Reed_City Sturgis Bradford Piqua Kittanning Freeport
    Monongahela Dover Elkton Aberdeen Havre_de_Grace Pocomoke Exmore Easton Snow_Hill Newark_(Delaware) Freeport Rochester Beaver_Falls Greencastle Elmira Watkins_Glen Penn_Yan Bellefonte Lewisburg Milesburg Ocean_City_(10th_Street) Tuckahoe Winslow_Junction Glassboro'''.split())
BIG = {b.replace('_', ' ') for b in BIG}
def cell(x):
    f = lambda v: f"{(v % 1440 // 60 - 1) % 12 + 1}.{v % 60:02d}{'p' if v % 1440 >= 720 else 'a'}"
    if x['a'] is None: return '-'
    sg = 'f' if x['sg'] == 'f' else ''
    return f"{sg}{f(x['a'])}" if x['a'] == x['d'] else f"ar {f(x['a'])} / lv {f(x['d'])}"
def write(L, d='timetables_prr', pfx='prr'):
    spec = []; used = set()
    for f in glob.glob(os.path.join(H, d, pfx + '_[0-9]*.csv')): os.remove(f)
    KF = os.path.join(H, d, 'keys.json'); KEYS = json.load(open(KF)) if os.path.exists(KF) else {}         # a line keeps its number from run to run (doubles.py and electrified.py name some)
    for k, l in enumerate(L, 1):
        sig = f"{pfx} {l['runs'][0][0]['num']} {l['s'][0]} {l['s'][-1]}"
        if sig not in KEYS: KEYS[sig] = max([v for q, v in KEYS.items() if q.startswith(pfx + ' ')], default=0) + 1
        k = KEYS[sig]; key = f"{pfx}_{k:03d}"; st = l['s']; cols = []; seen = collections.Counter(); at = {}
        for j, (r, dr) in enumerate(l['runs']):
            num = r['num']; seen[num] += 1; un = num.endswith('x'); col = num if un else f"c{j}"
            ix = lays(l, [x['s'] for x in r['M']][::1 if dr == 'down' else -1]); MM = r['M'][::1 if dr == 'down' else -1]
            for i, x in zip(ix, MM):
                if x['a'] is not None: at[i, col] = cell(x)
            cols.append((col, r, dr, un))
        used_rows = [i for i in range(len(st)) if any((i, c[0]) in at for c in cols)]
        # a station the trains pass is kept where the shortest track between their calls is another way than the train's own (Brendan, 22 Dec 2026: the expresses keep to the main line)
        k0 = 0
        while k0 < len(used_rows) - 1:
            i, j = used_rows[k0], used_rows[k0 + 1]
            if j - i > 1 and abs(l['c'][j] - l['c'][i] - dist(st[i], st[j])) > .1:
                m = max(range(i + 1, j), key=lambda m: min(m - i, j - m)); used_rows.insert(k0 + 1, m); continue
            k0 += 1
        mile = [0.0]
        for a, b in zip(used_rows, used_rows[1:]):
            t = l['c'][b] - l['c'][a]; p = PM.get((st[a], st[b])); mile.append(mile[-1] + (p if p is not None and abs(p - t) < max(2.5, .15 * t) else t))
        head = [f"# {'Reading' if d == 'timetables_rdg' else 'Jersey Central' if d == 'timetables_cnj' else 'Baltimore & Ohio' if d == 'timetables_bo' else 'Erie' if d == 'timetables_erie' else 'Norfolk & Western' if d == 'timetables_nw' else 'Nickel Plate' if d == 'timetables_nkp' else 'Santa Fe' if d == 'timetables_atsf' else 'Rock Island' if d == 'timetables_ri' else 'Chesapeake & Ohio' if d == 'timetables_co' else 'Pennsylvania'} Railroad, Official Guide, May 1948: line {k} of tools/{d.split('_')[1]}_lines.py (the notes are with the transcriptions, {d}/src). EASTERN STANDARD TIME throughout (Central an hour added)."]
        for col, r, dr, un in cols:
            dd = 'daily' if len(r['days']) == 7 else 'ex Sun' if r['days'] == set(range(6)) else ','.join(DAYS[x] for x in sorted(r['days']))
            nm, rm = split_name(r['name'], pfx == 'prsl'); head.append(f'#train col={col} num={"" if un else re.sub(r"^M(?=\d)", "", r["num"])} dir={dr} days="{dd}" kind={"motor" if motor(r) else "mixed" if r["num"][0] == "M" else "passenger"}' + (f' name="{nm}"' if nm else '') + (f' note="{rm}"' if rm else ''))
        with open(os.path.join(H, d, key + '.csv'), 'w', newline='') as fh:
            fh.write('\n'.join(head) + '\n'); w = csv.writer(fh, lineterminator='\n'); w.writerow(['mile', 'station', 'principal', 'tz'] + [c[0] for c in cols])
            for i, m in zip(used_rows, mile): w.writerow([round(m, 1), INFO[st[i]]['name'] + '|' + st[i], int(INFO[st[i]]['raw'] in BIG or i in (used_rows[0], used_rows[-1])), 'E'] + [at.get((i, c[0]), '') for c in cols])
        e = [re.sub(r', [^,]*$', '', INFO[st[i]]['name']) for i in (used_rows[0], used_rows[-1])]
        spec.append(dict(key=key, road=l['road'], ends=e, src=sorted({b for r, _ in l['runs'] for b in r['bases']}), n=len(cols)))
    json.dump(KEYS, open(KF, 'w'), indent=0)
    return spec
def ferry():
    """the boats Philadelphia (Market Street Wharf) - Camden: one a sailing time, on every day any of its trains runs"""
    B = {}
    for k, t in T.items():
        if k[0] == 'l': continue
        for i, num in enumerate(t['cols']):
            c = {strip(r['st']): r['cells'][i] for r in t['rows'] if isinstance(r['cells'][i], tuple)}; w, f = c.get('Philadelphia (Market Street Wharf)'), c.get('Camden')
            if not w or not f: continue
            d = 0 if w[2] < f[2] else 1
            if abs(w[2] - f[2]) > 20: print('ferry?', k, num); continue
            q = B.setdefault((d, w[1] % 1440), [f[1] % 1440, set(), []]); q[1] |= dset(t['days'][i]); q[2].append(num)
    json.dump([[d, w, f, ''.join('1' if x in s_ else '0' for x in range(7)), sorted(set(n))] for (d, w), (f, s_, n) in sorted(B.items())], open(os.path.join(H, 'timetables_prr', 'ferry.json'), 'w'), separators=(',', ':'))
    print(len(B), 'ferry sailings')
if __name__ == '__main__':
    for d in DIFF13: print('  Table 13 / 19 differs:', *d)
    ferry()
    print(len(C), 'columns;', len(TR), 'trains;', len(RUN), 'runs with their days;', len(INFO), 'stations'); print('\n'.join(LOG))
    got = {r['num'] for r in RUN}
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01))) for a, b in zip(k, k[1:]) if dist(a['s'], b['s']) > 3 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 82]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    if V:
        for s_, I in INFO.items():
            if any(km(p, q) > 6 for p, *_ in pos[I['raw']] for q, *_ in pos[I['raw']]): print('  two places:', I['raw'], s_, I['p'])
        for r in RUN:
            k = [x['s'] for x in r['M']]
            for a, b in zip(k, k[1:]):
                if (a, b) in PM and dist(a, b) > PM[a, b] * 1.25 + 2: print('  far:', r['num'], a, b, round(dist(a, b), 1), PM[a, b])
    print('condensed only:', ' '.join(sorted({c['num'] for c in C if c['aux'] and c['num'].split('-')[0] not in got})))
    RUN = [r for r in RUN if not (r['num'] in THEIRS and set(r['bases']) & {'022', '073', '020'})]
    for r in RUN:
        if r['num'] == '707' and '038' in r['bases']: r['days'] = {1, 2, 3, 4, 5}      # 785 runs in its place on Monday July 5, the same times
    for r in RUN:
        if r['num'] == '805x': r['days'] = {0, 5}                    # Tuesday to Friday it is No. 708 itself
    A = build_lines([r for r in RUN if road(r) != 'prsl']); B = build_lines([r for r in RUN if road(r) == 'prsl']); L = A + B; S = write(A) + write(B, pfx='prsl')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_prr', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(S), 'lines')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}")
    n = collections.Counter(motor(r) for r in RUN); print('motor trains', n[True])
    if PP.SYS == 'prr': import subprocess; subprocess.run([sys.executable, os.path.join(H, 'tools', 'prr_fix.py')], check=True)
