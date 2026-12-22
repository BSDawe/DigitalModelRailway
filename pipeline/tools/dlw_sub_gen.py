"""Delaware, Lackawanna & Western suburban tables, Official Guide, May 1948, pages 148, 149, 151 (dated April 25, 1948; Brendan's images, 22 Dec 2026; private repo scans/og1948_dlw/): Table 3 (Boonton line,
Washington), 4 (Montclair), 6 (Morris & Essex), 16 (Sussex Branch), 17 (Gladstone), transcribed here (Claude) and written as ab_table CSVs in timetables_dlw/. Eastern STANDARD time; light a.m., bold p.m.
Days: X daily except Sunday; T except Saturday and Sunday; K Saturday; S Sunday; A daily; M except Monday; O Monday. Note (square): July 5 runs the Sunday schedule, so in the target week X = Tue - Sat, T = Tue - Fri,
S = Sun and Mon. 'y' before a time = stops Saturday only: such a train is entered twice.
Brendan (22 Dec 2026): trains that keep to the electric district (Hoboken - Dover by Morristown, Montclair, Gladstone) are motor trains.
One train printed in several tables is entered once: the rows west of Dover in Table 6 are the Table 3 trains (the electrics end at Dover); Nos. 1009 and 1105 run through by Morristown to Branchville; Table 3 trains
whose number is also in Table 16 run through to the Sussex Branch; 1029-1033, 1107-1109, 1117-1125, 1053-1061 part at Netcong; 1022, 1050, 1108, 1120 join 1016 / 1018, 1054, 1106, 1124 there. Gladstone trains with
the Hoboken, Newark and Summit times of a Table 6 train begin or end at Summit; the others run through.
Additional trains (footnotes: only the first time printed) are unnumbered, all other times estimated (~) from the local trains' running; those that are Gladstone trains are not entered again. Ferry time to Hoboken 15 - 17 min.
Printed doubtfully: No. 651 Brick Church 7.59 between 7.47 and 7.51: 7.49. No. 685 (Saturday, all stops) prints one time for Short Hills, Summit and Chatham with No. 641 (weekday, no stops): estimated for Saturday.
No. 504 prints a Saturday-only stop at East Orange in a train that does not run on Saturday: left out. A 't' without a time (Table 4) is a Saturday stop with no time given: left out. Table 6 prints Wharton for some of
the Table 3 trains: used, but not for No. 1106 (8.44, one minute before Dover). Netcong 6.07 a.m. (Table 6, over No. 608) is in no other table: an unnumbered train to Dover. Table 16 No. 1108 prints Hoboken 10.11, Table 3
No. 1106 10.05: 1108 is ended at Netcong. Table 16, Sunday 4.00 p.m. Newton - Branchville repeats the number 1113: unnumbered."""
import dlw_gen as g, re
from dlw_gen import T
g.NJ |= {'Lyndhurst', 'Mountain Lakes', 'Denville', 'Wharton', 'Lake Hopatcong', 'Andover', 'Newton', 'Lafayette', 'Branchville', 'Harrison', 'Roseville Avenue', 'Ampere', 'Watsessing Avenue', 'Bloomfield', 'Glen Ridge', 'Montclair',
         'Grove Street', 'East Orange', 'Orange', 'Highland Avenue', 'Mountain Station', 'South Orange', 'Maplewood', 'Millburn', 'Short Hills', 'Chatham', 'Madison', 'Convent', 'Morris Plains', 'New Providence', 'Murray Hill',
         'Berkeley Heights', 'Gillette', 'Stirling', 'Millington', 'Lyons', 'Basking Ridge', 'Bernardsville', 'Mine Brook', 'Far Hills-Bedminster', 'Peapack', 'Gladstone'}
DAY = {'X': 'Tue,Wed,Thu,Fri,Sat', 'T': 'Tue,Wed,Thu,Fri', 'K': 'Sat', 'S': 'Mon,Sun', 'A': 'daily', 'M': 'Tue,Wed,Thu,Fri,Sat,Sun', 'O': 'Mon', 'U': 'Tue,Wed,Thu', 'F': 'Fri'}
BOO = [('Hoboken', 1.0, 1), ('Kingsland', 8.5, 0), ('Lyndhurst', 9.2, 0), ('Passaic', 11.6, 1), ('Paterson', 16.1, 1), ('Boonton', 30.2, 1), ('Mountain Lakes', 32.2, 0), ('Denville', 34.9, 0), ('Rockaway', 36.6, 0), ('Dover', 39.1, 1)]
OUTER = [('Wharton', 41.1, 0), ('Lake Hopatcong', 46.4, 0), ('Netcong', 49.0, 1)]
WASH = [('Hackettstown', 57.8, 0), ('Washington', 67.6, 1)]; SUSX = [('Andover', 56.2, 0), ('Newton', 61.1, 1), ('Lafayette', 65.7, 0), ('Branchville', 70.5, 1)]
MONT = [('Hoboken', 1.0, 1), ('Harrison', 8.1, 0), ('Newark', 8.8, 1), ('Roseville Avenue', 10.0, 0), ('Ampere', 10.7, 0), ('Watsessing Avenue', 11.9, 0), ('Bloomfield', 12.6, 0), ('Glen Ridge', 13.2, 0), ('Montclair', 14.1, 1)]
ME = [('Hoboken', 1.0, 1), ('Newark', 8.8, 1), ('Roseville Avenue', 10.0, 0), ('Grove Street', 10.6, 0), ('East Orange', 11.0, 0), ('Brick Church', 11.6, 0), ('Orange', 12.5, 1), ('Highland Avenue', 13.2, 0), ('Mountain Station', 14.1, 0),
      ('South Orange', 14.9, 1), ('Maplewood', 16.2, 0), ('Millburn', 17.8, 0), ('Short Hills', 18.8, 0), ('Summit', 21.1, 1), ('Chatham', 24.5, 0), ('Madison', 26.5, 0), ('Convent', 28.7, 0), ('Morristown', 30.8, 1),
      ('Morris Plains', 33.0, 0), ('Denville', 37.3, 0), ('Dover', 39.1, 1)]
GLA = [('Hoboken', 1.0, 1), ('Newark', 8.8, 1), ('Summit', 21.1, 1), ('New Providence', 22.8, 0), ('Murray Hill', 24.4, 0), ('Berkeley Heights', 26.8, 0), ('Gillette', 28.1, 0), ('Stirling', 29.5, 0), ('Millington', 31.1, 0), ('Lyons', 32.8, 0),
       ('Basking Ridge', 34.6, 0), ('Bernardsville', 35.8, 1), ('Mine Brook', 38.5, 0), ('Far Hills-Bedminster', 40.0, 0), ('Peapack', 42.3, 0), ('Gladstone', 43.3, 1)]
NU = [0]
def mins(x): m = re.match(r'(\d+)\.(\d\d)([ap])$', x); return (int(m[1]) % 12 + (12 if m[3] == 'p' else 0)) * 60 + int(m[2])
def txt(t): t %= 1440; return f"{(t // 60 - 1) % 12 + 1}.{t % 60:02d}{'p' if t >= 720 else 'a'}"
def col(rows, kind, note=''):
    """'num day first-time-with-a/p rest...': the following times take the half of the day by running on (never more than 8 hours between calls); '-' passes; '.' not in the train's run; '+n' minutes after the first time"""
    def f(s, kind=kind, note=note):
        num, day, *v = s.split(); assert len(v) <= len(rows), s; out, last = [], None
        for r, x in zip(rows, v):
            if x in '-.': continue
            k = re.match(r'([fy~]*)(.*)$', x); s1, b = k[1], k[2]
            if b[-1] in 'ap': t = mins(b)
            elif '.' in b:
                t = mins(b + 'a'); t = min((q for q in (t, t + 720, t + 1440, t + 2160) if q >= last), default=None); assert t is not None and t - last < 480, (s, x)
            else: t = last - last % 60 + int(b); t += 60 if t < last else 0      # minutes only
            assert last is None or last <= t or last - t > 700, (s, x); last = t; out.append((r[0], s1, txt(t)))
        res = []
        for d, sat in ([(day, None)] if not any('y' in q for _, q, _ in out) else [('T', 0), ('K', 1)]):
            z = [(n, q.replace('y', ''), t) for n, q, t in out if sat != 0 or 'y' not in q]
            if num == '-': NU[0] += 1
            res.append(T('' if num == '-' else num, DAY[d], '', note, '; '.join(f'{n}={q}{t}' for n, q, t in z), kind, ('U%d' % NU[0] if num == '-' else 'No' + num) + ('k' if sat else '')))
        return res
    return lambda s, **k: [t for l in s.strip().split('\n') for t in f(l.strip(), **k)]
def adds(rows, off, spec, kind, note):
    """additional trains: 'day time[=Hoboken time] ...' ; off = minutes from Hoboken (or from the first station) by station"""
    res = []
    for a, b, l in spec:
        names = [r[0] for r in rows]; i, j = names.index(a), names.index(b)
        for w in l.split():
            day, x = w[0], w[1:]; pr = '='not in x; h = x.split('=')[-1]; t0 = mins(h); NU[0] += 1; d = {}
            for n in names[i:j + 1]:
                if n in off: d[n] = ('' if n == a and pr else '~') + txt(t0 + off[n] - off[a])
            res.append(dict(num='', days=DAY[day], name='', note=note + ('' if pr else f' Leaves New York (Barclay Street ferry) {x.split("=")[0]}.'), d=d, kind=kind, col=f'U{NU[0]}'))
    return res
AN = 'Additional train: only its first time is printed; the others are estimated from the local trains.'
rev = lambda R: R[::-1]
# Table 3 with Table 16
R3 = BOO + OUTER + WASH; B3 = col(R3, 'passenger')
W3 = B3("""1005 X 5.45a 6.04 07 15 25 58 7.03 11 - 19
1011 X 7.00a - 22 29 40 8.07 f11 - 21 31 36 47 57 9.12 30
1019 X 8.50a 9.09 12 18 28 58 10.03 10 - 17 - 31
1033 X . . . . . . . . . . . . 1.10p 26 42
1045 K 3.00p - 20 25 34 4.03 08 15 23 30 34 43 49 5.04 22
1041 T 3.00p 19 22 28 39 4.10 14 21 29 41 45 55 5.06 20
1049 X 4.03p 20 23 29 40 5.08 12 19 - 25
1053 T 4.30p - - - - 5.14 19 - - 33 - 45 52 6.07 24
1055 T 4.33p - - 53 5.02 - - - 39 48
1067 T 5.00p - - - - 50 54 6.02 10 20
1071 X 5.45p 6.00 02 08 17 44 48 55 7.03 11 - 23 30
1073 X 7.00p 15 18 25 35 8.04 08 15 - 22 - 34 41 55 9.10
1075 X 8.30p 45 47 53 9.02 29 33 40 - 46
1077 X 10.00p 15 17 23 32 59 11.03 10 18 25
1079 A 11.20p 35 37 43 52 12.19 f23 f30 - 36
1107 S 7.50a 8.05 08 15 23 52 56 9.04 14 22 f27 37 44 10.02 20
1111 S 9.45a 10.00 02 08 17 44 48 55 - 11.02 - 14
1117 S 5.00p 15 18 24 32 58 6.02 10 18 26 - 39 46 59 7.12""") + B3('1025 K 12.00p - 15 20 27 50 54 - - 1.05 - 21 27')
OB = dict(zip([r[0] for r in BOO], (0, 15, 17, 23, 32, 59, 63, 70, 78, 86)))
W3 += adds(R3, OB, [('Hoboken', 'Dover', 'K11.15a=11.32a K12.15p=12.32p T12.43p=1.00p S2.30p=2.45p S6.45p=7.00p S8.15p=8.30p'), ('Hoboken', 'Paterson', 'X3.00a=3.20a T4.34p T5.03p'), ('Hoboken', 'Passaic', 'T4.48p')], 'passenger', AN)
RS = BOO + OUTER + SUSX; S3 = col(RS, 'passenger'); D = '. ' * 12
WS = S3("""1029 X 11.00a 14 16 22 33 12.00p 05 12 20 29 33 45 55 1.10 26 35 2.05
1037 K 1.30p 45 47 53 2.02 29 33 40 - 47 - 3.00 10 23 33 44 57
1047 T 4.00p - - - - 48 53 - - 5.06 - 18 26 40 50
1063 K 4.30p 47 50 59 5.10 39 44 50 - 57 - 6.10 20 35 46
1113 S 12.00p 15 18 25 34 58 1.02 09 17 24 - 39 47 2.06 19""") + S3(f"""1061 U {D}5.53p 6.06 17
1061 F {D}5.53p 6.06 17 27 40""", note='From Hoboken with No. 1053 (Hoboken 4.30 p.m.).') + S3(f'1109 S {D}9.50a 10.05 15 f25 37', note='From Hoboken with No. 1107 (Hoboken 7.50 a.m.).') + \
     S3(f'1125 S {D}6.53p 7.10 20', note='From Hoboken with No. 1117 (Hoboken 5.00 p.m.).') + S3(f'- S {D}. . 4.00p f11 22')
WS[6]['col'] = 'No1061f'
for t in W3:
    if t['num'] == '1033': t['note'] = 'From Hoboken with No. 1029 (Hoboken 11.00 a.m.).'
RM = ME + OUTER + SUSX
WM = col(RM, 'passenger')("""1009 X 3.05a 29 34 - 42 - 51 - - 58 4.04 - - 21 27 33 - 48 54 5.03 18 24 34 51 6.17 39 f48 7.13
1105 S 3.30a 44 49 - 53 - 58 - - 4.03 07 - - 16 22 27 - 35 40 48 56 5.01 09 26 39 51 f6.00 34""")
E3 = col(rev(R3), 'passenger')("""1006 X . . . . . 4.35a 41 51 56 5.00 27 37 43 46 6.04
1008 X . . . . . . . . . . 6.06a 16 22 25 41
1010 X . . . . . 5.30a 38 49 54 57 6.22 31 37 40 56
1012 X . . . . . 5.47a 53 6.03 08 12 39 y47 53 55 7.11
1014 T . . . . . 5.55a 6.03 16 21 25 - 58 - - 7.19
1016 T 5.25a 44 6.00 09 f16 22 - - 33 37 56 - - - 7.22
1018 K 5.25a 44 6.00 09 - 22 - - 33 37 7.01 08 12 14 30
- X . . 6.07a 17 f27 ~33
1026 X . . . . . 8.00a - 07 12 16 39 47 53 55 9.12
1030 X 10.00a 17 33 40 47 53 - - 11.03 07 29 36 41 - 57
1036 X . . . . . 12.35p 41 51 56 1.03 28 37 44 47 2.10
1044 X . . . . . 2.50p 57 3.07 11 21 47 58 4.05 09 27
1054 X 3.25p 44 4.02 08 15 22 - 29 33 39 5.03 11 18 22 42
1056 X . . . . . 6.10p - 17 22 26 48 56 7.02 05 22
1062 X 9.40p 54 10.08 13 - 25 - 32 f36 40 11.04 12 17 19 38
1104 S . . . . . 5.47a 53 6.03 08 12 39 47 53 55 7.11
1106 S 7.50a 8.07 24 30 - 45 51 9.01 06 10 33 41 47 49 10.05
1112 S . . . . . 10.53a 59 11.09 13 17 39 48 54 57 12.11
1116 S . . . . . 12.30p - 36 41 45 1.09 17 23 26 41
1118 S . . . . . 2.40p 46 56 3.01 05 30 38 44 47 4.03
1124 S 3.40p 56 4.14 20 f29 35 42 51 56 5.01 29 36 42 44 6.03
1126 S . . 5.50p 57 - 6.10 - 17 23 28 53 7.01 07 10 25""")
E3 += adds(rev(R3), {'Paterson': 0, 'Passaic': 10, 'Lyndhurst': 16, 'Kingsland': 19, 'Hoboken': 35}, [('Paterson', 'Hoboken', 'T4.51a'), ('Passaic', 'Hoboken', 'T7.09a T5.38p')], 'passenger', AN)
F = col(rev(RS), 'passenger')
ES = F("""1024 X . . 5.55a 6.04 21 31 - 43 - - 55 7.01 23 30 34 - 52
1028 X 7.43a 55 8.04 14 28 40 48 53 9.00 10 15 20 44 52 58 10.00 18
1128 S 7.25p 37 48 59 8.14 28 - 9.00 - 06 11 16 41 51 57 10.00 17""") + F('1022 X . . 5.26a 35 51', note='To Hoboken with No. 1016 (Saturday No. 1018).') + F('1050 X 3.05p 17 33 43 4.00', note='To Hoboken with No. 1054.') + \
     F('1108 S 7.30a 44 57 8.08 21', note='To Hoboken with No. 1106.') + F('1120 S 3.05p 29 41 53 4.12', note='To Hoboken with No. 1124.')
# Table 4
M = 'motor'; C4 = col(MONT, M)
W4 = C4("""105 M 12.50a - 1.03 06 08 10 12 14 17
107 X 5.17a 27 37 41 43 45 53 f56 6.00
109 T 5.50a 6.01 05 08 10 12 15 18 21
111 X 6.15a 27 29 32 34 36 38 40 43
113 X 6.48a 7.00 05 08 10 12 14 16 19
115 T 7.10a 21 23 26 28 30 32 f34 37
117 X 7.35a 46 48 51 53 55 57 59 8.02
119 X 8.15a - 28 31 33 35 37 39 42
121 X 8.45a - 58 9.01 03 05 07 09 12
123 X 9.15a - 28 31 33 35 37 39 42
125 X 9.45a - 58 10.01 03 05 07 09 12
127 X 10.15a - 28 31 33 35 37 39 42
129 X 10.45a 56 58 11.01 03 05 07 09 12
131 X 11.15a - 28 31 33 35 37 39 42
133 X 11.45a f56 58 12.01 03 05 07 09 12
135 X 12.15p - 28 31 33 35 37 39 42
139 X 12.45p 56 58 1.01 03 05 07 09 12
143 X 1.15p - 28 31 33 35 37 39 42
145 X 1.45p f56 58 2.01 03 05 07 09 12
147 X 2.15p f26 28 31 33 35 37 39 42
149 X 3.03p 15 17 20 22 24 26 28 31
151 X 3.37p 48 50 - 54 56 58 4.00 03
153 T 4.03p 15 17 20 22 24 26 28 31
155 X 4.15p 26 28 31 34 37 39 41 44
157 T 4.30p - - - - - - 49 52
159 T 4.37p - - 52 55 58 5.00 02 05
163 X 4.45p 57 59 5.02 04 06 09 11 14
165 T 5.00p - - - - - - 19 22
167 X 5.05p - 18 21 23 25 28 30 33
169 T 5.23p - - - 40 42 44 46 49
171 X 5.45p 57 59 6.02 04 06 08 10 13
173 X 6.17p - 30 33 35 37 39 41 43
175 X 6.45p - 58 7.01 03 05 07 09 12
177 X 7.15p f26 28 31 33 35 37 39 42
179 X 7.50p - 8.03 06 08 10 12 14 17
181 X 8.15p f27 29 32 35 37 39 41 44
183 X 8.45p - 58 9.01 03 05 07 09 12
185 X 9.15p f26 28 31 33 35 37 39 42
187 X 9.45p - 58 10.01 03 05 07 09 12
189 X 10.15p - 32 35 37 39 43 45 48
191 X 10.45p - 58 11.01 03 05 07 09 12
193 X 11.15p 26 28 31 33 35 37 39 42
195 A 11.45p - 58 12.01 03 05 07 09 12
715 S 12.30p f41 43 46 48 50 52 54 57
717 S 1.30p - 43 46 48 50 52 54 57
729 S 6.30p - 43 46 48 50 52 54 57
731 S 7.00p - 14 17 19 21 23 25 27
733 S 7.30p - 44 47 49 51 53 55 57
735 S 8.00p - 14 17 19 21 23 25 27
737 S 8.30p 42 44 47 49 51 53 55 57
739 S 9.30p - 43 46 48 50 52 54 57
741 S 10.30p - 43 46 48 50 52 54 57""")
nm = lambda R: [r[0] for r in R]
def plus15(l): return ' '.join(f'S{x}={txt(mins(x) + 15)}' for x in l.split())
W4 += adds(MONT, {k: v for k, v in zip(nm(MONT), (0, None, 13, 16, 18, 20, 22, 24, 27)) if v is not None}, [('Hoboken', 'Montclair', plus15('6.00a 7.00a 8.15a 9.15a 10.15a 11.15a 2.15p 3.15p 4.15p 5.15p 5.45p'))], M, AN)
E4 = col(rev(MONT), M)("""102 M 12.01a 03 05 07 09 11 14 - 27
104 A 12.30a 32 34 36 38 40 43 - 56
106 M 1.40a 42 44 46 48 50 53 - 2.06
108 X 4.57a 59 5.01 03 05 07 10 12 24
110 X 5.45a 47 49 51 53 55 58 6.00 12
112 X 6.20a 22 24 26 29 31 34 36 49
114 T 6.35a 37 40 42 44 46 48 - 7.02
116 X 6.46a 48 - - 52 54 - - 7.09
120 T 6.53a 55 57 59 7.01 03 - 08 19
122 T 7.05a 07 - - - - - - 25
124 X 7.07a 10 12 14 17 19 22 24 37
126 T 7.17a 19 21 23 25 - - - 42
128 X 7.32a 34 - - - 38 - - 53
130 T 7.46a 48 50 52 54 56 59 - 8.11
132 X 8.14a 16 18 20 22 24 27 - 40
134 T 8.30a 32 34 36 38 40 43 - 56
136 X 9.00a 02 04 06 08 10 13 - 26
138 X 9.30a 32 34 36 38 40 43 f45 56
142 X 10.30a 32 34 36 38 40 43 - 56
144 X 11.00a 02 04 06 08 10 13 f15 26
150 X 12.00p 02 04 06 08 10 13 - 26
154 X 1.00p 02 04 06 08 10 13 15 26
156 X 1.30p 32 34 36 38 40 43 45 56
158 X 2.00p 02 04 06 08 10 13 15 26
160 X 2.30p 32 34 36 38 40 43 45 56
162 X 3.00p 02 04 06 08 10 13 15 26
164 X 3.52p 54 56 58 4.01 03 05 07 18
166 X 4.13p 15 17 20 23 25 28 30 46
170 X 5.07p 09 11 13 16 18 21 23 34
172 X 5.28p 30 32 34 37 39 42 - 56
174 T 6.00p 02 04 06 08 10 13 15 26
178 X 7.12p 14 16 18 20 22 25 - 39
180 X 8.00p 02 04 06 08 10 13 - 26
186 X 9.30p 32 34 36 38 40 43 f45 56
188 X 10.00p 02 04 06 08 10 13 - 26
190 X 10.30p 32 34 36 38 40 43 - 56
192 X 11.04p 06 08 10 12 14 17 f19 30
194 X 11.30p 32 34 36 38 40 43 - 56""")
E4 += adds(rev(MONT), {k: v for k, v in zip(nm(rev(MONT)), (0, 2, 4, 6, 8, 10, 13, None, 26)) if v is not None}, [('Montclair', 'Hoboken', 'S6.15a S7.15a S8.15a S9.15a X10.00a S10.15a S11.15a X11.30a S12.15p X12.30p S1.15p S2.15p S3.15p S4.15p T4.40p S5.15p '
           'S6.15p X6.30p S6.45p S7.15p S7.45p S8.15p X8.30p S8.45p X9.00p S9.15p S10.15p S11.15p')], M, AN)
# Table 6
LW = '+13 16 17 19 21 23 25 27 29 31 34 36 40 46 49 53 57 61 69 75'
OW = dict(zip(nm(ME), (0, 13, 16, 17, 19, 21, 23, 25, 27, 29, 31, 34, 36, 40, 46, 49, 53, 57, 61, 69, 75))); OE = dict(zip(nm(rev(ME)), (0, 6, 14, 18, 21, 24, 28, 34, 38, 40, 43, 46, 48, 50, 52, 54, 56, 57, 59, 62, 75)))
OE2 = dict(zip(nm(rev(ME)), (0, 6, 13, 17, 20, 23, 27, 33, 37, 39, 42, 45, 47, 49, 51, 53, 55, 56, 58, 61, 73)))
def std(R, off, l):                                               # columns printed exactly to the pattern (checked against the scan)
    return [T('' if n == '-' else n, DAY[d], '', '', '; '.join(f'{k}={txt(mins(t) + v)}' for k, v in off.items()), M, ('No' + n) if n != '-' else 'P' + d + t.replace('.', '')) for n, d, t in (w.split('/') for w in l.split())]
W6 = std(ME, OW, '609/X/8.00a 611/X/9.00a 613/X/10.00a 615/T/11.00a 619/K/11.17a 627/X/1.00p 649/X/7.00p -/S/8.00a -/S/10.00a -/S/12.00p') + col(ME, M)("""605 X 6.05a 22 25 - 28 30 37 - 40 42 46 49 - 59 7.05 12 16 24 28 37 45
607 X 7.15a 28 31 32 34 36 38 40 42 44 46 49 51 55 8.01 04 08 12 16 24 30
617 K 11.10a 23 - - - - - - - - - - - 39 44 47 51 55 59 12.07 13
621 T 12.00p 14 17 18 20 22 25 27 29 32 35 38 40 45 51 54 58 1.02 06 14 20
681 K 12.03p 16 - - - - - - - - 27 30 32 37 43 46 50 54 58 1.06 12
625 K 12.39p 52 - - - - - - - - - - 1.06 10 16 20 24 28 32 40 46
629 X 2.00p 14 17 19 22 24 28 30 32 35 38 41 43 48 53 56 3.00 04 08 15 21
631 T 2.40p 53 - - - - - - - 3.02 05 08 11 16 22 25 29 33 37 45 51
633 X 3.15p 28 - - - y32 - - - y36 y37 y39 41 46 52 55 59 4.03 13 21 28
635 T 3.35p 48 - - - - - - - - - - - 4.05 10 13 17 21 25 33 40
637 T 4.07p 20 - - - - - - - - 31 34 36 - 45 48 52 56 5.00 08 14
639 T 4.30p - - - - - - - - - - - - - - 5.04 08 12 19 26 34
641 T 4.37p 50 - - - - - - - - - - 5.07 12 17 21 25 29 33 40 46
685 K 4.37p 50 53 54 56 58 5.00 02 04 06 08 11 ~12 ~15 ~19 21 25 29 33 40 46
533 T 4.51p 5.03 - - - - - - - - - - - 22 27 30 34 38 42
645 X 5.17p 30 - - - - - - - - y39 y41 y44 48 53 56 6.00 04 08 17 23
535 X 5.45p 58 y6.00 02 04 06 08 10 12 14 16 19 21 25 31 34 38 42
647 X 6.15p 27 - - - 32 - - - 36 39 42 44 48 53 56 7.00 04 08 16 22
651 X 7.30p 43 - - 47 49 51 53 55 57 59 8.02 04 08 13 16 20 24 28 35 46
653 X 8.30p 43 46 47 49 51 54 56 58 9.00 02 05 07 12 18 22 26 30 34 42 48
655 X 9.30p 43 46 47 49 51 53 55 57 59 10.01 04 06 10 16 19 23 27 31 39 45
657 X 11.22p - - - - - - - - - - - - 50 55 58 12.02 06 10 17 23
603 M 12.05a 19 22 23 25 27 29 31 33 35 37 40 42 46 52 56 59 1.03 07 15 22
- S 2.00p 13 16 17 19 21 24 26 28 30 32 35 37 42 47 50 54 58 3.02 09 15
- S 5.00p 13 16 17 19 21 23 25 27 29 31 34 36 40 46 50 53 57 6.01 09 15
- S 8.00p 13 16 17 19 21 23 25 27 29 31 34 36 40 46 50 53 57 9.01 09 15
- S 9.00p 13 16 17 19 21 23 25 27 29 32 35 37 41 47 51 54 58 10.01 09 15
- S 10.00p 13 16 17 19 21 23 25 27 29 31 34 36 40 46 50 53 57 11.01 09 15""")
W6 += adds(ME, OW, [('Hoboken', 'Orange', 'T6.43a=7.00a'), ('Hoboken', 'South Orange', 'K11.52a=12.09p X2.15p=2.34p X2.30p=2.47p K2.58p=3.17p X3.28p=3.47p T4.00p T4.15p T4.25p T4.36p T4.47p T4.55p T5.05p X5.15p'),
           ('Hoboken', 'Summit', 'X6.13a=6.30a K12.15p=12.32p T2.58p=3.17p X6.13p=6.30p X7.43p=8.00p X10.43p=11.17p X11.15p=11.47p T5.00p T5.15p'), ('Hoboken', 'Short Hills', 'T4.53p'), ('Hoboken', 'Millburn', 'T4.32p T4.45p T5.30p'),
           ('Hoboken', 'Morristown', 'X5.00a=5.17a X8.08a=8.25a X9.10a=9.27a X10.13a=10.30a X11.13a=11.30a T12.13p=12.30p X1.13p=1.30p X3.28p=3.45p S6.15p=6.30p S7.15p=7.30p S8.15p=8.30p X9.43p=10.00p T4.15p K4.17p T4.22p'),
           ('Hoboken', 'Morris Plains', 'O12.30a=12.45a M1.00a=1.15a X10.13p=10.30p'),
           ('Hoboken', 'Dover', 'S6.30a=6.45a S8.45a=9.00a S10.45a=11.00a S12.45p=1.00p K2.15p=2.32p S2.45p=3.00p S3.45p=4.00p S5.45p=6.00p S6.45p=7.00p S11.15p=11.47p')], M, AN)
E6 = std(ME, OE, '614/X/8.56a 616/X/9.56a 618/X/10.56a 620/X/12.06p 622/X/12.56p -/S/7.56a -/S/8.56a -/S/12.06p -/S/1.56p -/S/2.56p') + std(ME, OE2, '638/X/6.58p 640/X/7.58p 642/X/8.58p -/S/5.58p -/S/6.58p -/S/8.58p -/S/9.58p') + col(rev(ME), M)("""600 X 4.06a 12 19 23 26 30 34 40 44 46 49 52 54 56 58 5.00 02 03 05 08 21
502 X . . . 5.09a f12 15 19 25 29 31 34 36 38 40 42 44 46 48 - 51 6.05
602 X 5.22a 28 35 39 42 45 49 58 6.02 04 07 09 y11 y12 13 15 17 19 21 24 37
504 T . . . 6.02a f05 09 13 19 23 25 28 31 - 34 - - - - - 41 55
604 T 6.00a 06 14 18 21 25 29 - - - - - - - - - - - - 50 7.04
506 T . . . 6.35a 38 42 46 52 56 - - - - - - - - - - 7.10 24
606 T 6.27a 33 41 45 - 51 - - - 7.05 - - - - - - - - - 17 30
508 T . . . 6.50a 53 57 7.01 07 - - 15 - - - - - - - - 26 38
608 X 6.46a 52 59 7.03 06 10 14 20 - - y28 - - - - - - - - 39 52
510 T . . 7.17a 21 24 28 - 36 - - - - - - - - - - - - 8.03
610 X 7.18a 24 32 36 39 43 47 53 57 - - - - - - - - - - 8.10 23
612 X 7.57a 8.03 11 15 18 21 25 30 - - - - - - - - - - - 47 9.01
512 X . . . 8.44a 47 50 54 9.00 04 06 09 12 14 16 18 20 22 23 25 28 41
624 X 2.00p 07 13 19 22 26 30 36 40 42 45 48 50 52 55 57 3.00 01 03 06 20
626 X 3.04p 10 18 22 25 29 33 41 45 47 50 52 y53 y54 56 58 y59 y4.00 y01 03 16
630 X 3.35p 41 48 52 55 59 4.02 08 15 18 21 24 y25 27 y28 y29 y30 y31 y32 34 48
632 X 4.25p 31 38 42 45 48 52 58 5.02 04 07 10 - - - - - - - 19 31
634 X 5.23p 29 36 40 43 46 50 56 6.00 02 05 08 10 12 14 16 18 20 22 25 38
636 X 5.56p 6.02 10 14 17 20 24 30 34 36 39 42 44 46 48 50 52 53 55 58 7.11
644 X 10.00p 06 13 17 f20 23 26 32 36 38 41 44 46 48 50 52 54 55 57 11.00 12
646 X 10.58p 11.04 11 15 f18 21 25 31 35 37 40 43 45 47 49 51 53 54 56 59 12.11
- S 3.51p 57 4.05 10 12 15 19 25 29 31 34 37 39 41 43 45 47 48 50 53 5.06
- S 4.38p 44 51 55 58 5.01 05 11 15 17 20 23 25 27 29 31 33 34 36 39 52
- S 7.58p 8.04 11 15 18 21 25 31 35 37 40 43 45 47 49 51 53 54 56 9.00 12""")
E6 += adds(rev(ME), OE, [('Orange', 'Hoboken', 'T6.42a T7.10a'), ('South Orange', 'Hoboken', 'X5.10a T6.15a T6.41a T6.47a T7.22a T7.29a T3.58p T4.29p X5.14p'), ('Maplewood', 'Hoboken', 'T6.59a'), ('Millburn', 'Hoboken', 'X6.45a X7.45a'),
           ('Summit', 'Hoboken', 'M12.50a T6.36a K6.40a T7.01a T7.15a K7.21a T7.25a X8.00a X8.31a K7.01p X9.01p'), ('Morristown', 'Hoboken', 'X9.44a X10.44a X11.44a X12.44p X1.44p X2.44p X5.14p S6.45p S7.45p'),
           ('Morris Plains', 'Hoboken', 'X2.18a S2.26a X11.40p'), ('Dover', 'Hoboken', 'S4.57a S5.51a K5.54a K6.24a S6.56a S9.56a S10.56a S12.56p')], M, AN)
# Table 17
CG = col(GLA, M); GN = 'From Hoboken by the Morristown train.'
W17 = CG("""405 X 6.00a 13 44 47 52 58 f7.01 04 08 18 22 25 f29 32 36 38
409 X 9.05a 18 50 57 10.00 04 07 10 13 17 20 23 f27 30 34 36
413 K 11.47a 12.00p 18 21 24 27 30 32 35 41 44 47 f51 54 58 1.00
429 T 4.17p 31 49 - - - - - - - 5.07 10 14 17 21 23
433 T 4.53p 5.05 - 27 30 34 37 39 42 45 48 51 f55 58 6.02 04
483 K 4.53p 5.06 33 36 39 43 46 48 51 54 57 6.00 f04 07 11 13
441 X 9.00p 13 43 46 52 56 59 10.01 04 07 10 13 f17 20 24 26""") + CG("""403 X . . 4.45a f48 51 f55 f58 f5.00 f03 f06 f09 13 f17 22 f26 28
407 X . . 8.00a 03 06 13 15 18 22 25 28 31 f35 38 42 44
411 X . . 11.20a 27 30 34 37 39 42 45 50 53 f57 12.00 04 06
417 T . . 12.50p 57 1.00 04 07 10 13 17 20 23 f27 30 34 36
419 K . . 1.15p 18 22 26 28 31 34 37 40 43 f47 54 58 2.00
421 X . . 2.13p 16 22 26 28 30 33 35 38 40 f44 47 51 53
423 X . . 3.48p - - - - - - - 4.07 10 14 17 21 23
425 K . . 3.52p 55 58 4.01 04 07 10 15 18 21 f25 28 32 34
427 T . . 4.09p 12 15 19 22 26 29 32 35 39 f43 46 51 53
431 T . . 4.52p 54 58 5.02 05 07 10 13 15 19 f22 f26 f30 32
435 T . . 5.50p 53 56 6.00 03 05 08 11 14 17 f21 24 28 30
437 T . . 6.50p 53 56 7.00 03 05 08 11 14 17 f21 24 28 30
439 X . . 8.10p 13 16 20 23 25 28 31 34 37 f41 44 48 50
443 K . . 11.55p 58 12.01 05 08 10 13 16 19 22 f26 29 33 35
809 S . . 10.43a 46 49 53 56 58 11.01 04 07 10 f14 17 21 23
813 S . . 5.43p 46 49 53 56 58 6.01 04 07 10 f14 17 21 23
815 S . . 8.43p 46 49 53 56 58 9.01 04 07 10 f14 17 21 23""", note=GN)
OG = dict(zip(nm(GLA)[2:], (0, 3, 6, 10, 13, 15, 18, 21, 24, 27, 31, 34, 38, 40)))
x = adds(GLA, OG, [('Summit', 'Gladstone', 'S=7.43a S=12.43p S=11.30p')], M, '')
for t, a, b in zip(x, ('6.30 a.m.', '11.45 a.m.', '10.15 p.m.'), ('8.23a', '1.23p', '12.10a')):
    t['note'] = f'Additional train: leaves New York (Barclay Street ferry) {a}; only that and the arrival at Gladstone are printed. ' + GN; assert t['d']['Gladstone'] == '~' + b; t['d']['Gladstone'] = b
W17 += x
CG = col(rev(GLA), M); GT = 'To Hoboken by the Morristown train.'
E17 = CG("""404 T 5.46a 48 52 f55 59 6.01 04 07 10 12 15 19 22 27 46 7.00
480 K 5.46a 48 52 f55 59 6.01 04 07 10 12 15 19 22 30 58 7.11
406 T 6.04a 06 10 f13 18 20 23 26 29 31 34 38 41 46 7.03 17
482 K 6.17a 19 23 f27 31 34 37 41 44 46 48 53 56 7.02 29 42
408 T 6.27a 29 33 f37 41 44 47 51 54 56 7.00 04 07 12 28 41
410 X 6.55a 57 7.02 - 11 13 - 19 - - - - - y34 50 8.02
426 X 3.48p 50 54 f57 4.03 07 13 18 26 29 32 36 39 42 5.12 26
428 T 5.48p 50 58 f6.02 07 14 17 20 23 25 28 32 35 7.01 29 41
430 X 7.15p 17 24 f27 31 33 36 39 42 45 48 52 55 8.01 29 41
432 X 9.18p 20 24 f27 31 33 36 39 42 45 48 52 55 10.01 29 41
810 S 3.43p 45 49 f52 56 58 4.01 04 07 10 13 17 20 23 47 59""") + CG("""400 X 3.57a f59 4.02 f05 10 12 f15 f18 f21 f23 f26 f29 f32 40
402 X 5.16a 18 22 f25 29 31 34 37 40 42 45 49 52 58
412 X 7.43a 45 49 f52 56 58 8.01 04 07 10 13 17 20 30
414 X 9.18a 20 24 f27 31 33 36 39 42 45 48 52 55 10.00
416 X 10.48a 50 54 f57 11.01 03 06 09 12 15 18 22 25 30
420 X 12.18p 20 23 f26 30 34 37 39 42 45 48 52 55 1.00
422 X 1.48p 50 54 f57 2.01 03 06 09 12 15 18 22 25 36
424 X 2.57p 59 3.03 f06 10 12 15 18 21 23 26 30 33 41
434 K 10.48p f50 54 f57 11.01 03 06 09 12 f15 18 22 f25 31
804 S 6.48a 50 54 f57 7.01 03 06 09 12 15 18 22 25 30
806 S 9.48a 50 54 f57 10.01 03 06 09 12 15 18 22 25 30
808 S 11.48a 50 54 f57 12.01 03 06 09 12 15 18 22 25 40
812 S 7.44p 46 50 f53 57 59 8.02 05 08 11 14 18 21 31""", note=GT)
if __name__ == '__main__':
    P = [('t003w', 'Table 3 westward, Boonton line and Washington', R3, W3, 0), ('t003ws', 'Tables 3 and 16 westward, Hoboken - Boonton - Branchville', RS, WS, 0), ('t006ws', 'Tables 6 and 16 westward, Hoboken - Morristown - Branchville', RM, WM, 0),
         ('t003e', 'Table 3 eastward', R3, E3, 1), ('t003es', 'Tables 16 and 3 eastward, Branchville - Boonton - Hoboken', RS, ES, 1), ('t004w', 'Table 4 westward, Montclair Branch', MONT, W4, 0), ('t004e', 'Table 4 eastward', MONT, E4, 1),
         ('t006w', 'Table 6 westward, Morris and Essex Division', ME, W6, 0), ('t006e', 'Table 6 eastward', ME, E6, 1), ('t017w', 'Table 17 westward, Gladstone Branch', GLA, W17, 0), ('t017e', 'Table 17 eastward', GLA, E17, 1)]
    for k, title, R, TT, r in P:
        c = [t['col'] for t in TT]
        for i, t in enumerate(TT):
            if c.index(t['col']) != i: t['col'] += 'b'
        assert len({t['col'] for t in TT}) == len(TT), k; g.write(f'dlw_{k}.csv', title, R, TT, bool(r)); print(k, len(TT))
