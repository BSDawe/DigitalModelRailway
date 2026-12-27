"""State and province tags in the station names put right (Brendan, 26 December 2026), the last pass of the assembly that touches names. Many tables had one state given to every
station of a line, wrong past a border ("Williamson, Ky."). The state is the planner's (planner/states.py: the station's position, or states_by_hand.json), so the map, the feed and the
planner agree. Only a tag that names another state is changed; names without one stay so. Station ids (gid, stop_id) keep the old letters on purpose: they are what lines, joins, merges,
hand lists and people's saved links know a station by. It runs after everything that finds stations or trains by name. Plain Python: runs on the deploy machine."""
import csv, importlib.util, io, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
RX = re.compile(r',\s*([A-Z][A-Za-z. ]{0,12}?)\s*(\([^)]*\))?$')
SAME = {'nd': 'ndak', 'sd': 'sdak', 'neb': 'nebr', 'on': 'ont', 'qc': 'que', 'guat': 'guatemala', 'salv': 'elsalvador'}
norm = lambda s: SAME.get(re.sub(r'[^a-z]', '', s.lower()), re.sub(r'[^a-z]', '', s.lower()))

def apply(viz, gt=None):
    sp = importlib.util.spec_from_file_location('planner_states', os.path.join(HERE, 'planner', 'states.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    P = m.Places(); known = {norm(a) for a in P.full}; new = {}
    def fix(name, ab):
        t = RX.search(name or '')
        return name[:t.start(1)] + ab + name[t.end(1):] if t and norm(t[1]) in known and norm(t[1]) != norm(ab) else name
    for L in viz.get('lines', []):
        for s in L.get('stations') or []:
            if s.get('lon') is None or not any(RX.search(s.get(k) or '') for k in ('name', 'zname', 'city')): continue
            ab = P.hand.get(s.get('gid') or '') or P.at(s['lon'], s['lat'])
            if not ab: continue
            for k in ('name', 'zname', 'city'):
                x = s.get(k)
                if x and fix(x, ab) != x:
                    s[k] = fix(x, ab)
                    if s.get('gid'): new[s['gid']] = ab
    if gt and gt.get('stops.txt') and new:
        rows = list(csv.reader(io.StringIO(''.join(gt['stops.txt'])))); i, n = rows[0].index('stop_id'), rows[0].index('stop_name'); o = io.StringIO(); w = csv.writer(o, lineterminator='\n')
        for r in rows[1:]:
            if r and r[i] in new: r[n] = fix(r[n], new[r[i]])
        w.writerows(rows); gt['stops.txt'] = o.getvalue().splitlines(keepends=True)
    return sorted(new)
