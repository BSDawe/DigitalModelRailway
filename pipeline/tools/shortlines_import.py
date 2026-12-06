"""Mississippi Rails short-line KMZ -> traces/shortlines/<key>.geojson (only the pieces the trains use; the KMZ stays in the private repo).

  python3 tools/shortlines_import.py <private clone>/pipeline/traces/shortlines/X.kmz KEY ["piece name" ...]

With piece names, only placemarks whose name starts with one of them are kept; without, every LineString. Piece order is kept, so the
build's _c(key, piece, point) references stay put. Extra hand pieces (ties onto another railway) are added by EXTRA below."""
import json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# key -> [(name, desc, own, [[lon, lat], ...])]: ties onto another railway's track, drawn in its colour
EXTRA = {'tcgb': [('Gila Bend junction to Gila (SP)', 'Southern Pacific main line from the junction to the SP station (Claude: along the SP line on file)', 'sp',
                   [[-112.7091694233609, 32.9473114488769], [-112.725702, 32.944401]])]}
# key -> [(KML beside the KMZ, own, name, start point)]: another railway's line, cut from the start point (where it meets this one) to its end
EXTRA_KML = {'mne': [('CO_Baldwin_Traverse_City.kml', 'co', 'C&O Kaleva to Traverse City (Mississippi Rails, Baldwin - Traverse City; sent by Brendan, 5 Dec 2026: the C&O link of the M&NE advertisement)',
                      (-86.01197375637108, 44.375022122931256))]}         # the C&O / M&NE crossing at Kaleva
def main(kmz, key, names):
    t = zipfile.ZipFile(kmz).read('doc.kml').decode('utf-8')
    feats = []
    for pm in re.findall(r'<Placemark.*?</Placemark>', t, re.S):
        nm = re.search(r'<name>(.*?)</name>', pm, re.S); nm = nm.group(1).strip() if nm else ''
        if names and not any(nm.startswith(n) for n in names): continue
        ds = re.search(r'<description>(.*?)</description>', pm, re.S); ds = re.sub(r'\s+', ' ', ds.group(1)).strip() if ds else ''
        for c in re.findall(r'<LineString>.*?<coordinates>(.*?)</coordinates>', pm, re.S):
            pts = [[float(v) for v in p.split(',')[:2]] for p in c.split()]
            if len(pts) > 1: feats.append(dict(type='Feature', properties=dict(name=nm, desc=ds.replace('&amp;', '&')), geometry=dict(type='LineString', coordinates=pts)))
    if names: feats.sort(key=lambda f: next(i for i, n in enumerate(names) if f['properties']['name'].startswith(n)))
    for nm, ds, own, pts in EXTRA.get(key, []):
        feats.append(dict(type='Feature', properties=dict(name=nm, desc=ds, own=own), geometry=dict(type='LineString', coordinates=pts)))
    from shapely.geometry import LineString, Point
    for fn, own, nm, start in EXTRA_KML.get(key, []):
        c = [tuple(map(float, p.split(',')[:2])) for p in re.search(r'<coordinates>(.*?)</coordinates>', open(os.path.join(os.path.dirname(kmz), fn)).read(), re.S).group(1).split()]
        A = LineString(c); fa = A.project(Point(start)); i = next(k for k in range(len(c)) if A.project(Point(c[k])) > fa)
        feats.append(dict(type='Feature', properties=dict(name=nm, desc='Mississippi Rails trace, cut at the junction', own=own),
                          geometry=dict(type='LineString', coordinates=[list(start)] + [list(p) for p in c[i:]])))
    out = os.path.join(HERE, 'traces', 'shortlines', key + '.geojson')
    json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'), separators=(',', ':'))
    print(out, len(feats), 'pieces:', '; '.join(f['properties']['name'] for f in feats))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3:])
