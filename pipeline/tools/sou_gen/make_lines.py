"""timetables_sou/lines.json: the bases (one a table: its two directions), the states each runs through, the points given by hand (_pt), the ids of stations shared with railways already on the map (_gid), names and states. Run after gen.py: python3 tools/sou_gen/make_lines.py"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(H, 'tools'))
import prr_check
K = [t['key'] for f in sorted(glob.glob(os.path.join(H, 'timetables_sou', 'src', '*.txt'))) for t in prr_check.load(f)]
ST = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json')))['states']
def st(b): return ST[b[:4]] if b[:4] in ST else ST[b[:3]]
B = {}
for k in K:
    m = re.fullmatch(r'(t\d+)([swne])(_[a-z]\w*)?', k); b = (m[1] + (m[3] or '')) if m else k; B.setdefault(b, []).append(k)
E_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json')))
J = {k: E_[k] for k in ('_pt', '_gid', '_names', '_st')}
for b, v in B.items(): J[b] = dict(tables=v, states=st(b), **E_.get('bases', {}).get(b, {}))
json.dump(J, open(os.path.join(H, 'timetables_sou', 'lines.json'), 'w'), ensure_ascii=False, indent=0); print(len(B), 'bases', len(K), 'tables', {b: v for b, v in B.items() if len(v) != 2})
