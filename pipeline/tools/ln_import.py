"""traces/ln/ln.geojson: the Louisville & Nashville from Brendan's Mississippi Rails KMZ (29 Dec 2026; private repo traces/ln/), the pieces its passenger trains used in 1948 (KEEP, by their number in the file; '#n' in the name). Old alignments, mine spurs, sidings and yards are left out. tools/ln_gen/towns.json: the file's town points.
Run: python3 -I tools/ln_import.py Louisville__Nashville.kmz"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; O = []
def walk(e, p):
    for c in e:
        t = c.tag.split('}')[-1]
        if t in ('Folder', 'Document'): walk(c, p + [(c.findtext(K + 'name') or '').strip()])
        elif t == 'Placemark':
            for l in c.iter(K + 'coordinates'): O.append(((c.findtext(K + 'name') or '').strip(), '/'.join(p[2:]), [[round(float(a), 6) for a in x.split(',')[:2]] for x in l.text.split()]))
walk(ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')), [])
KEEP = {0, 1, 43, 60, 103, 104, 105, 153, 154, 576, 577, 683, 684, 685, 686, 687, 688, 696, 701, 704, 713, 718, 720, 721, 728, 733, 734, 747, 749, 750, 757, 759, 760, *range(762, 770), 771, 772, 778, 779, 780, 783, 784, 785, 788, 789, 790, 791, 792, 800, 819, 820, 821, 822, 824, 825, 827, 828, 829, 831,
        1007, 1014, *range(1367, 1386), 1388, 1389, 1390, 1391, 1393, 1394, 1395, 1396, 1399, 1430, 1442, 1443, 1479, 1480, 1585, 1586, 1634, 1662, 1663, 1806, 1812, 1817, 1820, 1821, 1822, 1823, 1826}
F = [dict(type='Feature', properties=dict(name=f'{O[i][0]} #{i}', own='nc' if i == 747 else 'ln'), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(O[i][2]) if not k or p != O[i][2][k - 1]])) for i in sorted(KEEP)]      # 747: over the Nashville, Chattanooga & St. Louis, its subsidiary
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Louisville & Nashville KMZ', features=F), open(os.path.join(H, 'traces', 'ln', 'ln.geojson'), 'w'))
T = {}
for n, f, c in O:
    if len(c) == 1 and 'Towns' in f and n: T.setdefault(f.split('/')[-1].split()[0], {}).setdefault(n.replace('.', '').strip(), c[0])
json.dump(T, open(os.path.join(H, 'tools', 'ln_gen', 'towns.json'), 'w'), indent=0); print(len(F), 'pieces;', {k: len(v) for k, v in T.items()})
