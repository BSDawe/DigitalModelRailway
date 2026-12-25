"""timetables_atsf/lines.json: the bases (one a table: its two directions), the states each runs through, the points given by hand (_pt), the ids of stations shared with railways already on the map (_gid), names and states. Run after gen.py: python3 tools/atsf_gen/make_lines.py"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(H, 'tools'))
import prr_check
K = [t['key'] for f in sorted(glob.glob(os.path.join(H, 'timetables_atsf', 'src', '*.txt'))) for t in prr_check.load(f)]
ST = {'t01': 'IL IA MO', 't03': 'KS CO NM', 't04': 'NM AZ CA', 't05a': 'CA', 't05': 'CA', 't06': 'CA', 't07': 'KS OK TX NM', 't08': 'KS OK MO', 't09a': 'CO', 't09b': 'CO', 't10': 'NM TX', 't11': 'AZ', 't12': 'AZ CA', 't13': 'IL', 't14': 'MO', 't15': 'MO KS', 't16': 'KS MO', 't02': 'KS MO', 't26': 'KS NE',
      't30': 'KS OK', 't31': 'OK', 't39': 'KS OK', 't40': 'KS OK CO', 't41': 'KS CO', 't42': 'CO', 't43': 'CO', 't44': 'NM', 't45': 'KS OK', 't46': 'OK KS', 't47': 'NM', 't48': 'NM', 't49': 'NM', 't50': 'OK', 't51': 'OK', 't53': 'NM', 't54': 'NM', 't55': 'AZ', 't56': 'AZ', 't57': 'AZ', 't58': 'CA', 't63': 'CA', 't64': 'CA', 't65': 'CA', 't66': 'CA',
      't72d': 'TX', 't72g': 'TX', 't72': 'KS OK TX', 't73': 'TX', 't75': 'TX', 't76': 'TX', 't77': 'OK', 't78': 'OK', 't79': 'TX', 't8': 'TX', 't85': 'TX', 't87': 'OK', 't88': 'TX LA', 't91': 'KS OK TX', 't92b': 'NM TX', 't92': 'TX', 't93': 'NM TX', 't94': 'OK TX', 't96': 'TX OK CO', 't101': 'TX OK', 't10x': 'TX', 't9': 'TX'}
def st(b):
    if b[:3] == 't20' and len(b) == 4: return 'CH' if b in ('t201', 't202') else 'SI'      # Chihuahua, Sinaloa: the Kansas City, Mexico y Oriente
    if re.match(r't10[02-4]', b): return 'TX'
    k = max((x for x in ST if b.startswith(x)), key=len, default=None); return ST[k] if k else 'KS'
B = {}
for k in K:
    m = re.fullmatch(r'(t\d+[a-d]?|t17v|t72g|t72d)([swne]{1,2}?)(_[a-z]\w*)?', k); b = (m[1] + (m[3] or '')) if m else k; B.setdefault(b, []).append(k)
E_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json')))
J = {k: E_[k] for k in ('_pt', '_gid', '_names', '_st')}
for b, v in B.items(): J[b] = dict(tables=v, states=st(b), **E_.get('bases', {}).get(b, {}))
json.dump(J, open(os.path.join(H, 'timetables_atsf', 'lines.json'), 'w'), ensure_ascii=False, indent=0); print(len(B), 'bases', len(K), 'tables', {b: v for b, v in B.items() if len(v) != 2})
