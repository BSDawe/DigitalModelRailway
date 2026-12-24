"""The Long Island Rail Road (the Pennsylvania's subsidiary; Brendan, 22 Dec 2026), Official Guide, May 1948, pages 343 - 350 (Tables 243 - 254; his images, private repo scans/og1948_lirr/), transcribed in
timetables_lirr/src and laid on lines by tools/lirr_lines.py (timetables_prr/lirr_*.csv, specs_lirr.json; how the New York and Brooklyn parts were shared out, and what is estimated, is told there).
The tables print DAYLIGHT time: an hour is taken off to reach Eastern Standard. Track: prr_track.py. Run after prr_build."""
import csv, json, os, re
import ab_lines, prr_build as P
from ab_lines import build, trace, report
HERE = P.HERE
P.R['lirr'] = ('LI', 'Long Island', 'LIRR', '9A4A2F', 'Long Island Rail Road', 'https://en.wikipedia.org/wiki/Long_Island_Rail_Road')
P.S = json.load(open(os.path.join(P.D, 'specs_lirr.json'))); P.ST = P.S['stations']
ab_lines.RAILS['lirr'] = dict(kind='LI', label='Long Island', own='lirr', agency='LIRR', color='9A4A2F', pfx='LIRR')
ab_lines.EXT_PLACE['lirr'] = lambda name, own=None: (*P.ST[name.split('|')[1]]['p'], 'hand', 900)
TAB = dict(lmn='243', loy='244', lpj='245', lmt='246', lcb='246', lhe='248', llb='254', lfr='252', lrk='253', lpw='247', lwh='247a', lrp='249', lrb='249')
LI8 = {'lfr', 'lrk', 'lrx', 'llc', 'llm'}                          # from the public folder of July 19, 1948
def spec(L):
    s = P.spec(dict(L, src=[])); t = sorted({TAB[b] for b in L['src'] if b in TAB and b not in LI8}); f = 'public folder LI-8, New York, Brooklyn - Far Rockaway, July 19, 1948 (trainsarefun.com)' if LI8 & set(L['src']) else ''
    s.update(src='Long Island Rail Road, ' + '; '.join(x for x in (f, f"Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if t else '') if x), shift=-14400, tzrows=False, tznote=' Printed in Eastern Daylight Time; shown in Pacific Standard Time, four hours earlier.')
    return s
if __name__ == '__main__':
    LS = [spec(L) for L in P.S['lines']]
    if os.environ.get('LIRR_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('lirr_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        V = json.load(open(vp)); E, B_ = {}, {}; day = lambda t: {i for i, c in enumerate(t['svc'][2:]) if c == '1'}; n = 0      # the Rockaway loop: one train under two numbers
        for L in V['lines']:
            if not L['key'].startswith('lirr_'): continue
            for t in L['trips']:
                k = re.search(r'lfr\d+x', t['id']); k = k.group(0) if k else t['num']
                if L['stations'][t['stops'][-1][0]]['gid'] == 'LIRR_FAR_ROCKAWAY_NY': E.setdefault(k, []).append(t)
                if L['stations'][t['stops'][0][0]]['gid'] == 'LIRR_FAR_ROCKAWAY_NY': B_.setdefault(k, []).append(t)
        for x, y in P.S['links']:
            for p in E.get(x, []):
                for q in B_.get(y, []):
                    if day(p) & day(q) and (q['stops'][0][2] - p['stops'][-1][1]) % 86400 <= 300:
                        n += 1
                        if not p.get('next'): p['next'] = q['id']
                        if not q.get('prev') or len(day(p)) > 3: q['prev'] = p['id']
        print(n, 'of', len(P.S['links']), 'loop trains linked'); open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'LIRR' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['LIRR', P.R['lirr'][4], P.R['lirr'][5], 'America/Vancouver', 'en', ''])
