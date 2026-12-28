"""timetables_ndm/lines.json: the bases (one a table: its two directions), states, points (_pt), shared stations (_gid), names. Run after gen.py and pts.py: python3 tools/ndm_gen/make_lines.py"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(H, 'tools'))
import prr_check
K = [t['key'] for f in sorted(glob.glob(os.path.join(H, 'timetables_ndm', 'src', '*.txt'))) for t in prr_check.load(f)]
B = {}
for k in K:
    m = re.fullmatch(r'([a-z]\d+)([swne])(_[a-z]\w*)?', k); b = (m[1] + (m[3] or '')) if m else k; B.setdefault(b, []).append(k)
E_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json')))
J = {k: E_[k] for k in ('_pt', '_gid', '_names', '_st')}
SEEN = {t['key']: [re.sub(r' (lv|ar)$', '', r['st']) for r in t['rows']] for f in glob.glob(os.path.join(H, 'timetables_ndm', 'src', '*.txt')) for t in prr_check.load(f)}
st = lambda v: ' '.join(sorted({J['_st'][s] for k in v for s in SEEN[k] if s in J['_st']}))
for b, v in B.items(): J[b] = dict(tables=v, states=st(v), **E_.get('bases', {}).get(b, {}))
json.dump(J, open(os.path.join(H, 'timetables_ndm', 'lines.json'), 'w'), ensure_ascii=False, indent=0); print(len(B), 'bases', len(K), 'tables', {b: v for b, v in B.items() if len(v) != 2})
