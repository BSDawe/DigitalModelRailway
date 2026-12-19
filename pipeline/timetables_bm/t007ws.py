HEAD = ['# Boston & Maine Table 7, Boston to Concord, N.H., SUNDAY schedules (New Hampshire Division, by Lowell), Official Guide, May 1948, page 101 (April 25, 1948; Brendan\'s',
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
('3', '3', 'Sun', 'a', 'passenger', 'Winnipesaukee', SRC + ' Sundays June 20 - Sept. 5.', W.format('7.50', '8.23', '8.42', '9.05', '9.30')),
('5', '5', 'Sun', 'a', 'passenger', '', SRC, W.format('8.00', '8.33', '8.52', '9.15', '9.40')),
('3361', '3361', 'Sun', 'a', 'passenger', '', SRC, C(0, '9.00 9.11 9.15 9.17 9.22 9.25 9.31 - 9.37 - 9.45 9.52')),
('307', '307', 'Sun', 'a', 'passenger', '', SRC, W.format('11.30', '12.04', '12.24', '12.47', '1.10')),
('3363', '3363', 'Sun', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '1.00 1.12 - 1.16 - 1.21 - - 1.30 1.33 - 1.48 - 2.08')),
('3365', '3365', 'Sun', 'p', 'passenger', '', SRC, C(0, '2.30 2.41 2.45 2.47 2.52 2.54 3.00 - 3.06 - - 3.21')),
('3367', '3367', 'Sun', 'p', 'passenger', '', SRC, C(0, '4.00 4.11 - 4.17 4.22 4.24 4.30 - 4.36')),
('3009', '3009', 'Sun', 'p', 'passenger', '', SRC, C(0, '5.00 - - 5.13 - - - - - - - 5.35 z5.45 5.57 6.20 6.45')),
('3371', '3371', 'Sun', 'p', 'passenger', '', SRC, C(0, '6.15 6.26 6.30 6.32 6.36 6.38 6.43 - 6.49 - - 7.05')),
('325', '325', 'Sun', 'p', 'passenger', '', SRC, W.format('7.45', '8.20', '8.40', '9.05', '9.30')),
('3343', '3343', 'Sun', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '8.50 9.01 9.05 9.08 9.13 9.16 9.22 - 9.28 z9.31 9.39 9.46')),
('3373', '3373', 'Sun', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '9.50 10.01 - 10.06 - 10.12 10.17 - 10.22 - - 10.37')),
('329', '329', 'Sun', 'p', 'passenger', '', SRC, W.format('10.30', '11.03', '11.22', '11.45', '12.10')),
('3347', '3347', 'Sun', 'p', 'passenger', '', SRC, C(0, '10.50 11.02 11.06 11.08 11.13 11.15 z11.21 - 11.26 - 11.34 11.42')),
]

# Winchester Highlands (main line) printed after the Woburn loop rows: moved before them so the miles run in order
_O = [0, 1, 2, 3, 7, 4, 5, 6] + list(range(8, len(_N)))
ROWS = [ROWS[i] for i in _O]
T = [t[:7] + (' '.join(t[7].split()[i] for i in _O),) for t in T]
