"""Mississippi Rails short-line KMZ -> traces/shortlines/<key>.geojson (only the pieces the trains use; the KMZ stays in the private repo).

  python3 tools/shortlines_import.py <private clone>/pipeline/traces/shortlines/X.kmz KEY ["piece name" ...]

With piece names, only placemarks whose name starts with one of them are kept; without, every LineString. Piece order is kept, so the
build's _c(key, piece, point) references stay put. Extra hand pieces (ties onto another railway) are added by EXTRA below."""
import json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# key -> [(name, desc, own, [[lon, lat], ...])]: ties onto another railway's track, drawn in its colour
EXTRA = {'dm': [('Bay City: NYC connection to the station (Brendan, 14 Dec 2026)', 'Brendan: the NYC track the D&M used into the Bay City NYC station, missing from the Mississippi Rails trace', 'nyc',
                  [[-83.88792100963065, 43.60487057497644], [-83.88752581676542, 43.60477629839816], [-83.88714476197734, 43.6047455307559], [-83.88690415869399, 43.60475689124767], [-83.88671727468692, 43.60479296362581], [-83.88652983276657, 43.60484483740049], [-83.88507127837946, 43.6053356823143], [-83.88412523569106, 43.60568974407015], [-83.88370364345627, 43.60586857610796], [-83.88292264364922, 43.60618616089316], [-83.88193950279621, 43.60650789453439], [-83.8814929752958, 43.60663006252689], [-83.87542226664067, 43.60787798806709], [-83.87208292757043, 43.60855054210645], [-83.87145071263667, 43.60867316929629], [-83.86733179635074, 43.60899163813925], [-83.86684354371432, 43.60905762849163], [-83.86376002642737, 43.6097906076339], [-83.86348673134253, 43.60984154698189], [-83.86046662313383, 43.61017241545654], [-83.86017561889796, 43.61021835351271], [-83.85955386280138, 43.61035296634277], [-83.85888802955655, 43.610498609123], [-83.85825294734352, 43.61070016879286], [-83.85779471555685, 43.610841793573]])],
         'bar': [('Northern Maine Junction connecting track (Brendan, 6 Dec 2026)', 'Brendan: the connecting track at Northern Maine Junction, Maine Central to the B&A', 'bar',
                   [[-68.85786709958252, 44.78963632957481], [-68.8587979514384, 44.78993474199606], [-68.85882044102317, 44.78993455742304], [-68.86168939057718, 44.7906183969537], [-68.86205189904082, 44.79076284724852], [-68.86236164995256, 44.79090710694999], [-68.86270762044543, 44.79113890335456], [-68.86286033604924, 44.79127877279459], [-68.86307095822336, 44.79148815514027], [-68.86323622524034, 44.79168192620187], [-68.86337384252505, 44.79188764172986], [-68.86347916200702, 44.79213732657779], [-68.86359564225614, 44.79243849659021], [-68.86357341915145, 44.79276488294105], [-68.86281081714272, 44.79627885766723], [-68.86257204581901, 44.79715628405961], [-68.86247008088326, 44.79746807160058], [-68.86220719565777, 44.79785284538833], [-68.8618215651729, 44.798274675763], [-68.86077766998598, 44.79929887849364]])],
         'tcgb': [('Gila Bend junction to Gila (SP)', 'Southern Pacific main line from the junction to the SP station (Claude: along the SP line on file)', 'sp',
                   [[-112.7091694233609, 32.9473114488769], [-112.725702, 32.944401]])]}
# key -> [(KML beside the KMZ, own, name, start point)]: another railway's line, cut from the start point (where it meets this one) to its end
# key -> [(geojson in the public tree, piece name prefix, own, box)]: another railway's track already on file, the part inside the box
EXTRA_GJ = {'sjlc': [('traces/maritimes/newengland.geojson', 'Canadian Pacific', 'cp', (-72.04, -72.0, 44.40, 44.43))],   # St. Johnsbury: the StJ&LC runs into Union Station over CP track by trackage rights from its junction (Brendan, 7 Dec 2026)
            'bar': [('traces/maritimes/mec.geojson', 'Maine Central: Waterville ME to Bangor ME', 'mec', (-68.88, -68.75, 44.77, 44.82))]}   # Bangor - Northern Maine Junction over the Maine Central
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
    for fn, pre, own, (x0, x1, y0, y1) in EXTRA_GJ.get(key, []):
        for f in json.load(open(os.path.join(HERE, fn)))['features']:
            if not f['properties']['name'].startswith(pre): continue
            run = [p for p in f['geometry']['coordinates'] if x0 <= p[0] <= x1 and y0 <= p[1] <= y1]
            if len(run) > 1: feats.append(dict(type='Feature', properties=dict(name=f['properties']['name'] + ' (part)', desc=f['properties'].get('note', ''), own=own), geometry=dict(type='LineString', coordinates=run)))
    for fn, own, nm, start in EXTRA_KML.get(key, []):
        c = [tuple(map(float, p.split(',')[:2])) for p in re.search(r'<coordinates>(.*?)</coordinates>', open(os.path.join(os.path.dirname(kmz), fn)).read(), re.S).group(1).split()]
        A = LineString(c); fa = A.project(Point(start)); i = next(k for k in range(len(c)) if A.project(Point(c[k])) > fa)
        feats.append(dict(type='Feature', properties=dict(name=nm, desc='Mississippi Rails trace, cut at the junction', own=own),
                          geometry=dict(type='LineString', coordinates=[list(start)] + [list(p) for p in c[i:]])))
    out = os.path.join(HERE, 'traces', 'shortlines', key + '.geojson')
    json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'), separators=(',', ':'))
    print(out, len(feats), 'pieces:', '; '.join(f['properties']['name'] for f in feats))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3:])
