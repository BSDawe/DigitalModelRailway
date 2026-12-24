"""The Baltimore & Ohio's Guide tables (Official Guide, May 1948; Brendan's images, 23 Dec 2026; private repo scans/og1948_bo/): writes timetables_bo/src/*.txt. Notation as tools/prr_gen/li8.py:
.24 = the same or the next hour; - = no call; -3 = three stations without a call. Run: python3 tools/bo_gen/bo.py; check: python3 tools/prr_check.py timetables_bo/src/*.txt"""
import os, sys
H = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(H, 'tools', 'prr_gen'))
import importlib.util as _u, re
src = open(os.path.join(H, 'tools', 'prr_gen', 'li8.py')).read(); exec(src[:src.index("B=R('11.3 Jamaica")])
D, W, Y, K, S = 'daily', 'exSun', 'Mon,Tue,Wed,Thu,Fri', 'Sat', 'Sun'
HD = ('# Baltimore & Ohio Railroad, Official Guide, May 1948 (Brendan\'s images, 23 Dec 2026): {} April 25, 1948. EASTERN STANDARD TIME.',)
def C(s):
    out = []
    for l in s.strip().split('\n'):
        n, d, h, t = l.split(None, 3); out.append((n, {'D': D, 'W': W, 'Y': Y, 'K': K, 'S': S}[d], h, t))
    return out
rv = lambda r: r[::-1]
def two(o, key, title, back, rows, a, b):
    if a: T(key + 'w', title, rows, C(a), o)
    if b: T(key + 'e', back, rv(rows), C(b), o)
def save(name, head, o): open(os.path.join(H, 'timetables_bo', 'src', name), 'w').write('\n'.join(['# Baltimore & Ohio Railroad, Official Guide, May 1948 (Brendan\'s images, 23 Dec 2026), tables of April 25, 1948. EASTERN STANDARD TIME.'] + ['# ' + x for x in head] + [''] + o) + '\n')

# ---------------------------------------------------------------- Table 1
o = []
R1 = R('0.0 Jersey City|11.5 Elizabeth|23.0 Plainfield|83.1 Wayne Junction|90.9 Philadelphia (24th and Chestnut) ar|90.9 Philadelphia (24th and Chestnut) lv|102.8 Chester|115.9 Wilmington|128.1 Newark, Del.|147.1 Aikin|154.3 Aberdeen|185.3 Baltimore (Mt. Royal)|186.8 Baltimore (Camden) ar|186.8 Baltimore (Camden) lv|223.6 Washington')
two(o, 'b01', 'New York - Washington', 'Washington - New York', R1, '''511 D p 11.59 c12.20 c12.39 2.06 .23 .30 - 3.00 x3.20 - f4.03 .50 .58 5.10 6.00
21 D a -3 6.45 7.01 .01 .16 .31 .45 f8.08 .18 .52 .57 9.00 .45
509 D a 7.35 c.51 c8.04 .59 9.15 .15 - .40 .53 -2 10.48 .53 .55 11.40
27 D a 8.30 c.46 c.59 9.54 10.10 .10 - .35 -3 11.37 .42 .44 12.30
45 D p -5 1.15 - .40 .54 f2.13 .23 .54 .59 3.00 .40
5 D p 12.00 c.16 c.29 1.24 .39 .41 .54 2.09 -3 3.18 .23 .25 4.10
1 D p 2.00 c.16 c.29 3.24 .39 .42 - 4.07 -3 5.16 .21 .25 6.10
523 D p 4.00 c.16 c.29 5.24 .39 .41 - 6.06 -3 7.11 .16 .18 .55
3 D p 4.55 c5.12 c.25 6.20 .35 .37 - 7.02 z.15 - f.42 8.17 .22 .25 9.10
7 D p 6.20 c.36 c.49 7.44 .59 8.02 f.16 .30 -2 f9.10 .42 .47 .50 10.35''', '''528 D a 1.00 .45 .48 2.03 f.41 -2 f3.28 - 4.03 .17 .34 n5.53 n6.11 .30
510 D a 7.00 .38 .40 .46 f8.17 - .44 .58 f9.13 .28 .35 .51 n10.46 n.59 11.15
2 D a 8.00 .38 .40 .46 -3 9.52 - 10.23 .25 .41 n11.36 n.49 12.05
6 D a 9.00 .38 .40 .46 -3 10.51 - 11.17 .20 .36 n12.31 n.44 1.00
44 D a 9.30 10.18 .20 .26 .56 f11.05 .24 .40 .56 12.15
4 D a 11.00 .38 .40 .46 f12.16 - v.41 .56 - 1.22 .25 .41 n2.36 n.49 3.05
504 D p 12.30 1.06 .08 .14 -3 2.20 - .50 .52 3.08 n4.03 n.16 .30
28 D p 2.45 3.21 .23 .29 -3 4.30 - .59 5.01 .16 n6.11 n.24 .40
8 D p 4.00 .38 .40 .46 -2 5.40 .56 6.10 .26 .30 .46 n7.41 n.54 8.10
22 D p 6.30 7.10 .15 .21 .53 f8.03 .23 .37 .55 9.15''')
o += [f'@name {n} {x}' for n, x in ()]
R12 = R('0.0 Singerly|1.3 Childs|6.0 Leslie|13.5 Aikin|15.9 Havre de Grace|20.7 Aberdeen|25.5 Belcamp|26.6 Sewell|29.2 Van Bibber|32.3 Joppa|33.6 Bradshaw|35.5 Loreley|37.6 White Marsh|46.4 Bay View|48.5 Baltimore (Gay Street)|51.7 Baltimore (Mt. Royal)|53.2 Baltimore (Camden)')
two(o, 'b12', 'Singerly - Baltimore', 'Baltimore - Singerly', R12, '61 W a 5.25 f.28 f.34 f.45 f.50 6.00 .09 f.12 .17 f.23 .30 f.35 .40 .55 7.00 .07 .12', '60 W p 4.00 .05 .10 f.17 .34 f.38 .43 f.46 .53 f.58 f5.01 .08 f.30 f.35 f.45 f.51 .55')
save('t01_t12.txt', ['Tables 1 (New York - Philadelphia - Baltimore - Washington), 12 (Singerly - Baltimore), 12a (Philadelphia - Singerly: stations only, no local trains).',
 'NAMES: 511 Washington Night Express, 528 New York Night Express, 27 / 28 Royal Blue, 5 / 6 Capitol Limited, 1 / 2 National Limited, 523 / 504 The Marylander, 3 / 4 Diplomat, 7 / 8 Shenandoah. The New York motor coaches (Routes 1 - 5) and the Liberty Street ferry are connections.',
 'The part New York - Philadelphia is already on the map (rbo_001, from the Reading\'s Table 1): compare. Signs c, n, v, x, z, f: conditional stops.', 'Table 12: 61 and 60 are motor trains; they do not run on the Fourth of July (a Sunday in 1948; no word of Monday the 5th).'], o)

# ---------------------------------------------------------------- Tables 3, 6, 7, 17
o = []
R3 = R("0.0 Baltimore (Mt. Royal)|1.5 Baltimore (Camden)|3.6 Mt. Winans|5.6 Lansdowne|8.7 Relay|13.0 Dorsey|15.4 Jessup|16.0 Bridewell|17.5 Fort George G. Meade Junction|20.9 Laurel|24.6 Muirkirk|26.8 Beltsville|29.9 Berwyn|32.1 Riverdale|33.1 Hyattsville|38.3 Washington ar|38.3 Washington lv|45.2 Silver Spring|54.3 Rockville|59.4 Gaithersburg|80.4 Point of Rocks|87.3 Brunswick|90.5 Weverton|93.4 Harper's Ferry|100.7 Shenandoah Junction|111.6 Martinsburg|119.2 North Mountain|125.3 Cherry Run|134.7 Hancock|140.3 Sir John's Run|144.4 Great Cacapon|157.2 Green Ridge|160.8 Magnolia|162.9 Paw Paw|164.9 Okonoko|170.1 Green Spring|184.2 Cumberland")
two(o, 'b03', 'Baltimore - Washington - Cumberland', 'Cumberland - Washington - Baltimore', R3, '''511 D a 4.50 5.10 -13 6.00
107 Y a - 5.20 -2 .30 f.36 .41 -2 .49 -4 6.03 .15
139 W a - 5.25 - f.32 f.39 f.49 .53 f.55 .58 6.10 f.18 f.24 f.32 f.38 .44 7.05
109 D a 5.40 .45 -2 .55 -4 6.07 -5 .30
11 D a -16 6.40 .55 -2 7.35 .56 - 8.07 .25 .47 -2 9.23 -4 10.01 - s.14 .38
143 Y a 6.10 .15 -2 .25 - .34 - .37 .42 -5 7.10
145 Y a 6.38 .45 -2 .55 -4 7.07 -5 .30
75 D a 7.00 .05 -13 .50 8.00 .13 -7 9.23
147 D a 8.00 .05 -13 .45
21 D a 8.52 9.00 -13 .45 10.05 .18 -5 11.11 - .36 -10 1.10
149 D a - 10.00 -4 .17 -2 .26 -5 .50
509 D a 10.48 .55 -13 11.40
27 D a 11.37 .44 -13 12.30
9 D p -16 1.00 .14 -3 2.00 - .11 .22 .43 -2 3.13 -4 .50 -2 4.26
151 D p - 12.45 -2 .55 -4 1.07 -5 .30
651 K p - 1.00 f.04 f.09 .17 f.28 .33 - f.37 .44 -3 f.58 - 2.10
153 W p - 1.40 -2 .50 .56 2.00 - f.04 .10 -5 .35
45 D p 2.54 3.00 -13 .40
77 W p -16 3.50 4.03 .22 .30 5.04 .20
5 D p 3.18 .25 -13 4.10 .30 .44 -7 s6.00
25 D p -16 4.40 d.54 -7 s6.10
37 W p -16 4.55 5.10 .26 .35 6.05 .18
157 D p - 4.10 -3 .28 .32 -2 .40 -3 .54 - 5.10
19 D p - 4.45 -13 5.35 .50 6.04 -5 f.58 - 7.24 -10 8.58
159 W p - 4.50 - f.59 5.07 f.17 .21 - .26 .30 f.59 f6.03 f.07 f.12 .16 .30
1 D p 5.16 .25 -13 6.10 .30 .44 -7 8.04
15 D p -16 7.10 .24 -3 8.15 -3 .51 -10 10.33
523 D p 7.11 .18 -13 .55
17 D p - 7.30 -13 8.15 .30 .44 -3 9.30 -3 10.07 -10 11.40
3 D p 8.17 .25 -13 9.10 .30 .44 -7 11.01
23 D p -16 10.00 .15 -3 11.09 -2 .42 12.07 -10 1.48
7 D p 9.42 .50 -13 10.35 .59 11.13 -6 12.16 .34 -10 2.08
167 D p - 10.30 -3 f.52 .55 - S11.00 .06 -5 .30
79 D p -16 11.50 12.04 -6 1.07 .27 -10 3.05''', '''528 D a -20 1.00 -13 .45 2.03
140 W a -20 5.00 f.14 f.17 f.24 f.29 f.34 .43 f.53 f.56 .58 f6.03 .15 -2 .30
38 W a -15 4.30 .39 5.12 .22 .42 6.00
144 W a -20 6.05 -5 .25 -2 .32 f.36 .47 .55 - 7.05
146 W a -20 6.25 - .35 -3 .46 -7 7.10
10 D a 2.57 -10 4.31 .49 5.01 - .12 -3 .57 6.15
510 D a -20 7.00 -13 .38 .46
78 W a -15 5.35 .45 6.20 .31 .50 7.05
80 D a 3.55 -10 5.38 -7 7.00 .20
18 D a 4.08 -10 5.50 -7 7.10 .30 .45 -13 8.25
2 D a -11 6.00 -7 7.20 .40 8.00 -13 .38 .46
20 D a 5.00 -10 6.37 - f7.02 -5 .58 8.15 .30 -13 9.15
26 D a 5.22 -10 6.51 -7 8.06 .25
6 D a 5.34 -10 d7.05 -7 8.20 .40 9.00 -13 .38 .46
44 D a -20 9.30 -5 .50 -2 .57 - f10.06 -2 .18 .26
4 D a -11 8.51 - d9.17 -5 10.10 .30 11.00 -13 .38 .46
656 K p -20 12.00 -5 .22 -2 .30 - n.40 -2 .50
504 D p -20 12.30 -13 1.06 .14
34 W a 5.45 6.08 .19 .29 f.36 - f7.01 f.08 .20 f.35 .46 8.04 .27 .44 .50 9.00 .15 10.07 .17 .40 11.05 12.35 f.50 f.55 f1.02 f.08 f.13 .20 .28 K.30 .32 f.39 .50 f2.00 - .10
734 S a 6.30 -7 7.40 -2 8.12 .29 .42 - .53 -3 9.41 .55
150 D p -20 2.00 -5 .21 -2 .29 S.32 .39 -2 .53
28 D p -20 2.45 -13 3.21 .29
152 Y p -20 3.35 -5 .54 -2 4.00 -4 .20 .27
660 K p -20 3.40 -5 .59 -2 4.05 - f.14 -2 .28 .35
154 Y p -20 3.45 -5 4.05 -4 d.18 -2 .28 .35
8 D p 12.17 -10 1.50 2.07 .20 -5 3.12 .30 4.00 -13 .38 .46
156 W p -20 4.03 .15 .18 .25 .33 f.53 5.02 .09 - .13 .17 .28 f.37 - .45
158 W p -20 4.32 -5 .52 -4 f5.04 -2 .15 .24
160 Y p -20 5.00 -5 .23 -2 .30 - f.40 -2 .55
164 D p -20 5.30 -5 .50 -7 6.13 .20
162 W p -20 5.35 .45 f.48 f.52 f.58 f6.02 .08 f.13 - .18 f.23 f.32 f.39 - .48
22 D p 2.47 -2 f3.18 -4 .55 -2 4.26 - .52 - 5.03 -3 .50 6.10 .30 -13 7.10 .21
76 D p -11 6.51 -7 7.57 8.15 .30 -13 9.08 .15
166 D p -20 10.30 .40 -4 .52 -2 11.01 d.04 f.09 -2 .20
12 D p 8.43 -2 f9.14 -4 .51 -2 10.25 - .51 - 11.02 -3 .46 .59''')
R6 = R("0.0 Baltimore (Camden)|2.1 Mt. Winans|4.1 Lansdowne|5.4 Halethorpe|6.7 St. Denis|7.2 Relay|7.8 Avalon|8.2 Glenartney|8.6 Vineyard|9.6 Orange Grove|10.7 Ilchester|11.8 Gray|12.8 Ellicott City|13.4 Oella|16.6 Hollofield|17.9 Daniels|21.8 Woodstock|24.4 Marriottsville|25.2 Henryton|26.9 Gorsuch|28.8 Sykesville|30.1 Gaither|31.3 Hood's Mill|33.3 Morgan|34.2 Woodbine|36.6 Watersville|39.6 Mount Airy")
two(o, 'b06', 'Baltimore - Mount Airy', 'Mount Airy - Baltimore', R6, '47 W p 4.30 -3 .41 .43 f.45 f.47 f.49 f.51 .53 f.56 5.02 f.04 f.12 .15 .23 f.29 f.32 f.35 .40 f.46 f.50 f.54 .57 f6.03 .20', '48 W a 5.30 f.44 .50 f.52 .56 f6.00 .04 f.08 f.11 f.13 .19 .26 f.29 f.35 .37 f.40 .42 f.44 f.46 f.48 f.50 .52 .56 f7.04 .07 - .20')
R6b = R('0.0 Frederick|3.6 Frederick Junction|6.2 Lime Kiln|7.9 Buckeystown|9.9 Adamstown|10.8 Doub|14.2 Point of Rocks|21.1 Brunswick')
two(o, 'b06b', 'Frederick - Brunswick', 'Brunswick - Frederick', R6b, '71 W p 3.55 4.07 f.11 f.15 f.20 f.23 .31 .45', '74 W p 2.10 .20 f.25 f.28 f.32 f.36 .40 .55')
R17 = R("0.0 Brunswick|2.4 Knoxville|3.2 Weverton|4.4 Stonebreaker|5.2 Garrett's Mill|6.5 Augusta|7.6 Brownsville|9.0 Gapland|10.0 Beeler's Summit|11.4 Rohrersville|14.3 Eakle's Mills|15.8 Keedysville|17.7 Showman|18.7 Burtner|20.2 Breatheds|21.4 Roxbury|23.2 Balls Road|23.6 Fiery Siding|24.9 Funkstown|25.7 Corbett|26.9 Hagerstown")
two(o, 'b17', 'Brunswick - Hagerstown', 'Hagerstown - Brunswick', R17, '73 W a 9.10 f.14 f.16 f.18 f.21 f.24 f.27 f.30 f.32 .35 f.41 .46 f.50 f.52 f.55 f.58 f10.02 f.03 f.06 f.08 .10', '74 W p 12.45 f.48 f.50 f.52 f.53 f.56 f.58 f1.01 f.03 .07 f.10 .16 f.19 f.21 f.24 f.27 f.30 f.32 f.35 f.37 .45')
R7 = R("0.0 Brunswick|3.2 Weverton|6.1 Harper's Ferry ar|6.1 Harper's Ferry lv|10.2 Millville|12.2 Halltown|16.4 Charles Town|19.6 Aldridge|24.1 Summit Point|28.5 Wadesville|32.9 Stephenson|37.8 Winchester|41.8 Kernstown|43.7 Bartonville|45.4 Stephens City|50.3 Middletown|52.1 Cedar Creek|55.4 Capon Road|56.5 Strasburg Junction|57.5 Strasburg")
two(o, 'b07', 'Brunswick - Strasburg', 'Strasburg - Brunswick', R7, '55 W a 9.35 f.40 .45 .48 .55 .59 10.07 f.12 .20 f.27 f.34 .50 f.58 f11.02 .06 .15 f.19 f.27 .30 .35', '54 W p 4.50 5.00 f.02 f.07 .11 f.19 f.22 f.26 .38 .46 f.53 6.04 f.10 .21 .29 .34 .42 .44 f.49 .54')
save('t03_t06_t07_t17.txt', ['Tables 3 (Baltimore - Washington - Cumberland, two pages), 6 (Baltimore - Mount Airy; Frederick - Point of Rocks), 7 (Harper\'s Ferry - Strasburg), 17 (Washington County Branch).',
 'Double headings: 109-11 = 109 to Washington, 11 beyond (the Baltimore part of 11); 27-9 = 27 and 9; 45-77, 5-25, 1-15, 3-23, 167-79 = the first to Washington, the second from there (entered apart); 109-11, 27-9, 10-510, 26-6, 734-4, 12-528 the same eastward.',
 'NAMES: 75 / 76 The Cincinnatian, 21 / 22 The Washingtonian, 25 / 26 The Columbian, 19 / 20 The Ambassador, 15 Blue Ridge Limited, 17 / 18 Cleveland Night Express, 23 The West Virginian, 10 Washington Express; the rest as Table 1.',
 'Days: Y = the sign a (except Saturday, Sunday and holidays) or h (except Saturday and Sunday). 37 and 38 do not run on the Fourth of July (a Sunday in 1948). S before a time: Sunday only; K: flag stop, Saturday only; s: Sunday only (5, 25 at Martinsburg: on notice); d: to discharge.',
 'As printed: 75, 5, 25, 1 and 3 have no time at Cumberland here (75, 1 and 3 go to Parkersburg: pages to come); 2, 4 and 76 come from there. 159: Laurel 5.30, Muirkirk 5.59 (3.7 miles in 29 minutes); 156 waits the same way.',
 'Read otherwise than printed: 22 has 7.10 against Mt. Winans and 7.21 against Camden, one row too high: Camden 7.10, Mt. Royal 7.21, as Table 1.',
 'The Fort Meade rows are buses. MOTOR (so headed): 71, 73, 74; "Motor." also stands by the ends of 47 and 48 in Table 6. 74 is one train Hagerstown - Brunswick (1.45, 2.10) - Point of Rocks - Frederick. Frederick - Brunswick miles counted from Table 6 and Table 3; Table 7\'s from Table 3 and 7.'], o)

# ---------------------------------------------------------------- Tables 8, 9
o = []
R8 = R("0.0 Cumberland|6.1 Ellerslie|8.9 Cook's Mills|13.8 Hyndman|16.0 Hoblitzell|19.4 Fairhope|23.3 Glencoe|26.1 Philson|29.9 Mance|33.2 Sand Patch|34.2 Keystone|37.0 Meyersdale|38.3 Salisbury Junction|41.9 Garrett|44.7 Atlantic|48.8 Rockwood|53.1 Casselman|55.8 Markleton|57.1 Pinkerton|63.3 Ursina|65.2 Confluence|70.2 Bidwell|75.4 Ohio Pyle|78.0 Kaufmann|84.8 Indian Creek|92.2 Connellsville ar|92.2 Connellsville lv|94.6 Broad Ford|97.6 Dawson|104.9 Layton|108.2 Banning|109.1 Jacobs Creek|111.0 Smithton|112.5 Fitz Henry|116.9 West Newton|120.8 Suter|122.2 Scott Haven|124.9 Shaner|127.6 Coulter|132.4 Versailles|135.3 McKeesport|139.3 Bessemer|140.3 Braddock (P. & L. E.)|140.5 Braddock (B. & O.)|141.2 Rankin|145.4 Glenwood|146.2 Hazelwood|150.1 Pittsburgh (P. & L. E. Station)|150.1 Pittsburgh (B. & O. Station)")
two(o, 'b08', 'Cumberland - Pittsburgh', 'Pittsburgh - Cumberland', R8, '''17 D p 11.45 -2 12.06 -21 2.06 .11 -13 3.08 -6 .35
15 D p 10.38 -21 f12.31 -2 1.00 .05 -20 2.28
19 D p 9.03 -24 11.23 .27 -13 12.24 -6 .51
25 D p s7.47 -25 s10.04 -13 s.58 -6 11.25
5 D p s7.36 -25 s9.52 -13 s10.42 -6 11.10
9 D p 4.31 -10 5.34 -3 .53 -4 f6.17 -4 .57 7.02 -13 8.00 - n.10 -4 .30
141 W p -26 4.25 .29 f.34 f.45 f.52 f.55 f.59 f5.02 .12 f.19 f.21 f.25 f.29 f.36 .45 f.54 - .58 f6.00 - .08 - .20
21 D p 1.15 -2 f.34 -2 f.56 -2 f2.20 - .29 - f.41 - .56 -4 3.23 -4 4.09 .14 -7 f.45 -5 5.12 - p.22 -4 .40
747 S a -26 8.30 f.34 f.39 f.50 f.55 f.58 f9.02 f.05 .14 f.21 f.24 f.29 f.38 .49 10.00 -2 .13 f.15 - .24 - .35
147 W a -26 4.55 f.59 f5.04 f.16 f.23 f.25 f.30 f.33 .44 f.52 f.56 f6.02 f.11 .24 .34 -2 .48 f.50 - 7.00 - .10
79 D a 3.10 -24 5.35 .40 -13 p6.40 -2 p.55 -4 7.20
7 D a 2.13 -10 3.16 -3 .36 -4 4.01 -4 .41 .47 -13 5.43 - n.54 -4 6.15''', '''18 D a - 12.08 -6 .34 -13 1.33 .38 -24 4.03
20 D a - 1.12 -6 d.38 -13 2.34 .37 -24 4.55
26 D a - 1.41 -6 z2.08 -13 3.02 .05 -24 5.17
6 D a - 1.51 -6 v2.18 -39 5.29
140 W a 6.00 - .08 .10 f.18 .21 - f.24 .38 f.47 f.55 f7.02 .08 f.11 .20 f.29 .33 f.36 f.38 .46 .57 f8.04 .10
8 D a - 8.20 -4 t.36 - .50 -5 f9.15 -7 .47 .52 -9 10.51 -3 11.12 -10 12.12
22 D a - 10.40 -4 t.58 - 11.09 -5 .34 -7 12.08 .13 -4 .49 -4 1.18 - .28 - .42 -10 2.42
32 D p 2.00 -4 .16 -2 .27 -5 .55 -5 3.24 - .40 .50 f4.00 - f.18 - .34 -2 f.54 - 5.10 - .21 - .37 -4 f6.04 -2 .22 -2 .50
158 D p 4.20 - .28 f.30 f.38 .40 -2 .52 f5.00 f.08 f.15 S.20 f.23 .34 f.42 .47 f.51 f.53 f6.01 .15 f.23 .30
10 D p - 10.43 -4 t11.01 - .13 -5 .38 -7 12.11 .16 -9 1.23 -3 .47 -7 2.29 -2 .50
80 D p 11.50 -4 12.08 -2 .20 -13 1.20 .25 -24 3.50''')
R9 = R('0.0 Versailles|1.1 Christy Park|2.9 McKeesport|4.1 Riverton|5.5 Demmler|6.9 Bessemer|8.0 Braddock (B. & O.)|8.7 Rankin|12.9 Glenwood|13.7 Hazelwood|17.6 Pittsburgh (B. & O. Station)')
two(o, 'b09', 'Versailles - Pittsburgh', 'Pittsburgh - Versailles', R9, '''167 W p 6.20 f.23 .28 .30 f.32 f.35 .38 f.40 .47 .49 7.00
165 W p 4.40 f.43 .48 f.50 - f.56 .59 f5.00 f.07 .09 .20
163 W p 3.05 f.08 .13 - f.18 f.21 .24 f.25 .32 .34 .45
161 W p 1.35 f.38 .44 f.46 f.49 f.52 .55 f.57 2.04 .06 .15
159 W a 11.40 f.43 .48 f.50 f.52 f.56 .58 f12.00 f.07 .09 .20
157 W a 9.05 f.08 .14 f.16 f.19 f.23 .25 f.27 .34 .36 .45
149 W a 7.25 f.28 .35 f.37 f.43 - .46 f.48 - .56 8.05
145 W a 6.00 f.03 .10 f.13 f.15 f.19 .22 .25 .32 .34 .45''', '''148 W a 7.10 .17 .19 f.26 .28 f.31 f.35 - .40 d.47 .50
150 W a 10.30 .37 .39 f.46 .48 f.51 f.55 - 11.00 d.07 .10
152 W p 12.01 .07 .09 f.16 .18 f.21 - f.26 .28 d.33 .35
154 W p 2.05 .12 .14 .21 .23 f.26 f.29 f.31 .34 d.39 .43
156 W p 3.40 -2 .53 .55 -3 4.05 d.11 .14
160 W p 5.00 .08 .10 f.17 .19 f.22 f.26 f.28 .32 d.38 .40
162 W p 5.30 .36 - .45 .47 f.50 - f.55 .58 d6.04 .07
164 W p 8.15 .23 .25 f.33 .35 f.38 f.42 f.45 .49 d.55 9.00''')
save('t08_t09.txt', ['Tables 8 (Cumberland - Pittsburgh) and 9 (Pittsburgh - Versailles locals). Table 11 (Hancock - Berkeley Springs) is a motor coach.',
 'Trains to and from the P. & L. E. Station run over the Pittsburgh & Lake Erie between McKeesport and Pittsburgh (and on to New Castle, Table 13); 79, 80, 32, 158, 140, 141, 147, 747 use the B. & O. Station.',
 'Signs: s stops on notice to receive (5, 25: McKeesport, Connellsville, Cumberland); S Sunday only; n, p, t, v, z, d conditional. 158 goes on as 70 to Fairmont (Table 15).',
 '149, 157, 152 and 160 do not run on the Fourth of July (a Sunday in 1948).'], o)

# ---------------------------------------------------------------- Table 13
o = []
R13 = R('0.0 Pittsburgh (P. & L. E. Station)|47.2 New Castle|47.2 New Castle (B. & O.)|57.2 Lowellville|65.5 Youngstown|85.1 Newton Falls|91.2 Apco|99.6 Ravenna|106.7 Kent|113.6 Cuyahoga Falls|118.7 Akron (Union Station)|126.1 Barberton|133.0 Warwick|141.1 Rittman|144.9 Sterling|154.7 Lodi|181.7 Greenwich|193.2 Willard ar|193.2 Willard lv|217.4 Tiffin|229.9 Fostoria|243.8 North Baltimore|255.6 Deshler|267.8 Holgate|280.6 Defiance|301.1 Hicksville|317.9 Auburn|321.1 Garrett ar|321.1 Garrett lv|336.6 Albion|343.2 Kimmell|346.6 Cromwell|351.4 Wawasee|353.7 Syracuse|367.0 Nappanee|374.6 Bremen|382.9 La Paz|392.3 Walkerton|400.3 Kingsbury|406.9 Wellsboro|438.1 Gary|444.6 Indiana Harbor|452.2 South Chicago|461.9 Chicago (63rd Street)|471.4 Chicago (Grand Central Station)')
two(o, 'b13', 'Pittsburgh - Chicago', 'Chicago - Pittsburgh', R13, '''9 D p 8.50 10.00 -2 .25 -5 11.40 -6 1.05 .20 c.46 c2.02 - .32 - c3.00 -2 3.45 2.50 -4 v3.30 -2 v.58 -3 r4.55 q5.07 .16 .35 6.00
45 D a -18 1.30 .58 2.16 - 3.00 - .27 - 4.05 .10 3.15 -4 f4.02 .20 - f.38 f.50 f.59 f5.09 .50 - 6.11 .30 .55
7 D a 6.40 7.50 -2 8.15 -5 9.15 f.25 -5 10.33 .38 11.04 .20 - .51 - 12.19 -2 .57 12.02 -11 f1.48 - 2.09 .30 .55
15 D a 2.42 3.47 -2 4.12 -2 d.50 d.58 - 5.35 f.45 - f6.05 -3 7.03 .08 .36 .53 8.10 .26 c.41 .57 f9.19 c.38 .42 8.45 9.13 -2 c.28 c.33 c.49 .59 d10.10 -3 f11.25 - .46 12.05 .30
19 D a 12.54 -3 2.13 -5 3.10 -6 4.30 .35 - z5.14
25 D p 11.35 -21 4.21 -4 5.23 4.27 -7 e5.26 -3 o6.20 - .46 7.02 .25
5 D p 11.20 -26 5.05 4.09 -5 j.53 - e5.08 -3 r6.07 - .28 .49 7.15''', '''10 D a 10.40 11.03 .22 e.32 .41 f12.08 f.14 f.20 f.29 .38 .49 1.06 f.11 -2 .27 .50 2.55 3.03 .23 .48 - 4.17 .32 .50 5.15 .48 .55 -3 6.46 - 7.05 .25 - v.41 v.50 -2 8.35 -2 9.05 10.18
20 D p -24 d8.18 d.32 .59 9.04 -6 10.20 -2 y.42 -2 11.20 -2 .45 1.00
26 D p 3.50 4.13 .31 - h.50 -3 h5.39 -7 6.33 7.38 -2 q8.14 -3 q9.00 q.18 .50 .55 -6 11.08 -5 12.08 -3 1.36
6 D p 4.15 .38 .55 - l5.15 -3 l6.06 - y.21 -5 7.01 8.05 -6 V9.26 V.40 10.08 .13 -6 11.25 -5 12.20 -3 1.48
46 D p 8.45 9.08 .26 f.36 .47 -2 d10.41 - d11.03 .12 d.29 -4 12.10 1.17 f.22 - 2.03 - .37 - 3.08 .27 .57
8 D p 10.00 .23 .40 - 11.00 -11 12.41 1.46 -4 2.53 -3 4.05 .10 -6 5.25 - V.40 -3 6.25 -2 .50 8.00
32 D p 10.45 -15 1.45 2.53 3.00 .21 .50 - 4.40 M.54 5.22 .45 6.25 .40 - f7.20 - f.35 - 8.00 .45 - 9.10 .25 - .50 10.30 - 11.05''')
i = next(i for i, l in enumerate(o) if l.startswith('321.1 | Garrett lv')); o.insert(i, '@tz C')
j = [i for i, l in enumerate(o) if l.startswith('471.4')][1]; o.insert(j, '@tz C'); k = next(i for i in range(j, len(o)) if o[i].startswith('321.1 | Garrett ar')); o.insert(k, '@tz E')
R13b = R('0.0 Pittsburgh (B. & O. Station)|7.8 Millvale|9.8 Etna|10.5 West Etna|12.9 Glenshaw|15.2 Allison Park|17.3 Sample|19.1 Wildwood|21.8 Gibsonia|23.5 Bakerstown|25.4 Valencia|27.4 Mars|30.3 Callery|33.4 Evans City|37.7 Harmony|39.1 Zelienople|42.8 Fombell|49.9 Ellwood City|53.5 Chewton|59.0 New Castle (B. & O.)')
two(o, 'b13b', 'Pittsburgh - Evans City - Ellwood City', 'New Castle - Ellwood City - Pittsburgh', R13b, '''55 W p 4.25 f.40 .44 .46 .50 .55 f.59 5.04 .11 .16 .19 .25 .31 .36 f.43 .47 f.52 6.05
52 D a 9.05 -8 f.47 - f.53 f.58 f10.03
50 D p 9.00 -8 f.42 - f.48 f.53 f.58''', '''56 W a -2 5.00 f.12 .18 f.21 .29 .34 .40 f.45 f.49 f.53 f.59 f6.03 .08 f.14 .19 .21 f.25 .50
53 D a -6 f6.57 f7.02 f.08 -10 8.05
51 D p -6 f7.21 .26 .32 - f.40 f.44 f.50 - f.58 f8.02 - f.10 - .35
32 D a 11.05 - .39 - .58 - 12.12 f.19 f.26 - p.37 -8 1.30''')
two(o, 'b13c', 'Pittsburgh - Akron - Cleveland', 'Cleveland - Akron - Pittsburgh', R('0.0 Pittsburgh (P. & L. E. Station)|65.5 Youngstown|122.1 Akron (Howard Street)|156.7 Cleveland (Union Terminal)'), '17 D a 3.45 5.10 6.22 7.35', '18 D p 8.15 9.20 10.25 11.55')
two(o, 'b13d', 'Pittsburgh - Youngstown - Cleveland by the Erie', 'Cleveland - Youngstown - Pittsburgh by the Erie', R('0.0 Pittsburgh (P. & L. E. Station)|47.2 New Castle|65.5 Youngstown (P. & L. E.)|126.0 Cleveland (93d Street)|131.0 Cleveland (Erie Station)'), '21 D p 6.00 u7.06 u.40 9.11 .25', '22 D a 7.00 .13 u8.40 u9.05 10.15')
two(o, 'b13t', 'Fostoria - Bowling Green - Toledo - Detroit', 'Detroit - Toledo - Bowling Green - Fostoria', R('229.9 Fostoria|243.8 North Baltimore|256.4 Bowling Green|277.0 Toledo|300.8 Monroe|334.6 Detroit (Michigan Central Station)'), '19 D a 5.14 - .51 6.30 a7.08 .50', '20 D p 5.45 a6.30 7.05 h.42 - d8.18')
save('t13.txt', ['Table 13 (Pittsburgh - Akron - Chicago; Pittsburgh - Butler line - Ellwood City; Pittsburgh - Cleveland; to Detroit). Garrett and west in CENTRAL TIME.',
 'Misprint: No. 9 arrives Garrett 2.45 E.T.: 3.45, as in Table 33.',
 '9 stops at Ravenna and Kent, Barberton and Rittman to leave passengers from Pittsburgh and east, without times: left out. Table 33 (Wheeling - Newark - Willard - Chicago) prints the times of its conditional stops farther west, and those of 5, 10 and 25: used. 32 at North Baltimore Mondays only (M).',
 '45 / 46: an air-conditioned coach only; the Wheeling - Chicago cars go in 9 from Willard. 45 comes from Wheeling and Newark (Table 14); Newark - Willard: Table 33.',
 'The Butler trains are printed 521 / 501 and 530 / 510: entered as 52, 50 and 53, 51 (Table 25, the same times). 32: New Castle to the B. & O. Station by Ellwood City. 21 / 22 run over the P. & L. E. to Youngstown and the Erie to Cleveland; their miles beyond Youngstown, and Ellwood City - New Castle, are Claude\'s.',
 'The Ellwood City rows of the P. & L. E. trains are buses. Not entered: the Deshler - Toledo - Detroit connections printed in the columns of 9 (4.40, 5.30, 7.20 a.m.), 7 (2.00, 3.05 p.m.; Detroit 7.10), 46 and 8 (Detroit 11.55 p.m., Toledo 1.30, Deshler 2.25 a.m.) and 32 / Sunday 4.45 - 5.40 p.m.: they are the trains of Table 50.',
 'The Cleveland (Erie Station) times in the columns of 5, 7, 8, 9 and 10 are a connecting service by the P. & L. E. and the Erie.'], o)

# ---------------------------------------------------------------- Tables 14, 15
o = []
R14 = R("0.0 Pittsburgh (B. & O. Station)|3.9 Hazelwood|4.7 Glenwood|9.2 Willock|11.9 Bruceton|13.8 Cochran's Mill|15.0 Snowden|17.8 Finleyville|19.9 Anderson|22.8 Thomas|24.3 Gilkeson|27.5 Wylandville|28.4 Eighty Four|29.1 Clokey|31.2 Zediker|35.2 Washington, Pa.|36.3 West Washington|39.5 Duvall|42.9 Taylorstown|46.5 Claysville|49.3 Vienna|52.9 West Alexander|57.5 Point Mills|58.2 Roneys Point|60.7 Triadelphia|62.5 Elm Grove|67.2 Wheeling ar|67.2 Wheeling lv|71.6 Benwood Junction|72.3 Bellaire|76.5 Neffs|81.3 Glencoe, Ohio|84.6 Warnock|88.2 Lamira|90.8 Belmont|92.8 Bethesda|95.3 Speidel|97.2 Tacoma|98.9 Barnesville|105.5 Eldon|107.2 Quaker City|109.1 Salesville|113.4 Gibson|115.9 Lore City|124.1 Cambridge|132.9 New Concord|136.3 Norwich|143.3 Sonora|150.8 Zanesville|154.3 Dillon|159.4 Pleasant Valley|165.9 Toboso|176.0 Newark, Ohio ar|176.0 Newark, Ohio lv|180.2 Heath|182.8 Kylesburg|187.4 Outville|191.7 Pataskala|195.7 Summit|199.0 Black Lick|200.8 Taylor|204.4 East Columbus|209.2 Columbus ar|209.2 Columbus lv|211.4 Columbus (Broad Street)|214.3 Briggsdale|217.8 Grove City|221.0 Pleasant Corners|224.1 Orient|227.8 Derby|230.7 Era|232.6 Mt. Sterling|235.9 Cooks|238.6 Madison Mills|242.8 Bloomingburg|248.4 Washington C. H.|254.5 Glendon|259.1 Sabina|261.4 Reesville|263.7 Melvin|269.8 Wilmington, Ohio|275.9 Cuba|280.6 Midland City|285.1 Blanchester|300.7 Loveland|312.1 Madisonville|313.7 Oakley|318.9 Winton Place|323.5 Cincinnati")
two(o, 'b14', 'Pittsburgh - Wheeling - Columbus - Cincinnati', 'Cincinnati - Columbus - Wheeling - Pittsburgh', R14, '''35 D p 10.10 -14 11.11 -3 f.30 -6 12.10 .20 .32 .44 -8 1.25 -5 2.03 -3 .48 -3 3.27 .34 -8 4.17 .33 -7 t5.05 -3 .22 - v.46 -2 6.05 - .27 .35 -2 7.21 .31 .45
77 D p 9.05 -6 f.41 -7 10.25 -3 f.47 - f11.00 -3 f.18 .30
45 D p -27 6.30 .42 .52 -8 7.33 -4 f8.01 .23 d.36 -2 9.17 -3 .55
33 D a 8.15 -14 9.23 -9 f10.14 .25 .40 .53 11.02 -5 v.36 -2 .48 - f12.00 -2 f.15 .29 .42 -2 1.14 -3 .47 .52 -8 2.32 .45 -11 3.33 - V.57 -2 4.18 - .34 .41 5.00 - .20 .30 .40''', '''36 D p 9.35 .45 .56 -2 f10.37 .44 - 11.00 -2 j.16 - .36 -11 12.23 .36 -8 1.20 .30 -3 2.17 -3 3.11 -5 .57 -8 4.42 .50 5.07 .32 .41 -3 f6.03 - f.14 f.22 -2 .42 -7 f7.16 -6 .55
38 D p 2.00 .10 .21 - f.36 3.03 .12 - .28 -2 j.44 - 4.07 -11 .53 5.03 -8 .43 .48 -3 6.31 -2 p.57 7.15 f.27 -2 f.40 - .59 -8 8.43 .48 9.05 .15 -10 10.10 -14 11.15
46 D a -36 6.52 f7.08 v.20 - .48 f8.01 - .18 .37 .49 f.53 f9.02 .07 - .28 -2 .39 f.43 -3 10.05 .14 .20 .35
72 D p -62 6.10 -6 f.45 -3 7.10 -7 f.40 -6 8.20''')
R15 = R('0.0 Connellsville|4.0 Dunbar|7.0 Mt. Braddock|13.0 Uniontown|16.5 Brownfield|17.9 Oliphant|19.9 Fairchance|23.2 Smithfield|25.9 Outcrop|27.6 Gans|30.5 Lake Lynn|32.3 Nilan|33.6 Point Marion|36.5 Hoard|38.9 Van Vorhis|41.6 Star City|44.9 Morgantown|48.5 Uffington|50.8 Round Bottom|52.5 Outing|53.6 Little Falls|57.3 Beechwood|59.4 Opekiska|61.2 Jordan|63.3 Catawba|65.2 Montana|67.8 Hoult|70.4 Fairmont|92.5 Grafton')
two(o, 'b15', 'Connellsville - Fairmont - Grafton', 'Grafton - Fairmont - Connellsville', R15, '''70 D p 7.20 -2 .50 -2 f8.04 .12 -4 .30 -3 .54 -10 9.45 10.40
66 W a 10.00 .12 f.20 .34 f.41 f.45 .48 .56 f11.01 f.04 .10 f.14 .19 f.24 f.28 .34 .55 f12.03 f.08 - f.15 f.22 .28 f.32 f.37 f.41 f.47 .55 1.40''', '''69 D a 6.30 7.20 -10 8.05 -3 .26 -4 .44 f.50 -2 9.06 -2 .35
65 W p 3.05 .50 f.57 f4.01 f.04 f.08 f.12 f.16 f.22 f.24 f.27 f.33 .45 .51 f.57 f5.01 .08 f.12 .15 f.23 f.27 .32 .39 f.44 - 6.05 f.19 .24 .40''')
save('t14_t15.txt', ['Tables 14 (Pittsburgh - Wheeling - Columbus - Cincinnati) and 15 (Connellsville - Fairmont - Grafton).', '77 and 72 go on from and to Wheeling by Table 19 (Kenova); 33 / 36 carry its cars too. 70 comes from Pittsburgh as 158 (Table 8); 66 connects with 8 and 65 with 9 at Connellsville.', 'Signs v, V, t, j, p, d: conditional stops.'], o)

# ---------------------------------------------------------------- Tables 19, 20, 21, 23
o = []
R19 = R("67.2 Wheeling|71.6 Benwood Junction|78.2 Moundsville|86.4 Lang|94.0 Clarington|103.2 Hannibal|104.6 New Martinsville|110.0 Paden City|114.5 Sistersville|119.1 Friendly|123.5 Bens Run|131.4 St. Mary's|141.9 Waverly|148.4 Williamstown|156.2 Vienna|161.0 Parkersburg")
two(o, 'b19', 'Wheeling - Parkersburg', 'Parkersburg - Wheeling', R19, '''77 D p 11.40 f.51 12.05 -3 .46 d.56 1.06 -2 .30 - .57 - 2.30
73 D a 10.45 .55 11.10 f.23 f.37 - .57 12.06 .18 .25 f.31 .42 f1.01 .10 - .40''', '''78 D a 2.25 - .46 - 3.13 -2 .38 d.47 .56 -3 4.35 .49 5.00
72 D p 3.00 - .25 f.34 .52 f4.04 f.10 .19 .29 .45 - f5.02 f.15 .32 .47 6.00''')
R19b = R("161.0 Parkersburg|163.5 Blennerhassett|167.1 Washington, W. Va.|168.3 Tallmans|170.0 Meldahls|172.4 New England|174.6 Harris Ferry|176.8 Lee Creek|177.9 Humphreys|178.9 Belleville|180.3 Pond Creek|182.0 Lone Cedar|183.3 Neptune|185.0 Murrayville|187.8 Polk|189.7 Morgan|191.2 Portland|191.9 Sherman|195.6 Ravenswood|199.5 Pleasant View|201.3 Hills Crossing|202.7 Willow Grove|205.4 Estar|206.6 Millwood ar|206.6 Millwood lv|211.6 Letart|214.2 Longdale|217.2 Graham|220.4 New Haven|222.1 Hartford|224.9 Mason City|226.6 Clifton|228.5 West Columbia|229.2 Hallwood|230.9 Lakin|235.4 York|239.9 Point Pleasant|241.2 Henderson|245.5 Gallipolis|251.4 Ben Lomond|252.7 Hogsett|254.8 Apple Grove|255.7 Mercers Bottom|257.3 Ashton|259.9 Glenwood, W. Va.|263.5 Homestead|265.2 Crown City|267.1 Green Bottom|268.3 Millersport|270.0 Lesage|272.6 Cox Landing|278.5 Guyandotte|281.9 Huntington|284.5 West Huntington|290.1 Kenova")
two(o, 'b19b', 'Parkersburg - Kenova', 'Kenova - Parkersburg', R19b, '''77 D a 2.45 -17 3.43 -11 4.27 -5 .53 -15 6.08 - .40
731 S p 1.50 - z2.01 -2 f.09 -3 f.19 - f.23 f.25 f.28 f.33 - f.38 - .47 f.53 - f.58 f3.02 f.06 f.06 .14 - f.22 f.27 f.30 .36 f.39 f.42 f.43 f.46 f.53 4.05 - f.15 f.23 f.25 f.28 f.30 f.32 f.36 f.41 f.43 f.47 - f.51 f.55 f5.03 .25 f.35 .45
73 W p 1.50 - z2.01 -2 f.09 -3 f.19 - f.23 f.25 f.28 f.33 - f.38 - .47 f.53 - f.58 f3.02 f.06 f.06 .14 -2 f.27 f.30 .36 -3 f.46 f.53 4.05 - f.15 -13 5.25 - .45
M81 W a 6.00 f.10 f.15 f.17 f.19 f.22 f.27 f.29 f.31 .40 f.43 f.45 f.48 f.50 f7.00 f.03 f.07 f.09 .30 f.45 f.48 f.50 f.55 8.00 10.15 .30 f.40 f.50 11.05 .25 .39 f.42 f.44 f.46 f.49 f.58 12.43 f.49 1.00 f.10 f.12 f.17 f.19 f.22 f.27 f.32 f.38 f.41 - f.47 f.53 f2.18 .40 f.50 3.05''', '''78 D p 10.05 - 11.10 -15 12.17 -5 .40 -11 1.25 -17 2.15
M82 W a 5.40 f.50 6.08 f.18 f.37 f.41 - f.45 f.52 f.54 f7.02 f.07 f.10 f.12 f.17 f.20 .35 f.43 .55 f8.25 f.32 f.40 f.42 f.45 .55 9.20 .30 f.38 f.42 .52 10.15 .15 f.18 f.30 f.33 f.36 11.25 f.31 f.32 f.34 f.45 f.50 f.52 f.54 f.56 12.10 f.13 f.15 f.25 f.29 f.32 f.35 f.50 f.55 1.10
72 W a 11.10 - .40 -15 12.43 f.53 -4 1.10 x.15 f.18 -2 x.30 f.37 f.37 f.39 -3 .54 - f2.00 f.02 f.05 f.09 d.12 f.14 - f.19 -8 .50
720 S a 11.10 f.18 .40 f.47 f.55 f.59 - f12.03 f.06 f.08 f.13 f.16 f.18 f.20 f.23 f.25 f.33 f.39 .43 f.53 f1.00 f.03 f.04 f.07 .10 x.15 f.18 f.22 - x.30 f.37 f.37 f.39 f.42 f.44 f.46 .54 f.59 f2.00 f.02 f.05 f.09 d.12 f.14 f.16 f.19 f.21 f.23 f.27 f.31 f.36 f.38 f.40 f.45 .50''')
R20 = R('0.0 Wheeling|4.4 Benwood Junction|5.1 Bellaire|9.5 Bridgeport|14.6 Blaine|18.0 Barton|19.9 Crescent|22.3 Maynard|26.6 Fairpoint|30.1 Bannock|32.5 Lafferty|36.4 Flushing|40.6 Holloway|44.6 Piedmont|48.5 Freeport|54.8 Tippecanoe|59.6 Stillwater|63.4 Newport|65.9 Uhrichsville|69.0 Midvale|74.8 New Philadelphia|77.7 Dover|83.9 Strasburg, Ohio|89.1 Beach City|92.3 Justus|100.1 Massillon|103.9 Crystal Springs|109.2 Canal Fulton|112.4 Warwick|113.1 Clinton|119.3 Barberton|126.7 Akron (Union Station)|130.1 Akron (Howard Street)|133.9 Old Portage|136.6 Botzum|138.1 Ira|139.8 Everett|142.7 Peninsula|144.2 Boston Mill|146.2 Jaite|148.5 Brecksville|151.3 Alexanders|153.6 South Park|156.1 Willow|159.9 Brooklyn|164.7 Cleveland (Union Terminal)')
two(o, 'b20', 'Wheeling - Akron - Cleveland', 'Cleveland - Akron - Wheeling', R20, '''59 W a 4.50 5.02 .10 .26 - f.39 - .46 .59 6.06 .11 .22 .34 .41 .51 7.03 -2 .21 f.30 .41 .47 8.04 .12 f.18 .41 - .57 9.07 - .17 .40 .52 -4 f10.12 - f.18 -2 f.30 -2 11.00
17 D a -32 6.22 -12 7.35''', '''58 W p 5.40 -2 f6.09 -2 f.21 - f.29 -4 .50 7.25 .35 - .50 f.55 - 8.15 f.28 .34 f.44 .59 9.05 y.14 .23 - f.34 f.41 .53 f10.01 .08 .21 .29 f.34 .40 .49 - f.58 - 11.12 .22 .29 .40
18 D p 8.15 -12 9.20''')
R21 = R('0.0 Ravenswood|0.5 R. S. & G. Junction|3.2 Silverton|4.9 Varners|6.3 Crow Summit|7.9 New Era|8.3 Sandyville|10.0 Murray|12.6 Meadowdale|14.4 Duncan|15.8 Leroy|17.0 Liverpool|18.8 Sandy Summit|19.9 Sun Flower|21.0 Seaman|21.6 Dukes|23.1 Reedy|24.9 Moores|27.1 Billings|29.1 Depue|30.0 Barrs|31.8 Nancy Run|33.1 Spencer')
two(o, 'b21', 'Ravenswood - Spencer', 'Spencer - Ravenswood', R21, '67 W p 3.10 - f.24 f.31 f.35 f.40 f.42 f.47 f.57 f4.01 f.06 f.11 f.19 f.22 f.25 f.27 f.38 f.43 f.54 f.59 f5.03 f.08 .25', '68 W a 10.50 f.53 f.57 f11.00 f.10 f.15 .25 f.28 f.30 f.35 f.45 .52 f.55 f12.00 f.08 f.16 .25 f.30 f.37 f.41 f.50 - 1.10')
two(o, 'b23', 'Millwood - Ripley', 'Ripley - Millwood', R('0.0 Millwood|1.9 Cushings|2.7 Cottageville|6.3 Angerona|8.0 Evans|9.0 Wesley Church|9.8 Parchment|12.3 Ripley'), '61 W a 8.15 f.20 f.25 f.38 f.43 f.46 f.49 9.00', '62 W a 9.30 f.38 f.40 f.44 f.51 f10.02 f.07 .15')
save('t19_t20_t21_t23.txt', ['Tables 19 (Wheeling - Parkersburg - Kenova), 20 (Wheeling - Akron - Cleveland), 21 (Ravenswood - Spencer), 23 (Millwood - Ripley; dated April 25, 1947 on the page).',
 '81 / 82 are mixed trains ("Mix."). 81 waits at Millwood 8.00 - 10.15 a.m., while its number\'s engine runs to Ripley and back as 61 / 62 (the times fit).',
 'The Pittsburgh - Wheeling rows of 77, 33-73, 72 and 78-36 are Table 14\'s trains. The Charleston and Hinton rows are the C. & O. and the N. Y. C. beyond Huntington and Kenova: through sleeping cars and connections.',
 'Clinton (Table 20) is a flag stop without times. Signs x, z, y, d, s: conditional stops.'], o)

# ---------------------------------------------------------------- Tables 25, 27, 28, 30
o = []
R25 = R('0.0 Pittsburgh (B. & O. Station)|52.4 Butler|55.2 East Butler|62.6 Fenelton|67.5 Craigsville|72.5 Cowan|80.0 East Mosgrove|94.6 Dayton, Pa.|105.8 Hamilton, Pa.|108.0 Valier|113.5 Punxsutawney|120.0 Big Run|127.8 Sykesville, Pa.|128.9 Stanley|134.9 Du Bois ar|134.9 Du Bois lv|137.0 Falls Creek|143.0 Lanes Mills|145.4 Brockway|155.0 Carman|162.7 Ridgway|170.4 Johnsonburg|175.6 Ketner|180.7 Rasselas|186.3 Hutchins|191.8 Mt. Jewett|200.7 Backus|203.2 Bingham|215.7 Bradford|221.0 Limestone|231.7 East Salamanca ar|231.7 East Salamanca lv|236.2 Great Valley|240.6 Ellicottville|245.0 Ashford|251.3 West Valley|260.6 Springville|264.1 East Concord|268.7 Glenwood, N. Y.|271.0 Colden|276.0 West Falls|276.9 Jewettville|278.0 Loveland, N. Y.|281.2 Orchard Park|287.5 Lackawanna|292.5 Buffalo (D. L. & W. Station)')
two(o, 'b25', 'Pittsburgh - East Salamanca - Buffalo', 'Buffalo - East Salamanca - Pittsburgh', R25, '''52 D a 9.05 10.52 - f11.09 f.17 f.26 - 12.03 - f.22 .37 .48 .59 - 1.12 .23 .28 - .44 - 2.17 .34 -3 3.14 -2 .55 - 4.16 .24 - f.37 - .53 5.11 -6 f.40 - 6.05
50 D p 9.00 10.41 -5 f11.47 -2 12.20 -3 .50 1.10 -2 f.31 - 2.06 .29 -3 3.15 -2 .59 - 4.21 .49 - f5.02 - f.20 .42 f.50 f.58 f6.02 f.10 f.14 - f.21 - .50
60 W a -15 6.30 .37 f.48 .54 f7.08 .21 .34 - f.55 - 8.13 - f.27 .50 f.57 9.11 .15 f.22 .28 f.34 .44 10.01 .07 .13 f.16 f.23 f.25 f.27 .32 f.42 11.00''', '''51 D a 11.10 - f.32 - f.39 f.41 f.49 f.53 f12.02 .10 f.28 - f.50 - 1.04 .15 - .40 -2 2.18 -3 .58 3.14 - .42 - f.56 4.06 .13 - .27 .35 .51 f5.00 - .21 - f6.00 f.08 f.21 - .50 8.35
53 D p 10.50 -8 11.42 -2 z12.14 - .26 .49 - 1.16 -2 .57 -3 2.38 3.00 - d.25 -2 .50 4.02 -3 .37 -2 5.05 -5 6.25 8.05
61 W p 5.00 f.13 .24 f.40 f.42 .44 f.51 f.55 f6.01 .06 .23 f.34 .40 f.47 .54 .59 f7.13 .25 f.47 - 8.03 - f.19 - .38 .52 f9.03 .18 - f.31 .40''')
R25b = R('231.7 East Salamanca|236.2 Great Valley|240.6 Ellicottville|245.0 Ashford|255.3 Machias|258.7 Elton|262.7 Farmersville|267.0 Freedom|272.4 Eagle|275.5 Bliss|280.7 Hardys|284.3 Gainesville|288.7 Silver Lake Junction|290.4 Rock Glen|294.9 Warsaw|300.5 Wyoming|303.0 Pearl Creek|305.6 Pavilion|309.3 D. L. & W. Junction|313.4 LeRoy|317.0 Lime Rock|319.5 P. & L. Junction|320.4 Mumford|324.4 Garbutt|326.7 Scottsville|331.0 Brookdale|336.8 Lincoln Park|338.6 Rochester (Main Street)')
two(o, 'b25r', 'East Salamanca - Rochester', 'Rochester - East Salamanca', R25b, '''152 D p 4.26 f.34 .41 f.48 5.02 f.08 .14 .21 f.28 .33 f.42 .51 f.58 c6.01 .10 .17 - .23 b.28 .36 -2 .51 - 7.03 - .18 .25
150 D a 4.44 - f.57 - f5.18 - b.28 b.34 f.41 .47 - 6.04 -2 .20 f.27 f.30 f.34 - .45 -2 .56 f7.01 .05 - .20 .25
68 W a -12 9.28 f.31 .37 .44 f.48 .51 f.56 10.03 -2 .13 f.18 .22 - .40 .45''', '''151 D a 10.00 .05 - .22 - .31 -2 .45 b.51 f.56 - f11.03 .12 - f.21 .29 f.35 .43 f.49 .56 f12.05 f.11 f.17 f.33 .39 f.46 .53
153 D p 9.50 .55 - f10.08 - f.17 -2 .30 - f.41 - a.49 .56 -2 f11.14 - f.28 - f.41 f.47 - f.57 - f12.18 - .30
67 W p 4.45 .50 f.58 5.04 f.08 .16 - f.23 .34 .40 .45 f.50 .55 6.10 f.17 .25''')
two(o, 'b30', 'Silver Lake Junction - Perry', 'Perry - Silver Lake Junction', R('49.9 Silver Lake Junction|51.2 Silver Springs|52.3 Chace|54.5 Fairview|55.5 Epworth Inn|55.8 Silver Lake|56.2 Walkers|57.6 Perry'), '67 W p 6.25 .29 - f.33 - f.40 - .50', '68 W a 9.05 - f.10 - f.12 - .22 .28')
two(o, 'b27', 'Punxsutawney - Indiana', 'Indiana - Punxsutawney', R('0.0 Punxsutawney|1.9 Riker|2.9 Cloe|5.0 Rossiter|6.6 Juneau|9.3 Locust|12.7 Savan|15.9 Oak Tree|18.9 Marion Center|22.5 Home|24.5 Kimmel|27.1 Chambersville|28.5 Cummings|29.5 Creekside|31.2 Ernest|36.1 Indiana'), '''211 W a 7.20 .26 .29 .35 .39 f.44 .50 f.55 8.02 .08 f.12 .15 f.18 .21 .25 .35
215 W p 2.30 .36 .39 .45 .50 f.56 3.02 f.07 .15 .21 f.25 .28 f.31 .34 .38 .50''', '''212 W a 9.00 .09 .13 f.16 .19 f.23 .28 .35 f.40 .46 f.54 10.00 .04 .08 .17 .25
216 W p 4.10 .18 .22 - .27 f.32 .36 .42 f.47 .52 f.59 5.05 .08 .12 .20 .25''')
two(o, 'b28', 'Addison - Galeton', 'Galeton - Addison', R('0.0 Addison|4.9 Freeman|6.8 Van Vleet|8.9 Nichols|14.2 Elkland|15.9 Osceola|21.2 Knoxville|24.0 Phillips|24.9 Cowanesque|27.0 Westfield|31.0 Sabinsville|35.6 Davis|40.3 Gaines|41.2 Gaines Junction|41.4 Watrous|45.2 Galeton (Bridge Street)|45.8 Galeton'), '79 D p 4.45 f.55 f5.01 f.05 .18 .23 .35 f.41 .45 .49 .59 f6.11 .20 .23 .24 f.38 .40', '78 D p 1.00 .01 .11 .12 .15 f.24 .36 .46 .52 f.55 2.03 .14 .20 f.34 f.39 f.44 3.00')
save('t25_t27_t28_t30.txt', ['Tables 25 (Pittsburgh - East Salamanca - Buffalo and Rochester), 27 (Punxsutawney - Indiana), 28 (Addison - Galeton), 30 (Rochester - Perry).',
 '50 / 150 and 52 / 152 divide at East Salamanca, 51 / 151 and 53 / 153 unite there. 67 and 68 run Rochester - Perry (the main line part in Table 25). Evans City - Butler: Table 34.',
 '211, 212, 215, 216 are motor trains (signed so). Signs b (150), c, z, d, a: conditional stops or Sunday flag stops; b also for the natural sign (daily except Sunday), 151 and 152 at D. L. & W. Junction.',
 'Table 29 (Genesee Dock - Cobourg, the Ontario Car Ferry, daily June 30 - September 12): on the map already (locf).'], o)

# ================================================================ by station name: "Name time" or "Name arrival/departure"
def nm(rows, t):
    names = [x[1] for x in rows]; out = ['-'] * len(rows); k = 0
    for x in t.split(','):
        n, v = x.strip().rsplit(' ', 1)
        try: k = next(i for i in range(k, len(names)) if names[i].startswith(n))
        except StopIteration: raise SystemExit(f'no {n!r} after {names[k]!r}')
        for y in v.split('/'): out[k] = y; k += 1
    return ' '.join(out)
def tab(o, key, title, back, rows, a, b, tz='E'):
    """tz: E, C, or (name of the first Central row going forward)"""
    for sfx, ti, rr, cc in ((key + 'w', title, rows, a), (key + 'e', back, rv(rows), b)):
        q = []; T(sfx, ti, rr, [(n, {'D': D, 'W': W, 'S': S}[d], h, nm(rr, t)) for n, d, h, t in (l.split(None, 3) for l in cc.strip().split('\n'))], q)
        if tz == 'C': q = [l.replace('@section A E', '@section A C') for l in q]
        elif tz != 'E':
            i = next(i for i, l in enumerate(q) if ' | ' + tz in l)
            if sfx[-1] == 'w': q.insert(i, '@tz C')
            else: q = [l.replace('@section A E', '@section A C') for l in q]; q.insert(i + 1, '@tz E')
        o += q
# ---------------------------------------------------------------- Tables 33, 34
o = []
tab(o, 'b33', 'Newark - Willard', 'Willard - Newark', R('108.8 Newark, Ohio|114.2 Vanatta|117.3 St. Louisville|122.1 Utica, Ohio|133.6 Mt. Vernon|140.5 Fredericktown|145.0 Ankenytown|151.0 Butler, Ohio|156.3 Bellville|162.0 Lexington, Ohio|170.1 Mansfield|181.7 Shelby|182.4 Shelby Junction|190.1 Plymouth|193.2 New Haven, Ohio|195.8 Willard'),
 '45 D p Newark 10.05, Mt. Vernon .45, Mansfield 11.48, Shelby 12.15, Willard .40', '46 D a Willard 4.12, Plymouth .23, Shelby .40, Mansfield 5.03, Butler f.32, Fredericktown f.47, Mt. Vernon 6.03, Utica .20, Newark .42')
tab(o, 'b34', 'Pittsburgh - Butler', 'Butler - Pittsburgh', R('0.0 Pittsburgh (B. & O. Station)|30.3 Callery|33.4 Evans City|40.4 Buhls|44.2 Ribold|46.2 Renfrew|49.6 Mackin|52.4 Butler'),
 """52 D a Pittsburgh 9.05, Callery f.58, Evans City f10.03, Buhls f.15, Ribold b.21, Renfrew f.25, Butler .40
50 D p Pittsburgh 9.00, Callery f.53, Evans City f.58, Buhls f10.10, Butler .33""", """53 D a Butler 6.25, Renfrew f.35, Ribold f.39, Buhls f.44, Evans City f.57, Callery f7.02, Pittsburgh 8.05
51 D p Butler 6.50, Renfrew f7.00, Ribold b.04, Buhls f.09, Evans City f.21, Callery .26, Pittsburgh 8.35""")
save('t33_t34.txt', ['Tables 33 (Wheeling - Newark - Willard - Chicago: only Newark - Willard entered here, Nos. 45 and 46, the rest being Tables 13 and 14) and 34 (Pittsburgh - Butler).',
 'Table 34: 521, 501, 530, 510 are the main-line 52, 50, 53, 51 (Table 25). 510 at Renfrew is printed 7.09, after Ribold 7.04: 7.00 (Claude). Ribold: on signal, Saturday only. Evans City by Table 13\'s mile.'], o)
# ---------------------------------------------------------------- Tables 35, 37, 38, 39
o = []
R35 = R("0.0 Cumberland|5.9 Amcelle|9.2 McKenzie|13.2 Rawlings|17.7 Dawson, Md.|23.3 Keyser|28.3 Piedmont, W. Va.|30.3 Bloomington|34.3 Bond|36.1 Frankville|41.3 Swanton|45.1 Altamont|47.9 Deer Park|51.3 Mountain Lake Park|53.9 Oakland|59.3 Hutton|59.9 Corinth|63.7 Terra Alta|69.0 Rodemer|72.3 Amblersburg|75.4 M. & K. Junction|76.1 Rowlesburg|80.6 Blaser|82.0 Tunnelton|83.7 West End|85.2 Austen|88.9 Newburg|90.1 Independence|91.5 Hardman|96.1 Thornton|101.4 Grafton ar|101.4 Grafton lv|109.4 Simpson|111.5 Flemington|113.4 Rosemont|119.0 Bridgeport, W. Va.|124.1 Clarksburg|128.2 Wilsonburg|131.4 Wolf Summit|135.5 Bristol|137.5 Salem|143.1 Long Run|148.3 Smithburg|151.3 West Union|154.3 Central|158.6 Greenwood|160.1 Toll Gate|163.5 Pennsboro|168.8 Ellenboro|173.6 Cornwallis|176.2 Cairo, W. Va.|178.3 Silver Run|183.2 Petroleum|186.2 Eaton|190.6 Walker|195.6 Kanawha|198.5 Davisville|204.8 Parkersburg (6th Street)")
tab(o, 'b35', 'Cumberland - Grafton - Parkersburg', 'Parkersburg - Grafton - Cumberland', R35, """23 D a Cumberland 1.58, Keyser 2.34, Piedmont .50, Oakland 3.54, Terra 4.20, M. & K. f.42, Tunnelton f5.02, Newburg f.16, Grafton .42/.57, Clarksburg 6.45, Salem 7.07, Long f.14, West Union .27, Central f.32, Pennsboro .51, Ellenboro 8.02, Cornwallis f.10, Cairo f.15, Silver f.22, Petroleum f.31, Eaton f.37, Walker f.45, Kanawha f.54, Davisville f9.00, Parkersburg .25
11 D a Cumberland 10.48, Keyser 11.23, Piedmont .34, Mountain 12.29, Oakland .39, Terra 1.00, M. & K. f.22, Tunnelton .41, Newburg f.55, Grafton 2.20/.30, Clarksburg 3.14, Salem .36, West Union 4.01, Pennsboro .25, Walker t5.15, Parkersburg .38
75 D a Keyser 11.01, Grafton 1.13/.18, Clarksburg .53, Parkersburg 3.42
1 D p Keyser 9.57, Oakland a10.57, Grafton 12.23/.28, Clarksburg z1.05, Parkersburg 3.12
3 D a Keyser 12.49, Grafton 3.08/.13, Clarksburg .52, Parkersburg 5.56""", """4 D a Parkersburg 1.41, Clarksburg 3.47, Grafton 4.25/.33, Piedmont b6.49, Keyser 7.00
30 D a Parkersburg 4.20, Davisville f.36, Kanawha f.41, Walker .50, Eaton f.57, Petroleum 5.03, Silver f.15, Cairo .20, Cornwallis .27, Ellenboro .40, Pennsboro .51, Toll f.54, Greenwood f.58, Central f6.09, West Union .16, Smithburg f.22, Long f.31, Salem .44, Bristol f.48, Wolf f.56, Wilsonburg f7.01, Clarksburg .30, Bridgeport .45, Rosemont f.54, Flemington 8.01, Simpson f.08, Grafton .40/.57, Thornton f9.08, Hardman f.16, Independence f.19, Newburg .22, Austen f.31, West End f.36, Tunnelton .41, Blaser f.44, Rowlesburg .53, M. & K. .57, Amblersburg f10.08, Rodemer f.18, Terra .36, Corinth f.42, Hutton f.44, Oakland .56, Mountain 11.02, Deer f.10, Altamont f.18, Swanton f.26, Frankville f.36, Bond f.42, Bloomington f.48, Piedmont .54, Keyser 12.04, Dawson f.11, Rawlings f.19, Cumberland .45
76 D p Parkersburg 12.30, Clarksburg 2.17, Grafton .53/.58, Keyser 5.12
12 D p Parkersburg 2.15, Pennsboro 3.30, West Union .50, Salem 4.13, Clarksburg .41, Grafton 5.17/.25, Newburg f.44, Tunnelton f6.03, M. & K. .18, Terra .50, Oakland 7.06, Piedmont .52, Keyser 8.02, Cumberland .36
24 D p Parkersburg 7.45, Davisville f.58, Kanawha f8.02, Walker f.11, Eaton f.17, Petroleum f.21, Silver f.30, Cairo f.34, Cornwallis f.38, Ellenboro .49, Pennsboro 9.00, Central f.15, West Union .20, Long f.33, Salem .43, Clarksburg 10.12, Grafton .50/.55, Newburg f11.15, Tunnelton f.35, Rowlesburg f.47, M. & K. .51, Terra 12.27, Oakland .44, Mountain f.49, Piedmont 1.37, Keyser .48, Cumberland 2.25
2 D p Parkersburg 10.24, Clarksburg 12.28, Grafton 1.12/.22, Keyser 4.03""")
tab(o, 'b37', 'Buckhannon - Pickens', 'Pickens - Buckhannon', R('0.0 Buckhannon|1.6 South Buckhannon|2.6 Tennerton|5.2 Hampton|7.9 Sago|12.7 Ten Mile|14.6 Imperial|18.0 Alton|19.6 Taylor and Gould|21.5 Alexander|24.6 Selbyville|25.2 Newlon|27.6 Craddock|29.6 Arvondale|30.4 Suncrest|31.2 Silica|34.5 Pickens'),
 '53 W p Buckhannon 1.40, South f.44, Tennerton f.47, Hampton f.54, Sago f2.01, Ten .16, Imperial f.22, Alton f.33, Taylor f.37, Alexander .45, Selbyville 3.00, Newlon f.03, Craddock f.10, Arvondale f.16, Suncrest f.19, Silica f.22, Pickens .35',
 '54 W a Pickens 8.00, Silica f.07, Suncrest f.09, Arvondale f.11, Craddock f.16, Newlon f.27, Selbyville f.30, Alexander .40, Taylor f.45, Alton f.48, Imperial f.56, Ten 9.04, Sago .17, Hampton f.26, Tennerton f.31, South f.34, Buckhannon .45')
R38 = R("0.0 Grafton|10.8 Pleasant Creek|12.8 Berryburg Junction|14.4 Meriden|15.9 Philippi|19.8 Lillian|21.2 Tygart Junction|22.1 Carrollton|25.4 Century Junction|26.4 Boulder|29.4 Murphy|31.7 Peck's Run|34.0 Fishing Camp|34.9 Post Mill|37.8 Buckhannon|43.0 Hampton|47.0 Adrian|49.5 Abbott|53.9 Frenchton|59.2 Crawford|60.4 Walkersville|67.1 Chapman|70.7 Orlando|71.7 Orlando Junction|74.7 Burnsville Junction|77.6 Hyers|79.5 Gilmer|81.1 Bower|83.0 Copen|85.5 Arnette|89.0 Exchange|90.8 Chapelle|92.5 Pembroke|97.0 Gassaway|101.0 Shady Side|105.5 Frametown|109.5 Glendon, W. Va.|111.7 Strange Creek|115.0 Villa Nova|118.0 Groves|125.1 Otter|136.8 Dundon|137.9 Clay|141.4 Hartland|144.3 Elkhurst|145.9 Dorfee|148.8 Shelton|154.0 Marne|156.9 Camp|161.2 Porters|164.3 Queen Shoals|168.4 Clendennin|170.0 Reamer|171.7 Falling Rock|174.0 Walgrove|175.5 Blue Creek|178.6 Pinch|184.5 Barlow|188.8 Charleston (B. & O.)")
two(o, 'b38', 'Grafton - Gassaway - Charleston', 'Charleston - Gassaway - Grafton', R38, '35 W a 9.25 .46 f.49 f.51 10.05 f.11 f.15 f.17 f.25 f.27 f.34 f.39 f.45 f.47 .53 f11.17 .27 f.32 .39 f.55 12.01 f.13 .20 f.22 .38 f.54 1.00 f.03 .09 f.13 .24 f.27 f.30 .45 f.53 2.03 f.10 .14 .20 f.26 .36 .56 3.03 f.09 f.15 f.18 f.24 f.36 f.42 .47 .53 4.06 f.10 .14 f.18 .22 f.28 f.40 .55',
 '36 W a 7.05 f.13 f.24 .32 f.35 .40 f.44 .52 .59 8.06 f.11 f.16 f.29 f.35 f.38 f.44 .50 .58 9.19 f.33 .39 .45 f.49 .58 f10.08 .25 f.34 f.38 .42 f.52 .56 f11.00 .05 f.09 .20 f.26 .30 f.36 .48 f.55 12.10 f.18 .23 f.30 .50 f.55 f.57 f1.02 f.09 f.17 f.22 f.26 f.30 f.33 .48 f.53 f.55 2.00 .35')
R39 = R('0.0 Burnsville Junction|0.2 Burnsville|2.3 Coger|7.1 Rollyson|8.7 Heaters|12.0 Shaversville|12.6 Flatwoods|15.0 Morrison|18.0 Gillespie|20.2 Holly|24.9 Centralia|26.6 Camp Run|28.0 Prestonia|33.5 Erbacon|35.8 Wainville|38.3 Arcola|41.3 Halo|44.5 Cowen|53.1 Camden-on-Gauley|54.1 Allingdale|60.7 Woodbine, W. Va.|62.6 Curtin|66.2 Holcomb|68.5 Fenwick|70.3 Dain|71.7 Richwood')
two(o, 'b39', 'Burnsville Junction - Richwood', 'Richwood - Burnsville Junction', R39, '65 W p 1.10 .13 f.17 f.28 .41 f.50 f.57 f2.03 .11 f.16 .28 f.34 f.38 .58 f3.06 f.15 f.25 .40 4.00 .03 f.17 f.22 f.32 f.37 f.40 .45', '62 W a 7.40 f.45 f.50 f.55 f8.02 f.07 .21 .26 .48 f.54 f9.04 f.12 .22 f.38 f.44 .50 f10.02 .07 f.15 .23 f.26 .35 f.39 f.49 11.02 .05')
save('t35_t37_t38_t39.txt', ['Tables 35 (Cumberland - Parkersburg), 37 (Buckhannon - Pickens), 38 (Grafton - Charleston), 39 (Burnsville Junction - Richwood).',
 '75, 1, 3 and 76, 2, 4 have no time at Cumberland (Tables 3 and 35 alike). 23 ends and 24 / 30 begin at Parkersburg. The Fairmont rows are a limousine to Grafton and Clarksburg.',
 'Table 38\'s 35 / 36 are not the Pittsburgh - Cincinnati 35 / 36 of Table 14; Table 39\'s 65 not Table 15\'s. 65 leaves Burnsville Junction 1.10, 36 having come in at 12.38.', 'Signs a, b, t, z: conditional stops.'], o)
# ---------------------------------------------------------------- Tables 42, 43, 44, 45, 47, 48
o = []
R42 = R("0.0 Parkersburg (6th Street)|1.3 Belpre|2.7 Rockland|5.7 Porterfield|8.4 Little Hocking|11.8 Torch Hill|13.9 Coolville|18.0 Frost's|21.3 Beebe|23.5 Stewart|25.6 Guysville|29.8 Canaanville|37.0 Athens|38.5 Grosvenor|41.4 Luhrig|44.0 New Marshfield|46.8 Mineral|48.9 Inghams|50.4 Moonville|52.0 Hope|55.7 Zaleski|58.9 Red Diamond|63.3 Dundas|67.7 Hamden|73.3 Richland|75.0 Byers|82.9 West Junction|85.4 Vigo|90.0 Schooleys|97.3 Chillicothe ar|97.3 Chillicothe lv|104.0 Anderson, Ohio|107.5 Musselman|110.2 Roxabel|114.6 Harpers|118.5 Lyndon|121.2 Greenfield|127.8 East Monroe|130.0 Leesburg|133.2 Highland|138.7 New Vienna|142.4 Farmers|145.1 Martinsville|150.3 Midland City|154.8 Blanchester|161.4 Pleasant Plain|164.1 Cozaddale|165.9 Hills|170.4 Loveland|181.8 Madisonville|183.4 Oakley|188.6 Winton Place|193.2 Cincinnati")
tab(o, 'b42', 'Parkersburg - Cincinnati', 'Cincinnati - Parkersburg', R42, """11 D p Parkersburg 5.50, Athens 6.36, Hamden 7.15, Chillicothe .58/8.05, Greenfield .52, Blanchester f9.37, Oakley 10.18, Winton .27, Cincinnati .40
75 D p Parkersburg 3.45, Athens 4.27, Chillicothe 5.32/.35, Oakley 7.07, Winton .16, Cincinnati .30
3 D a Parkersburg 6.00, Athens .42, Hamden 7.16, Chillicothe .55/8.00, Greenfield .30, Blanchester d9.06, Oakley .44, Winton .53, Cincinnati 10.05
1 D a Parkersburg 3.15, Athens .59, Chillicothe 5.07/.12, Oakley 6.51, Winton 7.01, Cincinnati .15""", """76 D a Cincinnati 8.45, Winton .55, Oakley 9.04, Chillicothe 10.32/.35, Athens 11.41, Parkersburg 12.28
12 D a Cincinnati 9.05, Winton .15, Oakley .27, Loveland .48, Blanchester 10.18, Midland .30, New Vienna .48, Leesburg 11.00, Greenfield .18, Chillicothe .48/.55, Hamden 12.36, Athens 1.19, Parkersburg 2.08
2 D p Cincinnati 6.20, Winton .29, Oakley .40, Greenfield f7.50, Chillicothe 8.18/.25, Hamden f.59, Athens 9.32, Parkersburg 10.21
4 D p Cincinnati 9.25, Winton .35, Oakley .45, Blanchester d10.22, Greenfield .55, Chillicothe 11.28/.33, Athens 12.46, Parkersburg 1.36""")
R43 = [x for x in R42 if x[0] <= 67.7] + R("67.7 Hamden lv|70.8 Wellston|73.8 Roads|79.7 Jackson|84.4 Keystone, Ohio|86.0 Camba|87.8 Banner|89.5 Clay, Ohio|92.6 Oak Hill|95.7 Black Fork Junction|97.2 Roman|99.2 Fire Brick|99.8 Eifort|101.8 Hale's Creek|102.9 Bloom Junction|103.3 Bloom|105.1 South Webster|107.9 Scioto Furnace|110.0 Gepharts|114.2 Slocums|117.1 Sciotoville|120.0 New Boston|122.8 Portsmouth (Waller Street)|123.6 Portsmouth (Market Street)")
R43[23] = (67.7, 'Hamden ar')
two(o, 'b43', 'Parkersburg - Hamden - Portsmouth', 'Portsmouth - Hamden - Parkersburg', R43, "43 W p 2.20 .25 f.28 .34 .39 .46 f.50 .58 f3.05 .10 .15 f.23 .36 f.39 f.45 .52 .59 f4.03 f.06 f.09 .19 f.25 .33 .43 5.05 .13 f.22 .41 f.50 f.53 f.57 f6.00 .07 .13 f.16 .20 .21 f.25 f.28 f.29 .33 .40 f.46 f.54 f7.00 f.08 f.16 .25",
 "44 W a 7.30 f.35 f.42 f.49 f.55 f8.03 .08 .16 f.19 f.21 f.24 .28 .30 f.34 .37 .44 f.50 f.53 f.58 f9.01 .13 f.27 .40 .50 .54 10.05 f.13 .20 f.28 f.32 f.35 .41 .46 f.50 f.56 11.06 f.19 .26 .32 f.37 .44 f.51 .56 12.12 .20 .25 .35 .45")
R44 = R("0.0 Zanesville|1.9 Fair Oaks|7.1 Sealover|9.3 Philo|13.7 Merriam|15.3 Stone, Ohio|18.0 Durant|19.2 Eagleport|23.6 Oil Spring|26.6 Malta (McConnelsville)|33.2 Hooksburg|36.1 Stockport|39.4 Roxbury, Ohio|43.4 Swift|45.6 Beckett|46.8 Relief|51.5 Waterford|56.3 Equity|61.0 Lowell|64.4 Rainbow|73.8 West Marietta|74.5 Marietta ar|74.5 Marietta lv|75.2 West Marietta|79.4 Moore's Junction|81.6 Gravel Bank|83.3 Constitution|84.9 Briggs|88.4 Belpre|89.7 Parkersburg (6th Street)")
two(o, 'b44', 'Zanesville - Marietta - Parkersburg', 'Parkersburg - Marietta - Zanesville', R44, '56 W a 8.05 f.12 - .27 .37 f.40 f.45 f.48 f.55 9.05 f.20 .26 f.34 f.42 f.46 f.49 .57 f10.07 .17 f.25 .42 .52 .52 f.56 f11.01 f.05 f.10 f.15 .30 .35', '55 W p 4.00 .05 f.11 f.14 f.19 f.24 .28 .42 .42 .47 f5.08 .15 f.25 .35 f.45 f.49 f.54 6.04 .10 f.15 .30 f.37 f.47 f.50 f.55 7.00 .10 - .26 .40')
tab(o, 'b45', 'North Vernon - Louisville', 'Louisville - North Vernon', R('0.0 North Vernon|6.7 Lovett|10.3 Commiskey|12.5 Paris|14.9 Deputy|20.1 Blocher|25.1 Lexington, Ind.|28.6 Nabb|30.1 Marysville, Ind.|33.4 Otisco|40.3 Charlestown|46.6 Watson|54.0 New Albany|57.6 Louisville'),
 """59 D a North Vernon 5.55, Commiskey f6.09, Paris f.13, Deputy f.18, Lexington f.31, Nabb f.36, Marysville f.40, Charlestown f.57, New Albany 7.25, Louisville .40
57 D a North Vernon 8.27, Charlestown f9.20, New Albany .50, Louisville 10.05
51 D a North Vernon 11.02, Charlestown .49, New Albany 12.09, Louisville .20
55 D p North Vernon 3.30, Charlestown f4.16, New Albany .35, Louisville .45
63 D p North Vernon 7.24, New Albany 8.35, Louisville .50""", """54 D a Louisville 8.15, New Albany .25, Charlestown f.40, North Vernon 9.26
50 D p Louisville 1.40, New Albany .50, Charlestown 2.07, North Vernon .55
52 D p Louisville 5.15, New Albany .25, Charlestown .40, North Vernon 6.24
58 D p Louisville 7.00, New Albany .10, North Vernon 8.14
56 D p Louisville 11.35, New Albany .45, Charlestown f.59, North Vernon 12.47""", 'C')
R47 = R("0.0 Cincinnati|0.7 Storrs|9.6 Delhi, Ohio|11.0 Fern Bank|12.2 Addyston|14.2 North Bend|17.4 Finney|18.2 Columbia Park|21.2 Lawrenceburg|24.9 Aurora, Ind.|26.4 Cochran|33.0 Dillsboro|36.5 Cold Springs|39.2 Moore's Hill|41.7 Milan, Ind.|44.3 Pierceville|46.5 Delaware, Ind.|50.6 Osgood|54.2 Dabney|57.2 Holton|61.2 Nebraska|64.7 Butlerville|67.5 Oakdale|71.3 North Vernon ar|71.3 North Vernon lv|77.9 Hayden|80.8 Fleming|86.3 Seymour|96.9 Brownstown|100.0 Vallonia|104.5 Medora|109.1 Sparksville|112.1 Fort Ritner|116.8 Tunnelton, Ind.|120.0 Rivervale|125.5 Mitchell|131.0 Georgia|137.1 Huron|140.5 Willow Valley|146.1 Shoals|154.6 Loogootee|159.1 Cannelburg|161.6 Montgomery|168.7 Washington, Ind.|175.8 Wheatland|182.3 Fritchton|187.6 Vincennes|197.5 Lawrenceville|201.5 Bridgeport, Ill.|207.3 Sumner|213.1 Claremont|219.3 Olney|227.1 Noble|234.2 Clay City|241.6 Flora|246.1 Kenner's|250.0 Xenia, Ill.|253.6 Greendale|258.4 Iuka|262.2 Bannister|266.8 Salem|272.6 Odin|276.3 Sandoval|280.3 Shattuc|285.6 Huey|289.8 Carlyle|293.4 Beckemeyer|298.5 Breese|302.7 Aviston|306.9 Trenton|310.6 Summerfield|313.5 Lebanon|319.3 O'Fallon|322.6 Furman|327.1 Caseyville|334.8 East St. Louis|338.1 St. Louis")
tab(o, 'b47', 'Cincinnati - St. Louis', 'St. Louis - Cincinnati', R47, """63 D p Cincinnati 6.30, Lawrenceburg f6.02, Aurora f.08, Milan f.33, Osgood f.53, North Vernon 7.19
61 W p Cincinnati 5.30, Delhi f.52, Fern f.54, Addyston f.56, North Bend f6.00, Finney f.04, Columbia f.05, Lawrenceburg 5.15, Aurora .25, Dillsboro .37, Cold f.42, Moore .47, Milan .53, Pierceville f.56, Delaware f.59, Osgood 6.05, Dabney f.10, Holton .14, Nebraska .19, Butlerville .24, Oakdale f.35, North Vernon .42/.52, Hayden f7.00, Fleming f.04, Seymour .09, Brownstown .23, Vallonia .29, Medora .37, Sparksville .45, Fort .50, Tunnelton f.57, Rivervale f8.03, Mitchell .20, Georgia f.28, Huron .36, Willow f.42, Shoals .52, Loogootee 9.10, Cannelburg .16, Montgomery .20, Washington .35
51 D a Cincinnati 10.25, Lawrenceburg f9.56, North Vernon 10.55
3 D a Cincinnati 10.20, Lawrenceburg z9.51, North Vernon 10.49/.54, Seymour 11.08, Mitchell .59, Washington 12.47, Vincennes 1.16, Lawrenceville t.27, Olney t.49, Flora t2.13, Salem t.44, East 3.55, St. Louis 4.15
57 D a Cincinnati 7.35, Lawrenceburg 7.10, Aurora .17, Milan f.44, Osgood f.56, North Vernon 8.21
1 D a Cincinnati 7.30, Lawrenceburg z7.01, North Vernon .59/8.02, Seymour y.16, Mitchell 9.00, Washington .47, Vincennes 10.11, East c12.40, St. Louis 1.00
11 D a Cincinnati 12.10, Lawrenceburg f11.43, Aurora f.51, North Vernon 12.49/1.07, Seymour .26, Mitchell 2.22, Washington 3.18, Vincennes 4.05, Lawrenceville f.18, Olney f.44, Flora 5.15, Salem v.47, Odin v.55, Carlyle v6.15, East 7.19, St. Louis .40""", """54 D a North Vernon 9.32, Osgood f.59, Milan f10.11, Aurora .35, Lawrenceburg .43, Cincinnati 12.20
62 W a Washington 8.10, Montgomery f.20, Cannelburg .24, Loogootee .31, Shoals .44, Willow f.50, Huron f.54, Georgia f9.06, Mitchell .18, Rivervale f.26, Tunnelton f.30, Fort f.35, Sparksville f.40, Medora .46, Vallonia f.52, Brownstown .58, Seymour 10.20, Fleming f.27, Hayden f.32, North Vernon 11.00/.10, Oakdale f.17, Butlerville f.22, Nebraska f.26, Holton f.31, Dabney f.34, Osgood .42, Delaware f.47, Pierceville .51, Milan 12.00, Moore f.05, Cold f.11, Dillsboro .17, Cochran f.27, Aurora .32, Lawrenceburg .45, Columbia f1.51, Finney f.53, North Bend f.59, Addyston f2.03, Fern f.05, Delhi f.08, Cincinnati .30
2 D a St. Louis 9.55, East 10.08, Salem e11.20, Flora e.44, Olney e12.06, Lawrenceville e.28, Vincennes .44, Washington 1.10, Mitchell 2.00, Seymour .51, North Vernon 3.08/.18, Lawrenceburg n4.24, Cincinnati 6.00
4 D p St. Louis 12.45, East .58, Salem 2.15, Flora .44, Olney x3.06, Lawrenceville x.30, Vincennes .49, Washington 4.15, Mitchell 5.06, Seymour .58, North Vernon 6.15/.20, Lawrenceburg n7.24, Cincinnati 9.00
52 D p North Vernon 6.29, Lawrenceburg f7.33, Cincinnati 9.10
58 D p North Vernon 8.20, Osgood z.44, Milan f.54, Aurora f9.17, Lawrenceburg .23, Cincinnati 11.00
30 D p St. Louis 9.30, East .47, Carlyle 10.42, Odin 11.05, Salem .20, Flora 12.10, Olney .40, Lawrenceville 1.12, Vincennes .40, Washington 2.15, Mitchell 3.15, Seymour 4.05, North Vernon .23/.35, Cincinnati 8.25
12 D p St. Louis 11.20, East .34, Vincennes 1.58, Washington 2.37, Mitchell 3.36, Seymour b4.28, North Vernon .47/.53, Aurora 5.55, Lawrenceburg 6.02, Cincinnati 7.50""", 'Lawrenceburg')
R48 = R('0.0 Grafton|6.1 Coffman|9.5 Hammond, W. Va.|11.1 Powell|14.4 Colfax|18.6 Kingmont|22.1 Fairmont|27.4 Barrackville|32.8 Farmington|36.6 Rachel|40.0 Mannington|44.3 Metz|47.3 Glover Gap|51.8 Burton|53.9 Hundred|58.0 Littleton|64.3 Denver, W. Va.|66.4 Woodruff|71.8 Cameron|73.8 Loudenville|76.4 Glen Easton|82.0 Roseby Rock|85.0 Grave Creek|88.8 Moundsville|95.4 Benwood Junction|99.8 Wheeling')
two(o, 'b48', 'Grafton - Wheeling', 'Wheeling - Grafton', R48, """65 W p 3.05 f.14 f.19 - f.27 f.34 .50
69 D a 6.30 f.39 f.44 f.46 f.53 f7.00 .20
43 D a -6 7.35 f.46 .56 f8.04 .11 f.17 f.25 .34 .38 .44 f.57 f9.03 .26 f.31 f.38 f.46 f.51 10.10 .29 .40""", """66 W p -19 12.55 f1.04 f.11 f.18 f.20 f.25 .40
44 D p 7.00 .11 .30 f.37 f.41 f.50 f.54 8.00 f.11 - f.27 f.35 -3 9.00 - f.12 - 10.00
70 D p -19 10.00 f.07 -4 .40""")
save('t42_t48.txt', ['Tables 42 (Parkersburg - Cincinnati), 43 (Hamden - Portsmouth), 44 (Zanesville - Parkersburg), 45 (Louisville - North Vernon), 47 (Cincinnati - St. Louis; CENTRAL TIME from Lawrenceburg; Table 45 all Central), 48 (Grafton - Wheeling).',
 '35, 33 and 38, 36 between Midland City and Cincinnati are Table 14\'s trains; Table 42 adds 35 at Pleasant Plain 6.43 and Cozaddale 6.50, 38 at Cozaddale 2.48 and Pleasant Plain 2.53, daily except Sunday (not entered).',
 'Headed Motor: 43 and 44 (Tables 42, 43); 55 and 56 of Table 44 (motor train sign). They are not the 43 / 44 of Table 48 (69-43 and 70-44, Grafton - Wheeling, with 69 / 70 of Table 15 to Fairmont) nor the 55 / 56 of Tables 7 and 45.',
 'Through at North Vernon: 63, 51, 57 Cincinnati - Louisville; 54, 52, 58 Louisville - Cincinnati; 59 (from 11), 55 (from 2), 50 (to 2) and 56 (to 12) connect. St. Louis - Louisville and Louisville - St. Louis passengers change there. Miles on Table 45 counted from North Vernon; beyond Marietta (Table 44) with the run in and out counted.',
 '62 waits 28 minutes Hayden - North Vernon (10.32 - 11.00). 1 at Vincennes 10.11 from Washington 9.47. The French Lick rows are motor coaches.', 'Signs: conditional stops.'], o)
# ---------------------------------------------------------------- Tables 50, 51, 54, 55, 58
o = []
R50 = R('0.0 Cincinnati|4.6 Winton Place|6.4 Ivorydale|7.3 Elmwood Place|9.4 Hartwell|10.6 Wyoming, Ohio|13.8 Glendale|18.0 Stockton|22.8 Lindenwald|24.3 Hamilton|28.9 Overpeck|32.6 Trenton, Ohio|36.4 Middletown, Ohio|40.8 Poast Town|42.8 Carlisle|47.7 Miamisburg|58.0 Dayton ar|58.0 Dayton lv|66.8 Vandalia|72.8 Tipp City|78.0 Troy|86.1 Piqua|91.3 Kirkwood|96.6 Sidney|101.8 Swanders|104.3 Anna|109.2 Botkins|116.5 Wapakoneta|122.7 Cridersville|129.4 Lima|135.5 Cairo, Ohio|141.7 Columbus Grove|148.7 Ottawa|155.5 Leipsic Junction|159.5 Belmore|163.7 Deshler ar|163.7 Deshler lv|169.8 Custar|171.1 Milton|174.6 Weston|180.4 Tontogany|184.0 Haskins|188.6 Roachton|191.8 Perrysburg|200.5 Toledo|224.3 Monroe|258.1 Detroit (Michigan Central Station)')
tab(o, 'b50', 'Cincinnati - Toledo - Detroit', 'Detroit - Toledo - Cincinnati', R50, """58 D p Cincinnati 11.45, Winton .56, Hamilton 12.35, Dayton 1.15/.25, Troy .56, Piqua 2.13, Sidney .30, Wapakoneta 3.00, Lima .25, Deshler 4.15/.40, Toledo s5.30, Detroit 7.20
54 D p Cincinnati 12.50, Winton 1.00, Hamilton .35, Middletown v.48, Dayton 2.12/.15, Troy .45, Piqua .57, Sidney 3.15, Wapakoneta .43, Lima 4.05, Deshler .45/.45, Toledo s5.40, Detroit 7.10
56 W a Cincinnati 8.25, Winton .35, Glendale .58, Hamilton 9.20, Overpeck f.27, Trenton .31, Middletown .37, Carlisle f.45, Miamisburg .54, Dayton 10.10/.20, Vandalia .34, Tipp .44, Troy .51, Piqua 11.07, Kirkwood f.20, Sidney .29, Anna f.40, Botkins f.47, Wapakoneta 12.01, Cridersville f.10, Lima .35, Cairo f.45, Columbus 1.00, Ottawa .12, Leipsic .25, Belmore f.30, Deshler 2.00/.00, Custar f.08, Milton f.11, Weston f.17, Tontogany f.25, Haskins f.31, Perrysburg .44, Toledo 3.05""", """57 D p Detroit 11.55, Toledo y1.30, Deshler 2.25/.25, Lima 3.15, Wapakoneta b.36, Sidney b4.04, Piqua b.20, Troy .40, Dayton 5.13/.18, Hamilton 6.05, Winton .47, Cincinnati 7.00
55 W a Toledo 7.30, Perrysburg .50, Haskins f8.01, Tontogany f.06, Weston f.14, Milton f.19, Custar f.23, Deshler .45/.45, Belmore f.52, Leipsic 9.00, Ottawa .13, Columbus .24, Cairo f.33, Lima .55, Cridersville f10.06, Wapakoneta .17, Botkins f.29, Anna .36, Sidney .50, Kirkwood f.58, Piqua 11.07, Troy .24, Tipp .32, Vandalia f.45, Dayton 12.05/.20, Miamisburg .36, Carlisle f.42, Middletown .53, Trenton .59, Overpeck f1.03, Hamilton .20, Glendale .36, Winton 2.05, Cincinnati .15
53 D p Detroit 2.45, Toledo y4.12, Deshler 5.00/.00, Lima .45, Wapakoneta 6.03, Sidney .31, Piqua .44, Troy 7.00, Dayton .30/.35, Middletown j8.00, Hamilton .18, Winton .53, Cincinnati 9.05""")
R51 = R('0.0 Flora|6.9 Rinard|11.1 Cisne|16.3 Geff|21.1 Fairfield|24.0 Hubbard|27.7 Barn Hill|30.5 Mill Shoals|35.3 Springer|40.9 Enfield|45.6 Sacramento|49.1 Norris City|52.3 Roland|55.9 Omaha, Ill.|62.6 Ridgway, Ill.|65.7 Bartley|68.2 Junction|72.1 New Shawneetown|74.0 Shawneetown')
q = []
two(q, 'b51', 'Flora - Shawneetown', 'Shawneetown - Flora', R51, '42 W a 7.00 .22 .33 .44 .58 f8.04 .11 .18 .29 .40 f.48 .58 f9.04 .12 .25 f.30 .35 .41 10.00', '43 W a 11.10 .17 .23 f.27 .34 .45 f.50 .58 f12.04 .13 .23 .33 - f.45 .56 1.06 .18 .28 .50')
R55 = R('0.0 Beardstown|5.1 Bluff Springs|9.6 Cass|13.0 Virginia|16.3 Burlingame|18.6 Philadelphia, Ill.|22.6 Gurney|25.2 Ashland|29.8 Pleasant Plains|33.7 Richland, Ill.|37.0 Farmingdale|40.5 Bradfordton|45.8 Springfield, Ill.|53.3 Rochester, Ill.|57.6 Berry|59.2 Breckenridge|63.4 Edinburg|67.1 Sharpsburg|72.4 Taylorville|76.7 Velma|79.9 Owaneco|82.7 Millersville|88.5 Pana|95.1 Tower Hill|100.6 Lakewood|106.2 Cowden|109.4 Holliday|112.2 Beecher City|115.5 Moccasin|121.5 Altamont|127.1 Gilmore|132.6 Edgewood|139.1 Iola|143.0 Riffle|146.9 Louis|154.1 Flora')
two(q, 'b55', 'Beardstown - Flora', 'Flora - Beardstown', R55, '40 W p 3.15 .25 f.34 .41 f.47 .53 f4.00 .06 .15 f.20 f.26 f.32 .55 5.14 f.21 f.24 .33 .39 .49 f.56 6.02 f.07 .22 .32 .42 .55 f7.00 .06 f.12 .30 f.38 .50 8.00 f.07 .17 .35', '41 W a 5.30 .44 f.51 .59 6.13 f.21 .35 f.46 .53 .59 7.00 .19 .29 .47 f.56 8.02 f.08 .20 .28 .35 f.43 f.46 .55 9.25 .36 f.41 f.48 .55 10.05 f.10 .17 f.21 .33 f.40 .49 11.10')
R58 = R('0.0 Indianapolis|15.4 Tilden|26.8 North Salem|29.7 Barnard|35.2 Roachdale|40.2 Raccoon|44.0 Russellville|47.8 Milligan|51.9 Guion|56.3 Marshall, Ind.|59.8 Bloomingdale|67.3 Montezuma|68.1 Hillsdale|74.6 Dana|80.3 Scotland|84.4 Chrisman|91.3 Metcalf|94.7 Hume|97.5 McCown|100.8 Newman|105.6 Murdock|110.4 Camargo|116.8 Tuscola|120.4 Ficklin|124.2 Garrett, Ill.|126.1 Atwood|129.7 Pierson|133.1 Hammond, Ill.|135.1 Burrowsville|137.0 Lintner|139.7 La Place|143.7 Casner|146.4 Long Creek|152.7 Decatur')
two(q, 'b58', 'Indianapolis - Decatur', 'Decatur - Indianapolis', R58, '48 W p 5.20 f.45 f6.01 - .12 f.21 f.29 f.34 - .45 .50 7.01 .10 .20 f.28 .35 f.45 .52 - 8.02 f.10 f.18 .25 - f.40 .46 f.55 f9.02 -2 f.12 -2 .35', '49 W a 7.30 -2 f.49 -2 f8.00 f.05 .10 f.14 - .27 f.36 f.43 .52 - 9.03 f.09 .21 f.28 .37 f.45 .46 10.04 .10 - f.22 f.28 f.36 .46 - f.59 f11.16 .45')
o += [l.replace('@section A E', '@section A C') for l in q]
R54 = R('24.3 Hamilton|38.4 Oxford, Ohio|43.8 College Corner|47.0 Cottage Grove|51.9 Liberty|58.1 Brownsville, Ind.|61.8 Lyonsville|66.2 Connersville|76.1 Glenwood, Ind.|83.9 Rushville|91.0 Arlington, Ind.|95.1 Gwynneville|97.9 Morristown|102.5 Fountaintown|104.9 Reedville|108.6 New Palestine|123.4 Indianapolis')
tab(o, 'b54', 'Hamilton - Indianapolis', 'Indianapolis - Hamilton', R54, '48 W a Hamilton 9.30, Oxford .56, College f9.04, Liberty .15, Connersville .36, Glenwood f.50, Rushville 10.00, Arlington f.08, Morristown f.16, New f.28, Indianapolis .50', '49 W p Indianapolis 4.30, New f.50, Morristown f5.01, Arlington f.08, Rushville .18, Glenwood f.26, Connersville .44, Liberty 6.05, College f.18, Oxford 7.29, Hamilton .55', 'College')
save('t50_t58.txt', ['Tables 50 (Cincinnati - Toledo - Detroit), 51 (Flora - Shawneetown), 54 (Hamilton - Indianapolis), 55 (Beardstown - Flora), 58 (Indianapolis - Decatur). 51, 55, 58 in CENTRAL TIME, 54 from College Corner.',
 'Louisville - Detroit through: 58 and 54 (Tables 45 and 47 to Cincinnati), 57 southward goes on as 57 at 7.35 a.m. 56 goes on from the St. Louis 12 at Cincinnati. Toledo - Detroit over the Michigan Central.',
 '56-48: the coach for Indianapolis changes at Hamilton to 48; 49 connects there with 53. Swanders: flag stop without times.', 'Motor trains (so printed): 42, 43 (Table 51), 48, 49 (54, 58), 40, 41 (55). The three stretches meet: 48 and 49 run Hamilton - Indianapolis - Decatur with a wait.',
 'Not entered: Table 52 (New York - Louisville - New Orleans, a summary with the Illinois Central). Freight only: 56, 57, 59, 65.'], o)
