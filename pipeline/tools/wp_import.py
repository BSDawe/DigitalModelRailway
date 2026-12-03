"""Western Pacific main line (Brendan, 2 Dec 2026) -> traces/wp/wp_main.geojson (read by up_lines.py).
Source (private repo): traces/msrails/Western_Pacific_Tracks.kml (Mississippi Rails, Tony Howe and David Price).
Kept: the main-line placemarks ("Western Pacific RR Co (1916-1987)") built by 1948, with the lines later abandoned for the Oroville dam (1963) and at Tunnel 15 (1968); the
"1923 reroute" pieces near Salt Lake City; the Loyalton Branch. Left out: pieces built after 1948 (the Oroville dam relocation 1957 - 62, the Tunnel 15 relocation 1966 - 68,
the Elko relocation 1978 - 83: the 1948 line through Elko is traces/sp/wp_elko.geojson), temporary lines, sidings, yards, spurs and the other branches.
Usage: python3 tools/wp_import.py <Western_Pacific_Tracks.kml>"""
import json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k = open(sys.argv[1]).read(); out = []; kept = []
for pm in re.findall(r'<Placemark>(.*?)</Placemark>', k, re.S):
    nm = re.search(r'<name>(.*?)</name>', pm, re.S).group(1).strip()
    ds = re.sub(r'\s+', ' ', (re.search(r'<description>(.*?)</description>', pm, re.S) or [None, ''])[1] if '<description>' in pm else '')
    if not (nm.startswith('Western Pacific RR Co') or nm == '1923 reroute' or 'Loyalton Branch' in nm): continue
    m = re.search(r'(\d{4})(?:-\d{4})? constr', ds)
    if m and int(m.group(1)) > 1948: continue
    if any(int(y) <= 1948 for y in re.findall(r'(\d{4}) aband', ds)): continue
    for c in re.findall(r'<coordinates>(.*?)</coordinates>', pm, re.S):
        pts = [[round(float(x.split(',')[0]), 7), round(float(x.split(',')[1]), 7)] for x in c.split()]
        if len(pts) > 1:
            out.append(dict(type='Feature', properties=dict(own='wp', name=nm, note=ds[:160], src='Mississippi Rails, Western_Pacific_Tracks.kml'), geometry=dict(type='LineString', coordinates=pts)))
            kept.append(f"{nm} {len(pts)}")
json.dump(dict(type='FeatureCollection', features=out), open(os.path.join(HERE, 'traces', 'wp', 'wp_main.geojson'), 'w'))
print(len(out), 'pieces:', '; '.join(kept))
