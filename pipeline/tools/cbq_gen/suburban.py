"""tools/cbq_gen/tables6.txt: the Burlington's suburban trains Chicago - Aurora, from its folder of July 2, 1949 (Tim Zukas collection, wx4.org; sent by Brendan, 28 Dec 2026), standing in for 1948. Chicago Daylight Saving Time as printed, which is Eastern Standard Time ('!E').
The through trains in the folder (3, 7, 9, 45, 51, 53, 55; 4, 6, 14, 30, 50, 52, 54, 56) are the Guide's, Tables 1, 2 and 6. Days: S Monday - Saturday, U Monday - Friday, K Saturday, N Sunday. A(t), B(t), C(t): a train calling everywhere, by the minutes most of them keep; checked against every printed column.
Not entered: signal stops at Western Austin, east of Aurora (203, 211, 224, 234, 236, 238, 240); No. 4's Sunday calls. An X number is the Saturday or Sunday form of a train. Run before gen.py: python3 tools/cbq_gen/suburban.py"""
import os
W = [(0, 'Chicago'), (1.8, 'Halsted Street'), (3.8, 'Western Avenue'), (6.9, 'Cicero'), (7.5, 'Morton Park'), (8.5, 'Clyde'), (9.1, 'La Vergne'), (9.6, 'Berwyn (Ill.)'), (10.1, 'Harlem Avenue'), (11.1, 'Riverside'), (11.8, 'Hollywood'), (12.3, 'Brookfield (Ill.)'), (13.1, 'Congress Park'), (13.8, 'La Grange'), (14.2, 'Stone Avenue'), (15.5, 'Western Springs'),
     (16.4, 'Highlands'), (16.9, 'Hinsdale'), (17.8, 'West Hinsdale'), (18.3, 'Clarendon Hills'), (19.5, 'Westmont'), (20.4, 'Fairview Avenue'), (21.2, 'Downers Grove'), (22.6, 'Belmont (Ill.)'), (24.5, 'Lisle'), (28.5, 'Naperville'), (33.5, 'Eola'), (38.0, 'Aurora')]
N = [s for _, s in W]; E = N[::-1]
SH = dict(ch=0, hal=1, wes=2, cic=3, mor=4, cly=5, lav=6, ber=7, har=8, riv=9, hol=10, bro=11, con=12, lag=13, sto=14, wsp=15, hig=16, hin=17, whi=18, cla=19, wmt=20, fai=21, mai=22, bel=23, lis=24, nap=25, eol=26, aur=27)
mn = lambda x: int(x.split('.')[0]) % 12 * 60 + int(x.split('.')[1]); hm = lambda v: f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}"
A_ = [0, 5, 9, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 39, 41, 43, 45, 47, 50, 52, 55]; TAIL = [58, 62, 68, 75, 83]
def full(t, off, sfx=''): return {N[i]: ('f' if i == 26 else '') + hm(mn(t) + o) for i, o in enumerate(off)}
A = lambda t: full(t, A_); AA = lambda t: full(t, A_ + TAIL)                                        # to Downers Grove; to Aurora, 83 minutes
B = lambda t: full(t, A_[:20] + [49, 51, 53, 56, 60, 66, 73, 80]); C = lambda t: full(t, A_[:20] + [50, 53, 56, 59, 63, 69, 76, 85])
P_ = [0, 2, 4, 6, 8, 10, 12, 14, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 40, 45, 49, 55]
def P(t, *first):                                                                                  # Downers Grove - Chicago, calling everywhere; first: Aurora, Eola, Naperville, Lisle, Belmont
    return {**{E[i]: x for i, x in enumerate(first) if x != '-'}, **{E[i + 5]: hm(mn(t) + o) for i, o in enumerate(P_)}}
def L(s):                                                                                          # 'ch 1.30 ber 1.50 ...'; several times after a station: the next stations in the direction of running
    out = {}; cur = None; d = 1 if s.startswith('ch') else -1
    for w in s.split():
        if w in SH: cur = SH[w]
        else:
            if w != '-': out[N[cur]] = w
            cur += d
    return out
WB = [('247', 'S', 'a', B('12.20')), ('157', 'S', 'a', {**A('12.59'), 'Westmont': '1.49', 'Fairview Avenue': '1.51', 'Downers Grove': '1.54', 'Halsted Street': '1.04'}), ('201', 'S', 'a', L('ch 1.30 ber 1.50 bro 1.57 lag 2.05 wsp 2.10 mai 2.25 2.28 2.32 2.39 - 2.55')),
      ('203', 'S', 'a', L('ch 5.35 ber 6.00 riv 6.06 bro 6.12 lag 6.25 wsp 6.31 hin 6.40 cla 6.45 wmt 6.50 mai 6.58 7.01 7.05 7.15 7.22 7.30')), ('101', 'U', 'a', A('6.25')), ('103', 'K', 'a', A('6.40')), ('105', 'U', 'a', A('7.10')), ('205', 'S', 'a', B('8.10')),
      ('107', 'U', 'a', L('ch 9.20 9.25 9.29 ber 9.37 riv 9.40 bro 9.44 lag 9.47 9.49 9.52 hin 9.56 wmt 10.01 mai 10.05')), ('109', 'K', 'a', A('9.40')), ('111', 'U', 'a', A('10.10')), ('207', 'U', 'a', B('11.10')), ('113', 'K', 'a', {**A('11.10'), 'Westmont': '11.59'}),
      ('209', 'K', 'p', L('ch 12.20 12.25 12.29 12.34 ber 12.39 riv 12.42 bro 12.45 lag 12.48 12.50 12.53 hin 12.56 wmt 1.00 mai 1.05 1.08 1.12 1.19 f1.26 1.34')), ('115', 'U', 'p', A('12.20')), ('115-x', 'K', 'p', A('12.45')),
      ('211', 'U', 'p', L('ch 12.45 ber 1.03 riv 1.07 bro 1.11 lag 1.18 wsp 1.22 hin 1.27 cla 1.31 1.34 mai 1.40 1.43 1.47 1.55 f2.02 2.10')), ('213', 'K', 'p', L('ch 1.10 1.15 1.19 lag 1.34 1.36 hig 1.40 1.42 mai 1.50 1.53 1.57 2.04 - 2.19')),
      ('119', 'K', 'p', L('ch 1.20 1.25 1.29 1.34 cly 1.37 1.39 1.41 1.43 1.45 1.47 1.49 1.51 wsp 1.56 whi 2.01 2.03 2.05 2.07 2.10')), ('217', 'K', 'p', L('ch 1.25 ber 1.43 riv 1.47 bro 1.51 lag 1.58 wsp 2.02 hin 2.07 cla 2.11 2.14 mai 2.20 2.23 2.27 2.35 f2.42 2.50')),
      ('121', 'S', 'p', A('2.10')), ('221', 'K', 'p', B('3.00')), ('123', 'U', 'p', A('3.10')), ('223', 'S', 'p', L('ch 3.40 3.45 3.49 ber 3.57 riv 4.00 bro 4.03 lag 4.07 4.09 4.12 hin 4.16 cla 4.20 4.23 mai 4.27 4.30 4.34 4.41 - 4.55')),
      ('225', 'U', 'p', L('ch 4.28 4.33 4.37 4.43 4.45 4.47 riv 4.52 lag 4.57 4.59 5.02 hin 5.06 wmt 5.11 mai 5.15 5.18 5.22 5.29 - 5.42')), ('129', 'K', 'p', A('4.32')), ('131', 'U', 'p', L('ch 4.38 4.43 4.47 4.52 lav 4.56 4.58 5.00 hol 5.04 5.06 5.08 hig 5.14 whi 5.18 5.20 fai 5.24 5.27')),
      ('133', 'U', 'p', L('ch 4.51 ber 5.05 bro 5.11 lag 5.14 5.16 5.19 hin 5.23 wmt 5.28 mai 5.33')), ('227', 'U', 'p', L('ch 4.54 4.59 5.03 5.09 bel 5.29 5.33 5.39 5.46 5.54')), ('135', 'U', 'p', L('ch 4.59 5.04 5.08 5.14 bro 5.22 hin 5.29 cla 5.33 fai 5.38 5.41')),
      ('137', 'U', 'p', L('ch 5.04 5.09 5.13 5.19 ber 5.24 lag 5.30 wsp 5.33 wmt 5.41 mai 5.46')), ('231', 'U', 'p', L('ch 5.09 5.14 5.18 5.24 riv 5.30 sto 5.35 hig 5.39 5.41 mai 5.51 5.54 5.58 6.04 - 6.17')),
      ('229', 'K', 'p', L('ch 5.10 5.15 5.19 5.24 ber 5.29 riv 5.32 bro 5.35 lag 5.38 5.40 5.43 hin 5.46 cla 5.49 5.51 5.54 5.57 6.00 6.04 6.10 6.17 6.25')), ('233', 'U', 'p', L('ch 5.18 5.23 sto 5.41 5.44 fai 5.53 bel 5.58 6.02 6.08 - 6.23')),
      ('141', 'U', 'p', L('ch 5.20 5.25 5.29 5.35 cly 5.38 5.40 5.42 bro 5.48 5.50 hig 5.56 whi 6.01 mai 6.08')), ('143', 'U', 'p', L('ch 5.23 5.28 lag 5.44 hin 5.51 5.53 5.55 5.58 mai 6.03')), ('145', 'U', 'p', L('ch 5.26 5.31 5.35 5.41 har 5.47 5.49 5.51 lag 5.56 5.58 hin 6.03 fai 6.10 6.13')),
      ('147', 'U', 'p', L('ch 5.32 5.37 5.41 5.46 5.48 5.50 5.52 5.54 bro 6.00 6.02 wsp 6.06 whi 6.11 6.13 6.16 mai 6.20')), ('237', 'U', 'p', L('ch 5.45 5.50 5.54 riv 6.05 hig 6.13 6.15 mai 6.24 6.27 6.31 6.37 - 6.50')), ('139', 'K', 'p', A('5.45')),
      ('149', 'U', 'p', L('ch 5.50 5.55 5.59 ber 6.07 6.09 bro 6.14 lag 6.18 6.20 6.23 whi 6.28 6.30 6.33 6.36 6.40')), ('241', 'S', 'p', B('6.15')), ('151', 'U', 'p', A('6.50')), ('151-x', 'K', 'p', {**A('7.30'), 'Chicago': '7.31'}), ('243', 'U', 'p', AA('7.50')), ('243-x', 'K', 'p', B('8.40')), ('153', 'U', 'p', A('8.50')),
      ('245', 'S', 'p', AA('9.55')), ('155', 'S', 'p', A('11.20')),
      ('247', 'N', 'a', B('12.20')), ('249', 'N', 'a', B('1.20')), ('103', 'N', 'a', A('7.00')), ('205', 'N', 'a', B('8.10')), ('109', 'N', 'a', A('9.40')), ('207', 'N', 'a', B('11.10')), ('117', 'N', 'p', {**A('12.40'), 'La Vergne': '12.59'}), ('219', 'N', 'p', C('2.05')), ('127', 'N', 'p', A('4.05')), ('235', 'N', 'p', C('5.35')),
      ('151', 'N', 'p', A('6.50')), ('243', 'N', 'p', AA('7.50')), ('153', 'N', 'p', A('8.50')), ('245', 'N', 'p', AA('9.55')), ('155', 'N', 'p', A('11.20'))]
SLOW = lambda *x: dict(zip(E, x))
T204 = L('mai 6.27 6.29 6.31 6.34 6.36 6.38 6.40 6.42 6.45 6.47 6.49 6.51 6.53 6.56 6.59 7.01 7.03 7.05 7.07 7.10 7.15 7.19 7.25')
MID = lambda h: L(f'eol {h}.26 {h}.33 {h}.39 {h}.43 {h}.46 {h}.48 {h}.51 {h}.53 {h}.55 {h}.57 {h}.59 ' + ' '.join(f'{h + 1}.{m}' for m in '02 05 07 09 11 13 16 18 20 22 24 26 29 35 39 45'.split()))
EB = [('200', 'S', 'a', P('5.20', '4.55', '-', '5.07', '5.13', '5.17')), ('100', 'U', 'a', P('6.00')), ('100-x', 'K', 'a', P('6.15')), ('204', 'U', 'a', {**L('aur 6.00 - 6.14 6.20 6.24'), **T204}), ('102', 'U', 'a', L('mai 6.43 6.45 6.47 6.50 hig 6.54 6.57 7.00 7.02 har 7.09 wes 7.21 7.25 7.31')),
      ('204-x', 'K', 'a', L('aur 6.10 - 6.24 6.30 6.34 6.37 6.39 6.41 6.44 6.46 6.48 6.50 6.52 6.55 6.57 6.59 7.01 7.03 7.06 7.09 7.11 7.13 7.15 7.17 7.20 7.25 7.29 7.35')), ('206', 'U', 'a', L('aur 6.37 - 6.50 6.56 7.00 cic 7.22 7.27 7.31 7.37')),
      ('208', 'U', 'a', L('aur 6.28 6.35 6.42 mai 6.53 whi 6.59 7.01 con 7.07 7.09 7.11 7.14 ber 7.18 7.20 7.22 cic 7.27 7.32 7.36 7.42')), ('208-x', 'K', 'a', L('aur 6.32 6.39 6.46 6.53 6.57 7.02 hin 7.09 7.11 7.14 7.17 7.19 cic 7.30 7.35 7.39 7.45')),
      ('104', 'U', 'a', L('mai 7.00 7.02 7.05 7.08 lag 7.16 7.18 riv 7.22 7.25 7.27 cic 7.34 7.39 7.43 7.49')), ('108', 'U', 'a', L('mai 7.07 whi 7.13 7.15 7.17 7.20 7.23 bro 7.27 cly 7.34 7.36 7.40 7.45 7.49 7.55')), ('106', 'K', 'a', L('mai 7.10 7.12 7.14 7.17 7.19 con 7.26 7.28 7.30 7.32 7.34 7.36 7.38 7.40 7.42 7.45 7.50 7.54 8.00')),
      ('110', 'U', 'a', L('mai 7.14 7.17 wsp 7.25 7.28 7.30 7.32 7.34 ber 7.39 cic 7.46 7.51 7.55 8.01')), ('210', 'U', 'a', L('aur 6.57 - 7.10 7.16 7.20 wmt 7.25 7.27 hin 7.31 hol 7.40 7.42 7.45 cic 7.53 7.58 8.02 8.08')), ('212', 'K', 'a', L('aur 7.02 - 7.15 7.21 7.25 7.28 hin 7.35 wsp 7.37 7.40 7.42 bro 7.45 riv 7.48 ber 7.51 cly 7.54 cic 7.58 8.03 8.07 8.13')),
      ('114', 'U', 'a', L('mai 7.30 hig 7.37 7.39 7.42 bro 7.47 ber 7.52 7.54 7.56 cic 8.00 8.05 8.09 8.15')), ('116', 'U', 'a', L('mai 7.35 7.37 whi 7.42 7.45 sto 7.50 7.52 riv 7.58 ber 8.02 wes 8.10 8.14 8.20')), ('112', 'K', 'a', L('mai 7.35 7.37 7.39 7.42 7.44 7.46 7.48 sto 7.52 con 7.55 7.57 7.59 8.01 8.03 8.05 wes 8.15 8.19 8.25')),
      ('214', 'U', 'a', L('aur 7.20 - 7.33 7.39 7.43 7.47 cla 7.52 7.54 7.57 wes 8.15 8.19 8.25')), ('120', 'U', 'a', L('mai 7.42 wmt 7.45 hin 7.49 wsp 7.52 7.55 7.56 7.58 8.00 8.02 8.04 8.07 8.09 cic 8.15 8.20 8.24 8.30')), ('122', 'S', 'a', L('mai 7.53 7.55 7.58 hin 8.02 wsp 8.05 lag 8.09 lav 8.17 8.19 8.21 8.24 8.29 8.33 8.39')),
      ('216', 'S', 'a', L('aur 7.34 - 7.47 7.53 7.57 8.00 cla 8.05 hig 8.09 sto 8.13 con 8.16 8.18 8.20 8.22 8.24 wes 8.34 8.38 8.44')), ('124', 'S', 'a', L('mai 8.25 8.27 8.29 8.31 8.33 8.35 wsp 8.38 8.41 8.43 riv 8.47 ber 8.50 wes 9.00 9.04 9.10')), ('220', 'U', 'a', P('8.55', '8.30', '-', '8.42', '8.48', '8.52')), ('220-x', 'K', 'a', P('9.15', '8.50', '-', '9.02', '9.08', '9.12')),
      ('128', 'U', 'a', L('mai 9.40 wmt 9.44 9.47 hin 9.50 wsp 9.53 9.56 9.58 bro 10.01 riv 10.04 10.06 10.08 ch 10.25')), ('130', 'K', 'a', P('10.15')), ('222', 'S', 'a', L('aur 9.50 9.57 10.05 10.11 10.15 10.20 wmt 10.23 10.26 hin 10.30 wsp 10.34 10.37 10.40 10.42 10.44 10.46 10.48 10.50 10.52 cic 11.00 11.05 ch 11.15')), ('132', 'U', 'a', P('10.50')),
      ('224', 'S', 'a', {'Aurora': '11.20', **MID(11)}), ('138', 'U', 'p', {**P('12.50'), 'Hinsdale': '12.59'}), ('140', 'K', 'p', P('1.05')), ('226', 'U', 'p', {'Aurora': '1.20', **MID(1), 'Eola': 'f1.26'}), ('230', 'K', 'p', L('aur 1.55 f2.01 2.07 2.13 2.17 2.20 wmt 2.24 2.26 hin 2.29 wsp 2.32 lag 2.35 bro 2.38 riv 2.42 ber 2.45 wes 2.55 2.59 3.05')), ('142', 'U', 'p', P('2.30')), ('144', 'K', 'p', P('3.05')), ('146', 'U', 'p', P('3.30')),
      ('234', 'S', 'p', L('aur 3.15 - 3.30 3.37 3.41 3.46 wmt 3.49 3.54 hin 4.00 wsp 4.05 lag 4.13 bro 4.18 riv 4.27 ber 4.30 ch 5.00')), ('148', 'K', 'p', P('4.20')), ('150', 'U', 'p', P('4.30')), ('238', 'U', 'p', L('aur 5.15 5.21 5.28 5.34 5.38 5.41 wmt 5.44 5.47 hin 5.50 wsp 5.53 5.56 5.58 bro 6.01 riv 6.04 ber 6.07 cly 6.11 6.13 wes 6.20 6.24 6.30')),
      ('240', 'K', 'p', P('5.40', '5.10', '5.17', '5.25', '5.32', '5.36')), ('152', 'U', 'p', P('6.00')), ('154', 'K', 'p', P('6.50')), ('156', 'U', 'p', P('7.00')), ('242', 'S', 'p', L('aur 7.15 7.22 7.30 7.37 7.41 7.46 7.48 7.51 7.54 7.56 7.58 8.00 8.02 8.05 8.10 8.12 8.15 8.17 8.19 8.22 8.24 8.31 8.33 8.35 8.38 8.44 8.49 8.55')),
      ('158', 'U', 'p', P('9.00')), ('158-x', 'K', 'p', P('9.25')), ('160', 'U', 'p', P('10.05')), ('246', 'S', 'p', P('10.50', '10.25', '10.31', '10.37', '10.43', '10.47')),
      ('200-x', 'N', 'a', P('5.20', '4.55', 'f5.01', '5.07', '5.13', '5.17')), ('204', 'N', 'a', {**L('aur 6.00 - 6.14 6.20 6.24'), **T204}), ('118', 'N', 'a', P('7.30')), ('218', 'N', 'a', P('8.25', '8.00', '8.06', '8.12', '8.18', '8.22')), ('126', 'N', 'a', P('9.30')), ('134', 'N', 'a', P('11.00')), ('136', 'N', 'p', P('12.30')),
      ('228', 'N', 'p', P('2.00', '1.30', '1.37', '1.45', '1.52', '1.56')), ('232', 'N', 'p', P('3.30', '3.00', 'f3.07', '3.15', '3.22', '3.26')), ('150', 'N', 'p', P('4.30')), ('236', 'N', 'p', P('5.30', '5.00', '5.07', '5.15', '5.22', '5.26')), ('154', 'N', 'p', P('6.30')), ('244', 'N', 'p', P('8.00', '7.30', '7.37', '7.45', '7.52', '7.56')), ('160', 'N', 'p', P('10.05')), ('246', 'N', 'p', P('10.50', '10.25', '10.31', '10.37', '10.43', '10.47'))]
ADD = dict(S='D', U='Mon,Tue,Wed,Thu,Fri,Sun', K='Sat,Sun')
def merge(T):
    """a train with the same times on Sunday as on weekdays is one train; other Sunday times under a weekday's number: '-n'"""
    O = [list(x) for x in T if x[1] != 'N']
    for num, d, ap, c in (x for x in T if x[1] == 'N'):
        same = next((o for o in O if o[0] == num), None)
        if same and same[3] == c: same[1] = ADD[same[1]]
        else: O.append([num + '-n' if same else num, 'N', ap, c])
    return O
if __name__ == '__main__':
    o = ['# written by tools/cbq_gen/suburban.py: change it there', '= T90 Chicago - Aurora suburban', '!E', ';'.join(f'{m} {s}' for m, s in W)]
    for k, T, D, u in (('t90w', WB, N, ''), ('t90e', EB, E, ' up')):
        o.append('> ' + k + u)
        for num, d, ap, c in merge(T):
            q = [s for s in D if s in c]; o.append(f'{num} {d} {ap}: ' + ';'.join(f'{s} {c[s]}' for s in q)); v = [mn(c[s].lstrip('f')) for s in q]
            for (a, x), (b, y) in zip(zip(q, v), zip(q[1:], v[1:])):
                g = (y - x) % 720; mi = abs(dict((s, m) for m, s in W)[a] - dict((s, m) for m, s in W)[b])
                if g > 12 + mi * 2 or g == 0 or mi / g * 60 > 62: print('look:', k, num, a, c[a], b, c[b], round(mi / max(g, .1) * 60))
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tables6.txt'), 'w').write('\n'.join(o) + '\n'); print(len(WB) + len(EB), 'columns,', len(o) - 6, 'trains')
