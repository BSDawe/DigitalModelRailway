"""New Haven track from Brendan's Mississippi Rails KMZ (21 Dec 2026; private repo traces/nh/): the pieces the 1948 passenger trains use, to traces/nh/nh.geojson. New York - Springfield and
New Haven - Stonington stay on the Northeast Corridor file (traces/maritimes/nec.geojson). Pieces given as gone before 1948 are left out by not being listed.
Usage: python3 -I tools/nh_import.py doc.kml out.geojson"""
import json, re, sys
from xml.dom import minidom
USE = '''Stonington CT to CT/RI State Line|CT/RI State Line to Providence RI|Providence RI to Boston Switch RI|East Jct MA to MA/RI State Line|East Jct MA to Readville MA|Back Bay MA to Readville MA|Boston South Station to Back Bay
Providence RI to Pawtucket RI|Boston Switch RI to RI/MA State Line|Millville MA to MA/RI State Line|Worcester MA to Millville MA|Stamford CT to New Canaan CT|Danbury CT to South Norwalk CT|Brookfield Jct to Danbury CT
Berkshire Jct to|Brookfield Jct to New Milford CT|New Milford CT to MA/CT State Line|CT/MA State Line to Rising Jct MA|Pittsfield MA to Rising Jct|Devon CT to Derby Jct|Derby Jct to Ansonia CT|Ansonia CT to Waterbury CT
Waterbury CT to Torrington CT|Torrington CT to Winsted CT|Waterbury CT to Bristol CT|Bristol CT to New Britain CT|Newington Jct to New Britain CT|Hartford CT to Connecticut River|Hartford CT to Manchester CT|Manchester CT to Willimantic CT
Mechanicsville CT to Willimantic CT|Mechanicsville CT to CT/MA State Line|Blackstone MA to MA/CT State Line|Blackstone MA to Franklin MA|Dedham MA to Franklin MA|Boston MA to South Dedham MA|Readville MA existing|Readville MA to Dedham MA
Forest Hills MA to West Roxbury MA|West Roxbury MA to Dedham MA|Canton Jct to Stoughton MA|Stoughton Jct to Easton MA|Roxbury MA to Needham Jct|Needham MA to Cabot MA|Millis MA to Needham MA|Millis MA to MA/RI State Line
Taunton MA to New Bedford MA|Taunton MA to Cranes|Cranes MA to Mansfield MA|Attleboro Jct to Attleboro MA|Weir Jct to Taunton MA|Fall River MA to Myricks MA|Myricks MA to Middleborough MA|Middleborough MA to Taunton MA
Braintree MA to Middleborough MA|Boston MA to Plymouth MA|North Plymouth to Plymouth MA|North Abington MA to Hanover MA|Braintree MA to Cohasset|Cohasset MA to Greenbush MA|Middleborough MA to Yarmouth MA|Yarmouth MA to Hyannis MA
Woods Hole MA to North Falmouth MA|Buzzards Bay MA to North Falmouth MA'''.replace('\n', '|').split('|')
F = []; seen = set()
for pm in minidom.parse(sys.argv[1]).getElementsByTagName('Placemark'):
    nm = [c for c in pm.childNodes if c.nodeName == 'name']; n = nm[0].firstChild.data.strip() if nm and nm[0].firstChild else ''
    if n not in USE: continue
    seen.add(n)
    for c in pm.getElementsByTagName('coordinates'):
        q = [[round(float(v), 7) for v in p.split(',')[:2]] for p in c.firstChild.data.split()]
        if len(q) > 1: F.append(dict(type='Feature', properties=dict(name=n, own='nh'), geometry=dict(type='LineString', coordinates=q)))
assert not set(USE) - seen, set(USE) - seen
# short links by Claude: Stonington (the corridor file ends a mile short of the next piece), Worcester Union Station over the Boston & Albany, Willimantic yard, Pittsfield Union Station (Boston & Albany), New Britain
for pm in minidom.parse(sys.argv[1]).getElementsByTagName('Placemark'):
    nm = [c for c in pm.childNodes if c.nodeName == 'name']
    if nm and nm[0].firstChild and nm[0].firstChild.data.strip() == 'Groton CT to Stonington CT':
        q = [[round(float(v), 7) for v in p.split(',')[:2]] for p in pm.getElementsByTagName('coordinates')[0].firstChild.data.split()]; q = [c for c in q if c[0] > -71.9365]
        F.append(dict(type='Feature', properties=dict(name='Groton CT to Stonington CT (east end)', own='nh'), geometry=dict(type='LineString', coordinates=q)))
for n, o, q in (('Worcester Union Station', 'nyc', [[-71.79972715, 42.25876393], [-71.79894, 42.259142], [-71.798176, 42.259528], [-71.797298, 42.25991], [-71.794455, 42.261], [-71.793147, 42.261393]]),
                ('Pittsfield Union Station', 'nyc', [[-73.2622609, 42.4479783], [-73.255866, 42.450629], [-73.254238, 42.451219], [-73.252984, 42.451582], [-73.251924, 42.451797], [-73.247589, 42.452408]]), ('New Britain', 'nh', 'NB'),
                ('Willimantic', 'nh', [[-72.21786, 41.71238], [-72.21277, 41.71119]])): F.append(dict(type='Feature', properties=dict(name=n + ' link (Claude)', own=o), geometry=dict(type='LineString', coordinates=q)))
e = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
# Providence: the 1980s relocated line is cut where Brendan's old Union Station right-of-way runs (traces/nh/providence_union_station_brendan.geojson)
for f in F:
    q = f['geometry']['coordinates']; n = f['properties']['name']
    if n == 'CT/RI State Line to Providence RI':
        k = next((i for i, c in enumerate(q) if c[0] > -71.42380 and c[1] > 41.82), None)
        if k: del q[k:]
    elif n in ('Providence RI to Pawtucket RI', 'Providence RI to Boston Switch RI'):
        assert q[0][1] < q[-1][1]; del q[:next(i for i, c in enumerate(q) if c[1] > 41.83080)]
for f in F:
    if f['geometry']['coordinates'] == 'NB': f['geometry']['coordinates'] = min(([a, b] for a in (e['Bristol CT to New Britain CT'][0], e['Bristol CT to New Britain CT'][-1]) for b in (e['Newington Jct to New Britain CT'][0], e['Newington Jct to New Britain CT'][-1])), key=lambda q: abs(q[0][0] - q[1][0]) + abs(q[0][1] - q[1][1]))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), New York New Haven & Hartford KMZ', features=F), open(sys.argv[2], 'w'), separators=(',', ':'))
print(len(F), 'pieces')
