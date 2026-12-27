#!/usr/bin/env python3
"""Write the hosted site (site/) as a small page plus separate data files, instead of one page with everything inside it.

  site/index.html                    the page: styles, controls and a loader (no data)
  site/app.<hash>.js                 the map's code (page_template.html's script)
  site/data/manifest.json            what to load: the files below and the order of the lines
  site/data/core.<hash>.json         the B.C. Electric base data (Chilliwack line, Burnaby Lake line, context lines)
  site/data/<step>.<hash>.json       the lines each build step made, one file per step (by the step that last changed the line)
  site/data/route/<line>.<hash>.json  a line's full track, fetched when it is in view (coarse.py)
  site/tiles/<hash>/...              the basemap (water and borders), copied from basemap/tiles (see basemap/build_tiles.py); the folder
                                     is named by a hash of its index, so a rebuilt basemap gets a new folder and no stale tiles are served
  site/planner.html, planner.<hash>.js  the journey planner (planner/), which reads the same data files
  site/gtfs.zip                      copied by the Pages workflow

Routes are packed: each route is one list of integers, the first point in millionths of a degree and tenths of a metre along the line, then
the differences from the point before. The loader unpacks them to exactly the values in viz_data.json, so the map runs the same code on the
same numbers as the single-file page (fraser_valley_1949.html, still written by make_page.py for the checking tools).

File names carry a hash of their contents: a file that has not changed keeps its name and browsers keep using their copy, so after an update
a visitor downloads only the steps that changed. The manifest is small and fetched fresh each time."""
import hashlib, json, os, re, shutil
import coarse                                                       # the simplified start-up track
import build                                                        # build.load_part (a part kept whole or as a folder of groups), build._group
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SITE, DATA = 'site', os.path.join('site', 'data')
dumps = lambda o: json.dumps(o, separators=(',', ':'), ensure_ascii=False)
h8 = lambda s: hashlib.sha1(s.encode()).hexdigest()[:10]

def pack(route):
    """[[lon, lat, d], ...] -> [lon0, lat0, d0, dlon, dlat, dd, ...] in 1e-6 degrees and decimetres"""
    out, p = [], (0, 0, 0)
    for lon, lat, d in route:
        q = (round(lon * 1e6), round(lat * 1e6), round(d * 10))
        out += [q[0] - p[0], q[1] - p[1], q[2] - p[2]]; p = q
    return out

def check_pack(route, packed):
    """unpacking must give back the same numbers (to the precision they are written in)"""
    a = b = c = 0
    for i, (lon, lat, d) in enumerate(route):
        a += packed[3 * i]; b += packed[3 * i + 1]; c += packed[3 * i + 2]
        if abs(a / 1e6 - lon) > 6e-7 or abs(b / 1e6 - lat) > 6e-7 or abs(c / 10 - d) > 0.06: raise SystemExit(f'pack error at point {i}: {lon, lat, d}')

MIXED, XY, FULL = {}, {}, [0, 0, 0]                                 # thin stretches; projected points; full points, points sent at once, bytes of the detail files
def packed_line(L):
    L = dict(L); r = L.get('route')
    if not r: return L
    p = pack(r); check_pack(r, p); L['route'] = {'p': p}; FULL[0] += len(r); k = L.get('key')
    if k in MIXED: L['mx'] = MIXED[k]
    if L.get('mainline') or L.get('water'):                          # (the B.C. Electric lines are always sent whole)
        keep = coarse.simplify(r, [s['chain'] for s in L['stations'] if not s.get('xy')], XY.get(k)) if len(r) >= coarse.MIN_POINTS else None
        if keep and len(keep) < 0.7 * len(r):
            s = dumps(p); fn = f'{k}.{h8(s)}.json'; open(os.path.join(DATA, 'route', fn), 'w').write(s); FULL[2] += len(s)
            L['route'] = {'p': pack([r[i] for i in keep]), 'f': fn}; FULL[1] += len(keep); return L
    FULL[1] += len(r); return L

def owners():
    """line key -> the step that last set it (replaying the parts in build order)"""
    steps = json.load(open('steps.json'))['steps']; own = {}
    for s in steps:
        part = build.load_part(s['name'])
        if part is None: continue
        for k in list(part.get('lines_set', {})) + part.get('append', []): own[k] = s['name']
    return own

def water():
    _cut = 'water_bc_cut.json'
    w = json.load(open(_cut if os.path.exists(_cut) else 'water_embedded.json'))
    for f in (['water_wa.json', 'water_ak.json', 'water_fill.json', 'water_north.json', 'water_sk.json', 'water_east.json'] if os.path.exists(_cut) else []) + ['water_alberta.json']:
        if os.path.exists(f): w += json.load(open(f))
    return w

def write(name, obj):
    s = dumps(obj); fn = f'{name}.{h8(s)}.json'
    open(os.path.join(DATA, fn), 'w').write(s)
    return {'name': name, 'file': fn, 'bytes': len(s.encode())}

# ---- the journey planner (planner/): a page of its own that reads the same data files as the map, so a new railway is in it as soon as it is on the map. What it shares with the
# map's page (colours, service days, name rules, the projection) is taken from page_template.html here, not kept twice.
SHARED = {'LAT0': 1, 'LCC': '})();', 'shortName': 1, 'inState': 1, 'KIND_COLOR': 1, 'BOAT_COLOR': 1, 'WKDY': 1, 'MAIN_ALL': 1, 'SERVICES': '] };'}   # 1: one line; else the end of its last line

def planner_states(viz):
    import importlib.util
    sp = importlib.util.spec_from_file_location('planner_states', os.path.join(HERE, 'planner', 'states.py')); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod); return mod.table(viz)

def planner(tp):
    rows, out = tp.split('\n'), []
    for name, end in SHARED.items():
        i = next((i for i, r in enumerate(rows) if r.startswith(f'const {name} = ')), None)
        if i is None: raise SystemExit(f'make_site: the planner needs "const {name} =" in page_template.html')
        j = i
        while end != 1 and not rows[j].rstrip().endswith(end): j += 1
        out += rows[i:j + 1]
    style = tp[tp.index('<style>') + 7:tp.index('</style>')]
    tokens = [m.group(0) for m in re.finditer(r'(?m)^(?::root(?:\[data-theme="dark"\])? \{[^{}]*\}|@media \(prefers-color-scheme: dark\) \{\s*:root:not\(\[data-theme="light"\]\) \{[^{}]*\}\s*\})', style)]
    app = '\n'.join(out) + '\n' + open('planner/router.js').read() + '\n' + open('planner/page.js').read()
    fn = f'planner.{h8(app)}.js'; open(os.path.join(SITE, fn), 'w').write(app)
    page = open('planner/page.html').read(); mark = re.search(r'/\*TOKENS[^*]*\*/', page)
    page = page[:mark.start()] + '\n'.join(tokens) + page[mark.end():]
    open(os.path.join(SITE, 'planner.html'), 'w').write(page.replace('__APP__', fn))

def main():
    viz = json.load(open('viz_data.json'))
    if os.path.isdir(SITE):
        for f in os.listdir(SITE):                                    # old hashed files go; the single-file index.html is replaced below
            p = os.path.join(SITE, f)
            if f in ('data', 'tiles'): shutil.rmtree(p)
            elif re.match(r'(app|planner)\.\w+\.js$', f) or f == 'index.html': os.remove(p)
    os.makedirs(os.path.join(DATA, 'route'), exist_ok=True)
    own = owners(); lines = viz.get('lines', [])
    XY.update((L['key'], [coarse.P(a, b) for a, b, _ in L['route']]) for L in lines if L.get('route')); MIXED.update(coarse.mixed_runs(lines, XY))
    core = {k: v for k, v in viz.items() if k != 'lines'}
    if 'route' in core: p = pack(core['route']); check_pack(core['route'], p); core['route'] = {'p': p}
    if 'bl' in core and 'route' in core['bl']: core['bl'] = packed_line(core['bl'])
    files = [write('core', core)]
    groups = {}
    for L in lines: groups.setdefault(own.get(L['key'], 'other'), []).append(packed_line(L))
    for g in [g for g, ls in groups.items() if len(dumps(ls)) > 1_500_000]:   # a big step (on_build) is cut by railway group, as its part is (build._group): a change
        sub = {}                                                       # to one railway re-downloads only that group's file (26 Nov 2026)
        for L in groups.pop(g): sub.setdefault(g + '.' + build._group(L['key']), []).append(L)
        groups.update(sub)
    for g, ls in groups.items(): files.append(write(g, {'lines': ls}))
    tiles_dir = os.path.join(os.path.dirname(HERE), 'basemap', 'tiles')
    tiles = None
    if os.path.exists(os.path.join(tiles_dir, 'index.json')):          # the tiled basemap; without it the page falls back to the water file
        idx = open(os.path.join(tiles_dir, 'index.json')).read(); tiles = 'tiles/' + h8(idx) + '/'
        shutil.copytree(tiles_dir, os.path.join(SITE, tiles))
    else:
        files.append(write('water', water()))
    tp = open('page_template.html').read()
    m = re.search(r'<script>\nconst DATA = __DATA__;\nconst WATER = __WATER__;[^\n]*\n(.*?)</script>', tp, re.S)
    if not m: raise SystemExit('make_site: the template script block was not found')
    app = 'const DATA = window.__DATA, WATER = window.__WATER;\n' + m.group(1)
    app_fn = f'app.{h8(app)}.js'; open(os.path.join(SITE, app_fn), 'w').write(app)
    st = dumps(planner_states(viz)); st_fn = f'states.{h8(st)}.json'; open(os.path.join(DATA, st_fn), 'w').write(st)   # for the journey planner and the search box
    manifest = {'states': st_fn, 'files': files, 'order': [L['key'] for L in lines], 'app': app_fn, 'tiles': tiles}
    open(os.path.join(DATA, 'manifest.json'), 'w').write(dumps(manifest))
    loader = open('site_loader.js').read()
    page = tp[:m.start()] + '<script>\n' + loader + '</script>' + tp[m.end():]
    page = ('<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="description" content="Passenger trains and steamships of the summer of 1948, running to their timetables.">\n' + page)
    open(os.path.join(SITE, 'index.html'), 'w').write(page)
    shutil.copyfile('sources.html', os.path.join(SITE, 'sources.html'))   # the Sources page (hand-maintained; Brendan, 30 Nov 2026)
    planner(tp)
    tot = sum(f['bytes'] for f in files)
    print(f'site: page {len(page)} bytes, app {len(app)} bytes, data {tot} bytes in {len(files)} files; track {FULL[1]} of {FULL[0]} points at once, the rest {FULL[2]} bytes on demand')

if __name__ == '__main__': main()
