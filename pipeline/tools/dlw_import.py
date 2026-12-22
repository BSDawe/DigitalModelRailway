"""Delaware, Lackawanna & Western track from Brendan's Mississippi Rails KMZ (22 Dec 2026; private repo traces/dlw/) to traces/dlw/dlw.geojson: every piece of the railway but the sidings, structures, mine
branches and pre-1948 alignments (SKIP). Usage: python3 -I tools/dlw_import.py doc.kml out.geojson"""
import json, sys, xml.etree.ElementTree as ET
SKIP = ('Old route', 'Auchincloss', 'Warnertown', 'Ice Pond', 'Mountain Home', 'Pettibone', 'Keyser Valley', 'National Mine', 'Sibley Mine', 'Winton Branch', 'Pancoast', 'Diamond Branch', 'Green Ridge', 'Stone Quarry',
        'Chester Furnace', 'Chester Jct', 'Franklin Jct to McAfee', 'Cincinnatus', 'Montrose', 'Martins Creek PA', 'Wind Gap PA', 'Pen Argyl PA')
tg = lambda e: e.tag.split('}')[-1]; F = []
def walk(e, path):
    n = next((c.text for c in e if tg(c) == 'name'), '') or ''
    if tg(e) == 'Placemark':
        if any(k in path for k in ('Siding', 'Structure')) or any(k in n for k in SKIP): return
        for g in e.iter():
            if tg(g) == 'LineString':
                c = [[round(float(v), 7) for v in p.split(',')[:2]] for p in next(q.text for q in g if tg(q) == 'coordinates').split()]
                if len(c) > 1: F.append(dict(type='Feature', properties=dict(name=n, own='dlw'), geometry=dict(type='LineString', coordinates=c)))
        return
    for c in e:
        if tg(c) in ('Document', 'Folder', 'Placemark'): walk(c, path + '/' + n)
walk(ET.parse(sys.argv[1]).getroot(), '')
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Delaware Lackawanna & Western RR KMZ', features=F), open(sys.argv[2], 'w')); print(len(F), 'pieces')
