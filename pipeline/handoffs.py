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
    'onmec002n': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'), 'onmec002s': ('MEC_PORTLAND_UNION_ME', B_BOSTON, 'Boston & Maine'),
    # Montreal - Boston (CV Ambassador, CP Alouette and Red Wing): B&M Concord - Boston (Table 7) for now; the B&M north of Concord when its tables come in
    'oncn051a': ('CP_CONCORD_N_H', B_BOSTON, 'Boston & Maine'), 'oncp024': ('CP_WOODSVILLE_N_H', B_BOSTON, 'Boston & Maine', False),   # the Alouette: B&M Concord - Plymouth - Woodsville (Table 19)
    'oncp024r': ('CP_CONCORD_N_H', B_BOSTON, 'Boston & Maine'),
}

def _days(svc):
    m = re.match(r'^W_([01]{7})$', svc or '')
    return {i for i, c in enumerate(m.group(1)) if c == '1'} if m else set(range(7))

def apply(viz, gt=None):
    lines = viz['lines']; byl = {}
    for L in lines: byl.setdefault(L.get('label'), []).append(L)
    cut, report = {}, []
    for L in lines:
        h = HANDOFF.get(L['key'])
        if not h: continue
        hg, fg, other = h[:3]; far = h[3] if len(h) > 3 else True; st = L['stations']
        for t in L.get('trips', []):
            s = t['stops']; gids = [st[x[0]]['gid'] for x in s]
            if hg not in gids or fg not in gids: continue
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
