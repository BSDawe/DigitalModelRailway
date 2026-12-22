"""New Haven, second part: the Shore Line and its locals (Official Guide, May 1948, Tables 1, 4, 7, 19, 23, 25, 32; April 25, 1948; Brendan's images, private repo scans/og1948_nh/), transcribed here (Claude).
New York - New Haven stops from Table 10 (nh_gen.BOSTON). Each train merged from every table that prints it. EASTERN STANDARD TIME.
Written 'STATION time ...': a/b = arrive / leave; f = flag; ~ estimated; STATION@DAYS = a stop made only on those days (the train is then split by days).
Days for the week Monday 5 - Sunday 11 July 1948: July 5 is a holiday by name; seasonal signs read for July. No. 41 runs Tuesday July 6 instead of Monday; the all-sleeping-car Owl (Nos. 2 / 3) prints Boston
and New York only. No. 35: Table 1's column stands one row high (8.43 is Stamford's time; Table 19 has 125th Street 9.19, Grand Central 9.30). Westbound night trains carry their Boston day."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nh_gen import BOSTON, D, X, S, K, MS, TF, TS, MF, XK, KH, SS, ST, OUT
ALLD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
def dset(d): return set(ALLD) if d == D else set(ALLD) - {'Sun'} if d == X else set(d.split(','))
def dstr(s): return D if len(s) == 7 else X if s == set(ALLD) - {'Sun'} else ','.join(x for x in ALLD if x in s)
CODE = dict(X=X, S=S, K=K, MS=MS, TF=TF, TS=TS, KH=KH, SS=SS)
def stn(c, mile, name, p=0): ST[c] = (mile, name, p)
for c, m, n, p in (('BRF', 81.4, 'Branford, Conn.', 0), ('PIN', 83.7, 'Pine Orchard, Conn.', 0), ('STO', 84.8, 'Stony Creek, Conn.', 0), ('LEE', 86.3, "Leete's Island, Conn.", 0), ('GUI', 89.1, 'Guilford, Conn.', 0),
                   ('MAD', 93.2, 'Madison, Conn.', 0), ('CLI', 96.9, 'Clinton, Conn.', 0), ('SAY', 105.3, 'Old Saybrook, Conn.', 1), ('NIA', 116.1, 'East Lyme and Niantic, Conn.', 0), ('NLO', 123.1, 'New London, Conn.', 1),
                   ('NOA', 130.5, 'Noank, Conn.', 0), ('WMY', 131.8, 'West Mystic, Conn.', 0), ('MYS', 132.6, 'Mystic, Conn.', 0), ('STN', 136.0, 'Stonington, Conn.', 0), ('WLY', 141.5, 'Westerly, R.I.', 1),
                   ('SHA', 153.3, 'Shannock, R.I.', 0), ('KEN', 154.0, 'Kenyons, R.I.', 0), ('KIN', 158.3, 'Kingston, R.I.', 1), ('WIC', 165.9, 'Wickford Junction, R.I.', 0), ('EGR', 172.0, 'East Greenwich, R.I.', 0),
                   ('PRO', 185.3, 'Providence, R.I.', 1), ('PAW', 189.8, 'Pawtucket and Central Falls, R.I.', 0), ('ATT', 197.2, 'Attleboro, Mass.', 0), ('MAN', 204.2, 'Mansfield, Mass.', 1), ('EFO', 206.5, 'East Foxboro, Mass.', 0),
                   ('SHR', 210.9, 'Sharon, Mass.', 0), ('CAN', 214.1, 'Canton Junction, Mass.', 0), ('RDV', 219.4, 'Readville, Mass.', 0), ('HYD', 220.6, 'Hyde Park, Mass.', 0), ('MTH', 222.7, 'Mount Hope, Mass.', 0),
                   ('BBY', 227.9, 'Boston (Back Bay Station), Mass.', 1), ('SST', 229.0, 'Boston (South Station), Mass.', 1), ('WOR', 228.5, 'Worcester, Mass.', 1),
                   ('VFA', 191.2, 'Valley Falls, R.I.', 0), ('BKY', 193.9, 'Berkeley, R.I.', 0), ('ASH', 194.5, 'Ashton, R.I.', 0), ('ALB', 196.0, 'Albion, R.I.', 0), ('MNV', 197.5, 'Manville, R.I.', 0), ('WOO', 201.1, 'Woonsocket, R.I.', 1),
                   ('BLK', 202.8, 'Blackstone, Mass.', 0), ('MLV', 205.0, 'Millville, Mass.', 0), ('UXB', 209.6, 'Uxbridge, Mass.', 0), ('WHI', 211.6, 'Whitins, Mass.', 0), ('NOB', 215.9, 'Northbridge, Mass.', 0),
                   ('FRN', 217.9, 'Farnumsville, Mass.', 0), ('SAU', 219.3, 'Saundersville, Mass.', 0), ('WIL', 220.0, 'Wilkinsonville, Mass.', 0), ('MIL2', 222.6, 'Millbury, Mass.', 0)): stn(c, m, n, p)
stn('WAS', -225.0, 'Washington (Union Station), D.C.', 1); stn('BAL', -184.9, 'Baltimore (Pennsylvania Station), Md.', 1); stn('WLM', -116.6, 'Wilmington, Del.', 1); stn('BRS', -91.4, 'Philadelphia (Broad Street Station), Pa.', 1)
stn('PH3', -90.5, 'Philadelphia (30th Street Station), Pa.', 1); stn('NPH', -85.0, 'North Philadelphia, Pa.', 1); stn('TRE', -57.0, 'Trenton, N.J.', 1); stn('NWK', -9.0, 'Newark (Pennsylvania Station), N.J.', 1)
SHORE = 'NY 125 STA SNO WES BRI MIL NEW BRF PIN STO LEE GUI MAD CLI SAY NIA NLO NOA WMY MYS STN WLY SHA KEN KIN WIC EGR PRO PAW ATT MAN EFO SHR CAN RDV HYD MTH BBY SST'.split()
MAINE = SHORE[:SHORE.index('PRO') + 1] + ['WOR']
WORC = 'PRO PAW VFA BKY ASH ALB MNV WOO BLK MLV UXB WHI NOB FRN SAU WIL MIL2 WOR'.split()
NEWB = {b[0] + ('' if b[0] != '45' or b[2] == S else 'M'): b for b in BOSTON}
def ny(num, tail, name=None, days=None, mer=None, head=False):
    """a Boston train: Table 10's New York - New Haven stops with the shore stops before (westward, head=True) or after them"""
    b = NEWB[num]; nm = name or (b[5] if len(b) > 5 else ''); t = b[4]
    if head:       # tail ends '... NEW <arrive>': merge with Table 10's leaving time
        a = tail.split(); assert a[-2] == 'NEW'; h = t.split(); assert h[0] == 'NEW'; s = ' '.join(a[:-1]) + f' {a[-1]}/{h[1]} ' + ' '.join(h[2:])
    else:          # tail starts '<leave> ...'
        h = t.split(); assert h[-2] == 'NEW'; a = tail.split(); s = ' '.join(h[:-1]) + (f' {h[-1]}/{a[0]} ' if h[-1] != a[0] else f' {a[0]} ') + ' '.join(a[1:])
    return (num.rstrip('M'), days or b[2], mer or b[3], s, nm, b[1])
E_, W_ = [], []
for n, t in (('32', '2.07 SAY 2.44 NLO 3.08 WLY 3.48 PRO 4.55/5.05 PAW 5.17 ATT 5.32 MAN 5.43 SHR 5.55 CAN 6.00 BBY 6.22 SST 6.27'), ('186', '3.15 NLO 4.12/4.18 WLY 4.43 KIN 5.02 PRO 5.32/5.43 BBY 6.40 SST 6.45'),
             ('172', '3.50 NLO 4.49 PRO 6.05/6.10 BBY 7.05 SST 7.10'), ('8', '8.40 CLI@X 9.08 SAY 9.21 NLO 9.44/9.49 MYS f10.05 WLY 10.16 KIN 10.38 PRO 11.09/11.14 BBY 12.05 SST 12.10'),
             ('12', '10.35 NLO 11.32/11.35 WLY 12.00 PRO 12.47/12.52 BBY 1.40 SST 1.45'), ('182', '10.45 NLO 11.42/11.45 WLY 12.09 PRO 12.57/1.02 BBY 1.50 SST 1.55'),
             ('188', '11.40 SAY 12.17 NLO 12.39/12.42 WLY 1.07 KIN 1.25 PRO 1.57/2.02 BBY 2.50 SST 2.55'), ('22', '1.30 NLO 2.26/2.28 PRO 3.32/3.37 BBY 4.25 SST 4.30'),
             ('174', '2.40 SAY 3.17 NLO 3.38/3.43 WLY 4.08 KIN 4.29 PRO 5.02/5.07 BBY 5.55 SST 6.00'), ('20', '3.35 NLO 4.31/4.34 WLY 4.59 PRO 5.48/5.52 BBY 6.40 SST 6.45'),
             ('42', '4.40 SAY 5.17 NLO 5.38/5.43 WLY 6.09 KIN 6.30 PRO 7.01/7.06 BBY 7.55 SST 8.00'), ('176', '5.45 MAD@Fri 6.12 SAY 6.24 NLO 6.46/6.51 WLY 7.16 KIN@Fri 7.36 PRO 8.08/8.13 BBY 9.05 SST 9.10'),
             ('30', '6.35 NLO 7.31/7.34 PRO 8.47/8.52 BBY 9.40 SST 9.45'), ('28', '6.40 MAD@Fri 7.05 SAY 7.17 NIA@Thu,Fri 7.29 NLO 7.40/7.44 WLY 8.08 KIN 8.26 PRO 8.56/9.08 BBY 10.00 SST 10.05'),
             ('170', '7.40 NLO 8.38/8.43 KIN@Fri 9.21 PRO 9.52/9.57 BBY 10.45 SST 10.50'), ('46', '8.40 NLO 9.37 PRO 10.47/10.52 BBY 11.40 SST 11.45'),
             ('2', '1.25 NLO 2.36 PRO 4.03/4.08 BBY 5.10 SST 5.15'), ('4', '2.00 NLO 3.00/3.15 PRO 4.35/4.48 BBY 5.45 SST 5.50')): E_.append(ny(n, t))
b = NEWB['24-40']
E_ += [('24', 'Mon,Tue,Wed,Thu,Sat', 'p', 'NY 3.00 125 3.10 NEW 4.25/4.30 MAD 4.58 SAY 5.10 NLO 5.33/5.38 WLY 6.03 KIN 6.22 PRO 6.52/6.57 BBY 7.45 SST 7.50', 'The Shoreliner', 'GCT'),
       ('40', 'Fri', 'p', 'NY 3.00 125 3.10 NEW 4.25/4.30 GUI 4.54 MAD 5.01 CLI 5.07 SAY 5.19 NIA 5.35 NLO 5.46/5.49 MYS 6.04 STN 6.10 WLY 6.20 KIN 6.39 PRO 7.09/7.12 BBY 8.00 SST 8.05', 'The Shoreliner', 'GCT'),
       ('6', X, 'a', 'NY 6.00 125 6.10 STA 6.49 BRI 7.16 NEW 7.40 NLO 8.38 KIN 9.17 PRO 9.45/9.47 BBY 10.35 SST 10.40', 'The Roger Williams', 'GCT'),
       ('10', S, 'a', 'NY 8.00 125 8.10 NEW 9.30 MAD 9.58 SAY 10.11 NLO 10.33/10.36 MYS f10.50 WLY 11.03 KIN 11.22 PRO 11.52/11.55 BBY 12.43 SST 12.48', 'The Mayflower', 'GCT'),
       ('14', D, 'a', 'NY 11.00 125 11.10 NEW 12.30 SAY 1.07 NLO 1.29/1.32 WLY 1.57 KIN 2.16 PRO 2.47/2.52 BBY 3.40 SST 3.45', 'The Bostonian', 'GCT'),
       ('26', TF, 'p', 'NY 4.00 NEW 5.28 PRO 7.23/7.27 BBY 8.15 SST 8.20', 'Merchants Limited', 'GCT'), ('36', S, 'p', 'NY 4.05 125 4.14 NEW 5.35 NLO 6.34 PRO 7.44/7.49 BBY 8.40 SST 8.45', 'The Hub', 'GCT'),
       ('2', XK, 'p', 'NY 11.30 BBY 5.10 SST 5.15', 'The Owl', 'GCT')]
# Table 4 (Brendan, 21 Dec 2026): the Pennsylvania Station trains run through on the Pennsylvania R.R. Miles there are Claude's (the table prints none). Its ':' sign is not explained on the page: taken as plain times.
SOUTH = {'186': ('p', 'BRS 11.25 PH3 11.33 NPH 11.44 TRE 12.12 NWK 12.57 NY 1.15'), '172': ('p', 'WAS 10.00 BAL 10.43 WLM 11.46 PH3 12.18 NPH 12.27 TRE 12.55 NWK 1.41 NY 1.58'),
         '182': ('a', 'BRS 7.05 PH3 7.09 NPH 7.17 TRE 7.43 NWK 8.30 NY 8.45'), '188': ('a', 'BRS 8.05 PH3 8.09 NPH 8.17 TRE 8.43 NWK 9.29 NY 9.45'), '174': ('a', 'WAS 9.00 BAL 9.41 WLM 10.43 PH3 11.12 NPH 11.21 NWK 12.28 NY 12.45'),
         '176': ('p', 'WAS 12.00 BAL 12.42 WLM 1.44 PH3 2.13 NPH 2.22 NWK 3.29 NY 3.45'), '170': ('p', 'WAS 2.00 BAL 2.42 WLM 3.44 PH3 4.13 NPH 4.22 NWK 5.29 NY 5.45'),
         '175': 'NY 1.30 NWK 1.45 NPH 2.58 PH3 3.09 WLM 3.39 BAL 4.45 WAS 5.30', '177': 'NY 4.30 NWK 4.44 NPH 6.01 PH3 6.11 WLM 6.40 BAL 7.42 WAS 8.25', '171': 'NY 6.55 NWK 7.10 NPH 8.24 PH3 8.34 WLM 9.03 BAL 10.04 WAS 10.45',
         '183': 'NY 8.20 NWK 8.34 TRE 9.25 NPH 9.53 PH3 10.01 BRS 10.05', '189': 'NY 10.30 NWK@X 10.45 TRE@X 11.37 NPH@X 12.03 PH3@X 12.13 BRS@X 12.17', '173': 'NY 2.53 PH3 g4.43 WLM g5.12 BAL g6.25 WAS 7.15',
         '187': 'NY 5.00 NWK 5.15 TRE 6.06 NPH g6.35 PH3 g6.45 BRS 6.50'}
def south(x):
    n, d, m, s, nm, t = x
    if t != 'PENN' or n not in SOUTH: return x
    a = s.split(); q = SOUTH[n]
    if a[0] == 'NY': m, q = q; return (n, d, m, q + '/' + a[1] + ' ' + ' '.join(a[2:]), nm, t)
    assert a[-2] == 'NY'; q = q.split(); return (n, d, m, ' '.join(a) + ('/' + q[1] if q[1] != a[-1] else '') + ' ' + ' '.join(q[2:]), nm, t)
E_ = [south(x) for x in E_]
M_E = [ny('124', '9.55 SAY 10.35 NLO 10.59/11.04 PRO 12.20/12.25 WOR 1.35'), ny('126', '10.50 SAY 11.29 NLO 11.52/12.00 PRO 1.10/1.20 WOR 2.30')]
M_W = [ny('125', 'WOR 1.10 PRO 2.20/2.25 NLO 3.35/3.40 NEW 4.40', head=True)]
for n, t, d, m in (('7', 'SST 6.00 BBY 6.05 PRO 6.52/6.55 KIN 7.23 NLO 8.01/8.03 SAY 8.26 NEW 9.02', None, 'a'), ('9', 'SST 7.00 BBY 7.05 PRO 7.52/7.55 WLY 8.40 NLO 9.04/9.07 SAY 9.30 NEW 10.08', None, 'a'),
                   ('175', 'SST 8.00 BBY 8.05 PRO 8.55/9.00 KIN 9.32 WLY 9.53 NLO 10.19/10.23 SAY 10.46 NEW 11.24', None, 'a'), ('11', 'SST 9.00 BBY 9.05 PRO 9.52/9.55 NLO 11.01/11.03 NEW 12.02', None, 'a'),
                   ('13', 'SST 10.00 BBY 10.05 PRO 10.52/10.55 KIN 11.25 WLY 11.43 NLO 12.07/12.09 SAY 12.32 NEW 1.10', None, 'a'), ('177', 'SST 11.00 BBY 11.05 PRO 11.55/12.00 KIN 12.29 WLY 12.51 NLO 1.15/1.20 SAY 1.43 NEW 2.23', None, 'a'),
                   ('15', 'SST 1.00 BBY 1.05 PRO 1.55/2.00 KIN 2.30 WLY 2.52 NLO 3.17/3.22 SAY 3.45 NEW 4.25', None, 'p'), ('171', 'SST 2.00 BBY 2.05 PRO 2.52/2.56 KIN 3.25 WLY 3.46 NLO 4.09/4.11 NEW 5.07', None, 'p'),
                   ('183', 'SST 3.00 BBY 3.05 PRO 3.55/4.00 KIN 4.31 WLY 4.50 NLO 5.15/5.19 SAY 5.42 MAD@MS 5.55 NEW 6.20', None, 'p'), ('29', 'SST 4.05 BBY 4.10 PRO 4.59/5.02 NLO 6.07/6.11 NEW 7.10', None, 'p'),
                   ('189', 'SST 5.00 BBY 5.05 PRO 5.52/5.59 KIN 6.28 WLY 6.48 NLO 7.12/7.15 SAY@S 7.38 NEW 8.15', None, 'p'), ('33', 'SST 6.00 BBY 6.05 PRO 6.52/7.00 EGR 7.19 NLO 8.11/8.19 SAY 8.42 NEW 9.20', None, 'p'),
                   ('43', 'SST 6.00 BBY 6.05 PRO 6.52/7.00 EGR@Mon 7.16 KIN 7.30 WLY 7.50 NLO 8.14/8.19 SAY 8.44 MAD 8.59 NEW 9.28', None, 'p'), ('45', 'SST 7.00 BBY 7.05 PRO 7.52/7.55 NLO 9.01 NEW 9.58', None, 'p'),
                   ('45M', 'SST 7.00 BBY 7.05 PRO 7.52/7.55 NLO 9.01 NEW 9.58', None, 'p'), ('179', 'SST 8.00 BBY 8.05 PRO 8.55/9.05 KIN 9.35 WLY 9.55 NLO 10.20/10.33 SAY 10.56 NEW 11.34', None, 'p'),
                   ('197', 'SST 8.00 BBY 8.05 PRO 8.58/9.13 KIN 9.43 WLY 10.03 NLO 10.27/10.34 SAY 10.57 NEW 11.35', None, 'p'), ('173', 'SST 10.00 BBY 10.05 PRO 11.00/11.05 NEW 1.10', None, 'p'),
                   ('187', 'SST 11.00 BBY 11.05 PRO 11.55/12.10 KIN 12.38 NLO 1.20/1.25 NEW 2.25', None, 'p'), ('1', 'SST 11.30 BBY 11.35 PRO 12.35/12.50 NLO 2.20 NEW 3.25', K, 'p'),
                   ('5', 'SST 11.45 BBY 11.50 PRO 12.45/1.10 NLO 2.50 NEW 4.00', XK, 'p')): W_.append(ny(n, t, days=d, mer=m, head=True, name='The Commander' if n == '45M' else None))
W_ += [('41', 'Tue', 'a', 'PRO 5.00 KIN 5.29 WLY 5.49 STN 5.59 MYS 6.06 NLO 6.21/6.24 NIA 6.35 SAY 6.49 MAD 7.02 NEW 7.30 125 8.50 NY 9.00', 'The Seashore', 'GCT'),
       ('23', D, 'p', 'SST 12.00 BBY 12.05 PRO 12.52/12.55 NLO 1.59/2.01 NEW 2.57 125 4.20 NY 4.30', 'Yankee Clipper', 'GCT'), ('27', TF, 'p', 'SST 4.00 BBY 4.05 PRO 4.52/4.55 NEW 6.51 125 8.10 NY 8.20', 'Merchants Limited', 'GCT'),
       ('35', MS, 'p', 'PRO 5.10 KIN 5.40 WLY 6.00 STN 6.08 MYS 6.15 NLO 6.30/6.33 NIA 6.45 SAY 7.03 CLI 7.15 MAD 7.23 GUI 7.31 NEW 7.55 STA 8.43 125 9.20 NY 9.30', 'Cabana', 'GCT'),
       ('31', MS, 'p', 'SST 4.55 BBY 5.00 PRO 5.47/5.50 EGR 6.07 NLO 7.00/7.03 NEW 8.05 125 9.25 NY 9.35', 'The Sundown', 'GCT'), ('3', XK, 'p', 'SST 11.30 BBY 11.35 NY 5.10', 'The Owl', 'GCT')]
W_ = [south(x) for x in W_]
def rows(rs, L): return [(n, d, m, ' '.join(f'{s} {t}' for s, t in zip(rs.split(), c.split()) if t != '-'), '', 'GCT') for n, d, m, c in L if len(c.split()) == len(rs.split()) or (_ for _ in ()).throw(AssertionError((n, len(c.split()), len(rs.split()))))]
PB, BP = 'PRO PAW ATT MAN EFO SHR CAN BBY SST', 'SST BBY CAN SHR EFO MAN ATT PAW PRO'
L_E = [('508', TS, 'a', 'NLO 5.35 NOA 5.47 WMY 5.49 MYS 5.58 STN 6.04 WLY 6.27 SHA 6.48 KEN 6.52 KIN 7.04 WIC 7.17 EGR 7.24 PRO 7.42/7.50 PAW 7.58 ATT 8.07 MAN 8.16 EFO 8.20 SHR 8.29 CAN 8.35 BBY 8.52 SST 8.57', '', 'GCT'),
       ('508', 'Mon', 'a', 'PRO 7.50 PAW 7.58 ATT 8.07 MAN 8.16 EFO 8.20 SHR 8.29 CAN 8.35 BBY 8.52 SST 8.57', '', 'GCT'),
       ('400', K, 'p', 'NEW 1.40 BRF 1.57 PIN 2.02 STO 2.05 LEE 2.08 GUI 2.12 MAD 2.18 CLI 2.23 SAY 2.32 NIA 2.50 NLO 3.03', '', 'GCT'),
       ('402', 'Tue,Wed,Thu', 'p', 'NEW 4.55 BRF 5.10 PIN 5.14 STO 5.17 LEE 5.20 GUI 5.25 MAD 5.32 CLI 5.38 SAY 5.54 NIA 6.15 NLO 6.27', '', 'GCT'),
       ('402', 'Fri', 'p', 'NEW 4.55 BRF 5.10 PIN 5.14 STO 5.17 LEE 5.20 GUI 5.25 MAD 5.38 CLI 5.44 SAY 6.04 NIA 6.15 NLO 6.27', '', 'GCT'),
       ('500', X, 'a', 'PRO 4.50 PAW 5.08 ATT 5.23 MAN 5.33 EFO 5.38 SHR 5.47 CAN 5.53 RDV 6.00 BBY 6.12 SST 6.17', '', 'GCT'),
       ('504', TS, 'a', 'PRO 5.45 PAW 5.55 ATT 6.05 MAN 6.15 EFO 6.20 SHR 6.29 CAN 6.36 RDV 6.44 HYD 6.48 BBY 7.01 SST 7.06', '', 'GCT')] + rows(PB, [
       ('506', X, 'a', '6.38 6.47 6.58 7.08 - 7.19 7.25 7.42 7.47'), ('550', TS, 'a', '7.20 7.28 7.38 - - - - 8.13 8.18'), ('512', S, 'a', '8.25 8.34 8.44 8.53 - 9.03 9.08 9.25 9.30'),
       ('510', X, 'a', '9.00 9.08 9.18 9.28 - 9.38 9.43 10.00 10.05'), ('562', S, 'a', '11.20 11.29 11.40 11.50 - 12.00 12.05 12.22 12.27'), ('520', X, 'a', '11.25 11.34 11.51 12.03 - 12.16 12.23 12.40 12.45'),
       ('554', MF, 'p', '2.08 2.17 2.28 2.38 - 2.48 2.54 3.10 3.15'), ('518', S, 'p', '3.45 3.53 4.03 4.12 - 4.22 4.27 4.45 4.50'), ('556', X, 'p', '4.35 4.44 4.55 5.05 - 5.15 5.20 5.37 5.42'),
       ('564', S, 'p', '5.10 5.19 5.30 5.40 - 5.50 5.55 6.12 6.17'), ('558', D, 'p', '8.25 8.34 8.45 8.55 - 9.05 9.10 9.27 9.32'), ('524', D, 'p', '10.55 11.10 11.24 11.34 - 11.42 11.48 12.05 12.10')])
L_W = [('401', TS, 'a', 'NLO 5.15 NIA 5.25 SAY 5.40 CLI 5.53 MAD 6.01 GUI 6.11 LEE 6.15 STO 6.18 PIN 6.21 BRF 6.30 NEW 6.45', '', 'GCT'),
       ('525', K, 'p', 'PRO 1.10 EGR 1.27 WIC 1.36 KIN 1.48 KEN 1.53 SHA 1.56 WLY 2.17 STN 2.25 MYS 2.32 NLO 2.50', '', 'GCT'),
       ('521', TF, 'p', 'PRO 4.30 EGR 4.48 WIC 4.58 KIN 5.13 KEN 5.40 SHA 5.43 WLY 6.06 STN 6.15 MYS 6.21 NLO 6.54', '', 'GCT'),
       ('523', X, 'p', 'SST 2.25 BBY 2.29 RDV@K 2.40 CAN 2.46 SHR 2.52 MAN 3.03 ATT 3.14 PAW 3.24 PRO 3.37', '', 'GCT'),
       ('527', TF, 'p', 'SST 3.28 BBY 3.32 HYD 3.43 RDV 3.47 CAN 3.55 SHR 4.01 EFO 4.09 MAN 4.14 ATT 4.25 PAW 4.35 PRO 4.47', '', 'GCT'),
       ('529', X, 'p', 'SST 4.18 BBY 4.23 HYD@K 4.31 RDV@K 4.35 CAN@KH 4.41 SHR 4.46 MAN 4.56 ATT 5.06 PAW 5.16 PRO 5.25', '', 'GCT'),
       ('537', TS, 'p', 'SST 8.15 BBY 8.20 HYD 8.30 CAN 8.42 SHR 8.51 MAN 9.22 ATT 9.49 PAW 10.14 PRO 10.23', '', 'GCT')] + rows(BP, [
       ('551', TS, 'a', '6.05 6.09 6.27 6.32 - 6.41 6.51 7.02 7.12'), ('563', S, 'a', '9.40 9.44 10.02 10.08 - 10.18 10.28 10.38 10.47'), ('515', X, 'a', '10.30 10.34 10.51 10.57 - 11.09 11.20 11.36 11.45'),
       ('565', K, 'a', '11.25 11.29 - - - - 12.04 12.14 12.23'), ('555', XK, 'p', '12.30 12.34 12.52 12.58 - 1.08 1.18 1.28 1.37'), ('517', K, 'p', '12.30 12.34 12.52 12.57 1.05 1.09 1.20 1.30 1.40'),
       ('567', S, 'p', '3.40 3.44 4.02 4.08 - 4.18 4.28 4.38 4.47'), ('533', MF, 'p', '5.20 5.24 5.42 5.48 - 5.58 6.22 6.41 6.50'), ('559', D, 'p', '6.30 6.34 6.52 6.57 - 7.06 7.16 7.26 7.35'),
       ('535', MS, 'p', '9.00 9.04 9.21 9.27 - 9.37 9.48 9.57 10.06'), ('539', X, 'p', '10.40 10.44 11.02 11.07 f11.15 11.19 11.29 11.39 11.47')])
P_E = [('576', TS, 'p', 'PRO 3.40 PAW 3.49 VFA 3.53 BKY f3.58 ASH 4.01 ALB 4.04 MNV 4.07 WOO 4.12/4.32 BLK 4.36 MLV 4.41 UXB 4.50 WHI 5.04 NOB f5.13 FRN f5.18 SAU 5.21 WIL 5.23 MIL2 5.30 WOR 5.42', '', 'GCT')]
P_W = [('575', TS, 'a', 'WOR 5.22 MIL2 5.33 WIL 5.38 SAU 5.40 FRN 5.43 NOB 5.47 WHI 6.00 UXB 6.05 MLV 6.12 BLK 6.17 WOO 6.21/6.35 MNV 6.41 ALB 6.45 ASH 6.49 BKY f6.51 VFA 6.58 PAW 7.05 PRO 7.15', '', 'GCT')]
NOTES = {'401': ' Connects at New Haven with No. 67 for New York.', '402': ' Connects at New Haven from No. 58 (New York 3.10 p.m.).', '400': ' Connects at New Haven from No. 22 (New York noon).', '2': '', '3': ''}
def write(fname, title, T, order, table, term='GCT', miles={}):
    pos = {s: i for i, s in enumerate(order)}; key = lambda s: term if s == 'NY' else s; cells = {s: {} for s in order}; cols, lines, used = [], [], set()
    for num, days, mer, txt, name, *_ in T:
        tk = txt.split(); pr = []
        for s, t in zip(tk[::2], tk[1::2]):
            s, c = s.split('@') if '@' in s else (s, None); pr.append((s, t, dset(CODE.get(c, c)) if c else None))
        assert [pos[s] for s, *_x in pr] == sorted({pos[s] for s, *_x in pr}), (num, txt)
        grp = {}
        for d in ALLD:
            if d in dset(days): grp.setdefault(tuple(c is None or d in c for *_x, c in pr), set()).add(d)
        for act, ds in grp.items():
            seq = [(s, t) for (s, t, c), a in zip(pr, act) if a]; col = num
            while col in cols: col += 'x'
            cols.append(col); last, cur = None, mer
            def one(t):
                nonlocal last, cur
                est = t[0] == '~'; t = t.lstrip('~'); f = t[0] if t[0].isalpha() else ''; h, m = t[len(f):].split('.'); v = int(h) % 12 * 60 + int(m)
                if last is not None and v < last: cur = 'p' if cur == 'a' else 'a'
                last = v; return ('~' if est else '') + f + t[len(f):] + cur
            for i, (s, t) in enumerate(seq):
                v = [one(x) for x in t.split('/')]; used.add(s)
                cells[s][col] = 'lv ' + v[-1] if i == 0 else 'ar ' + v[0] if i == len(seq) - 1 else v[0] if len(v) == 1 else f'ar {v[0]} / lv {v[1]}'
            nm = f' name="{name}"' if name else ''
            lines.append(f'#train col={col} num={num} dir=down days="{dstr(ds)}" kind=passenger{nm} note="New York, New Haven & Hartford; Official Guide, May 1948 (Tables {table}, April 25, 1948).{NOTES.get(num, "")}{" Sleeping cars only." if name == "The Owl" and dset(days) == dset(XK) else ""}"')
    order = [s for s in order if s in used]; ml = lambda s: miles.get(s, ST[key(s)][0]); m0 = ml(order[0])
    L = [f'# New York, New Haven & Hartford, Official Guide, May 1948, Tables {table} (April 25, 1948). {title}. Written by tools/nh_gen2.py (signs and notes there).'] + lines + [','.join(['mile', 'station', 'principal', 'prov', 'tz'] + cols)]
    for s in order:
        mi, nm, p = ST[key(s)]; mi = ml(s); pv = {'Conn.': 'CT', 'N.Y.': 'NY', 'R.I.': 'RI', 'Mass.': 'MA', 'N.J.': 'NJ', 'Pa.': 'PA', 'Del.': 'DE', 'Md.': 'MD', 'D.C.': 'DC'}[nm.rsplit(', ', 1)[1]]
        L.append(','.join([f'{abs(mi - m0):.1f}', f'"{nm}"', str(p), pv, 'E'] + [cells[s].get(c, '') for c in cols]))
    open(os.path.join(OUT, fname + '.csv'), 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    R = lambda x: x[::-1]; g = lambda T, t: [x for x in T if x[5] == t]
    write('nh_t001e', 'New York (Grand Central) - Boston, Shore Line', g(E_, 'GCT'), SHORE, '1, 10, 19 and 23'); write('nh_t001w', 'Boston - New York (Grand Central), Shore Line', g(W_, 'GCT'), R(SHORE), '1, 10, 19 and 23')
    BR = lambda T, y: [x for x in g(T, 'PENN') if ('BRS' in x[3]) == y]; WASH = 'WAS BAL WLM PH3 NPH TRE NWK'.split() + [c for c in SHORE if c != '125']; PHIL = ['BRS'] + WASH[3:]
    write('nh_t004e', 'Washington - New York (Pennsylvania Station) - Boston', BR(E_, False), WASH, '1, 4, 10, 19 and 23', 'PENN'); write('nh_t004w', 'Boston - New York (Pennsylvania Station) - Washington', BR(W_, False), R(WASH), '1, 4, 10, 19 and 23', 'PENN')
    write('nh_t004ep', 'Philadelphia (Broad Street) - New York (Pennsylvania Station) - Boston', BR(E_, True), PHIL, '1, 4, 10, 19 and 23', 'PENN'); write('nh_t004wp', 'Boston - New York (Pennsylvania Station) - Philadelphia (Broad Street)', BR(W_, True), R(PHIL), '1, 4, 10, 19 and 23', 'PENN')
    write('nh_t007e', 'State of Maine: New York - Providence - Worcester', M_E, MAINE, '1, 7, 10 and 32'); write('nh_t007w', 'State of Maine: Worcester - Providence - New York', M_W, R(MAINE), '1, 7, 10 and 32')
    write('nh_t019e', 'New Haven - New London - Providence - Boston locals', L_E, SHORE, '19, 23 and 25'); write('nh_t019w', 'Boston - Providence - New London - New Haven locals', L_W, R(SHORE), '19, 23 and 25')
    write('nh_t032e', 'Providence - Worcester', P_E, WORC, '32'); write('nh_t032w', 'Worcester - Providence', P_W, R(WORC), '32')
