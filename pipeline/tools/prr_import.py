"""traces/prr/prr.geojson from Brendan's Mississippi Rails Pennsylvania KMZ with his edits (22 Dec 2026). Run: python3 -I tools/prr_import.py <doc.kml>
Yards, spurs, Sanborn-map tracks and structures are left out. A line is left out when its description gives a last year before 1948 for the whole of it (OUT, printed); part-abandoned lines are kept (part=1);
'abandoned' without a year means before about 2017 (Brendan, 12 Dec 2026): kept, weight 1.1. own: prr, or the owner of the track where the description says trackage rights; lirr (Long Island),
prsl (Pennsylvania-Reading Seashore Lines: the former West Jersey & Seashore), nylb (New York & Long Branch, joint with the Jersey Central). folder: the company the piece is filed under."""
import json, math, os, re, sys, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]
SKIP = re.compile(r'Siding|Spur|Sanborn|Structures|Penn Station|Harsimus Cove 1919|Waldo Ave|1919$', re.I)
HOST = [('(PRR)', 'prr'), ('Lehigh Valley', 'lv'), ('Lackawanna', 'dlw'), ('New York Central', 'nyc'), ('Pere Marquette', 'co'), ('Wabash-Grand Trunk', 'wab'), ('Wabash', 'wab'), ('Ann Arbor', 'ann'), ('Reading', 'rdg'), ('Western Maryland', 'wm'), ('Erie', 'erie'), ('DL&W', 'dlw'), ('Delaware & Hudson', 'dh'), ('CNJ', 'cnj'), ('Buffalo Rochester', 'bo'),
        ('B&O', 'bo'), ('CH&D', 'bo'), ('IC', 'ic'), ('C&EI', 'cei'), ('Cleveland Painesville', 'nyc')]
GONE = re.compile(r'abandon|track removed|^removed', re.I); PART = re.compile(r'miles? |mile$|section|part|except|\bto\b.*abandon|south of|north of|west of|east of|remain|rest |over bridge|grade of|authorized|when new tunnel', re.I)
F, OUT = [], []
def walk(e, path):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, path + [next(((x.text or '').strip().replace('\n', ' ') for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            if any(SKIP.search(p) for p in path): continue
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            n, d = g('name'), re.sub(r'<[^>]+>', ' ', g('description')); pr = dict(name=n, own='prr', folder=path[-1])
            f = ' / '.join(path)
            if 'Long Island' in f: pr['own'] = 'lirr'
            elif 'West Jersey & Seashore' in f: pr['own'] = 'prsl'
            elif 'New York & Long Branch' in f: pr['own'] = 'nylb'
            m = re.search(r'(?:PRR|RR|\(PRR\)|Ry|Pennsylvania RR\)) ?trackage ri[g]?hts on(.*)', d, re.S)
            if m and not re.search(r'\w[^\n]* trackage rights on (PRR|Pennsylvania RR)', d):
                h = next((o for k, o in HOST if k in m[1].split('\n\n')[0][:90]), None)
                if h: pr['own'] = h
                pr['rights'] = ' '.join(m[1].split())[:60]
            lines = [l.strip() for l in d.split('\n') if GONE.search(l)]; ys = [int(y) for l in lines for y in re.findall(r'\b(1[89]\d\d|20[012]\d)\b', l)]
            whole = [l for l in lines if not PART.search(l)]
            if ys and max(ys) < 1948 and whole: OUT.append((path[-1], n, whole[0])); continue
            if ys and max(ys) < 1948: pr['part'] = 1; pr['note'] = '; '.join(lines)[:160]
            if lines and not ys: pr['ab'] = 1
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = []
                for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split():
                    p = [round(float(v), 6) for v in s.split(',')[:2]]
                    if not co or p != co[-1]: co.append(p)
                if len(co) > 1: F.append(dict(type='Feature', properties=pr, geometry=dict(type='LineString', coordinates=co)))
walk(ET.parse(sys.argv[1]).getroot(), [])
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Pennsylvania RR KMZ with Brendan Dawe\'s edits (22 Dec 2026)', features=F), open(os.path.join(H, 'traces', 'prr', 'prr.geojson'), 'w'), separators=(',', ':'))
L = lambda P: sum(math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1]) * 69.09 for a, b in zip(P, P[1:]))
print(len(F), 'pieces', round(sum(L(f['geometry']['coordinates']) for f in F)), 'mi; left out as gone before 1948:', len(OUT))
if '-v' in sys.argv:
    for o in OUT: print('  OUT', *o, sep=' | ')
    for f in F:
        p = f['properties']
        if p.get('part') or p.get('rights'): print('  ', 'PART' if p.get('part') else 'RIGHTS', p['folder'], '|', p['name'], '|', p['own'], '|', p.get('note') or p.get('rights'))
