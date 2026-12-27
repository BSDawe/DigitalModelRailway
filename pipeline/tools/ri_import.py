"""traces/rock/rock.geojson: the Rock Island system from Brendan's Mississippi Rails KMZ (26 Dec 2026; private repo traces/rock/): the folders of routes (Rock Island Routes, Chicago Rock Island & Gulf), each piece with its number in the file ('#n'), without the lines it
ran over (cut from their owners' in tools/ri_hosts.py), gone or built later (the Atlantic cut-off of 1953), the mines' and quarries'. Old alignments get cost 3: used only where the present line is missing. Run: python3 -I tools/ri_import.py traces/rock/Chicago_Rock_Island__Pacific.kmz traces/rock/Trinity__Brazos_Valley_Ry.kmz [-v]"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []
LEFT = r'Cutoff|CRI&P 1953|1953-1980|Spur$|mine spur|Lead$|Clinton IA|Noels IA|Elmira|Asher|Lindsay|Lehigh|Ardmore|to Frisco Jct|Cotton Plant|Jacksonport|Wiville|Kensett|Hollandale|Jasper|Griswold|Cashion|Grandfield|Jimkurn|Sherrin|Dalhart to Morse|Coal Valley|Carrollton|Waverly IA|Harlan IA$|Monroe IA to Newton|Dardanelle|Stillings|Bennett IA|Lime City|Wilton IA$|Anthony KS_'
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split()]
                if len(co) > 1 and re.search('Rock Island Routes|Rock Island & Gulf', '/'.join(p)): O.append((g('name'), co, g('description')))
walk(ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')), [])
for i, (n, c, d) in enumerate(O):
    if re.search('trackage rights', d) and '1953' not in d or re.search(LEFT, n) or re.search(LEFT, d) and '1869' not in d:
        if '-v' in sys.argv: print('left out:', i, n)
        continue
    own = 'rock'
    if n == 'Chicago to Joliet': c = [p for p in c if p[1] < 41.781]       # on to La Salle Street beside the New York Central: tools/ri_hosts.py
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own=own, **(dict(cost=3.0) if 'old alignment' in n else {})), geometry=dict(type='LineString', coordinates=[p for j, p in enumerate(c) if not j or p != c[j - 1]])))
O.clear()                                                           # the Burlington-Rock Island (Trinity & Brazos Valley KMZ, the second file): Dallas - Waxahachie on the M.-K.-T.
def walk2(e):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk2(c)
        elif q(c) == 'Placemark':
            n = next(((x.text or '').strip() for x in c if q(x) == 'name'), '')
            if n in ('Houston TX to Teague TX', 'Teague TX to Waxahachie TX', 'Waxahachie TX to Dallas'):
                for l in c.iter():
                    if q(l) == 'coordinates': F.append(dict(type='Feature', properties=dict(name=n, own='mkt' if n.endswith('Dallas') else 'rock'), geometry=dict(type='LineString', coordinates=[[round(float(a), 6) for a in s.split(',')[:2]] for s in l.text.split()])))
walk2(ET.fromstring(zipfile.ZipFile(sys.argv[2]).read('doc.kml')))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Chicago Rock Island & Pacific KMZ', features=F), open(os.path.join(H, 'traces', 'rock', 'rock.geojson'), 'w')); print(len(F), 'pieces of', len(O))
