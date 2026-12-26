"""traces/shortlines/wm.geojson and monon.geojson: the Western Maryland (Baltimore - Hagerstown - Cumberland - Elkins - Durbin) and the Monon (Hammond - Louisville, Monon - Indianapolis,
Orleans - French Lick) from Brendan's Mississippi Rails KMZs (24 Dec 2026; private repo traces/wm, traces/monon), with the tracks of others they ran over: the Pennsylvania in Baltimore, the C.&W.I. in
Chicago (traces/erie/erie_links.geojson), the N.Y.C. into Indianapolis Union Station, the bridge at New Albany (estimated, as for the B.&O.).
Run: python3 -I tools/wm_monon_import.py traces/wm/Western_Maryland.kmz traces/monon/Chicago_Indianapolis__Louisville_Monon.kmz"""
import json, math, os, re, sys, zipfile
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = lambda a, b: math.hypot((a[0] - b[0]) * .775, a[1] - b[1]) * 111195
def kmz(f, want, own):
    F = {}
    for p in re.findall(r'<Placemark.*?</Placemark>', zipfile.ZipFile(f).read('doc.kml').decode('utf8', 'replace'), re.S):
        n = re.search(r'<name>(.*?)</name>', p); c = re.search(r'<LineString>.*?<coordinates>(.*?)</coordinates>', p, re.S)
        if n and c and n[1].strip() in want: F[n[1].strip()] = feat(n[1].strip(), own, [[round(float(v), 6) for v in x.split(',')[:2]] for x in c[1].split()])
    assert len(F) == len(want), set(want) - set(F)
    return [F[w] for w in want]
def feat(n, own, c): return dict(type='Feature', properties=dict(name=n, own=own), geometry=dict(type='LineString', coordinates=c))
def load(f): return json.load(open(os.path.join(H, 'traces', f)))['features']
def cut(c, a, b):
    i, j = (min(range(len(c)), key=lambda k: D(c[k], p)) for p in (a, b)); return [q[:2] for q in (c[i:j + 1] if i <= j else c[j:i + 1][::-1])]
def write(k, F): json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'shortlines', k + '.geojson'), 'w')); print(k, len(F), 'pieces')
P = {f['properties']['name'] + str(len(f['geometry']['coordinates'])): f['geometry']['coordinates'] for f in load('prr/prr.geojson')}
W = kmz(sys.argv[1], ['Fulton Jct Baltimore to Owings Mills MD', 'Owings Mills MD to Westminster MD', 'Westminster MD to Union Bridge MD', 'Union Bridge MD to Hagerstown MD', 'Hagerstown MD to Williamsport MD', 'Cherry Run WV to Williamsport MD',
    'Cherry Run MD to Knobmont (Cumberland) MD', 'Cumberland MD to West Virginia Central Jct', 'Pearson WV to West Virginia Central Jct (Westernport)', 'Durbin WV to South Elkins WV', 'Cumberland wye'], 'wm')
calvert = P['Baltimore abandoned14']; tunnel = next(f['geometry']['coordinates'] for f in load('prr/prr.geojson') if f['properties']['name'] == 'Baltimore MD to Landover MD')
W.append(feat('Baltimore: the tunnels, Pennsylvania Station - Fulton Junction (Pennsylvania)', 'prr', cut(tunnel, (-76.61732, 39.30859), (-76.64636, 39.30245))))
W.append(feat('Baltimore: Pennsylvania Station to the Northern Central (Pennsylvania)', 'prr', [tunnel[0][:2] if D(tunnel[0], (-76.61732, 39.30859)) < 30 else [-76.61732, 39.30859], [-76.615837, 39.307715]] + cut(calvert, (-76.61287, 39.3064), (-76.61082, 39.29887)) + [[-76.60997, 39.29799], [-76.60962, 39.29781], [-76.6076, 39.2979], [-76.6066, 39.2975], [-76.6060, 39.2966]]))   # the last 300 m into Hillen Station: Claude
write('wm', W)
M = kmz(sys.argv[2], ['Rennselaer IN to Dyer IN', 'Monticello IN to Rensselaer IN', 'Monticello IN to Delphi IN', 'Delphi IN to Indianapolis', 'Medaryville IN to Lafayette IN', 'Crawfordsville IN to Lafayette IN', 'Crawfordsville IN to Cloverdale IN',
    'Cloverdale IN to Ellettsville IN', 'Bloomington to Hunters', 'Bloomington IN to Bedford IN', 'new alignment Quarry Jct to Harrodsburg', 'Bedford IN to Salem IN', 'New Albany IN to Salem IN', 'Orleans to French Lick'], 'monon')
E = load('erie/erie_links.geojson'); cwi = [f for f in E if f['properties']['own'] == 'cwi']
for f in cwi: M.append(feat(f['properties']['name'], 'est:cwi' if f['properties'].get('est') else 'cwi', f['geometry']['coordinates']))
J = load('shortlines/monon_dyer_state_line_brendan.geojson')[0]['geometry']['coordinates']      # Brendan's trace, 26 Dec 2026
w = next(f for f in cwi if 'State Line - Pullman' in f['properties']['name'])['geometry']['coordinates']; k = min(range(len(w)), key=lambda i: D(w[i], J[-1]))
while D(w[k], J[-1]) < 200 or w[k][1] < J[-1][1]: k += 1
next(f for f in M if 'State Line - Pullman' in f['properties']['name'])['geometry']['coordinates'] = w[k:]      # the C. & W. I. from the join only: the Monon has its own track beside it before that
M.append(feat('Dyer - Hammond - State Line (Brendan)', 'monon', J)); M.append(feat('State Line, on to the C. & W. I. (join, Claude)', 'monon', [J[-1], w[k]])); print('join', round(D(w[k], J[-1])), 'm')
nyc = next(f['geometry']['coordinates'] for f in load('nyc/nyc_mw.geojson') if f['properties'].get('name') == 'Indiapolis IN to IN/OH State Line')
M.append(feat('Massachusetts Avenue - Indianapolis Union Station (New York Central)', 'nyc', [[-86.15989, 39.762092]] + cut(nyc, (-86.15854, 39.76205), (-86.14018, 39.78))))
M.append(feat('New Albany - Louisville Union Station by the K. & I. Bridge and the south side of the city, the printed 6.6 miles (Claude)', 'est:monon', [M[12]['geometry']['coordinates'][-1], [-85.8035, 38.2815], [-85.8015, 38.2722], [-85.7990, 38.2660], [-85.7990, 38.2370], [-85.7950, 38.2325], [-85.7740, 38.2310], [-85.7690, 38.2350], [-85.769, 38.247]]))
write('monon', M)
