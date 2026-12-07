"""Maine Central track for shortlines_build (Brendan, 7 Dec 2026: Official Guide pages 91 - 94) -> traces/shortlines/mec.geojson.
The Gull's route already on file (traces/maritimes/mec.geojson: the B&M Western Route Boston - Portland, the Lower Road, the Back Route, Waterville - Bangor - Mattawamkeag, Brendan's
Waterville and Portland pieces) and Mattawamkeag - Vanceboro (traces/maritimes/cp_maine.geojson, own mec), plus the branches from the Mississippi Rails state maps (Tony Howe and
David Price; Maine, New Hampshire and Vermont; raw files in the private repo, traces/msrails/).
Usage: python3 tools/mec_import.py <msrails folder>"""
import json, os, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
WANT = {'Maine': {'Leeds Jct to Livermore Falls ME': 'mec', 'Livermore Falls ME to Farmington ME': 'mec', 'Rumford Jct to Mechanic Falls ME': 'mec',
                  'Mechanic Falls ME to Buckfield': 'mec', 'Buckfield ME to Canton ME': 'mec', 'Canton ME to Chisholm ME': 'mec', 'Chisholm ME to Livermore Falls ME': 'mec',
                  'Canton ME to Rumford ME': 'mec', 'Brunswick to Bath ME': 'mec', 'Bath ME to Rockland ME': 'mec', 'Brewer ME to Washington Jct': 'mec',
                  'Ayers Jct ME to Washington Jct': 'mec', 'Ayers Jct to St Croix Jct': 'mec', 'Baring ME to Milltown ME': 'mec', 'Calais ME to Milltown': 'mec',
                  'South Windham ME to ME/NH State Line': 'mec'},
        'New_Hampshire': {'Redstone NH to Crawford Notch NH': 'mec', 'Crawford Notch NY to Lunenburg': 'mec', 'Redstone NH to NH/ME State Line': 'mec', 'Union NH to Conway NH': 'bm', 'North Conway NH to Intervale NH': 'bm',
                          'Littleton NH to Groveton VT': 'bm', 'Dover NH to Alton Bay NH': 'bm', 'Somersworth NH to Union NH': 'bm'},
        'Vermont': {'Crawford Notch NY to Lunenburg': 'mec', 'St. Johnsbury VT to Lunenburg VT': 'mec'}}
feats = []
for fn in ('mec.geojson', 'cp_maine.geojson'):
    for f in json.load(open(os.path.join(HERE, 'traces', 'maritimes', fn)))['features']:
        if f['properties'].get('own') in ('mec', 'bm') and f['properties'].get('status', 'ok') == 'ok':
            feats.append(dict(type='Feature', properties=dict(name=f['properties']['name'], own=f['properties']['own'], src='traces/maritimes/' + fn), geometry=f['geometry']))
for st, want in WANT.items():
    z = zipfile.ZipFile(os.path.join(sys.argv[1], f'{st}_State_Map.kmz'))
    got = set()
    for c in ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0])).iter(K + 'Placemark'):
        n = c.find(K + 'name'); nm = (n.text or '').strip() if n is not None else ''
        if nm not in want: continue
        for q in c.iter(K + 'coordinates'):
            pts = [[round(float(v), 7) for v in x.split(',')[:2]] for x in q.text.split()]
            if len(pts) < 2: continue
            got.add(nm)
            feats.append(dict(type='Feature', properties=dict(name=f'{nm} ({st.replace("_", " ")} map)', own=want[nm], src='Mississippi Rails state map (Tony Howe and David Price)'),
                              geometry=dict(type='LineString', coordinates=pts)))
    assert got == set(want), (st, set(want) - got)
# Bangor - Brewer (Claude, 7 Dec 2026): the Mississippi Rails Brewer piece ends on the east bank of the Penobscot, 0.9 km from the main line at Bangor station; a straight tie
# across the river (the Maine Central bridge; alignment approximate)
import math
def km(a, b): return math.hypot((a[0] - b[0]) * 111.32 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 110.57)
br = [f for f in feats if f['properties']['name'].startswith('Brewer ME to Washington Jct')][0]['geometry']['coordinates'][-1]
main = min((q for f in feats if f['properties']['src'].startswith('traces/maritimes') for q in f['geometry']['coordinates']), key=lambda q: km(q, br))
feats.append(dict(type='Feature', properties=dict(name='tie, Bangor - Brewer across the Penobscot (Claude)', own='est', src='Claude: straight tie, approximate (drawn broken)'),
                  geometry=dict(type='LineString', coordinates=[main, br])))
print('Bangor - Brewer tie', round(km(main, br) * 1000), 'm')
out = os.path.join(HERE, 'traces', 'shortlines', 'mec.geojson')
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(out, len(feats), 'pieces')
