"""The Tremont & Gulf, the Hampton & Branchville, the Sandersville and the Talbotton (Official Guide, May 1948; Brendan's images, 27 Dec 2026): writes timetables_shortlines/{tg,hbr,snd,talb}_t001.csv and, given the files, the traces.
  python3 -I tools/tg_hb_gen.py [Tremont__Gulf.kmz Hampton__Branchville_RR.kmz Sandersville_RR.kmz talbotton.kml]"""
import json, math, os, re, sys, zipfile
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); H = os.path.join(B, 'timetables_shortlines')
def w(fn, t):
    with open(os.path.join(H, fn), 'w') as f: f.write(t)
w('tg_t001.csv', """# Tremont & Gulf Railway, Tremont - Winnfield (Official Guide, May 1948, table dated March, 1948; Brendan's image, 27 Dec 2026). Central time. Mixed trains, daily except Sunday (dagger). f flag stop. No times at Cartwright (5) and Gulf Crossing (25): left out.
# Wood Junction - West Monroe is freight service only. Menefee Junction - Rochelle - Grandstaff (19 miles): "Mixed train service operated, except Sunday", no times printed: not entered.
#train col=No15 num=15 dir=down days="ex Sun" kind=mixed note="Tremont & Gulf mixed train No. 15, daily except Sunday (Official Guide, May 1948; Central time)."
#train col=No16 num=16 dir=up days="ex Sun" kind=mixed note="Tremont & Gulf mixed train No. 16, daily except Sunday (Official Guide, May 1948; Central time)."
mile,station,principal,prov,tz,No15,No16
0,"Tremont, La.",1,LA,C,lv 11.05a,ar 10.35a
10,"Eros, La.",0,LA,C,11.40a,10.01a
14,"Wood Junction, La.",0,LA,C,11.55a,9.50a
17,"Chatham, La.",0,LA,C,12.20p,9.40a
22,"Womack, La.",0,LA,C,f12.40p,f9.15a
28,"Lyons, La.",0,LA,C,f12.50p,f9.05a
33,"Sikes, La.",0,LA,C,1.05p,8.50a
40,"Ringwood, La.",0,LA,C,f1.25p,f8.28a
44,"Menefee Junction, La.",0,LA,C,1.45p,8.15a
46,"Joyce, La.",0,LA,C,1.50p,8.10a
49,"Winnfield, La.",1,LA,C,ar 2.01p,lv 8.00a
""")
w('hbr_t001.csv', """# Hampton & Branchville Railroad, Hampton - Cannadys (Official Guide, May 1948, note dated January, 1948; Brendan's image, 27 Dec 2026). Eastern time. Daily except Sunday (dagger). Only the end times are printed; H. & B. Junction (17 miles) estimated (~) by the miles.
# "No regular service between Cannadys and Cottageville (12 miles)."
#train col=TrainA num=Train dir=down days="ex Sun" kind=passenger note="Hampton & Branchville 11.40 a.m. from Hampton, daily except Sunday (Official Guide, May 1948; Eastern time)."
#train col=TrainB num=Train dir=up days="ex Sun" kind=passenger note="Hampton & Branchville 2.00 p.m. from Cannadys, daily except Sunday (Official Guide, May 1948; Eastern time)."
mile,station,principal,prov,tz,TrainA,TrainB
0,"Hampton, S. C.",1,SC,E,lv 11.40a,ar 4.15p
17,"H. & B. Junction, S. C.",0,SC,E,~12.37p,~3.11p
36,"Cannadys, S. C.",1,SC,E,ar 1.40p,lv 2.00p
""")
S = lambda c, d, t, a: f'#train col={c} num=Train dir={d} days="daily" kind=passenger note="Sandersville Railroad {t} from {a}, daily (Official Guide, May 1948; Eastern time). Arrival not printed: estimated."\n'
w('snd_t001.csv', """# Sandersville Railroad, Sandersville - Tennille (Official Guide, May 1948, note dated April, 1948; Brendan's image, 27 Dec 2026). Eastern time. All daily (*). Only leaving times are printed; 4.0 miles in 20 minutes assumed (~; Claude).
""" + S('TrainA', 'down', '9.00 a.m.', 'Sandersville') + S('TrainB', 'down', '1.00 p.m.', 'Sandersville') + S('TrainC', 'down', '5.30 p.m.', 'Sandersville') + S('TrainD', 'up', '10.00 a.m.', 'Tennille') + S('TrainE', 'up', '1.40 p.m.', 'Tennille') + S('TrainF', 'up', '6.40 p.m.', 'Tennille') + """mile,station,principal,prov,tz,TrainA,TrainB,TrainC,TrainD,TrainE,TrainF
0,"Sandersville, Ga.",1,GA,E,lv 9.00a,lv 1.00p,lv 5.30p,~ar 10.20a,~ar 2.00p,~ar 7.00p
4.0,"Tennille, Ga.",1,GA,E,~ar 9.20a,~ar 1.20p,~ar 5.50p,lv 10.00a,lv 1.40p,lv 6.40p
""")
w('talb_t001.csv', """# Talbotton Railroad, Talbotton - Junction City (Official Guide, May 1948, note dated March, 1948; Brendan's image, 27 Dec 2026). Eastern time. Daily except Sunday (dagger). The train has no number.
#train col=TrainA num=Train dir=down days="ex Sun" kind=passenger note="Talbotton Railroad 1.00 p.m. from Talbotton, daily except Sunday (Official Guide, May 1948; Eastern time)."
#train col=TrainB num=Train dir=up days="ex Sun" kind=passenger note="Talbotton Railroad 4.00 p.m. from Junction City, daily except Sunday (Official Guide, May 1948; Eastern time)."
mile,station,principal,prov,tz,TrainA,TrainB
0,"Talbotton, Ga.",1,GA,E,lv 1.00p,ar 4.30p
8,"Junction City, Ga.",1,GA,E,ar 1.30p,lv 4.00p
""")
if len(sys.argv) > 4:
    def marks(a):
        if a.endswith('.kmz'):
            z = zipfile.ZipFile(a); s = z.read(next(n for n in z.namelist() if n.endswith('.kml'))).decode('utf8', 'replace')
        else: s = open(a, encoding='utf8').read()
        return {re.search(r'<name>([^<]*)', m)[1].strip().replace('&amp;', '&'): [[round(float(x), 6) for x in p.split(',')[:2]] for p in re.search(r'<coordinates>([^<]*)', m)[1].split()] for m in re.findall(r'<Placemark.*?</Placemark>', s, re.S) if '<LineString' in m}
    def save(k, F, src='Mississippi Rails (Tony Howe and David Price)'):
        json.dump(dict(type='FeatureCollection', source=src, features=[dict(type='Feature', properties=dict(name=n, **p), geometry=dict(type='LineString', coordinates=c)) for n, c, p in F]), open(os.path.join(B, 'traces', 'shortlines', k + '.geojson'), 'w'))
    T, C, S, K = map(marks, sys.argv[1:5])
    n = 'T&G Tremont to Woods Jct'; t = T[n]
    save('tg', [(n, t, {}), ('T&G Woods Jct to Winnfield', T['T&G Woods Jct to Winnfield'], {}), ('Tremont, to the Illinois Central station (Claude: no track on file; makes the 14 printed miles)', [t[-1], [-92.46361, 32.520497]], dict(own='est:tg'))])
    save('hbr', [(n, C[n], {}) for n in ('Hampton to H&B Jct SC', 'H&B Jct SC to Smoaks SC', 'Smoaks to Cottageville SC')])
    save('snd', [('Tennille GA to Sandersville GA', S['Tennille GA to Sandersville GA'], {})])
    save('talb', [('Talbotton Railroad', K['Talbotton Railroad'], {})], "Brendan Dawe's trace from the U.S.G.S. Talbotton 1:62,500 sheet of 1950")
    km = lambda a, b: math.hypot((a[0] - b[0]) * 111.3 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 111)
    ln = lambda c: sum(km(a, b) for a, b in zip(c, c[1:])) / 1.609
    c = C['Smoaks to Cottageville SC']; d = 0; x = 19 - ln(C['H&B Jct SC to Smoaks SC'])
    for a, b in zip(c, c[1:]):
        e = km(a, b) / 1.609
        if d + e > x: t = (x - d) / e; print('Cannadys', [round(a[k] + t * (b[k] - a[k]), 6) for k in (0, 1)]); break
        d += e
    print('Talbotton miles', round(ln(K['Talbotton Railroad']), 2))
