import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Chicago*
3 Western Avenue
23 Deerfield
32 Rondout
36 Libertyville
41 Gray's Lake
44 Round Lake
46 Long Lake
48 Ingleside
50 Fox Lake*
54 Spring Grove
56 Solon Mills
68 Zenda
74 Walworth*
82 Bardwell
89 Avalon
99 Janesville*
107 Milton Junction
115 Edgerton
124 Stoughton
127 Lake Kegonsa
133 McFarland
134 Lake Waubesa
140 Madison*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i <= 11 else ('Wis.', 'WI'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 16, April 25, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
def up(s): return full(','.join(reversed(s.split(','))))   # given in running order (from the far end), stations top-down reversed
D = [('147','daily','p','10.40,10.48,11.32,f11.45,11.53,12.01,12.06,12.10,12.15,12.20'),
 ('151','daily','p','8.20,8.28,9.12,-,9.30,9.38,9.43,9.48,9.53,10.00'),
 ('131','ex Sun','p','5.45,5.53,6.37,6.50,6.55,7.03,7.12,7.20,7.26,7.32'),
 ('141','ex Sun','p','4.42,4.50,5.24,-,5.41,5.48,5.54,f6.00,6.06,6.12'),
 ('139','ex Sun','p','4.15,4.23,4.59,o5.12,5.18,5.26,5.32,5.37,5.44,5.53'),
 ('143','ex Sat Sun','p','3.48,3.56,-,-,-,-,4.42,-,-,4.50,f4.55,f4.58,f5.12,5.23'),
 ('159','Sat','p','3.00,3.08,-,-,3.45,3.53,3.59,4.04,4.11,4.17,f4.22,f4.25,f4.39,4.50'),
 ('137','ex Sun','p','2.05,2.13,3.02,3.15,3.21,3.29,3.35,3.41,3.48,3.55'),
 ('145','daily','a','11.15,11.23,12.08,f12.20,12.26,12.33,12.38,12.42,12.48,12.58'),
 ('135','ex Sun','a','6.20,6.28,7.28,7.43,7.59,8.10,8.18,f8.24,8.33,8.45')]
T = [train(ST, 'No' + n, n, 'down', d, h, '', full(s), SRC) for n, d, h, s in D]
T += [train(ST, 'No113', '113', 'down', 'Sun', 'p', '', seq(9, '12.58,1.04,f1.08,f1.29,1.40'), SRC, links='same 145 at Fox Lake (column 145-113)'),
 train(ST, 'No3', '3', 'down', 'daily', 'p', 'The Marquette', {0:'10.30',13:'11.56',16:'ar 12.28 / lv 12.32',18:'u12.53',19:'a1.04',23:'1.24'}, SRC, links='same 3 at Madison (Table 13)'),
 train(ST, 'No11', '11', 'down', 'daily', 'p', 'The Sioux', {0:'6.45',13:'8.11',16:'ar 8.45 / lv 8.49',17:'f9.01',18:'9.13',19:'9.28',21:'u9.38',23:'9.49'}, SRC, links='joined by 23 (from Milwaukee, Table 13) at Janesville; same 11 at Madison (Table 13)'),
 train(ST, 'No117', '117', 'down', 'daily', 'a', 'The Varsity', {0:'9.20',9:'10.20',13:'10.50',14:'g11.00',15:'f11.10',16:'ar 11.25 / lv 11.29',18:'11.51',19:'12.04',23:'12.25'}, SRC, links='has section 117 to Mineral Point at Janesville (Table 19, column 117-21)'),
 train(ST, 'No33', '33', 'down', 'daily', 'a', '', {16:'8.20',17:'8.40',18:'8.51',19:'9.04',20:'f9.08',21:'9.16',23:'9.30'}, SRC, kind='motor'),
 train(ST, 'No130', '130', 'up', 'ex Sun', 'a', '', up('4.17,4.20,f4.24,4.28,4.32,4.39,f4.46,4.55,5.32,5.42'), SRC),
 train(ST, 'No134', '134', 'up', 'ex Sun', 'a', '', up('5.30,5.34,5.40,-,5.51,-,o6.04,-,6.55,7.05'), SRC),
 train(ST, 'No136', '136', 'up', 'ex Sun', 'a', '', up('5.48,-,-,5.57,-,6.10,-,6.24,7.04,7.14'), SRC),
 train(ST, 'No138', '138', 'up', 'ex Sun', 'a', '', up('6.15,6.19,6.22,-,6.30,6.38,-,-,7.28,7.38'), SRC),
 train(ST, 'No146', '146', 'up', 'ex Sun', 'a', '', up('6.05,f6.14,f6.28,f6.32,6.37,-,-,6.45,-,-,-,7.11,7.35,7.45'), SRC),
 train(ST, 'No140', '140', 'up', 'ex Sun', 'a', '', up('7.02,7.05,7.11,7.16,7.22,7.30,f7.35,7.46,8.30,8.40'), SRC),
 train(ST, 'No152', '152', 'up', 'ex Sat Sun', 'p', '', up('1.45,1.49,1.54,1.58,2.03,2.12,f2.18,2.30,3.20,3.30'), SRC),
 train(ST, 'No156', '156', 'up', 'Sun', 'p', '', {13:'7.00',12:'f7.10',11:'f7.24',10:'7.28',9:'7.42'}, SRC, links='same 158 at Fox Lake (column 156-158)'),
 train(ST, 'No158', '158', 'up', 'daily', 'p', '', up('7.42,-,7.50,7.55,8.00,8.05,8.15,8.16,8.27,9.10,9.20'.replace('7.42,-,','7.42,')), SRC, links='same 156 at Fox Lake (Sundays)'),
 train(ST, 'No22', '22', 'up', 'daily', 'a', 'The Sioux', {23:'5.26',19:'5.49',18:'6.02',16:'ar 6.31 / lv 6.36',13:'7.09',9:'e7.42',2:'t8.14',1:'8.40',0:'8.50'}, SRC, links='from Marquette (Table 13)'),
 train(ST, 'No20', '20', 'up', 'daily', 'a', 'The Varsity', {23:'8.00',21:'v8.08',19:'8.17',18:'8.30',17:'f8.40',16:'ar 8.53 / lv 8.55',13:'9.23',9:'9.54',0:'10.50'}, SRC, links='connection to 20 (Janesville *9.05 - Milwaukee, Table 13)'),
 train(ST, 'No118', '118', 'up', 'daily', 'p', 'The Marquette', {23:'4.55',19:'5.15',18:'5.29',16:'ar 5.53 / lv 5.57',13:'6.26',9:'6.55',0:'7.50'}, SRC, links='from Marquette (Table 13); has section 118 to Milwaukee at Janesville (lv. *5.58, Table 13)'),
 train(ST, 'No26', '26', 'up', 'daily', 'p', '', {23:'5.25',21:'5.37',19:'5.49',18:'6.00',17:'6.11',16:'6.30'}, SRC, kind='motor'),
]
XD = [('7.53','8.53','Sun'),('12.13','2.00','Sat'),('3.51','5.06','ex Sat Sun'),('4.17','5.55','Sun')]
XU = [('4.40','6.21','ex Sun','a'),('5.35','7.05','Sun','a'),('10.35','12.15','daily','a'),('2.05','3.35','Sun','p'),('2.05','3.50','Sat','p'),('4.20','6.00','Sun','p')]
for k, (a, b, d) in enumerate(XD):
    T.append(train(ST, f'Add{k+1}', 'additional', 'down', d, 'a' if k == 0 else 'p', '', {0:a, 9:b}, SRC, extra=' (an additional train printed under the table, no number)'))
for k, (a, b, d, h) in enumerate(XU):
    T.append(train(ST, f'AddU{k+1}', 'additional', 'up', d, h, '', {9:a, 0:b}, SRC, extra=' (an additional train printed under the table, no number)'))
head = ['Milwaukee Road, Table 16, Chicago - Fox Lake - Walworth - Janesville - Madison (Official Guide, May 1948, page 990; table dated April 25, 1948; Brendan\'s image, 30 Nov 2026;',
 'scan in the private repo, scans/og1948_milw/milw_t016.png; the page gutter hides the left edge of column 137 and the first time of the additional trains). CENTRAL TIME.',
 'Miles from Chicago. NOT BUILT YET.',
 'Days from the sign by the first time (legend, page 990): * daily; dagger daily except Sunday; b daily except Saturday and Sunday (Nos. 143, 152); k Saturday only (No. 159);',
 'section sign Sunday only. No. 137: the day sign is hidden by the gutter: entered dagger (daily except Sunday) as a GUESS, to confirm with Brendan.',
 'Column 145-113: No. 145 *11.15 a.m. Chicago - Fox Lake *12.58 p.m. daily; No. 113 on to Walworth Sundays only (section sign Spring Grove 1.04, Walworth 1.40). Column 156-158:',
 'No. 156 Walworth section sign 7.00 - Fox Lake (Sundays); No. 158 Fox Lake *7.42 - Chicago 9.20 p.m. daily. Column 135 / 33: No. 135 dagger Chicago 6.20 - Fox Lake 8.45 a.m.; No. 33',
 'motor (Psi) Janesville *8.20 - Madison 9.30 a.m. Column 152 / 26: No. 152 b Fox Lake 1.45 - Chicago 3.30 p.m.; No. 26 motor Madison *5.25 - Janesville 6.30 p.m.',
 'Additional Trains (printed under the table, no numbers, Chicago and Fox Lake times only): leave Chicago section sign 7.53 a.m. (the hour is hidden by the gutter; 7.53 is',
 'Brendan\'s reading), k 12.13, b 3.51, section sign 4.17 p.m., arrive Fox Lake 8.53 a.m., 2.00, 5.06, 5.55 p.m.; leave Fox Lake dagger 4.40, section 5.35, * 10.35 a.m., section',
 '2.05, k 2.05, section 4.20 p.m., arrive Chicago 6.21, 7.05 a.m., 12.15, 3.35, 3.50, 6.00 p.m. Entered as two-stop trips (Add1-4, AddU1-6); intermediate calls unknown.',
 'Signs kept as printed where a letter: a stops to leave from Chicago or take for Calmar or beyond; e stops Sunday and holidays to take or leave revenue passengers; f; g stops to',
 'take or leave revenue passengers for or from Nos. 21 and 27 (Table 9); o stops on flag to leave or take revenue passengers; t stops to leave revenue passengers from Madison or',
 'beyond; u stops to leave revenue passengers from Chicago and take for west of Marquette; v stops to take revenue passengers for Chicago. Dropped: square (No. 118 Fox Lake',
 '6.55: stops daily except Sunday and holidays), filled square (No. 158 Rondout 8.16: flag stop week-days, regular stop Sunday; as printed, a minute after',
 'Libertyville 8.15, 4 miles away).',
 'Janesville prints arr. / lve. rows: one row.']
write('milw_t016.csv', head, ST, T)
# ---- Table 24 (April 25, 1948) prints the Chicago - Rondout part of these trains with all the intermediate stations: widen the station list and add them.
NEW = ['6 Healy', '8 Grayland', '9 Mayfair', '10 Forest Glen', '11 Edgebrook', '14 Morton Grove', '16 Golf', '18 Glenview', '20 Techny', '21 Northbrook']
ST2 = ST[:2] + [(m, f'{n}, Ill.', 0, 'IL', 'C') for m, n in (x.split(' ', 1) for x in NEW)] + [('24',) + ST[2][1:], ('28', 'West Lake Forest, Ill.', 0, 'IL', 'C')] + ST[3:]
remap = lambda i: i if i < 2 else 12 if i == 2 else i + 11
def ap(v, h):
    out = []; 
    for x in v.split(','):
        out.append(x if x[-1] in 'ap' else x + h)
    return out
OV = {  # col: (half, {new index: time}) from Table 24
 'No137': {2:'2.19p',3:'2.22p',4:'2.24p',5:'2.27p',6:'2.29p',7:'2.35p',8:'2.39p',9:'2.45p',10:'2.50p',11:'2.55p',13:'f3.07p'},
 'No143': {2:'4.03p'}, 'No139': {2:'4.30p',9:'4.44p',11:'4.53p',13:'5.05p'},
 'No141': {2:'4.57p',9:'5.11p',10:'f5.15p',11:'5.20p',13:'u5.30p'},
 'No131': dict(zip([2,3,4,5,6,7,8,9,10,11,13], ap('5.59,6.02,6.04,6.07,6.10,6.16,6.20,6.24,6.29,6.32,6.43', 'p'))),
 'No151': dict(zip([2,3,4,5,6,7,8,9,10,11,13], ap('8.34,8.37,8.39,8.42,8.45,8.51,8.55,8.59,9.04,9.07,u9.18', 'p'))),
 'No147': dict(zip([2,3,4,5,6,7,8,9,10,11,13], ap('10.54,10.57,10.59,11.02,11.05,11.11,f11.15,11.18,11.24,11.27,f11.38', 'p'))),
 'No145': dict(zip([2,3,4,5,6,7,8,9,10,11,13], ap('11.30a,11.34a,11.38a,11.41a,11.44a,11.49a,11.53a,11.56a,11.59a,12.03p,f12.14p', ''))),
 'No135': dict(zip([2,3,4,5,6,7,8,9,10,11,13], ap('6.33,6.36,6.38,6.41,6.46,6.51,6.55,7.07,7.14,7.19,f7.36', 'a'))),
 'No130': dict(zip([14,13,11,10,9,8,7,6,5,4,3,2], ap('4.46,4.50,4.59,5.01,5.05,5.07,5.10,5.14,5.16,5.18,5.21,5.25', 'a'))),
 'No134': dict(zip([13,11,8,5,4,3,2], ap('6.10,6.20,6.26,6.34,6.39,6.43,6.47', 'a'))),
 'No138': {13:'6.49a',9:'7.04a',2:'7.21a'}, 'No146': {2:'7.29a'},
 'No140': dict(zip([14,13,11,10,9,8,7,6,5,4,3,2], ap('7.35,7.40,7.52,7.54,8.00,f8.03,8.07,8.12,8.15,8.18,8.20,8.24', 'a'))),
 'No152': dict(zip([13,11,10,9,8,7,6,5,4,3,2], ap('f2.24,2.37,2.39,2.44,2.47,2.54,3.00,3.04,3.06,3.10,3.14', 'p'))),
}
UPN = {'AddU1': ('132', 'ex Sun', 'a', '4.40', '5.14,5.21,5.28,5.32,5.34,5.39,f5.42,5.46,5.51,5.54,5.58,6.01,6.05,6.11,6.21'),
       'AddU2': ('142', 'Sun', 'a', '5.35', '6.05,6.10,6.15,6.19,f6.21,6.25,6.28,6.32,6.37,6.40,6.43,6.45,6.49,6.55,7.05'),
       'AddU3': ('144', 'daily', 'a', '10.35', '11.08,f11.13,11.19,11.24,11.26,11.31,11.34,11.39,11.44,11.47,11.50,11.53,11.59,12.05p,12.15p'),
       'AddU6': ('154', 'Sun', 'p', '4.20', '4.52,f4.58,5.05,5.10,5.13,5.19,5.22,5.25,5.30,5.33,5.36,5.40,5.43,5.50,6.00')}
DNN = {'Add3': ('155', 'ex Sat Sun', 'p', '3.51,3.59,4.05', '5.06'), 'Add4': ('153', 'Sun', 'p', '4.17,4.25,4.32,4.35,4.37,4.40,4.43,4.49,u4.53,4.56,u5.01,5.04,5.09,u5.14,5.20', '5.55')}
T2 = []
q = lambda d: f'"{d}"' if (' ' in d or ',' in d) else d
for t in T:
    L = [''] * len(ST2)
    for i, c in enumerate(t['cells']):
        if c: L[remap(i)] = c
    col = t['col']
    if col in OV:
        for k, v in OV[col].items(): L[k] = v
    if col in UPN:
        num, d, h, fl, s = UPN[col]; vals = ap(s, h); L = [''] * len(ST2)
        L[remap(9)] = 'lv ' + fl + h
        for k, v in zip(range(14, -1, -1), vals): L[k] = v
        L[0] = 'ar ' + L[0]
        t = dict(t, col='No' + num, num=num, days=q(DSTR[d]), note=f'Milwaukee Road No. {num}, {DAYS[d]}: Fox Lake {fmt(fl + h)} to Chicago {fmt(vals[-1])} ({SRC}; the stops from Table 24, April 25, 1948).')
    if col in DNN:
        num, d, h, s, fx = DNN[col]; vals = ap(s, h); L = [''] * len(ST2)
        for k, v in enumerate(vals): L[k] = v
        L[0] = 'lv ' + L[0]; L[remap(9)] = 'ar ' + fx + h
        t = dict(t, col='No' + num, num=num, days=q(DSTR[d]), note=f'Milwaukee Road No. {num}, {DAYS[d]}: Chicago {fmt(vals[0])} to Fox Lake {fmt(fx + h)} ({SRC}; the stops from Table 24, April 25, 1948).')
    if col == 'Add2': L[14] = '1.16p'
    if col == 'AddU4' or col == 'AddU5':
        L[13] = '2.40p' if col == 'AddU4' else '2.45p'
    if col == 'No158':   # Table 24: No. 156 dagger Rondout 8.16 - Chicago 9.20 p.m.; No. 158 section sign Rondout 8.20 - Chicago 9.35 p.m.
        L = [''] * len(ST2)
        for k, v in zip(range(14, -1, -1), ap('8.16,f8.21,8.27,8.31,f8.33,8.37,8.40,8.44,8.49,8.52,8.55,8.58,9.03,9.10,9.20', 'p')): L[k] = v
        for i in range(4, 10): L[remap(i)] = t['cells'][i]
        L[remap(9)] = 'lv ' + t['cells'][9].replace('lv ', ''); L[0] = 'ar ' + L[0]
        T2.append(dict(t, col='No156', num='156', days='"ex Sun"', cells=L, note=f'Milwaukee Road No. 156, daily except Sunday: Fox Lake 7.42 p.m. to Chicago 9.20 p.m. ({SRC}; Table 24, April 25, 1948, for the number and the stops).'))
        L = [''] * len(ST2)
        for k, v in zip(range(14, -1, -1), ap('8.20,f8.25,8.32,8.37,8.39,8.45,8.48,8.54,8.59,9.04,9.09,9.12,9.17,9.25,9.35', 'p')): L[k] = v
        for i in range(4, 10): L[remap(i)] = t['cells'][i]
        t = dict(t, col='No158', num='158', days='Sun', note=f'Milwaukee Road No. 158, Sunday only: Walworth 7.00 p.m. to Chicago 9.35 p.m. ({SRC}; Table 24, April 25, 1948, for the Rondout - Chicago times).', links='same 156 (Walworth - Fox Lake, Sundays)')
        T2.append(dict(t, cells=L)); continue
    if col == 'No156':
        t = dict(t, links='same 158 at Fox Lake (Sundays)')
    T2.append(dict(t, cells=L))
for t in T2:
    if t['col'] == 'No156' and 'Walworth' in t['note']: t['col'] = 'No156w'
write('milw_t016.csv', head + ['Stations widened to Table 24\'s Chicago - Rondout list (Healy ... Northbrook, West Lake Forest; Deerfield 24 miles as in Table 24, 23 in Table 16), with the stops',
 'from Table 24 (April 25, 1948). Table 24 numbers the additional Fox Lake trains: No. 155 (b 3.51 p.m.), No. 153 (section sign 4.17 p.m.), up No. 132 (dagger 4.40 a.m.), No. 142',
 '(section sign 5.35 a.m.), No. 144 (* 10.35 a.m.), No. 154 (section sign 4.20 p.m.); and splits column 156-158: No. 156 dagger Fox Lake 7.42 - Rondout 8.16 - Chicago 9.20 p.m.,',
 'No. 158 section sign (from Walworth 7.00) Rondout 8.20 - Chicago 9.35 p.m. (the Sunday Walworth - Fox Lake trip is No156w). No. 136: its Table 24 column is under the gutter: Table 16',
 'stops only.'], ST2, T2)
