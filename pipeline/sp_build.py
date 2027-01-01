"""Southern Pacific system east and south of the Overland Route (Brendan, 3 Dec 2026): the Official Guide, May 1948, pages 866 - 897, transcribed in timetables_sp/
(the Overland Route, Table 15, is built by up_build.py). Machinery: ab_lines.py with the track and places of sp_lines.py. Times are entered as printed, by the row's zone
(Central, Mountain, Pacific, California Daylight Saving) and shown in Pacific Standard time.
The Southern Pacific of Mexico (spm_*.csv, page 896) on MexList track (V313). Not built here: files listed in HOLD (track wanting; see TODO.md)."""
import glob, os, re, sys
import sp_lines, ab_table, ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Shown in Pacific Standard time; the Guide prints each station in its own zone (Central, Mountain, Pacific, or California "Daylight Saving" time).'
SKIP = {'sp_t015a', 'sp_t015b'}                     # up_build.py
# Released 3 Dec 2026 (V311), on the extra Mississippi Rails pieces: 053a, 053b, 064, 068, 069, 091a, 091b, the Douglas line, Nos. 357 / 358.
# Released 3 Dec 2026 (V320): 037, 045, 073, 074, 087, 091c (the 3-ft-gauge-built pieces, piece-end names from the extra set, De Ridder).
# Held back for want of track (Brendan to trace or export from NTAD; TODO.md): mostly straight estimates, or an end station off the track.
HOLD = set() | (set(os.environ.get('SP_HOLD', '').split(',')) - {''})
EXCL = {'sp_t110a': {'132', '170'}, 'sp_t110b': {'129'}}   # the Los Altos trains, entered whole in sp_t107 (Brendan, 4 Dec 2026: duplicated)
FORCE = {'sp_t010a': [('Weimar, Tex.', 'Glidden, Tex.'), ('Glidden, Tex.', 'Columbus, Tex.')],   # 2020 printed; 2023 by Table 7 and the track
         'sp_t885d': (('Monterey, Calif.', 'Pacific Grove, Calif.'),),
         'sp_t053a': (('Edinburg, Tex.', 'La Blanca, Tex.'),)}   # printed 13 mi; the 1927 Edinburg - Rogers Lacy line (Mississippi Rails, on file) is about 8.5 (Brendan, 4 Dec 2026)     # printed whole miles 123 / 124; the track between Brendan's points is 2.3 mi
LABEL = {'spm_t006': 'Nacozari Railroad', 'sp_tic01': 'Inter-California', 'spm': 'Southern Pacific of Mexico', 'nwp': 'Northwestern Pacific', 'sp_t867h': 'San Diego & Arizona Eastern', 'sp_t868e': 'San Diego & Arizona Eastern'}
TNO = re.compile(r'sp_t0(07|10|37|39|45|53|54|57|62|64|67|68|69|73|74|75|77|83)')    # Texas & New Orleans (SP Lines in Texas and Louisiana)
WAY = {'sp_t867a_lordsburg': 'sk:spsysw', 'sp_t867b_douglas': 'sk:spsysw', 'sp_t868i_douglas': 'sk:spsyse', 'sp_t868j_lordsburg': 'sk:spsyse'}     # Tucson - Mescal, a track for each way (sp_lines.py)
PAGE = lambda s: re.search(r'page (\d+)', s)
_ST = r',\s*(' + '|'.join(re.escape(k) for k in sp_lines.up_lines.STATES) + r')$'
sh = lambda s: re.sub(_ST, '', s)
def spec(stem):
    fn = os.path.join('timetables_sp', stem + '.csv'); tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    head = open(os.path.join(HERE, fn)).read(); m = re.search(r'Table (\d+)', head); pg = PAGE(head)
    a, b = R[0]['station'], R[-1]['station']
    short = ('NWP' if stem.startswith('nwp') else 'SP de M' if stem.startswith('spm') else 'SP') + (' Table ' + m.group(1) if m and not stem.startswith('nwp') else '')
    if stem == 'spm_t006': short = 'Nacozari RR'      # Nacozari Railroad Co., an SP of Mexico affiliate (Official Guide, May 1948)
    label = LABEL.get(stem[:8]) or LABEL.get(stem[:3]) or ('Texas & New Orleans' if TNO.match(stem) else None)
    return dict(key='spsys' + stem.replace('sp_t', '').replace('_', ''), rail='spsys', graph=WAY.get(stem, 'sk:spsys'), legs=[dict(csv=fn)], dirs=['to ' + sh(b), 'to ' + sh(a)], short=short,
                label=label, long=f'{sh(a)} – {sh(b)}', src=f"{short} (Official Guide, May 1948{', page ' + pg.group(1) if pg else ''})", cols=[t['col'] for t in tab['trains'] if t['col'] not in EXCL[stem]] if stem in EXCL else None, shift=-3600, tzrows=True,
                tznote=TZ, names={t['col']: t['name'] for t in tab['trains'] if t.get('name')}, notes={}, via=(), noplace=(), force=FORCE.get(stem, ()), drop=None, ends=True, realends=True)
STEMS = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(HERE, 'timetables_sp', '*.csv')))
SPECS = [spec(s) for s in STEMS if s not in SKIP and s not in HOLD]
if __name__ == '__main__':
    if os.environ.get('SP_DRY'):
        for s in SPECS:
            if os.environ['SP_DRY'] in ('1', s['key']) or (os.environ['SP_DRY'].endswith('*') and s['key'].startswith(os.environ['SP_DRY'][:-1])):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', s['key'], e)
    else:
        import json
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('spsys')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        todo = list(SPECS)
        while todo:
            left = []
            for s in todo:
                sp_lines.up_lines._MAPX.clear()
                try: build([s])
                except SystemExit as e: left.append((s, e))
            if len(left) == len(todo):
                for s, e in left: print('  NOT BUILT:', s['key'], e)
                break
            todo = [s for s, _ in left]
