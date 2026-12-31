"""After tools/prr_lines.py: the Southland between Richmond, Ind., and Fort Wayne (V580). Table 7's column for No. 200 leads by Logansport, so its Fort Wayne time was dropped, and the stretch was drawn as Nos. 537 and 506, which are its through cars from and to Grand Rapids.
Now 200 and 201 run it (Fort Wayne 2.27 a.m., Richmond 4.30 / 4.40; Richmond 12.30, Fort Wayne 2.53 Central, Tables 2, 7 and 8) and 537 / 506 begin and end at Fort Wayne. And the Philadelphia - New York trains 200 and 201 are not the Southland. Run: python3 tools/prr_fix.py (does nothing the second time)"""
import glob, os, re
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'timetables_prr')
for fn in sorted(glob.glob(os.path.join(D, 'prr_*.csv'))):
    X = open(fn).read()
    if 'The Southland (by Fort Wayne)' not in X: continue
    O = X.split('\n'); T = [re.search(r' num=(\S+)', l)[1] for l in O if l.startswith('#train')]
    if 'PRR_RICHMOND_IN' in X:
        for i, l in enumerate(O):
            m = re.match(r'(.*?\|(PRR_RICHMOND_IN|WAB_FORT_WAYNE_IN)",\d,\w,)(.*)', l)
            if not m: continue
            c = m[3].split(','); new = {'200': 'ar 5.30a / lv 5.40a', '201': '1.30a', '537': '', '506': ''} if m[2] == 'PRR_RICHMOND_IN' else {'200': '3.27a', '201': '3.53a', '537': '4.30a', '506': '2.23a'}
            O[i] = m[1] + ','.join(new.get(n, v) for n, v in zip(T, c))
    else: O = [l.replace(' name="The Southland (by Fort Wayne)"', '') if l.startswith('#train') else l for l in O]
    open(fn, 'w').write('\n'.join(O)); print(os.path.basename(fn), X != '\n'.join(O))
