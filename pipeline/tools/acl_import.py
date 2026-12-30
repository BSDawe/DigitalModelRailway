"""traces/acl/acl.geojson: the Atlantic Coast Line, the Charleston & Western Carolina, the Columbia, Newberry & Laurens and the Clinchfield from Mississippi Rails' KMZs (Tony Howe and David Price; Brendan's folder, 29 Dec 2026; private repo traces/acl/), the pieces the passenger and mixed trains of May 1948 used (KEEP, by number in the file), and from the state maps the short lines (Georgia Northern, Georgia, Ashburn, Sylvester & Camilla, Albany & Northern, St. Marys, Apalachicola Northern, Atlantic & East Carolina, Mississippi & Alabama) and other railways' track into cities.
Run: python3 -I tools/acl_import.py DIR"""
import json, os, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    z = zipfile.ZipFile(os.path.join(sys.argv[1], fn)); O = []
    def walk(e):
        for c in e:
            t = c.tag.split('}')[-1]
            if t in ('Folder', 'Document'): walk(c)
            elif t == 'Placemark':
                for l in c.iter(K + 'coordinates'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in l.text.split()]))
    walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml'))))); return O
def add(fn, tag, keep, box=None):
    O = lines(fn)
    for i, own in keep.items():
        n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]
        if box and i in box: b = box[i]; c = [p for p in c if b[0] < p[0] < b[2] and b[1] < p[1] < b[3]]
        F.append(dict(type='Feature', properties=dict(name=f'{n} #{tag}{i}', own=own), geometry=dict(type='LineString', coordinates=c)))
A = [10, 11, 13, 14, 15, 16, 17, 23, 37, 38, 39, 40, 44, 47, 49, 50, 51, 52, 54, 55, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 71, 72, 74, 75, 77, 78, 79, 80, 81, 82, 83, 84, 85, 88, 91, 92, 94, 95, 96, 97, 98, 99, 100, 103, 104, 105, 106, 108, 110, 113, 114, 115, 116, 117, 118, 119, 123, 125, 133, 137, 138, 139, 140, 146, 147, 148, 154, 155, 156,
     159, 160, 162, 163, 164, 165, 166, 167, 169, 170, 171, 175, 176, 177, 178, 180, 184, 185, 186, 187, 189, 190, 191, 192, 193, 194, 195, 196, 201]
add('Atlantic_Coast_Line.kmz', 'A', {**{i: 'acl' for i in A}, 31: 'cwc', 32: 'cwc', 182: 'cnl', 183: 'cnl'})
add('Clinchfield.kmz', 'C', {i: 'cln' for i in range(12)})
add('Georgia_State_Map.kmz', 'G', {276: 'gnr', 277: 'gnr', 279: 'gas', 280: 'gas', 281: 'gas', 282: 'aln', 207: 'stm', 65: 'cofg'}, {65: (-84.17, 31.575, -84.14, 31.605)})
add('Florida_State_Map.kmz', 'F', {248: 'apn', 249: 'apn', 61: 'sal', 64: 'sal'}, {61: (-84.85, 30.68, -84.825, 30.70)})
add('North_Carolina_State_Map.kmz', 'N', {101: 'aec', 210: 'sou'})
add('Virginia_State_Map.kmz', 'V', {184: 'rfp'})
add('Alabama_State_Map.kmz', 'L', {945: 'mal'}); add('Mississippi_State_Map.kmz', 'M', {3182: 'mal'})
# Tennessee, Alabama & Georgia; Nelson & Albemarle; Atlantic & Western (Version 568)
add('Tennessee_State_Map.kmz', 'T', {539: 'tag', 80: 'nc', 81: 'nc'}, {80: (-85.33, 35.0, -85.28, 35.05)}); add('Alabama_State_Map_w_Logging.kmz', 'K', {3588: 'tag'})
add('Georgia_State_Map.kmz', 'H', {358: 'tag', 359: 'tag'}); add('Virginia_State_Map.kmz', 'W', {353: 'nal', 50: 'co'}, {50: (-78.64, 37.825, -78.60, 37.86)}); add('North_Carolina_State_Map.kmz', 'O', {235: 'awn', 236: 'awn'})
# Florida East Coast (Version 569)
add('Florida_East_Coast.kmz', 'E', {i: 'fec' for i in (0, 1, 2, 3, 4, 6, 7, 8, 12, 13, 23)})
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'acl', 'acl.geojson'), 'w')); print(len(F), 'pieces')
