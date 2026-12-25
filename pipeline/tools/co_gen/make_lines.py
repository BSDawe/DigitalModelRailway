"""timetables_co/lines.json: the bases (one a table: its two directions), the states each runs through, the points given by hand (_pt), the ids of stations shared with railways already on the map (_gid), names and states. Run after gen.py: python3 tools/co_gen/make_lines.py"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(H, 'tools'))
import prr_check
K = [t['key'] for f in sorted(glob.glob(os.path.join(H, 'timetables_co', 'src', '*.txt'))) for t in prr_check.load(f)]
ST = {'t01': 'VA', 't02': 'DC VA', 't03': 'VA WV KY OH', 't04': 'VA', 't05': 'KY', 't06': 'OH', 't06a': 'KY OH', 't07': 'OH IN', 't08': 'VA', 't09': 'VA', 't10': 'WV', 't14': 'VA', 't15': 'VA', 't16': 'VA', 't17': 'VA', 't33': 'KY', 't36': 'KY', 't38': 'KY', 't39': 'KY', 't43': 'OH', 't44': 'OH',
      't47': 'IL IN MI', 't48': 'MI', 't49': 'MI', 't50': 'MI', 't50t': 'OH MI', 't51': 'MI', 't53': 'MI'}
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json'))); B = {}
for k in K:
    b = re.sub(r'[wens]$', '', k); B.setdefault(b, []).append(k)
J = {k: P[k] for k in ('_pt', '_gid', '_names', '_st')}
for b, v in B.items(): J[b] = dict(tables=v, states=ST.get(b) or ST.get(b[:3], 'WV'), **P.get('bases', {}).get(b, {}))
json.dump(J, open(os.path.join(H, 'timetables_co', 'lines.json'), 'w'), ensure_ascii=False, indent=0); print(len(B), 'bases', len(K), 'tables')
