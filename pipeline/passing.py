"""Trains that run through a place without stopping (Brendan, 22 December 2026). Some trains are drawn in two pieces that meet where the train does not call (the New York Central's limiteds at Buffalo). The pieces
need a time there to be drawn, but it is ours, not the timetable's: the stop is marked 2 (passing), and the page shows no stop, time or departure for it. In the feed no one can board or alight there.
AT: station id -> the start of the trip ids whose estimated (0) times there are passing points."""
AT = {'NYC_BUFFALO_CENTRAL_TERMINAL_N_Y': 'NYC-'}

def apply(viz, gt=None):
    hit = set()
    for L in viz['lines']:
        for t in L.get('trips', []):
            for s in t['stops']:
                g = L['stations'][s[0]].get('gid')
                if s[3] == 0 and g in AT and t['id'].startswith(AT[g]):
                    s[3] = 2; hit.add((t['id'], g))
                    if t.get('note'): t['note'] = t['note'].replace('no Ontario or Buffalo time printed (Buffalo estimated)', 'no Ontario or Buffalo time printed: it runs through without stopping')
    if gt and 'stop_times.txt' in gt:
        R = [l.rstrip('\r\n') for l in gt['stop_times.txt']]; out = [R[0] + ',pickup_type,drop_off_type']; n = R[0].count(',')
        for l in R[1:]:
            f = l.split(','); f += [''] * (n + 1 - len(f)); out.append(','.join(f + (['1', '1'] if (f[0], f[3]) in hit else ['', ''])))
        gt['stop_times.txt'] = [l + '\n' for l in out]      # (lines keep their line ends)
    return sorted({i for i, _ in hit})
