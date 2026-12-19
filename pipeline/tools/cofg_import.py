"""Central of Georgia track (Brendan, 18 Dec 2026, "for the Macon leg" of the Panama City - Atlanta through Pullman): his Central_of_Georgia_ga.kmz and Central_of_Georgia.kmz
(Mississippi Rails, Tony Howe and David Price; private repo traces/cofg/). Writes traces/cofg/cofg.geojson: every line piece of both files (duplicates are harmless)."""
import json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'traces', 'cofg')
feats = []
for fn in ('Central_of_Georgia_ga.kmz', 'Central_of_Georgia.kmz'):
    k = zipfile.ZipFile(os.path.join(SRC, fn)).read('doc.kml').decode()
    for m in re.finditer(r'<Placemark>.*?</Placemark>', k, re.S):
        n = re.search(r'<name>(.*?)</name>', m.group(0)); n = n.group(1).replace('&amp;', '&') if n else ''
        for c in re.findall(r'<LineString>.*?<coordinates>(.*?)</coordinates>', m.group(0), re.S):
            pts = [[round(float(v), 7) for v in x.split(',')[:2]] for x in c.split()]
            if len(pts) > 1: feats.append(dict(type='Feature', properties=dict(name=n, src=fn), geometry=dict(type='LineString', coordinates=pts)))
json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(HERE, 'traces', 'cofg', 'cofg.geojson'), 'w'))
print(len(feats), 'pieces')
