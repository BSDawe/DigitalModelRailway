"""traces/cbq/cbq.geojson: the Chicago, Burlington & Quincy, the Colorado & Southern and the Fort Worth & Denver City from Brendan's Mississippi Rails KMZ (27 Dec 2026; private repo traces/cbq/), each piece with its number in the file ('#n'), without the sidings, structures, mines' spurs and the
Colorado & Southern's narrow gauge and its old line Denver - Pueblo (its trains ran on the Rio Grande's and the Santa Fe's: tools/cbq_hosts.py). 'cost' 3: old alignments and unnamed pieces, used only where nothing else is there. Run: python3 -I tools/cbq_import.py traces/cbq/Chicago_Burlington__Quincy.kmz [-v]"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = []; F = []
def walk(e, p):
    for c in e:
        t = c.tag.split('}')[-1]; nm = next(((x.text or '').strip() for x in c if x.tag.split('}')[-1] == 'name'), '')
        if t in ('Folder', 'Document'): walk(c, p + [nm])
        elif t == 'Placemark':
            ds = next(((x.text or '') for x in c if x.tag.split('}')[-1] == 'description'), '')
            for l in c.iter():
                if l.tag.split('}')[-1] == 'LineString':
                    O.append((nm, re.sub(r'<[^>]+>|\s+', ' ', ds), '/'.join(p), [[round(float(a), 6) for a in x.split(',')[:2]] for x in next(x.text for x in l if x.tag.split('}')[-1] == 'coordinates').split()]))
z = zipfile.ZipFile(sys.argv[1]); walk(ET.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.kml')))), [])
HOST = {3: '', 4: 'nyc', 276: 'rock', 277: 'wab', 353: 'np', 354: 'np', 355: 'np'}      # trackage rights: the Alton (Gulf, Mobile & Ohio), New York Central, Rock Island, Wabash, Northern Pacific
LEFT = r'Kansas City to Mexico|Golden|Utah Jct to Longmont|Denver to Gulf Jct|Franceville|McFerren|Manitou Jct|Omaha Freight Yards|Pueblo trackage'
for i, (n, d, f, c) in enumerate(O):
    if len(c) < 2 or re.search(r'Sidings|Structures|South Park|Leadville|Black Hills|Deadwood Central', f) or re.search(LEFT, n) or re.search(r'[Ss]pur\b|[Mm]ine\b|Sput|coal dock|quarry|wye$', n):
        if '-v' in sys.argv and not re.search('Sidings|Structures', f): print('left out', i, n)
        continue
    if '-v' in sys.argv: print(i, n, '|', d[:230])
    low = i != 106 and re.search(r'[Uu]ntitled|abandoned|old line|Abandoned', n)
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own=HOST.get(i, 'cbq'), **(dict(cost=3.0) if low else {})), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Chicago Burlington & Quincy KMZ', features=F), open(os.path.join(H, 'traces', 'cbq', 'cbq.geojson'), 'w')); print(len(F), 'pieces of', len(O))
