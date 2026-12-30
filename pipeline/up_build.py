"""Union Pacific system east of Washington (Brendan, 2 Dec 2026): the Official Guide, May 1948, pages 832 - 851 (Tables 1 - 92, of February - April 1948), with the
Saratoga & Encampment Valley and the Laramie, North Park & Western (UP subsidiaries, their own tables), transcribed in timetables_up/*.csv (times as printed, by the
row's zone; shown in Pacific time). Machinery: ab_lines.py with the track and places of up_lines.py. The main lines are built first, one file at a time, so the
branches find their junction stations on the map; a file whose end stations are not placed yet is tried again after the others.
Not built here: the lines built in October (wa_build.py: Portland - Pendleton - Spokane, Washington and the Camas Prairie, so Tables 5g - 5l, 56, 58, 60, 61, 62, 65 and
74 are not used; Table 5's trains end at Pendleton and are joined to the Oregon line there; Tables 57 and 66 are built from Colfax and Tekoa only); the ferry Oakland Pier - San Francisco (Tables 1e and 2b are built to
Oakland Pier over the Southern Pacific, Brendan 2 Dec 2026); the condensed Salt Lake City - Los Angeles rows of Tables 1f
and 2a (Table 3 has the same trains in full)."""
import glob, os, re
import up_lines, ab_table, ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Shown in Pacific time: two hours earlier than the Central time printed, an hour earlier than the Mountain time.'
SRC = 'Official Guide, May 1948'
SKIP = {'up_t001x_cnw', 'up_t002x_cnw',      # Chicago - Omaha: the C. & N. W.'s own trains now (cnw_build, V572)
        'up_t001e', 'up_t002b', 'up_t001f', 'up_t002a', 'up_t005g', 'up_t005h', 'up_t005i', 'up_t005j', 'up_t005k', 'up_t005l', 'up_t056a', 'up_t056b',
        'up_t058a', 'up_t058b', 'up_t060', 'up_t061', 'up_t062', 'up_t065', 'up_t074'}
FIRST = ['up_t001a', 'up_t001b', 'up_t002c', 'up_t002d', 'up_t003a', 'up_t003d', 'up_t005a', 'up_t005b', 'up_t005e', 'up_t005f',
         'up_t006a', 'up_t006b', 'up_t006c', 'up_t001c', 'up_t002f', 'up_t001d', 'up_t002e', 'up_t029a']
JOIN = {'up_t003a': ['up_t003a', 'up_t003c'], 'up_t003d': ['up_t003d', 'up_t003b']}   # Table 3 is printed in two halves meeting at Leith (no times there): one line each way
OVER = {'up_t004w': dict(long='North Platte – Julesburg – Denver (National Parks Special)'), 'up_t004e': dict(long='Denver – Julesburg – North Platte (National Parks Special)'), 'up_t003a': dict(via=[('Salt Lake City, Utah', 'Passenger Line, Utah', 2.8)], force=[('Passenger Line, Utah', 'Garfield, Utah')]), 'up_t003d': dict(via=[('Buena Vista, Utah', 'Passenger Line, Utah', 2.2)], force=[('Garfield, Utah', 'Passenger Line, Utah')]),   # Brendan, 7 Dec 2026: south of the station over the Passenger line, then the Leamington Cutoff by Tooele
        'up_t029a': dict(force=[('Silver Bow, Mont.', 'Butte, Mont.')]),   # into the NP station at Butte (Brendan, 2 Dec 2026) by NP track: 4.8 mi, 7.0 printed
        'up_t001x_cnw': dict(short='UP Table 1 (C&NW)', long='Chicago – Council Bluffs – Omaha (Chicago & North Western)'),
        'up_t002x_cnw': dict(short='UP Table 2 (C&NW)', long='Omaha – Council Bluffs – Chicago (Chicago & North Western)'),
        'up_t001e': dict(b='Oakland Pier, Calif.', short='UP Table 1 (SP)', long='Ogden – Reno – Sacramento – Oakland Pier (Southern Pacific)'),
        'up_t002b': dict(a='Oakland Pier, Calif.', short='UP Table 2 (SP)', long='Oakland Pier – Sacramento – Reno – Ogden (Southern Pacific)'),
        'up_t043': dict(force=[('Burley, Idaho', 'Declo, Idaho')]), 'up_t037b': dict(force=[('Ucon, Idaho', 'Menan, Idaho'), ('Menan, Idaho', 'St. Anthony, Idaho'), ('Idaho Falls, Idaho', 'Ucon, Idaho')]),'up_t005e': dict(b='Pendleton, Ore.'), 'up_t005f': dict(a='Pendleton, Ore.'),
        'up_t057': dict(a='Colfax, Wash.', short='UP Table 67', long='Colfax – Pullman – Moscow'),
        'up_t066': dict(a='Tekoa, Wash.', long='Tekoa – Plummer – Harrison – Wallace'),
        'up_sev': dict(rail='upmw', label='Saratoga & Encampment Valley', short='SE&V', src='SE&V (Official Guide, May 1948; table of May 5, 1942)'),
        'up_lnpw': dict(rail='upmw', label='Laramie, North Park & Western', short='LNP&W', src='LNP&W (Official Guide, May 1948; table of July 1, 1940)')}
_ST = r',\s*(' + '|'.join(re.escape(k) for k in up_lines.STATES) + r')$'
sh = lambda s: re.sub(_ST, '', s)
def spec(stem):
    o = OVER.get(stem, {}); fn = os.path.join('timetables_up', stem + '.csv'); tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    a = o.get('a') or R[0]['station']; b = o.get('b') or R[-1]['station']
    m = re.match(r'up_t0*(\d+)([a-z]*)', stem)
    short = o.get('short') or ('UP Table ' + m.group(1) + m.group(2))
    names = {t['col']: t['name'] for t in tab['trains'] if t.get('name')}
    leg = dict(csv=fn, **{k: o[k] for k in ('a', 'b') if o.get(k)})
    legs = [leg] + [dict(csv=os.path.join('timetables_up', j + '.csv')) for j in JOIN.get(stem, [])[1:]]
    if stem in JOIN: b = ab_table.load(os.path.join(HERE, legs[-1]['csv']))['rows'][-1]['station']
    key = 'upmw' + (m.group(1) + m.group(2) if m else stem[3:])
    return dict(key=key, rail='upmw', graph='sk:upmw', legs=legs, dirs=['to ' + sh(b), 'to ' + sh(a)], short=short, label=o.get('label'),
                long=o.get('long', f'{sh(a)} – {sh(b)}'), src=o.get('src') or f"{short} ({SRC})", cols=o.get('cols'), shift=-7200, tzrows=True, tznote=TZ, names=names, notes={},
                via=o.get('via', ()), noplace=o.get('noplace', ()), force=o.get('force', ()), drop=o.get('drop'), ends=True, realends=True)
SP_SPECS = [dict(key='spmw15' + x, rail='spmw' if x == 'a' else 'spme', graph='sk:spw' if x == 'a' else 'sk:spe', legs=[dict(csv=f'timetables_sp/sp_t015{x}.csv')], dirs=d, short='SP Table 15',
                 long=lg, src='SP Table 15 (Official Guide, May 1948; March 1948)', cols=None, shift=-3600, tzrows=True,
                 tznote=' Shown in Pacific Standard time: the Guide prints Mountain time at Ogden, Pacific Standard time to Fernley and California Daylight Saving time from Sparks west (an hour later).',
                 names={t['col']: t['name'] for t in ab_table.load(os.path.join(HERE, f'timetables_sp/sp_t015{x}.csv'))['trains'] if t.get('name')}, notes={},
                 via=(), noplace=(), force=(), drop=None, ends=True, realends=True, tidpfx='UP')   # 'UP' trip ids: one train with the UP pieces at Ogden
            for x, d, lg in (('a', ['to Oakland Pier', 'to Ogden'], 'Ogden – Reno – Sacramento – Oakland Pier'), ('b', ['to Ogden', 'to Oakland Pier'], 'Oakland Pier – Sacramento – Reno – Ogden'))]
WPTZ = ' Shown in Pacific time, as printed (Salt Lake City in Mountain time, an hour later).'
WP_SRC = 'WP (Official Guide, May 1948; table of July 6, 1947)'
_wpn = lambda f: {t['col']: t['name'] for t in ab_table.load(os.path.join(HERE, f))['trains'] if t.get('name')}
WP_SPECS = [dict(key='wpmwe', rail='wpme', graph='sk:wpe', legs=[dict(csv='timetables_wp/wp_east.csv', a='Oakland Pier, Calif.')], dirs=['to Salt Lake City', 'to Oakland Pier'],
                 short='WP', long='Oakland Pier – Sacramento – Portola – Winnemucca – Salt Lake City', src=WP_SRC, cols=None, shift=-3600, tzrows=True, tznote=WPTZ,
                 names=_wpn('timetables_wp/wp_east.csv'), notes={}, via=(), noplace=(), force=(), drop=None, ends=True, realends=True, tidpfx='WP'),
            dict(key='wpmww', rail='wpmw', graph='sk:wpw', legs=[dict(csv='timetables_wp/wp_west.csv', b='Oakland Pier, Calif.')], dirs=['to Oakland Pier', 'to Salt Lake City'],
                 short='WP', long='Salt Lake City – Winnemucca – Portola – Sacramento – Oakland Pier', src=WP_SRC, cols=None, shift=-3600, tzrows=True, tznote=WPTZ,
                 names=_wpn('timetables_wp/wp_west.csv'), notes={}, via=(), noplace=(), force=(), drop=None, ends=True, realends=True, tidpfx='WP'),
            dict(key='wpmwloy', rail='wpmw', graph='sk:wpw', legs=[dict(csv='timetables_wp/wp_loyalton.csv')], dirs=['to Loyalton', 'to Portola'], short='WP Loyalton Branch',
                 long='Portola – Loyalton', src=WP_SRC, cols=None, shift=-3600, tzrows=True, tznote=' Shown in Pacific time, as printed.', names={}, notes={}, via=(), noplace=(),
                 force=(), drop=None, ends=True, realends=True, tidpfx='WP')]
STEMS = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(HERE, 'timetables_up', 'up_*.csv')))
SPECS = [spec(s) for s in FIRST] + SP_SPECS + WP_SPECS + [spec(s) for s in STEMS if s not in FIRST and s not in SKIP and s not in {j for v in JOIN.values() for j in v}]
if __name__ == '__main__':
    if os.environ.get('UP_DRY'):
        for s in SPECS:
            if os.environ['UP_DRY'] in ('1', s['key']) or (os.environ['UP_DRY'].endswith('*') and s['key'].startswith(os.environ['UP_DRY'][:-1])):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', e)
    else:
        import json
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith(('upmw', 'spmw', 'wpmw'))]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        import csv
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'SP' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['SP', 'Southern Pacific Company', 'https://en.wikipedia.org/wiki/Southern_Pacific_Transportation_Company', 'America/Vancouver', 'en', ''])
        if not any(r[0] == 'WP' for r in csv.reader(open(ap)) if r):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['WP', 'Western Pacific Railroad', 'https://en.wikipedia.org/wiki/Western_Pacific_Railroad', 'America/Vancouver', 'en', ''])
        todo = list(SPECS)
        while todo:
            left = []
            for s in todo:
                up_lines._MAPX.clear(); up_lines.ANCH.clear()
                try: build([s])
                except SystemExit as e: left.append((s, e))
            if len(left) == len(todo):
                for s, e in left: print('  NOT BUILT:', e)
                break
            todo = [s for s, _ in left]
