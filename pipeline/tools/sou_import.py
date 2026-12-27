"""traces/sou/sou.geojson: the Southern Railway System from Brendan's Mississippi Rails KMZ (27 Dec 2026; private repo traces/sou/), each piece with its number in the file ('#n'), without the sidings, spurs, structures and yard plans (but for those named in KEEP) and the lines gone or built later (LEFT).
'cost' 3: old alignments, wyes, unnamed pieces: used only where nothing else is there. Run: python3 -I tools/sou_import.py traces/sou/Southern_Railway.kmz [-v]"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; O = []; F = []
def walk(e, p):
    for c in e:
        t = c.tag.split('}')[-1]
        if t in ('Folder', 'Document'): walk(c, p + [(c.findtext(K + 'name') or '').strip()])
        elif t == 'Placemark':
            for l in c.iter(K + 'LineString'):
                O.append(((c.findtext(K + 'name') or '').strip(), re.sub(r'<[^>]+>|\s+', ' ', c.findtext(K + 'description') or ''), '/'.join(p[2:]), [[round(float(a), 6) for a in x.split(',')[:2]] for x in l.findtext(K + 'coordinates').split()]))
walk(ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')), [])
KEEP = {640, 1626, 1628, 1791, 1792}      # New Orleans Terminal Station's lead, Chattanooga Terminal Station's, the way into Memphis Union Station
LEFT = {11, 13, 14, 22, 25, 26, 573, 579, 915, 957, 960, 2145, 2159, 2160, 2190, 2220, 2221, 2232, 2250, 2251, 2268, 2316, 2422}
OLD = {39, 2140, 2141, 2142, 2143, 2144}          # cheaper than the later line beside them; old alignments in use in 1948
HOST = {2245: 'acl', 2274: 'acl', 2275: 'acl', 2328: 'ln'}      # trackage rights: the Atlantic Coast Line; the Nashville, Chattanooga & St. Louis (the L. & N.'s subsidiary, in its colour)
for i, (n, d, f, c) in enumerate(O):
    side = re.search(r'[Ss]purs|[Ss]iding|Structures|Yard|Sanborn|Maps', f)
    if len(c) < 2 or i in LEFT or side and i not in KEEP: continue
    if '-v' in sys.argv: print(i, f, '|', n, '|', d[:200])
    low = re.search(r'[Uu]ntitled|[Ss]pur|wye|abandoned$|old route|Old NOT|old wye|old AGS', n) and i not in OLD and i not in KEEP
    own = HOST.get(i, 'sou'); k = dict(cost=.3) if i in OLD else dict(cost=3.0) if low else {}
    if i == 7: k['est'] = 1                                       # Portsmouth - Shoulders Hill: 'abandoned by 1940'; the way in 1948 is not known
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own=own, **k), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Southern Railway KMZ', features=F), open(os.path.join(H, 'traces', 'sou', 'sou.geojson'), 'w')); print(len(F), 'pieces of', len(O))
