"""Small drawing fixes to the assembled lines, applied at assembly (build.finish), so the routing steps need not be re-run.
- Vancouver (CPR) (Brendan, 29 - 30 Nov 2026): the CP lines' track west of the station (a 150 m stub towards the pier) is pared: their routes start at the station.
- Burnaby Lake line (Brendan, 30 Nov 2026): the track from Sapperton to the New Westminster (Columbia Street) depot was out of use in 1948 (the cars ended at Sapperton,
  a bus on to New Westminster; no trip of the 1942 timetable goes beyond): the route ends at Sapperton, the rest goes to the background interurban track (ctx), and the
  New Westminster stop leaves the line."""
TRIM_BEFORE = {'CP_VANCOUVER': ('cp', 'cpm', 'cpc', 'kv')}   # station gid: lines whose route is cut at that station (the part with smaller chain dropped)

def apply(viz):
    n = 0
    for gid, keys in TRIM_BEFORE.items():
        for L in viz['lines']:
            if L['key'] not in keys: continue
            c = next((s['chain'] for s in L['stations'] if s['gid'] == gid), None)
            if c is None: continue
            R = L['route']; keep = [q for q in R if q[2] >= c - 0.5]
            if len(keep) == len(R): continue
            if len(keep) < len(R) and keep and keep[0][2] > c + 0.5:            # put a point exactly at the station
                i = len(R) - len(keep); a, b = R[i - 1], R[i]; t = (c - a[2]) / (b[2] - a[2])
                keep.insert(0, [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]), c] + list(a[3:]))
            L['route'] = keep; n += 1
    return n + trim_bl(viz)

def trim_bl(viz):
    B = viz.get('bl')
    if not B or B['stations'][-1]['name'] != 'New Westminster' or B['stations'][-2]['name'] != 'Sapperton': return 0
    c = B['stations'][-2]['chain']; R = B['route']
    st = B['stations'][-2]; tail = [[st['lon'], st['lat'], c]] + [q for q in R if q[2] > c]; B['route'] = [q for q in R if q[2] < c] + [[st['lon'], st['lat'], c]]
    if len(tail) > 1: viz['ctx']['interurban'].append([v for q in tail for v in q[:2]])
    n = len(B['stations']) - 1; B['stations'] = B['stations'][:-1]
    B['pattern'] = {k: [s for s in v if s[0] != n] for k, v in B['pattern'].items()}
    for t in B['trips']: t['stops'] = [s for s in t['stops'] if s[0] != n]
    return 1
