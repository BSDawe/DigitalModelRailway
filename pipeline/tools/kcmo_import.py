"""traces/kcmo/kcmo.geojson: the Ferrocarril Kansas City, Mexico y Oriente as it was in 1948, from the Chihuahua al Pacifico KMZs Brendan sent (24 Dec 2026; private repo traces/kcmo/chp_hist.zip): the lines built by the K.C.M.& O. and the F.C.K.C.M.y O. with the
old ways given up later (San Blas - Sufragio, the Creel and Bocoyna loops), without the line changes and connectors of 1963 and 1967, the yards and the North Western (Mexico Northwestern). Stations: timetables_atsf points from the same collection's second file.
Run: python3 -I tools/kcmo_import.py traces/kcmo/chp_hist.zip"""
import io, json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; F = []
Z = zipfile.ZipFile(sys.argv[1]); doc = zipfile.ZipFile(io.BytesIO(Z.read('_FC_Chihuahua_al_Pacifico_20250316.kmz'))).read('doc.kml')
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            d = re.sub(r'\s+', ' ', re.sub('<[^>]*>', ' ', g('description'))); f = '/'.join(p)
            if not re.search(r'principal/L.nea Q$|aband/L.nea Q$', f) or re.search(r'^\W*196[37] constr', d) or 'conexi' in d: continue
            nw = 'Chihuahua & Pacific' in d[:60]             # the Mexico North Western's track: only La Junta - Minaca and Tabalaopa - Chihuahua, which these trains used
            for l in c.iter():
                if q(l) == 'LineString':
                    co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in next(x.text for x in l if q(x) == 'coordinates').split()]
                    if nw and abs(co[0][0] + 107.33077) > .001:
                        i = min(range(len(co)), key=lambda k: (co[k][0] + 106.07041) ** 2 + (co[k][1] - 28.62256) ** 2); co = co[:i + 1]
                    F.append(dict(type='Feature', properties=dict(name=f'K.C.M.& O. {d[:40]} #k{len(F)}', own='kcmo'), geometry=dict(type='LineString', coordinates=co)))
walk(ET.fromstring(doc), [])
json.dump(dict(type='FeatureCollection', source='FC Chihuahua al Pacifico KMZ (Brendan, 24 Dec 2026)', features=F), open(os.path.join(H, 'traces', 'kcmo', 'kcmo.geojson'), 'w')); print(len(F), 'pieces', [(f['properties']['name'][11:], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1]) for f in F])
