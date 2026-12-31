"""traces/mp/mp.geojson: the Missouri Pacific Lines, the Missouri-Illinois, the Rio Grande Southern and the Doniphan, Kensett & Searcy, from Mississippi Rails' KMZs (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/mp/), by number in the file: only the lines with passenger trains in May 1948. Run: python3 -I tools/mp_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    p = os.path.join(H, 'traces', 'mp', fn); O = []
    def walk(e):
        for c in e:
            t = c.tag.split('}')[-1]
            if t in ('Folder', 'Document'): walk(c)
            elif t == 'Placemark':
                for g in c.iter(K + 'LineString'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
    if fn.endswith('.kml'): walk(ET.parse(p).getroot()); return O
    z = zipfile.ZipFile(p); walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml'))))); return O
def add(fn, tag, keep):
    O = lines(fn)
    for i, own in keep.items():
        n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]; F.append(dict(type='Feature', properties=dict(name=f'{n} #{tag}{i}', own=own), geometry=dict(type='LineString', coordinates=c)))
# the numbers are the places of the lines in the file; own 'union': the Galveston, Houston & Henderson (half the Katy's, half the International-Great Northern's)
M = (2, 9, 10, 12, 14, 15, 16, 17, 28, 29, 30, 31, 34, 35, 36, 37, 38, 42, 43, 51, 52, 53, 54, 55, 57, 58, 60, 62, 107, 109, 110, 111, 115, 116, 117, 118, 119, 120, 121, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135,
     137, 138, 139, 140, 141, 144, 145, 147, 149, 150, 151, 153, 154, 155, 157, 158, 159, 160, 171, 172, 173, 185, 186, 187, 188, 189, 190, 197, 198, 199, 200, 201, 203, 204, 205, 207, 217, 218, 220, 221, 222, 223, 224, 226, 230, 231,
     232, 233, 245, 246, 250, 251, 252, 253, 257, 261, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 679, 680, 682, 683, 685, 686, 687, 688, 689, 690, 691, 692, 693, 694, 696, 697, 698, 700, 701, 703, 704, 705, 706, 707, 710,
     711, 720, 721, 722, 728, 731, 734, 735, 736, 737, 738, 739, 740, 741, 745, 746, 765, 767, 854, 856, 857, 858, 860, 863, 864, 865, 866, 867, 868, 872, 873, 874, 875, 876, 877, 878, 879, 952)
add('Missouri_Pacific.kmz', 'P', {**{i: 'mp' for i in M}, **{i: 'mi' for i in (845, 846, 847, 849, 852)}})
add('Texas_State_Map.kmz', 'X', {i: 'union' for i in (1277, 1278, 1280)}); add('Texas_State_Map.kmz', 'X', {1053: 'tp', 1061: 'tp'}); [f['geometry'].update(coordinates=f['geometry']['coordinates'][-5:] if f['properties']['name'].endswith('#X1053') else f['geometry']['coordinates'][:4]) for f in F if f['properties']['name'].endswith(('#X1053', '#X1061'))]      # the Texas & Pacific at Fort Worth: only the last mile, till that railway comes in
add('Nebraska_State_Map.kmz', 'N', {124: 'up'}); add('Colorado_State_Map.kmz', 'C', {i: 'rgs' for i in (424, 425, 428, 429)}); add('Arkansas_State_Map.kml', 'R', {73: 'dks'})
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'mp', 'mp.geojson'), 'w')); print(len(F), 'pieces')
for f in F:
    if f['properties']['name'].split('#')[-1][0] in 'XCRN': print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
