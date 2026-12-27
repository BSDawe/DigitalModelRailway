"""The St. Louis Southwestern Railway, the Cotton Belt Route (Southern Pacific subsidiary; Brendan, 15 Dec 2026): the Official Guide, May 1948, pages 906 - 907, transcribed in
timetables_ssw/. Drawn as SP (owner sp, the SP colour), labelled Cotton Belt, like the T&NO. Machinery: ab_lines.py (as sp_build.py), with its own track graph 'sk:ssw':
  traces/ssw/ssw.geojson (tools/ssw_import.py from Brendan's St_Louis_Southwestern.kmz; Thebes - Valley Junction is Missouri Pacific track, SSW trackage rights: own mp);
  traces/ssw/ri_little_rock_memphis_brendan.geojson (Rock Island, Brinkley - Memphis trackage rights: own rock; Brendan's trace);
  traces/ssw/stlouis_approach.geojson (Union Station - MacArthur Bridge - TRRA East Approach - Valley Junction, Brendan 15 and 17 Dec 2026);
  traces/ssw/ssw_brendan.geojson (Brendan's Memphis Union Station Co. access, Dallas Union Terminal access, Rivervale branch, and the Illinois Central Monroe - Shreveport);
  and track already on the map near Dallas Union Terminal and Waco Union Station (small penalty).
Stations: SSW_<name>_<state>; shared with stations on the map: St. Louis Union Station (the NYC's), Dallas Union Terminal and Waco Union Station (the SP's). Points: by hand
(HAND), else a station already on the map, else a named piece end of the KMZ ("Texarkana to Pine Bluff"), else the U.S. Cities town point snapped to the track (3.5 km),
else by printed mileage. Central time as printed, shown two hours earlier (Pacific).
Shared too: Shreveport Union Station (the SP's Table 73 station). Texarkana Union Station and Memphis Union Station by Brendan's points. Nothing held (V413)."""
import json, os, re
import ab_lines, up_lines
from ab_lines import build, trace, report
from up_lines import canon, _us
HERE = os.path.dirname(os.path.abspath(__file__))
up_lines.STATES.update({'Tex.': 'TX', 'La.': 'LA', 'Ark.': 'AR', 'Tenn.': 'TN'})
up_lines._RX = re.compile(r'^(.*?),\s*(' + '|'.join(re.escape(k) for k in up_lines.STATES) + r')$')
split = up_lines.split
ab_lines.RAILS['ssw'] = dict(kind='SP', label='Cotton Belt', own='sp', agency='SSW', color='B22234', pfx='SSW')
SHARE = {('st louis union station', 'MO'): 'NYC_ST_LOUIS_UNION_STATION_MO', ('dallas union station', 'TX'): 'SP_DALLAS_UNION_STATION_TX',
         ('waco union station', 'TX'): 'SP_WACO_UNION_STATION_TX',
         ('shreveport union station', 'LA'): 'SP_SHREVEPORT_UNION_STATION_LA'}   # Brendan: Shreveport Union Station (Cotton Belt, SP (T&NO), KCS, L&A, IC), reached over the IC
HAND = {('valley jct', 'IL'): (-90.15564, 38.59733, 'Valley Junction, where the Cotton Belt (over the Missouri Pacific from Thebes) meets the TRRA (Mississippi Rails / TRRA piece ends)', 300),
        ('memphis union station', 'TN'): (-90.05559690, 35.13245285, 'Memphis Union Station, the end of Brendan\'s Memphis Union Station Co. access trace', 300),
        ('hodge', 'TX'): (-97.313013, 32.81134, 'Hodge, 5 printed miles short of Fort Worth on the Mississippi Rails Commerce - Fort Worth line (Claude, approximate; Brendan: cab service on to Fort Worth)', 800),
        ('brinkley', 'AR'): (-91.19128, 34.88760, 'Brinkley Union Station, at the crossing of the Cotton Belt and the Rock Island (Claude)', 600),
        ('north little rock yard', 'AR'): (-92.2506359, 34.7636700, 'North Little Rock Yard, the end of the Altheimer - Little Rock line (Mississippi Rails piece end)', 600),
        ('texarkana union station', 'TX'): (-94.0425, 33.42, 'Texarkana Union Station (Brendan, 33 25 12 N 94 2 33 W)', 600),
        ('caraway jct', 'AR'): (-90.31948, 35.75635, 'Caraway Junction, the start of Brendan\'s Rivervale branch trace', 300),
        ('rivervale', 'AR'): (-90.34085, 35.6749, 'Rivervale, the end of Brendan\'s Rivervale branch trace', 300)}
NOTOWN = set()
def key(name):
    n, st = split(name); return canon(n), st
def gid(name):
    c, st = key(name)
    return SHARE.get((c, st)) or 'SSW_' + re.sub(r'\W+', '_', c.upper()).strip('_') + (('_' + st) if st else '')
_ANCH = {}
def anchors():
    if not _ANCH:
        for f in json.load(open(os.path.join(HERE, 'traces', 'ssw', 'ssw.geojson')))['features']:
            m = re.match(r'^(.+?) to (.+?)$', f['properties']['name'])
            if not m: continue
            c = f['geometry']['coordinates']
            for part, pt in ((m.group(1), c[0]), (m.group(2), c[-1])):
                w = part.split(); st = w[-1] if w and w[-1] in ('MO', 'AR', 'TX', 'LA', 'IL') else ''
                nm = canon(' '.join(w[:-1]) if st else part); nm = re.sub(r'\s+jct$', '', nm) if nm != 'rice jct' else nm
                _ANCH.setdefault((nm, st), pt); _ANCH.setdefault((nm, ''), pt)
    return _ANCH
_MP = {}
def _map():
    if not _MP:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            for s in L['stations']: _MP.setdefault(s['gid'], (s['lon'], s['lat']))
    return _MP
BOXES = [(-96.83, -96.79, 32.76, 32.80), (-97.16, -97.12, 31.53, 31.57)]    # Dallas Union Terminal, Waco Union Station
def _graph():
    def feed(add):
        T = lambda *a: json.load(open(os.path.join(HERE, 'traces', *a)))['features']
        for f in T('ssw', 'ssw.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', f['properties']['own'])
        for f in T('ssw', 'ri_little_rock_memphis_brendan.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'rock')
        for f in T('ssw', 'stlouis_approach.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', f['properties']['own'])
        for f in T('ssw', 'ssw_brendan.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', f['properties']['own'])
        for pts, own in LINKS: add(ab_lines._xy(pts), 1.0, 't', own)
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:       # track already drawn at Dallas and Waco
            if L.get('water') or L.get('ocean') or L['key'].startswith(('ssw', 'ter')): continue
            c = [p[:2] for p in L['route']]
            for x0, x1, y0, y1 in BOXES:
                cur = []
                for p in c + [None]:
                    if p and x0 <= p[0] <= x1 and y0 <= p[1] <= y1: cur.append(p)
                    else:
                        if len(cur) > 1: add(ab_lines._xy(cur), 1.05, 't', 'none')
                        cur = []
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
LINKS = [([[-90.10510, 35.14675], [-90.10397130682141, 35.14648329623215]], 'union'),     # Memphis: Brendan's Union Station access trace end to the end of his Rock Island trace (~105 m)
         ([[-90.3174459150857, 35.7589176989132], [-90.31830684425461, 35.757384085498]], 'sp')]   # Caraway: the BL&AS piece end to the Lunsford - Caraway piece (190 m)
ab_lines.EXT_GRAPH['sk:ssw'] = _graph()
def place(name):
    c, st = key(name)
    if (c, st) in HAND: h = HAND[(c, st)]; return (h[0], h[1], 'hand', h[3])
    m = _map().get(gid(name))
    if m and gid(name) in SHARE.values(): return (m[0], m[1], 'map', 300)
    base = re.sub(r'\s+(union station|yard|shops)$', '', c)
    a = anchors().get((c, st)) or anchors().get((base, st)) or anchors().get((c, '')) or anchors().get((base, ''))
    t = _us().get((base, st)) or _us().get((c, st))
    if a and (not t or ((a[0] - t[0]) ** 2 * 0.7 + (a[1] - t[1]) ** 2) ** 0.5 * 111 < 8): return (a[0], a[1], 'piece end', 1500)
    if t and (c, st) not in NOTOWN:
        G, nodes, tree = ab_lines.graph('sk:ssw'); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
        if c == 'forrest city': return (t[0], t[1], 'town', 3000)
    return None
ab_lines.EXT_PLACE['ssw'] = place
_G2 = ab_lines.EXT_GID.get
class _GS(type(ab_lines.EXT_GID)):
    def get(self, k, d=None):
        return gid(k[1]) if k[0] == 'ssw' else _G2(k, d)
ab_lines.EXT_GID = _GS(ab_lines.EXT_GID)
TZ = ' Shown in Pacific Standard time, two hours earlier than the Central time printed.'
LABEL = 'Cotton Belt'
FORCE = {}   # the MacArthur Bridge approach traces 4.8 mi, 4.3 printed: no longer forced
HOLD = set()
def spec(stem):
    import ab_table
    fn = os.path.join('timetables_ssw', stem + '.csv'); tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    m = re.search(r'Table (\d+)', open(os.path.join(HERE, fn)).read())
    sh = lambda s: split(s)[0]
    a, b = R[0]['station'], R[-1]['station']
    return dict(key='ssw' + stem[4:].replace('_', ''), rail='ssw', graph='sk:ssw', legs=[dict(csv=fn)], dirs=['to ' + sh(b), 'to ' + sh(a)], short='SSW Table ' + m.group(1),
                label=LABEL, long=f'{sh(a)} – {sh(b)}', src=f"Cotton Belt (St. Louis Southwestern) Table {m.group(1)} (Official Guide, May 1948, pages 906 - 907)", cols=None,
                shift=-7200, tzrows=True, tznote=TZ, names={t['col']: t['name'] for t in tab['trains'] if t.get('name')}, notes={}, via=(), noplace=(), force=(), drop=None, ends=True, realends=True) | ({'force': FORCE[stem]} if stem in FORCE else {})
import glob
STEMS = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(HERE, 'timetables_ssw', '*.csv')))
SPECS = [spec(s) for s in STEMS if not any(s.startswith(h) for h in HOLD)]
if __name__ == '__main__':
    if os.environ.get('SSW_DRY'):
        for s in SPECS:
            if os.environ['SSW_DRY'] in ('1', s['key']):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', s['key'], e)
    else:
        import csv
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('ssw')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ag = os.path.join(HERE, 'gtfs', 'agency.txt')
        if not any(r and r[0] == 'SSW' for r in csv.reader(open(ag))):
            with open(ag, 'a', newline='') as fh: csv.writer(fh).writerow(['SSW', 'St. Louis Southwestern Railway (Cotton Belt Route)', 'https://en.wikipedia.org/wiki/St._Louis_Southwestern_Railway', 'America/Vancouver', 'en', ''])
