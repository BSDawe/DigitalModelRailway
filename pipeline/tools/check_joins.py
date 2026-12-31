"""Through trains that change number, with weak evidence (Brendan, 30 Dec 2026: a heading of two numbers often only names a connection). Reads viz_data.json and the parts. Run after building a railway: python3 -W ignore tools/check_joins.py [-v]
WEAK: no name printed on both pieces, and one of the two numbers goes on past the joint or comes in from before it, or the wait is over an hour. -v lists every pair without a name on both sides."""
import collections, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H); os.chdir(H)
import build, real_ends as R
W = json.load(open('viz_data.json')); T = {t['id']: (L, t) for L in W['lines'] for t in L['trips'] if not L.get('water')}; raw = {}
def names(o):
    if isinstance(o, dict):
        if 'stops' in o and 'id' in o: raw[o['id']] = o.get('name') or ''
        else: [names(v) for v in o.values()]
    elif isinstance(o, list): [names(v) for v in o]
for s in json.load(open('steps.json'))['steps']:
    try: names(build.load_part(s['name']))
    except Exception: names(build.load_part('parts/' + s['name']))
num = lambda i: re.sub(r'^M', '', str(T[i][1].get('num'))); st = lambda i, k: T[i][0]['stations'][T[i][1]['stops'][k][0]]
low = lambda s: re.sub(r'^the (new )?', '', (s or '').lower()).strip(); P = set(); at = collections.defaultdict(set)
for i, (L, t) in T.items():
    for r in t['stops'][1:-1]: at[L['label'], num(i), L['stations'][r[0]]['gid']].add(i)
    if L['label'] == 'Long Island': continue
    for a, b in ((i, t.get('next')), (t.get('prev'), i)):
        if a in T and b in T and num(a) != num(b): P.add((a, b))
n = 0
for a, b in sorted(P):
    x, y = low(raw.get(a)), low(raw.get(b)); side = (a, b) in R.SPLIT_OFF or (a, b) in R.PUT_ON
    if x and y and x not in R.GENERIC and (x in y or y in x): continue
    j = st(b, 0) if (a, b) not in R.PUT_ON else st(a, -1); g = 0 if side else (T[b][1]['stops'][0][2] - T[a][1]['stops'][-1][1]) % 86400 // 60
    on = [i for q in (a, b) for i in at[T[q][0]['label'], num(q), j['gid']] - {a, b} if set(T[i][1]['svc'][2:]) and any(u == v == '1' for u, v in zip(T[i][1]['svc'][2:], T[q][1]['svc'][2:]))]
    weak = side or on or g > 60
    if weak or '-v' in sys.argv: n += 1; print('WEAK' if weak else '    ', T[a][0]['label'], '|', T[b][0]['label'], a, b, j['name'], f'{g} min' if g else '', raw.get(a) or '-', '/', raw.get(b) or '-', on[:2] or '')
print(len(P), 'joins with a change of number;', n, 'listed')
