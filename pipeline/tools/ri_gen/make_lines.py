"""timetables_ri/lines.json: the bases (one a table: its two directions), the states each runs through, the points given by hand (_pt), the ids of stations shared with railways already on the map (_gid), names and states. Run after gen.py: python3 tools/ri_gen/make_lines.py"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(H, 'tools'))
import prr_check
K = [t['key'] for f in sorted(glob.glob(os.path.join(H, 'timetables_ri', 'src', '*.txt'))) for t in prr_check.load(f)]
ST = {'t01': 'IL IA NE', 't03': 'IL', 't03x': 'IA', 't02': 'NE KS CO', 't04': 'MO', 't04x': 'KS', 't05': 'IA', 't07': 'KS NE', 't09': 'IL IA MO', 't09x': 'MO KS OK TX NM', 't10': 'IL', 't11': 'IA', 't12': 'MO KS', 't13': 'IA', 't16': 'IA MO', 't16x': 'MO KS OK TX',
      't18': 'MN IA', 't19': 'IA MN SD', 't20': 'IA', 't21': 'IA', 't22': 'MN IA', 't23': 'IA', 't27': 'IA', 't29': 'IA', 't32': 'IA', 't33': 'KS', 't35': 'KS', 't36': 'AR', 't38': 'AR', 't39': 'OK', 't41': 'TN AR OK', 't41x': 'OK TX NM', 't42': 'OK', 't43': 'AR', 't44': 'AR LA', 't45': 'OK', 't46': 'OK',
      't51': 'TX OK KS', 't52': 'OK', 't54': 'TX', 't57': 'TX'}
def st(b):
    k = b[:3]
    if b == 't03_s': return 'IL'
    if k == 't03': return 'IA'
    return ST[k + 'x'] if '_b' in b and k + 'x' in ST else ST[k]
B = {}
for k in K:
    m = re.fullmatch(r'(t\d+)([swne]{1,2}?)(_[a-z]\w*)?', k); b = (m[1] + (m[3] or '')) if m else k; B.setdefault(b, []).append(k)
E_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json')))
J = {k: E_[k] for k in ('_pt', '_gid', '_names', '_st')}
for b, v in B.items(): J[b] = dict(tables=v, states=st(b), **E_.get('bases', {}).get(b, {}))
json.dump(J, open(os.path.join(H, 'timetables_ri', 'lines.json'), 'w'), ensure_ascii=False, indent=0); print(len(B), 'bases', len(K), 'tables', {b: v for b, v in B.items() if len(v) != 2})
