"""traces/drg/drg.geojson: the Denver & Rio Grande Western from Brendan's Mississippi Rails KMZ (27 Dec 2026; private repo traces/drg/). Run: python3 -I tools/drg_import.py traces/drg/Denver__Rio_Grande_Western.kmz
Property 'g': the graph a piece is in. 's' and 'n': Denver - Pueblo, the paired track of the Rio Grande and the Santa Fe, southbound trains on the western line and northbound on the eastern one, put together from the two railways' tracks where they cross
(Sedalia, Palmer Lake, Buttes). Both railways' tables (Rio Grande Table 1, Santa Fe Table 9) print whose station each direction uses, and the letters fit this at every place. The old line by Thistle and Swallows, as in 1948 (landslide 1983, reservoir 1970s)."""
import json, math, os, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; P = []
for c in ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')).iter(K + 'Placemark'):
    for q in c.iter(K + 'coordinates'): P.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in q.text.split()]))
def get(n, i=0): return [c for m, c in P if m == n][i]
def D(a, b): return math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1]) * 111195
def nr(L, p): return min(range(len(L)), key=lambda i: D(L[i], p))
def dense(L, step=60):
    o = [L[0]]
    for a, b in zip(L, L[1:]): n = max(1, int(D(a, b) / step)); o += [[round(a[0] + (b[0] - a[0]) * k / n, 6), round(a[1] + (b[1] - a[1]) * k / n, 6)] for k in range(1, n + 1)]
    return o
F = []
def add(name, c, own='drg', g='m', **k): F.append(dict(type='Feature', properties=dict(name=name, own=own, g=g, **k), geometry=dict(type='LineString', coordinates=c)))
def cut(key, a, b): R = [p[:2] for p in V[key]['route']]; i, j = nr(R, a), nr(R, b); return R[i:j + 1] if i <= j else R[j:i + 1][::-1]
V = {l['key']: l for l in json.load(open(os.path.join(H, 'viz_data.json')))['lines']}
DEN, OLD = [-105.0005, 39.7535], [-104.994913, 39.757822]                    # Denver Union Station, the tracks behind the building; the point the U.P. and others had (terminal_track.STATIONS carries them on)
SLC = [-111.905436, 40.7624]                                                # the Rio Grande depot, Salt Lake City, 300 South; on the station track
# Denver - Pueblo
S = get('Denver abandoned')[::-1]; R = get('Denver CO to Florence CO', 1)[::-1] + get('Crews to Colorado Springs') + get('Denver CO to Florence CO', 0)[::-1]
if '029s' in V: raise SystemExit('run on a viz without the split Santa Fe line')
A = dense([p[:2] for p in V['atsf_029']['route']][::-1]); PUE = V['atsf_029']['route'][0][:2]        # Denver -> Pueblo
X = ([-104.9927, 39.70727], [-104.95667, 39.43677], [-104.90858, 39.12645], [-104.71102, 38.70931], PUE)      # Denver, Sedalia, Palmer Lake, Buttes, Pueblo Union Depot
r, a = [nr(R, x) for x in X], [nr(A, x) for x in X]; print('crossings', [round(D(R[i], A[j])) for i, j in zip(r, a)])
R[r[4]] = PUE
for g, d in (('s', (1, 0, 1, 0)), ('n', (0, 1, 0, 1))):                     # which stretches are on the Rio Grande's own track
    add('Union Station - Denver', [DEN] + S[::1][0:1] * 0 + S + R[1:r[0] + 1], 'drg', g); last = R[r[0]]
    for i, own in enumerate(d):
        L = (R[r[i]:r[i + 1] + 1] if own else A[a[i]:a[i + 1] + 1]); L = [last] + L[1:]; last = L[-1]
        add(f'Denver - Pueblo {"south" if g == "s" else "north"}bound {i + 1}', L, 'drg' if own else 'atsf', g)
# Pueblo - Ogden
W = R[r[4]:]; Q = get('Old route Swallows to Pueblo'); i, j = nr(W, Q[-1]), nr(W, Q[0]); print('Swallows', round(D(W[i], Q[-1])), round(D(W[j], Q[0])))
add('Pueblo - Swallows', W[:i + 1] + Q[::-1]); add('Swallows - Florence', [Q[0]] + W[j + 1:])
for n in ('Florence CO to Canon City CO', 'Canon City CO to Texas Creek CO', 'Texas Creek CO to Salida CO', 'Salida CO to Leadville CO', 'Malta CO to Rock Creek CO', 'Glenwood Springs CO to Rock Creek (Minturn)', 'Glenwood Springs west old alignment', 'Rifle to Glenwood Springs CO',
          'Rifle Creek to Grand Junction CO', 'Grand Jct to CO/UT State Line', 'CO/UT State Line to Pleasant Valley Jct (Colton) UT', 'Provo UT to Springville UT', 'Salt Lake City UT to Provo UT', 'Salt Lake City to Centerville', 'Centerville UT to Ogden UT', 'Ogden trackage existing',
          'Salt Lake City station lead', 'Grand Jct to Montrose CO', 'Durango to Chama', 'Chama NM to Antonito CO', 'Antonito CO to Alamosa CO', 'Alamosa CO to Garland CO', 'La Veta Pass New Route', 'Walsenburg to La Veta', 'Walsenburg to Southern Jct', 'Pueblo trackage',
          'Arboles old route', 'Durango CO to Silverton CO', 'Thistle to Manti UT', 'Manti to Marysvale UT', 'Moffat Tunnel', 'Craig to Steamboat Springs CO', 'Dotsero Cutoff', 'Utah Jct (Denver) to Steamboat Springs', 'Utah Jct (Denver) to Steamboat Springs CO'): add(n, get(n))
for i in (0, 1): add('La Veta CO to Garland CO', get('La Veta CO to Garland CO', i))
T, O = get('Springville UT to Pleasant Valley UT'), get('Old route'); i, j = sorted((nr(T, O[0]), nr(T, O[-1]))); print('Thistle', round(D(T[i], O[-1])), round(D(T[j], O[0])))
O = O if D(T[i], O[0]) < D(T[j], O[0]) else O[::-1]; add('Springville - Thistle - Colton', T[:i] + O + T[j + 1:])
M = get('Utah Jct (Denver) to Steamboat Springs CO')[-1]
add('Union Station - the Moffat line', [DEN, [-104.9984, 39.7555], [-104.9983, 39.7575], M], est=1)
add('Antonito', [get('Chama NM to Antonito CO')[-1]] + get('Antonito spur')); add('Alamosa', [get('Antonito CO to Alamosa CO')[-1], get('Alamosa CO to Garland CO')[-1]])
add('Salt Lake City, north of the depot', [get('Salt Lake City station lead')[-1], get('Salt Lake City to Centerville')[-1]], est=1)
add('Ogden, Southern Pacific', [get('Ogden trackage existing')[-1]] + cut('spmw15a', [-111.98527, 41.22923], [-111.980151, 41.221252]), 'sp')
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Denver & Rio Grande Western KMZ', features=F), open(os.path.join(H, 'traces', 'drg', 'drg.geojson'), 'w')); print(len(F), 'pieces')
