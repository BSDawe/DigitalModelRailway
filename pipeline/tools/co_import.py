"""traces/co/co.geojson: the Chesapeake & Ohio and the Pere Marquette from Brendan's two Mississippi Rails KMZs (24 Dec 2026; private repo traces/co/), each piece with its number in its file ('#n', the Pere Marquette's '#pn'), without the logging spurs, the
Columbus and Marion yard plans (but for the tracks into Union Station) and the pieces gone before 1948. 'yard': spurs, wyes and unnamed pieces, which co_track.py keeps the trains off where there is another way.
Run: python3 -I tools/co_import.py traces/co/Chesapeake__Ohio.kmz traces/co/Pere_Marquette.kmz"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; F = []
SKIP = {'': {34, 52, 82, 83, 81, 113, 276}, 'p': {6, 16, 17, 20, 21, 28, 54, 62, 158, 164, 165, 25, 26, 27, 29}}       # gone before 1948 (113 built that year, for coal)
KEEP = {322, 323}                                                 # of the Columbus plan: Union Station - Parsons Yard
def pieces(fn):
    O = []; z = zipfile.ZipFile(fn)
    def walk(e, p):
        for c in e:
            if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
            elif q(c) == 'Placemark':
                nm = next(((x.text or '').strip() for x in c if q(x) == 'name'), '')
                for l in c.iter():
                    if q(l) != 'LineString': continue
                    co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split()]
                    if len(co) > 1: O.append((nm, co, p[-1]))
    walk(ET.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.kml')))), []); return O
for pre, fn in zip(('', 'p'), sys.argv[1:]):
    for i, (n, c, f) in enumerate(pieces(fn)):
        if i in SKIP[pre] or f in ('Columbus', 'Marion', 'From 1937 Maps', 'logging spurs') and i not in KEEP: continue
        y = dict(yard=1) if re.search(r'Untitled Path|spur|wye|mine\b|belt|Belt|Turntable', n) and not (pre == 'p' and i == 48) else {}
        F.append(dict(type='Feature', properties=dict(name=f'{n} #{pre}{i}', own='co', **y), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Chesapeake & Ohio and Pere Marquette KMZs', features=F), open(os.path.join(H, 'traces', 'co', 'co.geojson'), 'w')); print(len(F), 'pieces')
