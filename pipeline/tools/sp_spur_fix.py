"""Stations of the SP system lines placed on spurs (Brendan, 3 Dec 2026: the town points snapped to the nearest track, often a siding or a branch stub, so trains ran out and
back and the mileage-placed stations beside them were thrown off). Finds every intermediate station where a spsys line's route doubles back on itself (an out-and-back of 100 m
or more) and writes traces/sp/sp_spur_fix.json: {gid: [lon, lat, note]}, the point of the line's through route (the route with the spur cut out) nearest the station. sp_lines.place
uses it after the hand points. Re-run after sp_build until it finds nothing; KEEP lists stations where the trains really do reverse.
Usage: python3 tools/sp_spur_fix.py [--write]"""
import bisect, json, math, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'traces', 'sp', 'sp_spur_fix.json')
KEEP = {'SP_MCALLEN_TX'}     # trains really run out and back (Table 53: Edinburg - McAllen - Edinburg, as printed)
def dist(p, q): return math.hypot((p[0] - q[0]) * 111320 * math.cos(math.radians(p[1])), (p[1] - q[1]) * 110540)
def at(R, ch, c):
    i = min(max(bisect.bisect_left(ch, c), 1), len(R) - 1); a, b = R[i - 1], R[i]
    t = 0 if b[2] == a[2] else min(max((c - a[2]) / (b[2] - a[2]), 0), 1)
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def near(R, p):
    best = None
    for a, b in zip(R, R[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dy * dy
        t = 0 if not L2 else min(max(((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2, 0), 1)
        q = (a[0] + dx * t, a[1] + dy * t); d = dist(p, q)
        if best is None or d < best[0]: best = (d, q)
    return best
def main():
    V = json.load(open(os.path.join(HERE, 'viz_data.json')))
    fix = json.load(open(OUT)) if os.path.exists(OUT) else {}
    found = 0
    for L in V['lines']:
        if not L['key'].startswith('spsys'): continue
        R = L['route']; ch = [p[2] for p in R]; S = L['stations']
        for k, s in enumerate(S[1:-1], 1):
            if s['gid'] in KEEP: continue
            c = s['chain']; spur = 0
            for d in range(25, 9000, 25):
                if c - d < 0 or c + d > ch[-1]: break
                if dist(at(R, ch, c - d), at(R, ch, c + d)) < 0.25 * d: spur = d
                elif d > spur + 200: break
            if spur < 100: continue
            found += 1
            through = [p for p in R if not (c - spur - 50 < p[2] < c + spur + 50)]
            d, q = near(through, (s['lon'], s['lat']))
            print(f"  {L['key']:22s} {s['name']:28s} spur {spur / 1000:4.1f} km -> through line {d / 1000:4.1f} km from the old point")
            fix[s['gid']] = [round(q[0], 7), round(q[1], 7), f'on the through line nearest the town point (moved off a {spur / 1000:.1f} km spur, Claude)']
    print(found, 'stations on spurs')
    if '--write' in sys.argv: json.dump(fix, open(OUT, 'w'), indent=0)
if __name__ == '__main__': main()
