HEAD = ['# Boston & Maine Table 7, Boston to Concord, N.H., week-day schedules (New Hampshire Division, by Lowell), Official Guide, May 1948, page 101 (April 25, 1948; Brendan\'s',
        '# image, 18 Dec 2026; private repo scans/og1948_bm/). EASTERN STANDARD TIME. Miles as printed (Winchester Highlands 9.0 is on the main line; Woburn Highlands, Woburn and',
        '# North Woburn on the Woburn loop). Signs: dagger daily except Sunday; d daily except Saturday and Sunday; k Saturday only; f on signal; z stops to leave passengers;',
        '# square: will not run May 31, June 17, July 5, Sept. 6, Oct. 12; moon: will not run May 31, July 5, Sept. 6; diamond: also runs May 31, June 17, July 5, Sept. 6, Oct. 12;',
        '# triangle: no checked baggage (not a day sign in this table); g stops on those holidays only: left out (No. 303 at Woburn); a: by connecting motor coach (No. 315 Nashua -',
        '# Manchester - Concord: not entered, a bus). No. 3 "Winnipesaukee" runs July 5 and Sept. 6 only: entered for Monday 5 July. Additional trains printed with the Boston time',
        '# only (Winchester Highlands k12.15, 4.30, d5.00 p.m.; Woburn 4.05 p.m.): arrivals estimated from the table\'s other trains (Claude).']
_N = ['Boston, Mass.', 'West Medford, Mass.', 'Wedgemere, Mass.', 'Winchester, Mass.', 'Woburn Highlands, Mass.', 'Woburn, Mass.', 'North Woburn, Mass.', 'Winchester Highlands, Mass.',
      'Wilmington, Mass.', 'Silver Lake, Mass.', 'North Billerica, Mass.', 'Lowell, Mass.', 'Tyngsboro, Mass.', 'Nashua (Union Station), N.H.', 'Manchester, N.H.', 'Concord, N.H.']
_M = [0, 5.5, 7.3, 7.8, 9.5, 10.0, 12.2, 9.0, 15.2, 16.6, 21.8, 25.6, 32.1, 39.0, 55.7, 73.3]
_P = {'Boston, Mass.', 'Winchester, Mass.', 'Woburn, Mass.', 'Wilmington, Mass.', 'Lowell, Mass.', 'Nashua (Union Station), N.H.', 'Manchester, N.H.', 'Concord, N.H.'}
ROWS = [(m, n, int(n in _P), 'NH' if 'N.H.' in n else 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 7, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
X, D = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri'
W = '{} - - - - - - - - - - {} - {} {} {}'           # Boston, Lowell, Nashua, Manchester, Concord
T = [
('1', '1', 'ex Sun', 'a', 'passenger', '', SRC, W.format('1.50', '2.45', '3.15', '3.45', '4.10')),
('303', '303', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '5.00 5.13 - 5.21 - - - - 5.35 - 5.49 6.07 6.21 6.44 7.14 7.40')),
('3303', '3303', D, 'a', 'passenger', '', SRC + NX, C(0, '5.40 5.54 - 5.59 6.04 6.08 6.12 - 6.18')),
('305', '305', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '6.33 6.45 - 6.52 - 7.01 - - 7.14 - 7.26 7.38 - 8.02 8.30 8.55')),
('3307', '3307', D, 'a', 'passenger', '', SRC + NX, C(0, '7.11 7.23 - 7.29 7.33 7.35')),
('3', '3', 'Mon', 'a', 'passenger', 'Winnipesaukee', SRC + ' Runs July 5 and Sept. 6 only.', W.format('7.50', '8.23', '8.42', '9.05', '9.30')),
('5', '5', 'ex Sun', 'a', 'passenger', '', SRC, W.format('8.00', '8.33', '8.52', '9.15', '9.40')),
('3309', '3309', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '9.00 9.11 9.15 9.17 - 9.22 - - 9.31 - - 9.45')),
('3311', '3311', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '10.00 10.11 - 10.16 - 10.22 10.27 - 10.33 - 10.43 10.50')),
('311', '311', 'Sat', 'a', 'passenger', '', SRC, C(0, '11.25 - - - - - - - - - - 11.57')),
('307', '307', 'ex Sun', 'a', 'passenger', '', SRC, W.format('11.30', '12.04', '12.24', '12.47', '1.10')),
('3315', '3315', X, 'a', 'passenger', '', SRC + NX, C(0, '11.40 11.52 11.56 11.58 12.03 12.06 12.11 - 12.17')),
('3317', '3317', 'Sat', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '12.05 - - 12.19 12.24 12.26 - - 12.37 f12.41 12.50 12.57')),
('3319', '3319', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '12.40 12.51 12.55 12.57 1.02 1.04 1.10 - 1.16')),
('309', '309', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '1.00 - - 1.13 - - - z1.15 1.27 1.30 1.40 1.47')),
('3321', '3321', D, 'p', 'passenger', '', SRC + NX, C(0, '1.31 1.42 1.47 1.49 1.54 1.57 2.02 - 2.09')),
('3323', '3323', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '2.05 2.17 - 2.22 - 2.29 - - 2.39 - - 2.55')),
('3325', '3325', X, 'p', 'passenger', '', SRC + NX, C(0, '2.50 3.03 3.06 3.09 3.14 3.17 3.24 - 3.30')),
('3327', '3327', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '3.18 3.29 3.33 3.36 3.41 3.44 3.50 - 3.57 4.01 4.10 4.20')),
('313', '313', 'ex Sun', 'p', 'passenger', '', SRC, W.format('3.30', '4.03', '4.23', '4.45', '5.10')),
('3329', '3329', X, 'p', 'passenger', '', SRC + ' Not on May 31, July 5, Sept. 6.', C(0, '3.45 3.57 4.01 4.04 4.10 4.13 4.19 - 4.25')),
('315', '315', D, 'p', 'passenger', '', SRC + NX + ' No checked baggage. Manchester and Concord by connecting motor coach (not drawn).', C(0, '4.14 - - - - - - - - - - 4.47 4.58 5.07')),
('3333', '3333', D, 'p', 'passenger', '', SRC + ' Not on May 31, July 5, Sept. 6. No checked baggage.', C(0, '4.17 4.31 4.36 4.39 4.46 4.50 4.57 - 5.04')),
('319', '319', D, 'p', 'passenger', '', SRC + NX, C(0, '4.40 - - 4.57 - - - - 5.11 5.15 5.23 5.32')),
('321', '321', 'Mon,Sat', 'p', 'passenger', '', SRC + ' Saturday only, also May 31, June 17, July 5, Sept. 6, Oct. 12. No checked baggage.', C(0, '4.40 - - 4.56 - - - - 5.07 5.11 5.19 5.27 - 5.45')),
('3335', '3335', 'ex Sun', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '4.50 5.01 5.05 5.07 5.13 5.17 5.24 - 5.30')),
('3337', '3337', D, 'p', 'passenger', '', SRC + NX, C(0, '5.15 5.26 5.30 5.32 5.38 5.41 5.48 - 5.54')),
('323', '323', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '5.35 - - 5.48 - - - 5.51 6.02 6.06 6.14 6.22')),
('3339', '3339', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '6.00 6.14 6.18 6.20 6.26 6.29 6.35 - 6.42')),
('3341', '3341', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '6.50 7.01 - 7.06 - 7.11 - - 7.22 - 7.32 7.39')),
('325', '325', 'ex Sun', 'p', 'passenger', '', SRC, W.format('7.45', '8.20', '8.40', '9.05', '9.30')),
('3351', '3351', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '7.50 8.01 8.05 8.08 8.13 8.16 8.22 - 8.28')),
('3343', '3343', 'ex Sun', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '8.50 9.01 9.05 9.08 9.13 9.16 9.22 - 9.28 z9.31 9.39 9.46')),
('3345', '3345', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '9.50 10.02 10.06 10.08 10.13 10.15 10.21 - 10.26 - - 10.41')),
('329', '329', 'ex Sun', 'p', 'passenger', '', SRC, W.format('10.30', '11.03', '11.22', '11.45', '12.10')),
('3347', '3347', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '10.50 11.02 11.06 11.08 11.13 11.15 z11.21 - 11.26 - 11.34 11.42')),
('A1215', 'Train', 'Sat', 'p', 'passenger', '', SRC + ' Additional train: Boston 12.15 p.m. for Winchester Highlands, Saturday only (arrival estimated). No checked baggage.', C(0, '12.15 - - - - - - 12.30')),
('A0405', 'Train', D, 'p', 'passenger', '', SRC + ' Additional train: Boston 4.05 p.m. for Woburn (arrival estimated).' + NX, C(0, '4.05 - - - - 4.26')),
('A0430', 'Train', D, 'p', 'passenger', '', SRC + ' Additional train: Boston 4.30 p.m. for Winchester Highlands (arrival estimated).' + NX, C(0, '4.30 - - - - - - 4.45')),
('A0500', 'Train', D, 'p', 'passenger', '', SRC + ' Additional train: Boston 5.00 p.m. for Winchester Highlands, daily except Saturday and Sunday (arrival estimated).' + NX, C(0, '5.00 - - - - - - 5.15')),
]

# Winchester Highlands (main line) printed after the Woburn loop rows: moved before them so the miles run in order
_O = [0, 1, 2, 3, 7, 4, 5, 6] + list(range(8, len(_N)))
ROWS = [ROWS[i] for i in _O]
T = [t[:7] + (' '.join(t[7].split()[i] for i in _O),) for t in T]
