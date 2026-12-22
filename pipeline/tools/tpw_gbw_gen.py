"""Toledo, Peoria & Western and Green Bay & Western, Official Guide, May 1948 (Brendan's images, 22 Dec 2026; private repo scans/og1948_tpw_gbw/), transcribed here (Claude), written as ab_table CSVs. Central standard time;
light a.m., bold p.m. All trains are mixed.
T.P.&W. (table dated September 1942, still printed in May 1948): b = not on Saturday night or the night before a holiday: Nos. 24 and 25 entered except Saturday. Nos. 25 / 24 end and start at Peoria Yard, not Peoria. No. 123 runs through Peoria -
Keokuk; No. 120 ends at La Harpe in the evening and No. 122 leaves there in the morning. Nos. 101 / 102 Monday, Wednesday, Friday ("will not run holidays" does not name July 5: ignored). Freight only: La Harpe - Lomax.
G.B.&W. (August 17, 1947): daily except Sunday. Freight only: Scandinavia - Iola - , Plover - Stevens Point, and the Kewaunee, Green Bay & Western."""
import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = [('Effner', 0, 1, 'b8.25p', '1.10a'), ('Sheldon', 2.1, 1, 'f8.31p', 'f1.05a'), ('Webster', 4.1, 0, 'f8.36p', 'f12.55a'), ('Watseka', 11.1, 1, 'f9.01p', 'f12.30a'), ('Crescent City', 17.4, 0, 'f9.15p', 'f12.15a'), ('Gilman', 24.6, 1, 'f9.35p', 'f11.55p'),
     ('La Hogue', 29.5, 0, 'f9.45p', 'f11.45p'), ('Piper City', 35.0, 0, 'f9.55p', 'f11.35p'), ('Chatsworth', 40.3, 1, 'f10.10p', 'f11.20p'), ('Forrest', 46.2, 1, 'f11.00p', 'f11.00p'), ('Fairbury', 51.8, 1, 'f11.24p', 'f10.40p'), ('Weston', 57.9, 0, 'f11.40p', 'f10.30p'),
     ('Chenoa', 62.8, 1, 'f11.52p', 'f10.20p'), ('Meadows', 67.2, 0, 'f12.02a', 'f10.08p'), ('Gridley', 71.2, 0, 'f12.12a', 'f10.00p'), ('El Paso', 78.3, 1, 'f12.29a', 'f9.30p'), ('Secor', 84.8, 0, 'f12.43a', 'f9.10p'), ('Eureka', 92.0, 1, 'f1.00a', 'f8.55p'),
     ('Cruger', 94.0, 0, 'f1.03a', 'f8.30p'), ('Washington', 99.5, 1, 'f1.11a', 'f8.20p'), ('Farmdale', 105.8, 1, 'f1.26a', 'f8.05p'), ('Peoria Yard', 108.0, 1, '1.30a', 'b8.00p')]
W = [('Peoria', 111.1, 1, '9.40p', '9.30a', ''), ('Hollis', 118.6, 0, 'f10.07p', 'f8.50a', ''), ('Mapleton', 122.5, 0, 'f10.13p', 'f8.43a', ''), ('Glasford', 127.1, 0, 'f10.26p', 'f8.36a', ''), ('Breeds', 133.6, 0, 'f10.35p', 'f8.23a', ''), ('Rawalts', 136.8, 0, 'f10.46p', 'f8.17a', ''),
     ('Canton', 139.5, 1, 'f10.53p', 'f8.10a', ''), ('Civer', 144.1, 0, 'f11.00p', 'f8.02a', ''), ('Cuba', 149.2, 1, 'f11.11p', 'f7.54a', ''), ('Smithfield', 154.5, 0, 'f11.19p', 'f7.45a', ''), ('Seville', 157.8, 0, 'f11.24p', 'f7.34a', ''), ('Marietta', 161.2, 0, 'f11.31p', 'f7.29a', ''),
     ('New Philadelphia', 165.5, 0, 'f11.40p', 'f7.22a', ''), ('Bushnell', 170.9, 1, 'f11.50p', 'f7.10a', ''), ('Scottsburg', 175.4, 0, 'f11.57p', 'f7.02a', ''), ('Good Hope', 179.6, 0, 'f12.04a', 'f6.55a', ''), ('Sciota', 183.4, 0, 'f12.10a', 'f6.49a', ''),
     ('Blandinsville', 189.4, 0, 'f12.19a', 'f6.40a', ''), ('La Harpe', 195.5, 1, '12.30a', '6.30a', '8.20p'), ('La Crosse', 200.1, 0, 'f12.37a', '', 'f8.01p'), ('Burnside', 205.1, 0, 'f12.45a', '', 'f7.55p'), ('Ferris', 209.5, 1, 'f12.52a', '', 'f7.46p'),
     ('McCall', 211.5, 0, 'f12.55a', '', 'f7.42p'), ('Elvaston', 216.0, 1, 'f1.02a', '', 'f7.35p'), ('Hamilton', 222.6, 1, 'f1.15a', '', 'f7.20p'), ('Keokuk', 223.9, 1, '1.30a', '', '7.05p')]
X = [('Hamilton', 0, 1, '4.00p', '4.45p'), ('Warsaw', 5.0, 1, '4.15p', '4.30p')]
G = [('Green Bay', 0, 1, '6.30a', '5.01p'), ('Norwood', 0.7, 1, '7.01a', '4.40p'), ('Howard', 3.0, 0, '7.07a', '4.28p'), ('Oneida', 10.2, 0, '7.27a', '4.08p'), ('Seymour', 17.0, 0, '8.01a', '3.30p'), ('Black Creek', 23.5, 1, '8.20a', '2.52p'), ('Shiocton', 30.6, 0, '8.41a', '2.26p'),
     ('New London', 39.3, 1, '9.26a', '2.01p'), ('Manawa', 50.2, 0, '10.01a', '1.25p'), ('Ogdensburg', 55.3, 0, '10.20a', '1.05p'), ('Scandinavia', 61.0, 1, 'ar 10.35a / lv 12.01p', 'ar 11.45a / lv 12.50p'), ('Amherst Junction', 69.8, 1, '12.30p', '11.25a'), ('Arnott', 76.4, 0, '12.42p', '11.12a'),
     ('Plover', 81.4, 1, 'ar 12.52p / lv 1.45p', 'ar 8.25a / lv 11.01a'), ('Wisconsin Rapids', 95.5, 1, '2.20p', '8.01a')]
G2 = [('Wisconsin Rapids', 95.5, 1, '8.30a', '10.01p'), ('Dexterville', 110.2, 0, '8.54a', '9.38p'), ('City Point', 121.0, 0, '9.12a', '9.27p'), ('Pray', 130.0, 0, '9.26a', '9.14p'), ('Hatfield', 141.8, 0, '9.45a', '8.53p'), ('Merrillan', 148.1, 1, '10.10a', '8.40p'), ('Alma Center', 151.9, 0, '10.25a', '8.15p'),
      ('Hixton', 157.9, 0, '10.50a', '7.56p'), ('Taylor', 164.9, 0, '11.22a', '7.35p'), ('Blair', 170.8, 0, '11.50a', '7.16p'), ('Whitehall', 177.7, 0, '12.40p', '6.50p'), ('Independence', 183.7, 0, '12.58p', '6.05p'), ('Arcadia', 192.2, 0, '1.30p', '5.35p'), ('Paso', 198.6, 0, '1.47p', '5.05p'),
      ('Dodge', 204.6, 0, '2.05p', '4.45p'), ('East Winona', 211.9, 1, '2.20p', '4.15p'), ('Winona', 213.9, 1, '2.30p', '4.01p')]
def cell(c):
    if c[:1] in 'fb' and c: return c[1:] + ('[f]' if c[0] == 'f' else '')
    return c
def write(fn, title, src, st, rows, trains):
    O = [f'# {src} Written by tools/tpw_gbw_gen.py (notes and signs there).', '# ' + title]
    for n, d, days in trains: O.append(f'#train col=M{n} num={n} dir={d} days="{days}" kind=mixed')
    O.append('mile,station,principal,prov,tz,' + ','.join(f'M{t[0]}' for t in trains))
    for r in rows: O.append(f'{r[1]},"{r[0]}, {"Iowa" if r[0] == "Keokuk" else "Minn." if r[0] == "Winona" else st}",{r[2]},{"IL" if st == "Ill." else "WI"},C,' + ','.join(cell(c) for c in r[3:]))
    open(os.path.join(H, fn), 'w').write('\n'.join(O) + '\n')
T, B = 'Toledo, Peoria & Western, Official Guide, May 1948 (table dated September 1942).', 'Green Bay & Western, Official Guide, May 1948 (table dated August 17, 1947).'
write('timetables_tpw/tpw_e.csv', 'Effner - Peoria Yard', T, 'Ill.', E, [(25, 'down', 'Mon,Tue,Wed,Thu,Fri,Sun'), (24, 'up', 'Mon,Tue,Wed,Thu,Fri,Sun')]); write('timetables_tpw/tpw_w.csv', 'Peoria - La Harpe - Keokuk', T, 'Ill.', W, [(123, 'down', 'daily'), (122, 'up', 'daily'), (120, 'up', 'daily')])
write('timetables_tpw/tpw_x.csv', 'Hamilton - Warsaw', T, 'Ill.', X, [(101, 'down', 'Mon,Wed,Fri'), (102, 'up', 'Mon,Wed,Fri')])
write('timetables_gbw/gbw_e.csv', 'Green Bay - Wisconsin Rapids', B, 'Wis.', G, [(7, 'down', 'ex Sun'), (8, 'up', 'ex Sun')]); write('timetables_gbw/gbw_w.csv', 'Wisconsin Rapids - Winona', B, 'Wis.', G2, [(5, 'down', 'ex Sun'), (6, 'up', 'ex Sun')])
