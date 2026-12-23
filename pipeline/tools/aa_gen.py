"""Ann Arbor Railroad (a Wabash subsidiary), Official Guide, May 1948 (table still dated June 24, 1945; Brendan's images, 22 Dec 2026; private repo scans/og1948_aa/), transcribed here (Claude). Eastern standard time; light a.m., bold p.m.
Nos. 51 and 52, daily except Sunday, Toledo (A. A. R.R. Station, Cherry Street) - Frankfort - Boat Landing. Printed miles: Frankfort 292.3, then Elberta 290.7 and Boat Landing 291.8: Frankfort is across Betsie Lake on its own spur, so the train
runs into Frankfort and back out to Elberta. The miles after Frankfort are written on from it by way of the junction, at mile JX (290.4 from the track).
Steamships (approximate schedule, all year; running time 5 to 6 hours, Manistique 7) are in BOATS: for the boat step."""
import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); JX = 290.4
R = """0 Toledo|7.55a|5.05p;9.3 Temperance|8.16a|4.36p;11.5 Samaria|f8.19a|f4.32p;16.7 Lulu|f8.27a|f4.24p;18.6 Federman|-|-;22.8 Dundee|8.37a|4.15p;26.8 Azalia|f8.44a|f4.07p;30.9 Milan|8.51a|4.01p;36.5 Urania|f9.06a|f3.51p;40.4 Pittsfield|f9.11a|f3.46p;45.2 Ann Arbor|9.35a|3.35p;
56.9 Whitmore Lake|9.53a|3.07p;59.4 Hamburg|f9.58a|f3.01p;61.8 Lakeland|f10.05a|f2.56p;66.9 Chilson|-|-;73.9 Howell|10.25a|2.36p;80.2 Oak Grove|f10.40a|f2.24p;84.5 Cohoctah|f10.48a|f2.17p;88.9 Byron|10.55a|2.10p;95.5 Durand|11.25a|2.00p;98.7 Vernon|f11.31a|f1.41p;104.0 Corunna|f11.39a|f1.33p;
107.1 Owosso|11.47a|1.16p;107.7 Owosso Junction|-|-;115.7 Carland|f12.19p|f1.02p;120.2 Elsie|12.27p|12.53p;123.7 Bannister|f12.33p|f12.47p;128.3 Ashley|12.40p|12.40p;133.7 North Star|f12.49p|f12.30p;138.3 Ithaca|12.55p|12.23p;145.2 Alma|1.18p|12.06p;149.8 Forest Hill|f1.26p|f11.54a;
156.1 Shepherd|1.38p|11.45a;163.7 Mt. Pleasant|2.02p|11.23a;170.4 Rosebush|2.13p|11.11a;178.8 Clare|2.30p|10.49a;183.6 Farwell|2.39p|10.42a;194.2 Lake George|f2.55p|f10.28a;200.7 Temple|f3.05p|f10.17a;208.6 Marion|3.20p|10.03a;216.4 McBain|3.32p|9.52a;220.4 Lucas|f3.38p|f9.43a;
227.0 Cadillac|3.57p|9.34a;235.0 Millersville|f4.15p|f9.11a;237.8 Boon|4.19p|9.07a;244.0 Harrietta|4.33p|8.55a;249.1 Yuma|f4.41p|f8.45a;254.1 Mesick|4.51p|8.37a;261.5 Harlan|f5.05p|f8.23a;267.5 Copemish|5.15p|8.14a;270.3 Thompsonville|5.27p|8.08a;282.8 Beulah|5.51p|7.43a;
292.3 Frankfort|6.15p|7.25a;290.7 Elberta|6.31p|7.03a;291.8 Frankfort (Boat Landing)|6.35p|7.00a"""
BIG = {'Toledo', 'Dundee', 'Milan', 'Ann Arbor', 'Howell', 'Durand', 'Owosso', 'Ashley', 'Ithaca', 'Alma', 'Mt. Pleasant', 'Clare', 'Cadillac', 'Thompsonville', 'Frankfort', 'Frankfort (Boat Landing)'}
# from, to, days, leaves, zone of the time printed
BOATS = [('Frankfort', 'Kewaunee', 'daily', '4.00a', 'E'), ('Frankfort', 'Kewaunee', 'daily', '4.00p', 'E'), ('Frankfort', 'Manistique', 'daily', '6.00a', 'E'), ('Frankfort', 'Manitowoc', 'ex Sun', '9.00a', 'E'), ('Frankfort', 'Manitowoc', 'daily', '10.00p', 'E'),
         ('Frankfort', 'Marinette', 'ex Sun', '5.30p', 'E'), ('Frankfort', 'Menominee', 'ex Sun', '5.30p', 'E'), ('Kewaunee', 'Frankfort', 'daily', '9.00a', 'C'), ('Kewaunee', 'Frankfort', 'daily', '9.00p', 'C'), ('Manistique', 'Frankfort', 'daily', '1.00p', 'C'),
         ('Manitowoc', 'Frankfort', 'daily', '9.00a', 'C'), ('Manitowoc', 'Frankfort', 'ex Sun', '9.00p', 'C'), ('Menominee', 'Frankfort', 'ex Sun', '11.55p', 'C')]
c = lambda t: t[1:] + '[f]' if t[0] == 'f' else t
if __name__ == '__main__':
    os.makedirs(os.path.join(H, 'timetables_aa'), exist_ok=True)
    L = ['# Ann Arbor, Official Guide, May 1948 (table dated June 24, 1945). Written by tools/aa_gen.py (notes there).', '#train col=51 num=51 dir=down days="ex Sun" kind=passenger', '#train col=52 num=52 dir=up days="ex Sun" kind=passenger', 'mile,station,principal,prov,tz,51,52']
    for x in R.replace('\n', '').split(';'):
        a, d, u = x.split('|'); m, n = a.split(' ', 1); m = float(m)
        if n in ('Elberta', 'Frankfort (Boat Landing)'): m = 292.3 + (292.3 - JX) + (m - JX)
        o = ('Ohio', 'OH') if n == 'Toledo' else ('Mich.', 'MI'); L.append(f'{m:.1f},"{n}, {o[0]}",{int(n in BIG)},{o[1]},E,{c(d)},{c(u)}')
    open(os.path.join(H, 'timetables_aa', 'aa_main.csv'), 'w').write('\n'.join(L) + '\n')
