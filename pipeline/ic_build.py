"""Illinois Central (Brendan, 17 Dec 2026): the Official Guide, May 1948, pages 653 - 662 (private repo scans/og1948_ic/), timetables_ic/*.csv, one line per table (file).
All labelled Illinois Central: the former Yazoo & Mississippi Valley and Gulf & Ship Island were merged into the IC in 1945 - 46, and the Alabama & Vicksburg / Vicksburg,
Shreveport & Pacific (leased since 1926) are not named in the tables (Brendan: a subsidiary only where the timetable names it). Colour: the IC brown already on the map (#6B3E26).
Track: Mississippi Rails Illinois Central KMZ (Tony Howe and David Price; tools/ic_import.py -> traces/ic/ic.geojson; sidings weighted 1.4), plus the NYC's St. Louis route
Union Station - Eads Bridge - Relay (already drawn: own none), the IC approach to New Orleans Union Station (traces/sp/new_orleans_ic_approach.geojson) and Brendan's
Monroe - Shreveport trace (traces/ssw/ssw_brendan.geojson), the TRRA (traces/nyc/trra_stlouis.geojson), the Union Station - MacArthur Bridge -
Valley Junction approach (traces/ssw/stlouis_approach.geojson) and Brendan's Litchfield & Madison piece at Madison (traces/ic/ic_brendan.geojson, own lm: IC trackage rights). Stations: shared where already on the map (Chicago Central Station, Woodlawn (63rd Street), Kensington, Harvey,
Kankakee, St. Louis Union Station, New Orleans and Shreveport Union Stations); else the KMZ depot outlines, Mississippi Rails piece ends, U.S. Cities points snapped to the track,
or printed mileage. Central Standard Time printed. Held: ic_t040gcl (Gulf Coast Lines trains over the IC: for when the Gulf Coast Lines come in)."""
import json, os, re, glob
import ab_lines, up_lines
from ab_lines import build, trace, report
from up_lines import canon, _us
HERE = os.path.dirname(os.path.abspath(__file__))
up_lines.STATES.update({'Ky.': 'KY', 'Tenn.': 'TN', 'Miss.': 'MS', 'La.': 'LA', 'Ala.': 'AL', 'Minn.': 'MN', 'S.Dak.': 'SD'})
up_lines._RX = re.compile(r'^(.*?),\s*(' + '|'.join(re.escape(k) for k in up_lines.STATES) + r')$')
split = up_lines.split
ab_lines.RAILS['ic'] = dict(kind='IC', label='Illinois Central', own='ic', agency='IC', color='6B3E26', pfx='IC')
SHARE = {('chicago central station', 'IL'): 'NYC_CHICAGO_CENTRAL_ILL', ('chicago 63rd street', 'IL'): 'NYC_WOODLAWN_63D_STREET_ILL',
         ('kensington', 'IL'): 'NYC_KENSINGTON_ILL', ('harvey', 'IL'): 'NYC_HARVEY_ILL', ('kankakee', 'IL'): 'NYC_KANKAKEE_ILL',
         ('st louis union station', 'MO'): 'NYC_ST_LOUIS_UNION_STATION_MO', ('new orleans', 'LA'): 'SP_NEW_ORLEANS_UNION_STATION_LA',
         ('shreveport union station', 'LA'): 'SP_SHREVEPORT_UNION_STATION_LA', ('birmingham', 'AL'): 'SOU_BIRMINGHAM_AL'}
_R = json.load(open(os.path.join(HERE, 'traces', 'nyc', 'stlouis_nyc_route.geojson')))['features'][0]['geometry']['coordinates']
RELAY = (-90.164133, 38.627956); RELAYPT = tuple(min(_R, key=lambda p: ((p[0] - RELAY[0]) ** 2 * 0.6 + (p[1] - RELAY[1]) ** 2))[:2])
DEP = json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic_depots.json')))
HAND = {('louisville', 'KY'): (-85.76182, 38.258446, 'Louisville Central Station, the 7th Street depot (Brendan, 23 Dec 2026)', 300),
        ('memphis central station', 'TN'): (-90.059458, 35.132376, 'Memphis Central Station (Mississippi Rails depot outline)', 300),
        ('east st louis relay depot', 'IL'): RELAY + ('East St. Louis, the Relay Depot (Brendan, 18 Dec 2026)', 400),
        ('macarthur bridge', 'MO'): (-90.183745, 38.614769, 'the west end of the MacArthur Bridge', 200),
        ('ethel', 'LA'): (-91.131339, 30.790053, 'Ethel, on the main line in the topographic maps of the time (Brendan, 22 Dec 2026)', 300),
        ('henderson union station', 'KY'): (-87.577306, 37.836878, 'Henderson Union Station, shared with the L&N (Brendan, 17 Dec 2026)', 300),
        ('birmingham', 'AL'): (-86.798216, 33.5222, 'Birmingham Terminal Station, 26th Street and 5th Avenue North', 200),
        ('valley junction', 'IL'): (-90.15564, 38.59733, 'Valley Junction (TRRA / Alton & Southern / IC)', 300),
        ('vicksburg cherry street', 'MS'): tuple(DEP['cherry street'][0]['pt']) + ('Vicksburg, the Cherry Street station (A&V; Mississippi Rails depot outline)', 300),
        ('vicksburg levee street', 'MS'): tuple(DEP['vicksburg levee st'][0]['pt']) + ('Vicksburg, the Levee Street station (Y&MV; Mississippi Rails depot outline)', 300)}
def key(name):
    n, st = split(name); return canon(n), st
def gid(name):
    c, st = key(name)
    return SHARE.get((c, st)) or 'IC_' + re.sub(r'\W+', '_', c.upper()).strip('_') + (('_' + st) if st else '')
_ANCH = {}
def anchors():
    if not _ANCH:
        for f in json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic.geojson')))['features']:
            m = re.match(r'^(.+?) to (.+?)$', f['properties']['name'])
            if not m or f['properties']['w'] > 1.1: continue
            c = f['geometry']['coordinates']
            for part, pt in ((m.group(1), c[0]), (m.group(2), c[-1])):
                w = part.split(); st = w[-1] if w and w[-1] in ('IL', 'KY', 'TN', 'MS', 'LA', 'AL', 'IA', 'MO', 'MN', 'SD', 'WI') else ''
                nm = canon(' '.join(w[:-1]) if st else part); nm = re.sub(r'\s+jct$', '', nm)
                _ANCH.setdefault((nm, st), []).append(pt); _ANCH.setdefault((nm, ''), []).append(pt)
    return _ANCH
_MP = {}
def _map():
    if not _MP:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            if L['key'].startswith('ic') and not L['key'].startswith('ic_'): continue
            for s in L['stations']: _MP.setdefault(s['gid'], (s['lon'], s['lat']))
    return _MP
km = lambda a, b: ((a[0] - b[0]) ** 2 * 0.72 + (a[1] - b[1]) ** 2) ** 0.5 * 111.0
def _graph():
    def feed(add):
        for f in json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic.geojson')))['features']:
            c = f['geometry']['coordinates']
            if f['properties']['w'] > 1.1 and any(CS_BOX[0] < p[0] < CS_BOX[1] and CS_BOX[2] < p[1] < CS_BOX[3] for p in c): continue   # Central Station's yard tracks
            add(ab_lines._xy(c), f['properties']['w'], 'b' if f['properties']['w'] <= 1.1 else 't', 'ic')
        add(ab_lines._xy(_mc_in()), 0.9, 't', 'none')       # the Michigan Central's line Central Station - Kensington (already drawn: the steam / diesel track)
        R = json.load(open(os.path.join(HERE, 'traces', 'nyc', 'stlouis_nyc_route.geojson')))['features'][0]['geometry']['coordinates']
        i = min(range(len(R)), key=lambda k: km(R[k], RELAY))
        add(ab_lines._xy(R[:i + 1]), 1.0, 't', 'none')
        for f in json.load(open(os.path.join(HERE, 'traces', 'sp', 'new_orleans_ic_approach.geojson')))['features']:
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'ic')
        for f in json.load(open(os.path.join(HERE, 'traces', 'ssw', 'ssw_brendan.geojson')))['features']:
            if f['properties']['own'] == 'ic': add(ab_lines._xy(f['geometry']['coordinates']), 0.95, 't', 'ic')
        for f in json.load(open(os.path.join(HERE, 'traces', 'nyc', 'trra_stlouis.geojson')))['features']:     # Terminal Railroad Association (Madison - East St. Louis)
            if f['geometry']['type'] == 'LineString': add(ab_lines._xy(f['geometry']['coordinates']), 1.1, 't', 'union')
        for f in json.load(open(os.path.join(HERE, 'traces', 'ssw', 'stlouis_approach.geojson')))['features']:   # Union Station - MacArthur Bridge - Valley Junction (Brendan)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', f['properties']['own'])
        for f in json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic_brendan.geojson')))['features']:          # Brendan's Litchfield & Madison piece (IC trackage rights)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', f['properties']['own'])
        add(ab_lines._xy(json.load(open(os.path.join(HERE, 'traces', 'sou', 'birmingham_terminal.geojson')))['features'][0]['geometry']['coordinates']), 1.0, 't', 'union')      # into Birmingham Terminal Station (V544)
        for pts, own in LINKS: add(ab_lines._xy(pts), 1.0, 't', own)
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
# Central Station (Brendan, 18 Dec 2026): the steam / diesel trains run in on one straight track, the Michigan Central's, and the electric suburban service has its own
# (icsub_build); the KMZ's station and yard tracks here (sidings) are left out, so the trains no longer wander through them.
CS_BOX = (-87.6265, -87.6140, 41.8555, 41.8700)
def _mc_in():
    for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
        if L['key'] == 'onmc006':
            k = next(s['chain'] for s in L['stations'] if s['gid'] == 'NYC_KENSINGTON_ILL')
            return [p[:2] for p in L['route'] if p[2] <= k + 1]
    raise SystemExit('ic_build: the Michigan Central line onmc006 is not on the map')
LINKS = [([[-87.27342453828913, 33.82682511220248], [-87.27466292181896, 33.828143890214236]], 'ic'),     # Jasper: the Birmingham - Jasper piece to the Haleyville line (187 m)
         ([[-86.8554808, 33.5223561], [-86.803558, 33.529807]], 'est')]   # Birmingham: from the end of the Jasper trace by the Frisco's line to 9th Avenue, the north end of the Birmingham Terminal Company's track (4.9 km, no track on file: dashed; 41.5 miles from Jasper for 41.9 printed). Henderson: Brendan's piece (shared with the L&N), traces/ic/ic_brendan.geojson
ab_lines.EXT_GRAPH['sk:ic'] = _graph()
def place(name):
    c, st = key(name)
    if (c, st) in HAND: h = HAND[(c, st)]; return (h[0], h[1], 'hand', h[3])
    g = gid(name)
    if g in SHARE.values() and _map().get(g): m = _map()[g]; return (m[0], m[1], 'map', 300)
    base = re.sub(r'\s+(union station|central station|station|depot)$', '', c)
    t = _us().get((base, st)) or _us().get((c, st))
    for k in (c, base):
        if k in DEP:
            cands = [d['pt'] for d in DEP[k]]
            if t: cands = [p for p in cands if km(p, t) < 5]
            if cands:
                G, nodes, tree = ab_lines.graph('sk:ic'); cands = [p for p in cands if tree.query(ab_lines.fwd(*p))[0] <= 400]
            if cands: p = min(cands, key=lambda p: km(p, t) if t else 0); return (p[0], p[1], 'depot', 300)
    a = [p for p in (anchors().get((c, st)) or anchors().get((base, st)) or anchors().get((c, '')) or anchors().get((base, '')) or []) if not t or km(p, t) < 8]
    if a: return (a[0][0], a[0][1], 'piece end', 1500)
    if t:
        G, nodes, tree = ab_lines.graph('sk:ic'); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    return None
ab_lines.EXT_PLACE['ic'] = place
_G2 = ab_lines.EXT_GID.get
class _GS(type(ab_lines.EXT_GID)):
    def get(self, k, d=None):
        return gid(k[1]) if k[0] == 'ic' else _G2(k, d)
ab_lines.EXT_GID = _GS(ab_lines.EXT_GID)
TZ = ' Shown in Pacific Standard time, two hours earlier than the Central time printed.'
PAGES = {'001': '653 - 654', '004': '655', '005': '656', '006': '656', '010': '656', '018': '657', '028': '658', '031': '659', '040': '660', '043': '660', '059': '662', '062': '662'}
FORCE = {'ic_t040': (('Roxie, Miss.', 'Centreville, Miss.'),)}   # the Gloster line traces 37.9 weighted mi (abandoned-piece penalty) against 34.2 printed
HOLD = {'ic_t040gcl'}   # the Gulf Coast Lines' trains Baton Rouge - New Orleans: in mp_build since V582 (Missouri Pacific Table 58)
# St. Louis (Brendan, 18 Dec 2026): the St. Louis - Carbondale trains (Tables 4, 10) take the MacArthur Bridge to the Relay Depot, reverse there (Terminal Railroad crews to Union Station) and go on by the
# IC's own line to Belleville. Chicago - St. Louis trains (Table 18) go Madison - Litchfield & Madison - TRRA - Relay Depot - Eads Bridge: their stop is the point of the Eads line beside the depot.
SLVIA = dict(via=(('St. Louis (Union Station), Mo.', 'MacArthur Bridge, Mo.', 1.7),))
# Geismar: on the main line, by its printed mileage; the spur to the town's point is an industrial one built after 1948 (Brendan, 22 Dec 2026)
EXTRA = {'ic_t040': dict(noplace=('Geismar, La.',)), 'ic_t040gcl': dict(label='Gulf Coast Lines', long='Baton Rouge – New Orleans (Gulf Coast Lines over the Illinois Central)', short='IC Table 40 (Gulf Coast Lines)'), 'ic_t004s': SLVIA, 'ic_t010': SLVIA, 'ic_t018': dict(places={'East St. Louis (Relay Depot), Ill.': RELAYPT})}
def spec(stem):
    import ab_table
    fn = os.path.join('timetables_ic', stem + '.csv'); tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    m = re.search(r'Table (\d+)', open(os.path.join(HERE, fn)).read())
    sh = lambda s: re.sub(r'\s*\(.*\)$', '', split(s)[0])
    a, b = R[0]['station'], R[-1]['station']
    return dict(key='ic' + stem[3:].replace('_', ''), rail='ic', graph='sk:ic', legs=[dict(csv=fn)], dirs=['to ' + sh(b), 'to ' + sh(a)], short='IC Table ' + m.group(1),
                label='Illinois Central', long=f'{sh(a)} – {sh(b)}', src=f"Illinois Central Table {m.group(1)} (Official Guide, May 1948, page {PAGES.get(stem[4:7], '653 - 662')})", cols=None,
                shift=-7200, tzrows=True, tznote=TZ, names={t['col']: t['name'] for t in tab['trains'] if t.get('name')}, notes={}, via=(), noplace=(), force=FORCE.get(stem, ()),
                drop=None, ends=True, realends=True) | EXTRA.get(stem, {})
STEMS = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(HERE, 'timetables_ic', 'ic_t*.csv')))   # ic_s*: the electric suburban service (icsub_build)
SPECS = [spec(s) for s in STEMS if s not in HOLD]
if __name__ == '__main__':
    if os.environ.get('IC_DRY'):
        for s in SPECS:
            if os.environ['IC_DRY'] in ('1', s['key']):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', s['key'], e)
    else:
        import csv
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not re.match(r'^ict\d', L['key'])]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ag = os.path.join(HERE, 'gtfs', 'agency.txt')
        if not any(r and r[0] == 'IC' for r in csv.reader(open(ag))):
            with open(ag, 'a', newline='') as fh: csv.writer(fh).writerow(['IC', 'Illinois Central Railroad', 'https://en.wikipedia.org/wiki/Illinois_Central_Railroad', 'America/Vancouver', 'en', ''])
