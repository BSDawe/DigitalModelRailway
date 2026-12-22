"""Joint trains handed off between railways (Brendan, 18 Dec 2026: his general approach to joint trains, like the UP - SP handoff at Ogden).

Each railway draws a through train over its own track in its own colour; at the handoff station the train passes to the next railway and the two
pieces are joined as one train (next / prev), so clicking it shows the whole timetable and lights the whole route. Applied at assembly, before
real_ends: the foreign railway's piece is cut at the handoff station (the part over the other railway's track dropped, in the page and in the
feed), its unused stations and track beyond dropped, and it is joined to the other railway's train that meets it there (same time at the
handoff, else the same number within an hour, else the nearest within an hour; the days must agree).

HANDOFF: line key -> (handoff station id, the far-end station id whose side is dropped, the label of the railway that runs that side).
"""
import re

B_BOSTON = 'CP_BOSTON_NORTH'
HANDOFF = {
    # Maine Central through trains Boston - Portland - Bangor / Saint John: B&M to Portland
    'mec': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'), 'mec_lw': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'),
    'mec_ro': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'),
    'mec_mt': ('MEC_INTERVALE_ME', B_BOSTON, 'Boston & Maine'),   # the Mountaineer: B&M Boston - Dover - Conway - Intervale (Table 33), the MEC beyond
    'onmec002n': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'), 'onmec002s': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'),
    # Montreal - Boston (CV Ambassador, CP Alouette and Red Wing): B&M Concord - Boston (Table 7) for now; the B&M north of Concord when its tables come in
    'oncn051a': ('CP_WHITE_RIVER_JUNCTION_VT', B_BOSTON, 'Boston & Maine', False),   # the Ambassador: B&M Concord - White River Jct. (Table 22)
    'oncp024': ('CP_WOODSVILLE_N_H', B_BOSTON, 'Boston & Maine', False),   # the Alouette: B&M Concord - Plymouth - Woodsville (Table 19)
    'oncp024r': ('CP_WELLS_RIVER_VT', B_BOSTON, 'Boston & Maine', False),   # the Red Wing (B&M New Englander): B&M Concord - White River Jct. - Wells River (Tables 22, 16)
    # the Ambassador's New York section (CV Nos. 77 / 74 New York - White River Jct.): B&M Springfield - White River Jct. (Table 16, Nos. 777 / 744)
    'oncn051n': ('CN_SPRINGFIELD_MASS', 'CP_WHITE_RIVER_JUNCTION_VT', 'Boston & Maine', False),
}

# A railway's track in the middle of a through train: the foreign line is split in two at the two handoff stations (the part between dropped), each half
# joined to the B&M train between. key -> (station id A, station id B, the railway between).
MID = {'oncn051v': ('CN_SPRINGFIELD_MASS', 'CP_WHITE_RIVER_JUNCTION_VT', 'Boston & Maine'),
       'onrut001': ('DH_TROY_N_Y', 'RUT_NORTH_BENNINGTON_VT', 'Boston & Maine')}   # the Rutland's New York trains: B&M Troy - North Bennington (Table 26)   # the Montrealer / Washingtonian: B&M Springfield - White River Jct. (Table 16)

def _split_mid(viz, gt):
    import copy
    out, cut = [], {}
    for L in viz['lines']:
        m = MID.get(L['key'])
        if not m: out.append(L); continue
        A, B, other = m; st = L['stations']
        ca = next(s['chain'] for s in st if s.get('gid') == A); cb = next(s['chain'] for s in st if s.get('gid') == B)
        lo, hi = min(ca, cb), max(ca, cb)
        L2 = copy.deepcopy(L); L2['key'] = L['key'] + 's'; L2['trips'] = []; keep = []
        for t in L['trips']:
            ch = [st[x[0]]['chain'] for x in t['stops']]
            if min(ch) >= lo and max(ch) <= hi: continue
            if max(ch) <= lo or min(ch) >= hi:
                (keep if min(ch) >= hi else L2['trips']).append(t); continue
            a = [x for x, c in zip(t['stops'], ch) if c <= lo]; b = [x for x, c in zip(t['stops'], ch) if c >= hi]
            ta, tb = dict(t, stops=a, _split=1), dict(t, stops=b, id=t['id'] + '-b', _split=1)
            hi_part, lo_part = (tb, ta)
            keep.append(hi_part); L2['trips'].append(lo_part)
            cut[t['id']] = {st[x[0]]['gid'] for x, c in zip(t['stops'], ch) if lo < c < hi}
        L['trips'] = keep
        out.append(L); out.append(L2)
        HANDOFF[L['key']] = (A if ca >= hi else B, None, other, False)
        HANDOFF[L2['key']] = (A if ca <= lo else B, None, other, False)
    viz['lines'] = out
    if gt and 'stop_times.txt' in gt and cut:          # the feed keeps one trip; the stops between are dropped
        rows = gt['stop_times.txt']; out2, by = [rows[0]], {}
        for l in rows[1:]:
            tid = l.split(',', 1)[0]
            if tid in cut: by.setdefault(tid, []).append(l)
            else: out2.append(l)
        for tid, ls in by.items():
            ls.sort(key=lambda l: int(l.split(',')[4]))
            for q, l in enumerate([l for l in ls if l.split(',')[3] not in cut[tid]], 1):
                f = l.split(','); f[4] = str(q); out2.append(','.join(f))
        gt['stop_times.txt'] = out2
    return cut

def _days(svc):
    m = re.match(r'^W_([01]{7})$', svc or '')
    return {i for i, c in enumerate(m.group(1)) if c == '1'} if m else set(range(7))

NHV, PENN = 'New York, New Haven & Hartford', 'CN_NEW_YORK_PENNSYLVANIA_N_Y'

def _new_haven(viz, gt, report):
    """The Central Vermont's New York trains between Springfield and New York are the New Haven's own (nh_build; Brendan, 21 Dec 2026). The Ambassador's piece (oncn051n) goes: Nos. 66 / 59
    join the B&M trains at Springfield. The Montrealer / Washingtonian (oncn051v) keep Pennsylvania Station - Washington: Nos. 168 / 169 between. In the feed the Ambassador's piece is dropped;
    the Montrealer stays one trip there, its New York - Springfield part also running as the New Haven's."""
    T = {t['id']: (t, L) for L in viz['lines'] for t in L.get('trips', [])}
    if 'NH-66' not in T: return
    L = next((L for L in viz['lines'] if L['key'] == 'oncn051n'), None)
    if L:
        for t in L['trips']:
            for k, back in (('next', 'prev'), ('prev', 'next')):
                p = T.get(t.get(k), (None,))[0]
                if p is None: continue
                n = T['NH-66' if k == 'next' else 'NH-59'][0]; n[k] = p['id']; p[back] = n['id']; n.setdefault('name', 'The Ambassador'); report.append(f"{n['num']}/{p['num']}")
        viz['lines'].remove(L); gone = {t['id'] for t in L['trips']}
        if gt:
            for f, col in (('trips.txt', 2), ('stop_times.txt', 0), ('shapes.txt', 0)):
                if f in gt: gt[f] = [r for r in gt[f] if r.split(',')[col].strip() not in gone]
    L = next((L for L in viz['lines'] if L['key'] == 'oncn051v'), None)
    if L:
        old = {t['id']: (t.get('next'), t.get('prev')) for t in L['trips']}
        _pass(viz, None, {'oncn051v': (PENN, 'CN_SPRINGFIELD_MASS', NHV)}, report)
        for t in L['trips']:
            nx, pv = old[t['id']]
            if t.get('prev', '').startswith('NH-') and pv: n = T[t['prev']][0]; n['prev'] = pv; T[pv][0]['next'] = n['id']
            if t.get('next', '').startswith('NH-') and nx: n = T[t['next']][0]; n['next'] = nx; T[nx][0]['prev'] = n['id']

def apply(viz, gt=None):
    _split_mid(viz, gt); report = []
    _pass(viz, gt, HANDOFF, report); _new_haven(viz, gt, report)
    return report

def _pass(viz, gt, table, report):
    lines = viz['lines']; byl = {}
    for L in lines: byl.setdefault(L.get('label'), []).append(L)
    cut = {}
    for L in lines:
        h = table.get(L['key'])
        if not h: continue
        hg, fg, other = h[:3]; far = h[3] if len(h) > 3 else True; st = L['stations']
        for t in L.get('trips', []):
            s = t['stops']; gids = [st[x[0]]['gid'] for x in s]
            if hg not in gids: continue
            if fg is None:                                       # already cut (MID): the handoff is this piece's first or last stop
                if not t.pop('_split', None): continue
                if gids[0] == hg: b, k = -1, 0
                elif gids[-1] == hg: b, k = len(gids), len(gids) - 1
                else: continue
            else:
                if fg not in gids: continue
                k, b = gids.index(hg), gids.index(fg)
                t['stops'] = s[k:] if b < k else s[:k + 1]
                cut[t['id']] = (hg, 'after' if b < k else 'before')
            # the partner: the other railway's train ending (or starting) at the handoff
            mine = t['stops'][0] if b < k else t['stops'][-1]
            want_end = b < k                                     # the other train runs from the far end and ends here
            tm = mine[1] if want_end else mine[2]
            best = None
            for M in byl.get(other, []):
                ms = M['stations']
                for u in M.get('trips', []):
                    if not u.get('stops'): continue
                    e = u['stops'][-1] if want_end else u['stops'][0]
                    if ms[e[0]]['gid'] != hg: continue
                    if far and not any(ms[x[0]]['gid'] == fg for x in u['stops']): continue   # the other piece runs from (to) the far end
                    if not (_days(u['svc']) & _days(t['svc'])): continue
                    ut = e[1] if want_end else e[2]
                    gap = (tm - ut) % 86400 if want_end else (ut - tm) % 86400
                    if gap > 3600: continue
                    score = (0 if gap == 0 else 1 if u['num'] == t['num'] else 2, gap)
                    if best is None or score < best[0]: best = (score, u, M)
            if best:
                u = best[1]
                if want_end: u['next'] = t['id']; t['prev'] = u['id']
                else: t['next'] = u['id']; u['prev'] = t['id']
                report.append(f"{t['num']}/{u['num']}")
            else: report.append(f"{t['num']}/-")
        # stations no trip uses and the track beyond them go
        used = sorted({x[0] for t in L.get('trips', []) for x in t['stops']})
        if not used: continue
        lo, hi = min(st[i]['chain'] for i in used), max(st[i]['chain'] for i in used)
        keep = [i for i, s in enumerate(st) if i in used or lo <= s['chain'] <= hi]
        if len(keep) < len(st):
            idx = {o: n for n, o in enumerate(keep)}
            L['stations'] = [st[i] for i in keep]
            for t in L.get('trips', []): t['stops'] = [[idx[x[0]]] + list(x[1:]) for x in t['stops']]
        R = L['route']
        if R[0][2] < lo - 1 or R[-1][2] > hi + 1:
            def at(c):
                for a, b2 in zip(R, R[1:]):
                    if a[2] <= c <= b2[2]:
                        f = (c - a[2]) / ((b2[2] - a[2]) or 1); return [a[0] + f * (b2[0] - a[0]), a[1] + f * (b2[1] - a[1]), c]
                return None
            mid = [q for q in R if lo < q[2] < hi]
            a0, a1 = at(lo), at(hi)
            L['route'] = ([a0] if a0 else []) + mid + ([a1] if a1 else [])
            L['segments'] = [dict(sg, a=max(sg['a'], lo), b=min(sg['b'], hi)) for sg in L.get('segments', []) if sg['b'] > lo and sg['a'] < hi]
    if gt and 'stop_times.txt' in gt and cut:
        rows = gt['stop_times.txt']; out, by = [rows[0]], {}
        for l in rows[1:]:
            tid = l.split(',', 1)[0]
            if tid in cut: by.setdefault(tid, []).append(l)
            else: out.append(l)
        for tid, ls in by.items():
            g, side = cut[tid]; ls.sort(key=lambda l: int(l.split(',')[4]))
            k = next((j for j, l in enumerate(ls) if l.split(',')[3] == g), None)
            keep = ls if k is None else (ls[k:] if side == 'after' else ls[:k + 1])
            for q, l in enumerate(keep, 1):
                f = l.split(','); f[4] = str(q); out.append(','.join(f))
        gt['stop_times.txt'] = out
    return report
