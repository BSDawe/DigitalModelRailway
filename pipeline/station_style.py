"""One style for station names (Brendan, 27 December 2026: "make the station naming consistent"), the last pass of the assembly, after state_tags: everything that finds a station by its
name has run, so only what is shown changes; ids, trips and the timetable files (names as printed) do not. The patterns, from his rulings of 22 November 2026 on (station_names.py):
  zoomed out the city; zoomed in a proper 1948 name alone ("Union Station"), a street alone and spelled out ("Park Avenue"), otherwise "Town (RR)" where a place has several stations,
  and the town where it has one; panels, boards and search add the city.
Done here: abbreviations in names spelled out (St., Ave., Jct., Sta., Mt., 63d ...); railways in one short form, without full stops ("B&O", not "B. & O."); "Street (City)" and "City (Street)"
both the street alone, with its city; two railways' stations that came out alike told apart by the railway; union and terminal stations that go by the name (HAND).
His additions the same day: the Jersey terminals are station names, in Jersey City or Hoboken (not places: replaces the rule of 21 December); a railway with "and" in its name takes "&" in its abbreviation unless the usual one
has none (CRANDIC, BAR); a named station or street never stands in brackets after the town ("Mount Royal Station, Baltimore"); steamer landings the same way: the pier alone at close zoom where the place has other
stations or landings, the place alone where it has none, "Colman Dock, Seattle" in panels. A company's name alone stays in brackets, as for railways ("Halifax (Furness Withy)")."""
import csv, io, math, re
from collections import defaultdict
import station_names as SN
TAIL = r'(?=$|,| \(|\)| &| [NSEW]\.| - )'
LONG = [(r'(?<=[\w.)]) St\.' + TAIL, ' Street'), (r'\bAve?\.' + TAIL, 'Avenue'), (r'\bBlvd\.' + TAIL, 'Boulevard'), (r'(?<=\w )Rd\.' + TAIL, 'Road'), (r'(?<=\w )Pl\.' + TAIL, 'Place'), (r'(?<=\w )Pk\.' + TAIL, 'Park'),
        (r'(?<=\w )Spgs\.' + TAIL, 'Springs'), (r'(?<=[\w.] )(Jct|Jn|Junc)\.' + TAIL, 'Junction'), (r'(?<=[\w.] )Sta\.' + TAIL, 'Station'), (r'\bPriv\. ', 'Private '), (r'^W\. (?=First)', 'West '),
        (r'\bMt\. ', 'Mount '), (r'\bFt\. ', 'Fort '), (r'^Cent\. (?=Ave)', 'Central '), (r'^Gen\. (?=Ave)', 'Genesee '), (r'\bCan\. Nat\. ', 'Canadian National '), (r'\bNor\. Pac\. Ry\. ', 'Northern Pacific Railway '), (r'^B\. Falls\b', 'Beaver Falls'),
        (r'\bAvenue W\.', 'Avenue West'),
        (r'(?<=\w) St\.(?= (Dock|Pier|Wharf|Ferry)\b)', ' Street'), (r'\bAve\.(?= (Dock|Pier|Wharf|Ferry)\b)', 'Avenue'), (r"(?<=\w )Hr\.", 'Harbour'), (r'^Hr\. ', 'Harbour '), (r'\bN\.W\. Arm', 'Northwest Arm'),
        (r'\bC\.N\.(R\.)?(?= |\)|$)', 'CN'), (r'\bC\.P\.(R\.)?(?= |\)|$)', 'CPR'), (r'\bC\.S\.L\.', 'CSL'), (r'\bO\.S\.T\. Co\.', 'OST Co.')]
ORD = re.compile(r'\b(\d*[02-9])?([23])d\b(?= |-|,|\)|$)')
def _ord(m):
    n = (m.group(1) or '') + m.group(2); return n + ('nd' if m.group(2) == '2' else 'rd')
RRS = re.compile(r'\b((?:[A-Z]\. ){0,3})([A-Z])\. & ((?:[A-Z]\. ?)+)(?=[ )]|$)')           # B. & O., P. & L. E., D. L. & W.
RR = {'SOU': 'Southern', 'HF': 'H&F', 'FDDM': 'FDDM&S', 'DMCI': 'DM&CI', 'WCFN': 'WCF&N', 'BAM': 'Bamberger', 'Mon Ry': 'Monongahela', 'South Shore': 'CSS&SB', 'South Shore Line': 'CSS&SB', 'Roberval & Saguenay': 'R&S', 'P.R.R.': 'PRR',
      'O&W Station': 'O&W', 'O. & W. Sta.': 'O&W', 'North Shore Line': 'North Shore', 'C.N.R.': 'CN'}
RRN = set(SN.ABBR_OWN.values()) | set(SN.ABBR_LABEL.values()) | set(RR.values()) | {'CMSt.P&P', 'Milwaukee', 'NP', 'GN', 'IC'}
def tidy(n):
    if not isinstance(n, str): return n
    for a, b in LONG: n = re.sub(a, b, n)
    n = ORD.sub(_ord, n)
    n = RRS.sub(lambda m: (m.group(1) + m.group(2) + '&' + m.group(3)).replace('.', '').replace(' ', ''), n)
    n = re.sub(r'(?<=, )([A-Z][\w. ]{0,6}\.), \1$', r'\1', n)                                     # "Bluefield, Va., Va."
    return re.sub(r'\(([^()]*)\)', lambda m: f'({RR.get(m.group(1), m.group(1))})', n)
STREETY = re.compile(r'(?<!Hall)(\b(Street|Streets|Avenue|Road|Broadway)$|^\d+(st|nd|rd|th)( |-)|^[A-Z][\w ]+ & [A-Z0-9][\w ]+$|^Center Square$|^Montcalm$|^\d+(st|nd|rd|th) & )')
# (zoomed-in name, city) by station id. Brendan's names and the timetables' first; the union and terminal stations marked * are the names they went by in 1948 as far as Claude knows (list in CHANGELOG, V542)
U, D, T = 'Union Station', 'Union Depot', 'Terminal Station'
HAND = {'DLW_HOBOKEN_N_J': ('Hoboken Terminal', 'Hoboken'), 'HM_HOBOKEN': ('Hoboken (H&M)', 'Hoboken'), 'PRR_JERSEY_CITY_EXCHANGE_PLACE_NJ': ('Exchange Place', 'Jersey City'), 'ERIE_JERSEY_CITY_N_J': ('Pavonia Terminal', 'Jersey City'), 'CNJ_COMMUNIPAW_NJ': ('Communipaw', 'Jersey City'),
        'HM_EXCHANGE_PLACE': ('Exchange Place', 'Jersey City'), 'HM_ERIE_STATION': ('Erie Station', 'Jersey City'), 'HM_GROVE_STREET': ('Grove Street', 'Jersey City'),
        'PRR_EDMONDSON_BALTIMORE_MD': ('Edmondson', 'Baltimore'), 'WM_WALBROOK_MD': ('Walbrook', 'Baltimore'), 'PRR_NORWOOD_CINCINNATI_OH': ('Norwood', 'Norwood'),
        # landings
        'PORT_HUNTSVILLE_TOWN_DOCK': ('Town Dock', 'Huntsville'), 'PORT_PRESCOTT_DOCK': ('Prescott Dock', 'Prescott'), 'CN_DETROIT_FERRY_SLIP': ('Ferry Slip', 'Detroit'), 'PORT_GENESEE_DOCKS_ROCHESTER': ('Genesee Docks', 'Rochester'), 'PORT_WHITEHORSE_LANDING': ('Whitehorse Landing', 'Whitehorse'),
        'PORT_SELKIRK_WHARF': ('Selkirk Wharf', 'Selkirk'), 'PORT_MIDLAND_ONT_TOWN_DOCK': ('Town Dock', 'Midland'), 'TSL_THREE_RIVERS_FERRY_WHARF': ('Ferry Wharf', 'Trois Rivieres'), 'PORT_PORT_DALHOUSIE_C_N_R': ('Port Dalhousie (CN)', 'Port Dalhousie'),
        'PORT_MICHIPICOTEN_HARBOUR': ('Michipicoten Harbour', 'Michipicoten'), 'PORT_ST_JOHN_S_HARBOUR': ("St. John's Harbour", "St. John's"), 'PORT_SARNIA_POINT_EDWARD': ('Point Edward', 'Sarnia'), 'PORT_NENANA_RIVER_LANDING': ('River Landing', 'Nenana'),
        'PORT_MUSKEGON_THE_MART': ('The Mart', 'Muskegon'), 'PORT_MILWAUKEE_JONES_ISLAND': ('Jones Island', 'Milwaukee'), 'PORT_NEW_YORK_LIBERTY_STREET_CNJ': ('Liberty Street Ferry', 'New York'), 'PORT_VANCOUVER_NV_FERRIES': ('North Vancouver Ferries', 'Vancouver'),
        'NST_NIAGARA_FALLS_UNION_BUS_TERMINAL': ('Union Bus Terminal', 'Niagara Falls, ON'), 'NST_NIAGARA_FALLS_BRIDGE_AND_VICTORIA': ('Bridge and Victoria', 'Niagara Falls, ON'),
        'CN_ST_THOMAS': ('St. Thomas (CN)', 'St. Thomas'), 'CN_SMITHS_FALLS_C_N': ('Smiths Falls (CN)', 'Smiths Falls'), 'NYC_CHARLESTON_W_VA': ('Charleston (NYC)', 'Charleston'),
        'BO_PITTSBURGH_B_O_STATION_PA': ('Pittsburgh (B&O)', 'Pittsburgh'), 'BO_BRADDOCK_B_O_STATION_PA': ('Braddock (B&O)', 'Braddock'), 'BO_CLEVELAND_ERIE_STATION_OH': ('Cleveland (Erie)', 'Cleveland'),
        'NYC_NEW_YORK_CENTRAL_STA_OHIO': ('Youngstown (NYC)', 'Youngstown'), 'RI_KANSAS_CITY_KANSAS_ROCK_ISLAND_STATION_KS': ('Kansas City, Kansas (CRI&P)', 'Kansas City, Kansas'),
        'ATSF_KANSAS_CITY_KANSAS_ARGENTINE_STATION_KS': ('Argentine', 'Kansas City, Kansas'), 'NKP_EAST_ST_LOUIS_NICKEL_PLATE_TERMINAL_IL': ('East St. Louis (Nickel Plate)', 'East St. Louis'),
        'NYC_KANAUGA_ARR_OHIO': ('Kanauga', 'Kanauga'), 'NYC_KANAUGA_LVE_OHIO': ('Kanauga', 'Kanauga'), 'CP_MACKINAW_CITY_MICH': ('Mackinaw City', 'Mackinaw City'),
        'CO_CHARLOTTESVILLE_UNION_STA_VA': (U, 'Charlottesville'), 'NYC_COLUMBUS_UNION_STATION_OHIO': (U, 'Columbus'), 'CN_SPRINGFIELD_MASS': (U, 'Springfield'), 'NH_PROVIDENCE_R_I': (U, 'Providence'),
        'NP_CENT_AVE_SUPERIOR_WI': ('Central Avenue', 'Superior'), 'DMIR_57TH_AVE_W_MN': ('57th Avenue West', 'Duluth'), 'LWV_RIVER_STREET_WILKES_BARRE_PA': ('River Street', 'Wilkes-Barre'),
        'CP_SUPERIOR_21ST_ST_WIS': ('21st Street', 'Superior'),
        # * 
        'CGA_ATLANTA_GA': (T, 'Atlanta'), 'SOU_CHATTANOOGA_TN': (T, 'Chattanooga'), 'CGA_MACON_GA': (T, 'Macon'), 'SOU_BIRMINGHAM_AL': (T, 'Birmingham'), 'SOU_MOBILE_AL': (T, 'Mobile'), 'SOU_NEW_ORLEANS_LA': (T, 'New Orleans'), 'SOU_JACKSONVILLE_FL': ('Jacksonville Terminal', 'Jacksonville'),
        'MON_NEW_ALBANY_IN': ('New Albany (Monon)', 'New Albany'), 'NC_CHATTANOOGA_TN': (U, 'Chattanooga'), 'LN_ATLANTA_GA': (U, 'Atlanta'), 'LN_NASHVILLE_TN': (U, 'Nashville'), 'LN_MONTGOMERY_AL': (U, 'Montgomery'), 'LN_EVANSVILLE_IN': (U, 'Evansville'), 'LN_OWENSBORO_KY': (U, 'Owensboro'), 'CO_LEXINGTON_KY': (U, 'Lexington'), 'LN_NEW_ORLEANS_LA': ('Canal Street Station', 'New Orleans'),      # V562
        'SOU_COLUMBIA_SC': (U, 'Columbia'), 'SOU_SAVANNAH_GA': (U, 'Savannah'), 'SOU_COLUMBUS_GA': (U, 'Columbus'), 'SOU_CHARLESTON_SC': ('Line Street Station', 'Charleston'), 'SAL_CHARLESTON_SC': ('Grove Street Station', 'Charleston'), 'SOU_AUGUSTA_GA': (U, 'Augusta'), 'NW_WINSTON_SALEM_NC': (U, 'Winston-Salem'), 'NW_DURHAM_NC': (U, 'Durham'), 'IC_MERIDIAN_MS': (U, 'Meridian'),
        'NYC_DAYTON_OHIO': (U, 'Dayton'), 'NYC_WORCESTER_MASS': (U, 'Worcester'), 'NH_NEW_LONDON_CONN': (U, 'New London'), 'NH_HARTFORD_CONN': (U, 'Hartford'), 'NH_NEW_HAVEN_CONN': (U, 'New Haven'), 'MEC_BANGOR_ME': (U, 'Bangor'), 'RUT_BURLINGTON_VT': (U, 'Burlington'),
        'CN_SOUTH_BEND_IND': (U, 'South Bend'), 'PRR_GRAND_RAPIDS_MI': (U, 'Grand Rapids'), 'PRR_TERRE_HAUTE_IN': (U, 'Terre Haute'), 'NYC_ERIE_PA': (U, 'Erie'), 'ATSF_PUEBLO_CO': (D, 'Pueblo'), 'ATSF_WICHITA_KS': (U, 'Wichita'), 'ATSF_TULSA_OK': (D, 'Tulsa'), 'KCS_JOPLIN_UNION_DEPOT_MO': (D, 'Joplin'), 'MP_LINCOLN_NE': (D, 'Lincoln'), 'RI_ALEXANDRIA_LA': (U, 'Alexandria'), 'TP_NEW_ORLEANS_LA': ('Texas Pacific-Missouri Pacific Station', 'New Orleans'), 'TP_SHREVEPORT_LA': ('Texas & Pacific Station', 'Shreveport'), 'TP_SHREVEPORT_TEXAS_AVENUE_LA': ('Texas Avenue', 'Shreveport'), 'MP_SALINA_KS': (D, 'Salina'), 'MP_LITTLE_ROCK_AR': (U, 'Little Rock'), 'LNA_NEW_ORLEANS_RAMPART_STREET_LA': ('Rampart Street Station', 'New Orleans'),
        'SP_PHOENIX_AZ': (U, 'Phoenix'), 'SP_SAN_DIEGO_CA': (U, 'San Diego'), 'BO_BALTIMORE_MT_ROYAL_MD': ('Mount Royal Station', 'Baltimore')}
WAS = {'NYC_WHITE_PLAINS_NORTH_STA_N_Y'}
PIERWORD = re.compile(r'\b(dock|docks|pier|wharf|terminal|landing|ferry|ferries|slip|bridge|building|cove)\b|^foot of', re.I)
PRE = {'CP_': 'CPR', 'CN_': 'CN', 'ATSF_': 'Santa Fe', 'DRG_': 'D&RGW', 'SP_': 'SP', 'SSW_': 'Cotton Belt'}       # by id, where the same railways' trains call at both stations
pre = lambda g: next((v for k, v in PRE.items() if g.startswith(k)), None)
SAMEPLACE = ('ICS_', 'KEY_', 'PE_', 'CNSM_', 'CAE_', 'BCER', 'S0', 'HM_')      # interurban and suburban stops beside or under a main-line station keep the plain name
km = lambda a, b: math.hypot((a[0] - b[0]) * 111.3 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 111.0)

def apply(viz, gt=None):
    S = {}; notyet = set(HAND)
    for L in viz['lines']:
        if L.get('water') or L.get('kind') in ('v', 'O'): continue
        for s in L['stations']:
            g = s.get('gid') or 'NAME:' + s['name']; e = S.setdefault(g, dict(z=s.get('zname') or s['name'], c=s.get('city') or s['name'], n=s['name'], p=(s['lon'], s['lat']), rr=set())); e['rr'].add(SN.served_by(L)); notyet.discard(g)
    water = {s.get('gid') for L in viz['lines'] if L.get('water') or L.get('kind') in ('v', 'O') for s in L['stations']}
    new = {}; bare = lambda x: SN.tagless(x).strip()
    for g, e in S.items():
        z, c = tidy(e['z']), tidy(e['c'])
        if g in HAND: z, c = HAND[g]
        else:
            m = re.fullmatch(r'(.*?) \((.*)\)', bare(z))
            if m and (m[1].endswith(' Station') and m[2] not in RRN or m[2] == 'ferry slip'): z, c = (m[1], m[2]) if m[2] != 'ferry slip' else ('Ferry Slip', m[1]); new[g] = [z, c]; continue       # "Boulevard Station (Indianapolis)", "Borden (ferry slip)"
            q = re.fullmatch(r'(.*?)(?: \(Main Station\))?, ([A-Z][\w .-]+)', bare(z))
            if q and STREETY.search(q[1]): z, c = q[1], q[2]                                                                         # "Elm Street (Main Station), Winnetka"
            elif m and bare(c) == m[1] and STREETY.search(m[1]) and not STREETY.search(m[2]) and m[2] not in RRN: z, c = m[1], m[2]                        # "Euclid Avenue (Cleveland)": a street in a city
            elif m and bare(c) == m[1] and (STREETY.search(m[2]) or re.fullmatch(r'\w+ Station', m[2])) and (g in WAS or not g.startswith('NYC_')): z, c = m[2], m[1]       # "Camden (Federal Street)": the street alone (the New York Central's Bronx stations have both names: "Fordham (190th Street)")
        new[g] = [z, c]
    same = defaultdict(list)
    for g, (z, c) in new.items():
        if g not in water and not g.startswith(SAMEPLACE): same[bare(z), bare(c)].append(g)
    apart = []
    for (z, c), gs in same.items():
        if z != c or len(gs) < 2: continue
        for g in gs:
            near = [h for h in gs if h != g and km(S[g]['p'], S[h]['p']) < 25 and (S[h]['rr'] != S[g]['rr'] or pre(g) and pre(h) and pre(g) != pre(h))]
            if not near: continue
            own = S[g]['rr'] - set().union(*(S[h]['rr'] for h in near)) or {pre(g)}; own = {RR.get(x, x) for x in own if x}
            if own: new[g][0] = f"{z} ({min(own, key=lambda x: (not g.startswith(x.upper().replace('&', '')[:2]), x))})"; apart.append(new[g][0])
    out = {}
    for g, (z, c) in new.items():
        e = S[g]
        if (z, c) == (e['z'], e['c']) and tidy(e['n']) == e['n']: continue
        n = tidy(e['n']) if (bare(z), bare(c)) == (bare(tidy(e['z'])), bare(tidy(e['c']))) else z if bare(c) in z else f'{z}, {c}'
        out[g] = (n, z, c)
    # the landings
    W = {}
    for L in viz['lines']:
        if L.get('water') or L.get('kind') in ('v', 'O'):
            for s in L['stations']:
                g = s.get('gid')
                if g and g not in S: W[g] = dict(z=s.get('zname') or s['name'], c=s.get('city') or s['name'], n=s['name'], p=(s['lon'], s['lat'])); notyet.discard(g)
    new.update({g: [e['z'], HAND[g][1] if g in HAND else e['c']] for g, e in W.items()}); AT = {**S, **W}; byc = defaultdict(list)
    for g, (z, c) in new.items(): byc[bare(tidy(c))].append(g)
    cap = lambda x: re.sub(r'\b(dock|docks|pier|wharf|terminal|landing|ferry|slip|harbour)\b', lambda m: m[0].capitalize(), x[0].upper() + x[1:])
    for g, e in W.items():
        z, c = tidy(e['z']), tidy(e['c'])
        if g in HAND: z, c = HAND[g]; land = z != c
        else:
            m = re.fullmatch(r'(.*?) \((.*)\)', bare(tidy(e['n']))); land = bool(m) and bare(c) == m[1] and bool(PIERWORD.search(m[2]) or STREETY.search(m[2]) or re.match(r'Pier \d', m[2]))
            if land:
                z = cap(m[2])
                if not any(h != g and km(e['p'], AT[h]['p']) < 25 for h in byc[bare(c)]): out[g] = (f'{z}, {c}', c, c); continue      # the only one there: the place on the map, the pier in the panel
        if land: n = z if bare(c) in z else f'{z}, {c}'
        else: n = tidy(e['n'])
        if (n, z, c) != (e['n'], e['z'], e['c']): out[g] = (n, z, c)
    for g, e in S.items():                                                                   # stations trains and boats share, still "Town (Landing)" in panels
        n, z, c = out.get(g, (e['n'], e['z'], e['c'])); m = re.fullmatch(r'(.*?) \((.*)\)', bare(n))
        if m and bare(z) == m[2] and bare(c) == m[1]: out[g] = (f'{z}, {bare(c)}', z, c)
    k = 0
    for L in viz['lines']:
        w = L.get('water') or L.get('kind') in ('v', 'O')
        for s in L['stations']:
            d = out.get(s.get('gid') or 'NAME:' + s['name'])
            if d: s['name'], s['zname'], s['city'] = d; k += 1
        if isinstance(L.get('long'), str): L['long'] = tidy(L['long'])
        if L.get('dirLabels'): L['dirLabels'] = [tidy(x) for x in L['dirLabels']] if isinstance(L['dirLabels'], list) else {a: tidy(b) for a, b in L['dirLabels'].items()}
        for t in L.get('trips', []):
            for q in ('from', 'to'):
                if t.get(q):
                    x = tidy(t[q]); m = re.fullmatch(r'(.*?) \((.*?)\)(, .*)?', x); t[q] = m[2] + (m[3] or '') if m and STREETY.search(m[1]) and not STREETY.search(m[2]) else x
            if t.get('name') == 'Ponce De Leon': t['name'] = 'Ponce de Leon'
    if gt:
        for fn, idc, cols in (('stops.txt', 'stop_id', ('stop_name',)), ('trips.txt', None, ('trip_headsign',)), ('routes.txt', None, ('route_long_name',))):
            if fn not in gt: continue
            crlf = gt[fn][0].endswith('\r\n'); rows = list(csv.reader(io.StringIO(''.join(gt[fn])))); h = rows[0]; ix = [h.index(x) for x in cols if x in h]; o = io.StringIO(); w = csv.writer(o, lineterminator='\r\n' if crlf else '\n')
            for r in rows[1:]:
                if not r: continue
                for i in ix:
                    if idc is None: r[i] = tidy(r[i])
                    elif r[h.index(idc)] in out : r[i] = out[r[h.index(idc)]][0]
            w.writerows(rows); gt[fn] = o.getvalue().splitlines(keepends=True)
    return len(out), len(apart), sorted(notyet), out
