#!/usr/bin/env python3
"""Incremental build. Each step (one script, one or a few lines of the map) is run on its own and what it added or changed is saved as a part
file in parts/<step>.json: its lines for the page, and its rows for the GTFS feed. Putting the parts together (viz_data.json, gtfs/, the zip and
the page) is a cheap merge, so a fix to one line means re-running that step and the steps that read it, not the whole chain.

  python3 build.py              re-run only the steps that are out of date (script or input files changed, or a step they read was re-run)
  python3 build.py kv_build     re-run the named step(s) and whatever reads them
  python3 build.py --all        re-run everything
  python3 build.py --assemble   no step is run: merge the parts and write the page
  python3 build.py --status     list the steps, what they read, and which are out of date

Steps and their order are in steps.json. A step's script works exactly as before (reads viz_data.json and appends to gtfs/); build.py puts the
state of the earlier steps in place, runs it quietly (log in build_logs/), and keeps the difference. Only a summary and any failure are printed."""
import hashlib, json, os, re, subprocess, sys, time, zipfile
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
PARTS, GT, LOGS, VIZ, ZIP = 'parts', 'gtfs', 'build_logs', 'viz_data.json', 'bcer_fraser_valley_1949_gtfs.zip'
STEPS = json.load(open('steps.json'))['steps']
NAMES = [s['name'] for s in STEPS]
dumps = lambda o: json.dumps(o, separators=(',', ':'))
sha = lambda b: hashlib.sha1(b if isinstance(b, bytes) else b.encode()).hexdigest()[:12]

def inputs(step):
    """the script, the local modules it imports and the data files it names (found in its source), plus anything listed under 'inputs'"""
    seen, todo = [], [step['script']]
    while todo:
        f = todo.pop()
        if f in seen or not os.path.exists(f): continue
        seen.append(f); src = open(f).read()
        todo += [m + '.py' for m in re.findall(r'^\s*(?:from|import)\s+(\w+)', src, re.M)]
    files = set(seen) | set(step.get('inputs', []))
    import glob as _glob                                            # files a script finds by a pattern (a folder of traces) are inputs too
    pats = list(step.get('input_globs', []))                         # (24 October 2026: a new trace in traces/saskatchewan/ did not make sk_build stale)
    for f in seen:
        for m in re.findall(r"os\.path\.join\(HERE,\s*((?:'[^']*'\s*,\s*)*'[^']*\*[^']*')\s*\)", open(f).read()):
            pats.append(os.path.join(*re.findall(r"'([^']*)'", m)))
        for m in re.findall(r"glob\.glob\('([^']*\*[^']*)'\)", open(f).read()): pats.append(m)
    for pat in pats: files |= set(_glob.glob(pat))
    for f in seen:
        for m in re.findall(r"'([\w.-]+\.(?:csv|tsv|json|pkl|kml|kmz|gpkg|txt))'", open(f).read()): files |= {m, 'nrwn/' + m, 'traces/' + m, 'places/' + m}
    return sorted(f for f in files if os.path.exists(f) and f not in (VIZ, 'steps.json') and not f.startswith(PARTS))

def signature(step):
    return {f: sha(open(f, 'rb').read()) for f in inputs(step)}

# ---- state: the page data (a dict) and the GTFS files (name -> list of lines)
def read_state():
    viz = json.load(open(VIZ)) if os.path.exists(VIZ) else {}
    gt = {fn: open(os.path.join(GT, fn), newline='').read().splitlines(keepends=True) for fn in sorted(os.listdir(GT))} if os.path.isdir(GT) else {}
    return viz, gt

def write_state(viz, gt):
    os.makedirs(GT, exist_ok=True)
    for fn in os.listdir(GT):
        if fn not in gt: os.remove(os.path.join(GT, fn))
    for fn, lines in gt.items(): open(os.path.join(GT, fn), 'w', newline='').write(''.join(lines))
    if viz: open(VIZ, 'w').write(dumps(viz))
    elif os.path.exists(VIZ): os.remove(VIZ)

def diff(before, after):
    (v0, g0), (v1, g1) = before, after
    l0 = {l['key']: l for l in v0.get('lines', [])}; l1 = {l['key']: l for l in v1.get('lines', [])}
    k0 = [k for k in l0 if k in l1]; k1 = list(l1)
    changed = {k for k in l1 if k not in l0 or dumps(l0[k]) != dumps(l1[k])}
    part = dict(top={k: v for k, v in v1.items() if k != 'lines' and (k not in v0 or dumps(v0[k]) != dumps(v))}, top_removed=[k for k in v0 if k != 'lines' and k not in v1],
                lines_removed=[k for k in l0 if k not in l1], append=[], gtfs={})
    for cut in range(len(k1), -1, -1):                       # the lines moved to (or added at) the end; the rest keep their place
        tail = k1[cut:]
        if k1[:cut] == [k for k in k0 if k not in tail]: part['append'] = tail; break
    else: part['order'] = k1
    part['lines_set'] = {k: l1[k] for k in k1 if k in changed or k in part['append']}
    for fn in sorted(set(g0) | set(g1)):
        a, b = g0.get(fn, []), g1.get(fn)
        if b is None: part['gtfs'][fn] = dict(delete=True); continue
        if a == b: continue
        if b[:len(a)] == a: part['gtfs'][fn] = dict(removed=[], added=b[len(a):]); continue
        have = Counter(a); added = []
        for ln in b:
            if have[ln] > 0: have[ln] -= 1
            else: added.append(ln)
        part['gtfs'][fn] = dict(removed=[ln for ln, n in have.items() for _ in range(n)], added=added)
    return part

def apply(state, part):
    viz, gt = state
    for k in part['top_removed']: viz.pop(k, None)
    viz.update(part['top'])
    if part['lines_set'] or part['lines_removed'] or part['append'] or 'lines' in viz:
        lines = {l['key']: l for l in viz.get('lines', [])}
        for k in part['lines_removed']: lines.pop(k, None)
        for k in part['append']: lines.pop(k, None)
        for k, l in part['lines_set'].items(): lines[k] = l                          # in place if it was there, else at the end, in order
        if 'order' in part: lines = {k: lines[k] for k in part['order'] if k in lines} | lines
        if lines or 'lines' in viz: viz.pop('lines', None); viz['lines'] = list(lines.values())
    for fn, d in part['gtfs'].items():
        if d.get('delete'): gt.pop(fn, None); continue
        cur = gt.get(fn, [])
        if d['removed']:
            gone = Counter(d['removed']); keep = []
            for ln in cur:
                if gone[ln] > 0: gone[ln] -= 1
                else: keep.append(ln)
            cur = keep
        gt[fn] = cur + d['added']
        h = next((x for x in d['added'] if x.startswith('stop_id,stop_name')), None) if fn == 'stops.txt' and d['removed'] else None      # a part that rewrote the whole file (nysw_build): the header stays first
        if h and gt[fn][0] != h: gt[fn].remove(h); gt[fn].insert(0, h)
    return viz, gt

# A large part (over SHARD_BYTES) is kept as a folder, parts/<step>/: index.json (everything but the lines and the added GTFS rows) and one file per group
# of lines (the railway prefix of the line key and the first two digits of its table: oncn00, oncn01, oncp07 ...) with those lines and their GTFS rows. A change to one
# railway then rewrites (and commits) only its group's file, not the whole 35 MB part (Brendan, 26 Nov 2026: planning for timetables to Panama).
SHARD_BYTES = 8_000_000
def _group(key):
    m = re.match(r'([a-z]+?)(\d\d?)', key)
    return (m.group(1) + m.group(2)) if m else re.match(r'[a-z_]*', key).group(0)[:12] or 'misc'

def save_part(name, part):
    s = dumps(part); single = os.path.join(PARTS, name + '.json'); folder = os.path.join(PARTS, name)
    if len(s) < SHARD_BYTES:
        open(single, 'w').write(s)
        if os.path.isdir(folder):
            for f in os.listdir(folder): os.remove(os.path.join(folder, f))
            os.rmdir(folder)
        return
    grp_of = {}                                                       # GTFS first column -> group: route ids, shape ids, trip ids
    for k, l in part['lines_set'].items():
        g = _group(k); grp_of[k.upper()] = g
        for t in l.get('trips', []): grp_of[t['id']] = g
    def gfor(row):
        c = row.split(',', 1)[0]
        return grp_of.get(c) or grp_of.get(c.rsplit('_', 1)[0]) or 'misc'
    shards = {}
    index = {k: v for k, v in part.items() if k not in ('lines_set', 'gtfs')}
    index['lines_order'] = [[k, _group(k)] for k in part['lines_set']]
    index['gtfs'] = {}
    for k, l in part['lines_set'].items(): shards.setdefault(_group(k), {'lines_set': {}, 'gtfs': {}})['lines_set'][k] = l
    for fn, d in part['gtfs'].items():
        if 'added' not in d: index['gtfs'][fn] = d; continue
        runs = []                                                     # the order of the added rows, as runs of [group, count], so assembly is unchanged
        for row in d['added']:
            g = gfor(row); shards.setdefault(g, {'lines_set': {}, 'gtfs': {}})['gtfs'].setdefault(fn, []).append(row)
            if runs and runs[-1][0] == g: runs[-1][1] += 1
            else: runs.append([g, 1])
        index['gtfs'][fn] = dict(removed=d['removed'], runs=runs)
    os.makedirs(folder, exist_ok=True)
    keep = {'index.json'} | {g + '.json' for g in shards}
    for f in os.listdir(folder):
        if f not in keep: os.remove(os.path.join(folder, f))
    for g, sh in shards.items():
        p = os.path.join(folder, g + '.json'); t = dumps(sh)
        if not os.path.exists(p) or open(p).read() != t: open(p, 'w').write(t)
    open(os.path.join(folder, 'index.json'), 'w').write(dumps(index))
    if os.path.exists(single): os.remove(single)

def load_part(name):
    p = os.path.join(PARTS, name + '.json'); folder = os.path.join(PARTS, name)
    if os.path.exists(p): return json.load(open(p))
    if not os.path.isdir(folder): return None
    index = json.load(open(os.path.join(folder, 'index.json')))
    shards = {f[:-5]: json.load(open(os.path.join(folder, f))) for f in os.listdir(folder) if f != 'index.json'}
    part = {k: v for k, v in index.items() if k not in ('lines_order', 'gtfs')}
    part['lines_set'] = {k: shards[g]['lines_set'][k] for k, g in index['lines_order']}
    part['gtfs'] = {}
    for fn, d in index['gtfs'].items():
        if 'runs' not in d: part['gtfs'][fn] = d; continue
        pos = {}; added = []
        for g, n in d['runs']:
            i = pos.get(g, 0); added += shards[g]['gtfs'][fn][i:i + n]; pos[g] = i + n
        part['gtfs'][fn] = dict(removed=d['removed'], added=added)
    return part

def stale_reason(step, part, rerun):
    if part is None: return 'no part yet'
    sig = signature(step)
    ch = [f for f in sig if part['sig'].get(f) != sig[f]]         # an input that is absent (bcer_inputs.zip not unpacked) does not make a step stale
    if ch: return 'changed: ' + ', '.join(ch[:4])
    dep = [d for d in step.get('needs', []) if d in rerun or part['needs_sig'].get(d) != part_sha(d)]
    if dep: return 'reads ' + ', '.join(dep)
    return None

def part_sha(name):
    p = os.path.join(PARTS, name + '.json'); folder = os.path.join(PARTS, name)
    if os.path.exists(p): return sha(open(p, 'rb').read())
    if os.path.isdir(folder): return sha(b''.join(open(os.path.join(folder, f), 'rb').read() for f in sorted(os.listdir(folder))))
    return None

def finish(state):
    viz, gt = state
    import boats; print('  boats:', boats.apply(viz, gt))               # boats kept off the land, their distances measured on the ground (24 December 2026)
    import track_tidy as _te; print('  stations changed:', ' '.join(_te.early(viz, gt)))
    import merge_stations                                              # joint stations: one stop for two railways (Brendan, 17 October 2026)
    unused = merge_stations.apply(viz, gt)
    if unused: print('  merge_stations: no such stations', unused)
    import split_stops                                                 # one id per place: same-named stations far apart get their own ids (31 October 2026)
    print('  split_stops:', ' '.join(split_stops.apply(viz, gt)))
    unused = merge_stations.apply(viz, gt, merge_stations.MERGE_AFTER)          # joint stations whose ids split_stops gives (Rosedale, Alta.)
    if unused: print('  merge_stations (after split): no such stations', unused)
    import names                                                       # one spelling for one place (16 November 2026)
    print('  names:', names.apply(viz, gt), 'stations respelled')
    import stubs                                                       # stations off the track: stop beside it, no out-and-back stub (1 November 2026)
    _st = stubs.apply(viz, gt); print(f'  stubs: {len(_st)} cut;', '; '.join(x for x in _st if int(x.rsplit(' ', 2)[1]) > 250))
    import track_fixes; print('  cut trips:', track_fixes.cut_trips(viz, gt))   # one train in two lines' files (Camas Prairie, 2 Dec 2026)
    import handoffs; print('  handoffs (theirs/ours):', ' '.join(handoffs.apply(viz, gt)))   # joint trains handed off at the railway boundary (Brendan, 18 Dec 2026)
    import real_ends                                                   # where trains that run off the map really start and end
    miss = real_ends.apply(viz, gt)
    import doubles; doubles.apply(viz, gt)                             # one train printed in two tables is drawn once (Brendan, 22 December 2026)
    import passing; print('  passing without a stop:', ' '.join(passing.apply(viz, gt)))   # the N.Y.C. limiteds at Buffalo (Brendan, 22 December 2026)
    if 'calendar.txt' in gt:                                           # a service added by two steps (W_ day lists) is written once
        seen = set(); gt['calendar.txt'] = [l for l in gt['calendar.txt'] if not (l.split(',')[0] in seen or seen.add(l.split(',')[0]))]
    if miss: print('  real_ends: no such trips', miss)
    import station_names                                               # names by zoom (city / station), owners, CPR (22 November 2026)
    print('  station_names:', station_names.apply(viz, gt), 'stations renamed')
    import station_moves; print('  station moves:', station_moves.apply(viz, gt))   # misplaced small stations to their towns; one place for one station (24 December 2026)
    import spikes; print('  spikes:', spikes.apply(viz, gt))               # out-and-back track no train needs (24 December 2026)
    import track_fixes; print('  track fixes:', track_fixes.apply(viz), 'lines trimmed')
    import track_tidy; print('  track tidy:', track_tidy.apply(viz, gt))           # misleading spurs, unused wye curves, track drawn twice (track_tidy.json, 24 December 2026)
    import terminal_track; print('  terminal track:', len(terminal_track.apply(viz)), 'lines on the hand-traced terminal approaches;', len(terminal_track.extend(viz)), 'carried on to a union station')   # Boston North Station (18 Dec 2026)
    print('  stations carried on to the building:', len(terminal_track.stations(viz)))      # Denver, Salt Lake City (27 December 2026)
    import parallel; _pr, _pn = parallel.apply(viz); print(f"  parallel railways: {sum(_pr.values()) / 1000:.0f} km drawn again ({', '.join(f'{x} beside {y} {m / 1000:.0f}' for (x, y), m in sorted(_pr.items(), key=lambda q: -q[1])[:8])}); {_pn} lines moved aside")   # (Brendan, 22 December 2026)
    print('  Washington Union Station, one line in:', len(terminal_track.washington(viz)))
    print('  junctions closed up:', track_tidy.join(viz))
    print('  Los Angeles Union Station, joint track:', len(terminal_track.los_angeles(viz)))
    import electrified                                                 # electrified main-line track: solid at main-line width (29 November 2026)
    _el = electrified.apply(viz); print(f'  electrified: {_el[0]} lines', ('; missing lines ' + str(_el[1])) if _el[1] else '')
    import state_tags; print('  state tags put right:', len(state_tags.apply(viz, gt)), 'stations')   # last: earlier passes find stations and trains by name (26 December 2026)
    import station_style; _sy = station_style.apply(viz, gt); print(f'  station style: {_sy[0]} stations put in the one style, {_sy[1]} told apart by railway' + (f' !! not found: {_sy[2]}' if _sy[2] else ''))   # the very last on names (27 December 2026)
    RECOLOUR = {',D98A1C,': ',E8582A,', ',E07B1A,': ',E8582A,', ',B87333,': ',3A9A87,', ',9A4A2F,': ',7C3030,'}   # feed colours changed after the steps ran: GN Omaha Orange, BA&P verdigris (Brendan, 30 Nov 2026), the Long Island in P.R.R. red (26 Dec 2026)
    if 'routes.txt' in gt:
        for i, l in enumerate(gt['routes.txt']):
            for a, b in RECOLOUR.items(): l = l.replace(a, b)
            gt['routes.txt'][i] = l
    write_state(viz, gt)
    with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for fn in sorted(gt): z.write(os.path.join(GT, fn), fn)
    out = subprocess.run([sys.executable, 'make_page.py'], capture_output=True, text=True)
    if out.returncode: sys.exit('make_page failed:\n' + out.stderr[-800:])
    site = subprocess.run([sys.executable, 'make_site.py'], capture_output=True, text=True)    # the hosted site: page + data files (GitHub Pages)
    if site.returncode: sys.exit('make_site failed:\n' + site.stderr[-800:])
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tools')); import check_speeds   # standing check (16 November 2026)
    _h = check_speeds.hops(viz)
    # standing check (Brendan, 21 Dec 2026): every state / province tag must be on the hidden list, and the page's list must be the same as station_names.TAG
    import station_names as _sn
    _pg = re.search(r"const shortName = n => n.replace\(/,\\s\*\((.*?)\)", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_template.html')).read())
    _same = bool(_pg) and _pg.group(1) == _sn.TAG.pattern.split('(', 1)[1].split(')\\.?$')[0]
    _tags = sorted({re.search(r',\s*(\S.*)$', s['name']).group(1) for L in viz['lines'] for s in L['stations']
                    if re.search(r',\s*([A-Z][A-Za-z]{0,4}\.(\s?[A-Z][a-z]{0,3}\.)*|[A-Z]{2})$', s['name']) and not _sn.TAG.search(s['name'])})
    print(f"  state tags: {len(_tags)} not hidden" + (f" !! {', '.join(_tags)} (add to station_names.TAG and shortName in page_template.html)" if _tags else '') + ('' if _same else ' !! page shortName list differs from station_names.TAG'))
    print(f"  check_speeds: {len(_h)} impossible hops" + ''.join(f"\n    !! {e['line']} {e['a']} - {e['b']}: {e['miles']} mi in {sorted(e['mins'])} min ({', '.join(sorted(e['trains'])[:4])})" for e in _h))
    n = {fn: len(l) - 1 for fn, l in gt.items()}
    print(f"assembled: {len(viz.get('lines', []))} lines on the page; GTFS {n.get('routes.txt')} routes, {n.get('trips.txt')} trips, {n.get('stops.txt')} stops; {out.stdout.strip()}; {site.stdout.strip()}")

def main(argv):
    flags = {a for a in argv if a.startswith('--')}; named = [a for a in argv if not a.startswith('--')]
    for a in named:
        if a not in NAMES: sys.exit(f'no step called {a}; steps: ' + ' '.join(NAMES))
    os.makedirs(PARTS, exist_ok=True); os.makedirs(LOGS, exist_ok=True)
    if '--status' in flags:
        for s in STEPS:
            p = load_part(s['name']); why = stale_reason(s, p, set())
            gone = [f for f in (p['sig'] if p else {}) if not os.path.exists(f)]
            print(f"{s['name']:18s} {'OUT OF DATE (' + why + ')' if why else 'ok, inputs absent' if gone else 'ok':40s} lines: {' '.join(p['lines_set']) if p else '-':40.40s} reads: {' '.join(s.get('needs', [])) or '-'}")
        return
    state = ({}, {}); rerun = set()
    for s in STEPS:
        name = s['name']; part = load_part(name)
        why = None if '--assemble' in flags else 'asked' if ('--all' in flags or name in named) else stale_reason(s, part, rerun)
        if '--assemble' in flags and part is None: sys.exit(f'no part for {name}: run build.py first')
        if why is None: state = apply(state, part); continue
        write_state(*state); t0 = time.time()
        with open(os.path.join(LOGS, name + '.log'), 'w') as log:
            rc = subprocess.run([sys.executable, s['script']], stdout=log, stderr=subprocess.STDOUT).returncode
        if rc:
            print(f'FAILED: {name} (see {LOGS}/{name}.log)'); print(''.join(open(os.path.join(LOGS, name + '.log')).readlines()[-8:]))
            write_state(*state); sys.exit(1)
        after = read_state(); part = diff(state, after)
        part.update(step=name, sig=signature(s), needs_sig={d: part_sha(d) for d in s.get('needs', [])})
        save_part(name, part)
        state = after; rerun.add(name)
        print(f"ran {name:18s} {time.time() - t0:5.1f}s  ({why})  lines: {' '.join(part['lines_set']) or '-'}")
    if not rerun and '--assemble' not in flags: print('nothing out of date')
    finish(state)

if __name__ == '__main__': main(sys.argv[1:])
