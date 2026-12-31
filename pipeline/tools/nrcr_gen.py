"""timetables_nrcr/*.csv: the Northern Railway of Costa Rica (Official Guide, May 1948, note dated April, 1948; Brendan's image, 30 Dec 2026). The page is a note in words: end times only; the calls between are estimated by the distance (~), as are the two
Alajuela times it does not print. Run after tools/nrcr_import.py: python3 -I tools/nrcr_gen.py"""
import json, math, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = {f['properties']['name']: f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'nrcr', 'nrcr.geojson')))['features']}
D = lambda a, b: math.hypot((a[0] - b[0]) * 109.7, (a[1] - b[1]) * 110.6) / 1.609344
L = lambda c: sum(D(a, b) for a, b in zip(c, c[1:]))
c = F['Limon - Siquirres']; k = min(range(len(c)), key=lambda i: D(c[i], (-83.34135, 10.08455))); M = [('Limon', 0), ('Bataan', L(c[:k + 1])), ('Siquirres', L(c))]
for n in ('Siquirres - Turrialba', 'Turrialba - Cartago', 'Cartago - San Jose', 'San Jose - Alajuela'): M.append((n.split(' - ')[1], M[-1][1] + L(F[n])))
G = M[2][1] + L(F['Siquirres - Guapiles']); m = dict(M); SJ = m['San Jose']; AL = m['Alajuela']
hm = lambda v: f'{(round(v) // 60 - 1) % 12 + 1}.{round(v) % 60:02d}{"ap"[round(v) // 60 % 24 >= 12]}'
up = lambda x: 570 + 370 * x / SJ                                      # Limon 9.30 a.m. - San Jose 3.40 p.m.
dn = lambda x: 480 + 360 * (SJ - x) / SJ                               # San Jose 8.00 a.m. - Limon 2.00 p.m.
al = round(370 * (AL - SJ) / SJ)                                       # San Jose - Alajuela at the same pace
print([(n, round(x, 1)) for n, x in M], round(G, 1), 'Alajuela', al, 'min')
R = {n: ['', '', '', ''] for n, _ in M}
for n, x in M[:6]: R[n][0] = ('lv ' if n == 'Limon' else 'ar ' if n == 'San Jose' else '~') + hm(up(x)); R[n][2] = ('lv ' if n == 'San Jose' else 'ar ' if n == 'Limon' else '~') + hm(dn(x))
R['San Jose'][1] = 'lv 5.00p'; R['Alajuela'][1] = '~ar ' + hm(1020 + al); R['Alajuela'][3] = 'lv 6.00a'; R['San Jose'][3] = '~ar ' + hm(360 + al)
src = '(Official Guide, May 1948; Central time)'; est = 'Only the times at the ends are printed; those between are estimated from the distance.'; no = 'The arrival is not printed: estimated.'
T = [('TrainA', 'down', 'daily', f'Northern Railway of Costa Rica, 9.30 a.m. from Limon, daily {src}. {est} A train goes on to Alajuela at 5.00 p.m.'), ('TrainB', 'down', 'daily', f'Northern Railway of Costa Rica, 5.00 p.m. from San Jose, daily {src}. {no}'),
     ('TrainC', 'up', 'daily', f'Northern Railway of Costa Rica, 8.00 a.m. from San Jose, daily {src}. {est}'), ('TrainD', 'up', 'daily', f'Northern Railway of Costa Rica, 6.00 a.m. from Alajuela, daily {src}. {no} A train goes on to Limon at 8.00 a.m.')]
def write(fn, title, T, rows):
    with open(os.path.join(H, 'timetables_nrcr', fn), 'w') as f:
        f.write(f"# Northern Railway of Costa Rica, {title} (Official Guide, May 1948, note dated April, 1948; Brendan's image, 30 Dec 2026). Central time. Written by tools/nrcr_gen.py. No train numbers. ~ = estimated (Claude). Miles measured on the track.\n")
        for n, d, days, note in T: f.write(f'#train col={n} num=Train dir={d} days="{days}" kind=passenger note="{note}"\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(t[0] for t in T) + '\n')
        for n, x, cells in rows: f.write(f'{x:.1f},"{n}, C. R.",1,C.R.,C,' + ','.join(cells) + '\n')
write('nrcr_main.csv', 'Limon - San Jose - Alajuela', T, [(n, x, R[n]) for n, x in M])
write('nrcr_guapiles.csv', 'Limon - Siquirres - Guapiles', [('TrainE', 'down', 'Sun', f'Northern Railway of Costa Rica, 2.10 p.m. from Limon to Guapiles, Sundays only {src}. No train back is printed.')], [('Limon', 0, ['lv 2.10p']), ('Guapiles', G, ['ar 6.10p'])])
