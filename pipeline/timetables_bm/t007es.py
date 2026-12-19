HEAD = ['# Boston & Maine Table 7, Concord, N.H., to Boston, SUNDAY schedules, Official Guide, May 1948, page 101 (April 25, 1948; Brendan\'s image, 18 Dec 2026; private repo',
        '# scans/og1948_bm/). EASTERN STANDARD TIME. Signs as the southbound table; c on signal Monday only, x stops to receive passengers Friday only, y Saturday and holidays',
        '# only: entered as stops. g (holidays only): left out (No. 326 at Woburn). 34xx trains start at Winchester Highlands. No. 4 "Winnipesaukee" runs July 5 and Sept. 6 only:',
        '# entered for Monday 5 July. Additional trains printed with the Woburn time only (d7.53 a.m., 5.00 p.m.): Boston arrivals estimated (Claude).']
_N = ['Concord, N.H.', 'Manchester, N.H.', 'Nashua (Union Station), N.H.', 'Tyngsboro, Mass.', 'Lowell, Mass.', 'North Billerica, Mass.', 'Silver Lake, Mass.', 'Wilmington, Mass.',
      'Winchester Highlands, Mass.', 'North Woburn, Mass.', 'Woburn, Mass.', 'Woburn Highlands, Mass.', 'Winchester, Mass.', 'Wedgemere, Mass.', 'West Medford, Mass.', 'Boston, Mass.']
_M = [73.3, 55.7, 39.0, 32.1, 25.6, 21.8, 16.6, 15.2, 9.0, 12.2, 10.0, 9.5, 7.8, 7.3, 5.5, 0]
_P = {'Boston, Mass.', 'Winchester, Mass.', 'Woburn, Mass.', 'Wilmington, Mass.', 'Lowell, Mass.', 'Nashua (Union Station), N.H.', 'Manchester, N.H.', 'Concord, N.H.'}
ROWS = [(m, n, int(n in _P), 'NH' if 'N.H.' in n else 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 7, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NM = ' Not on May 31, July 5, Sept. 6.'
NB = ' No checked baggage.'
X, D = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri'
E = '{} {} {} - {} - - - - - - - - - - {}'           # Concord, Manchester, Nashua, Lowell, Boston
T = [
('302', '302', 'Sun', 'a', 'passenger', '', SRC, E.format('5.10', '5.41', '6.05', '6.28', '7.05')),
('3358', '3358', 'Sun', 'a', 'passenger', '', SRC, C(4, '7.00 - - 7.14 - 7.19 7.25 - 7.31 7.33 7.37 7.47')),
('3360', '3360', 'Sun', 'a', 'passenger', '', SRC + NB, C(2, '7.55 - 8.15 8.21 f8.27 8.30 - 8.35 8.41 - 8.46 - 8.51 9.02')),
('3006', '3006', 'Sun', 'a', 'passenger', '', SRC, C(0, '8.45 9.08 9.29 - 9.49 - - - - - - - 10.10 - - 10.25')),
('3322', '3322', 'Sun', 'a', 'passenger', '', SRC, C(4, '10.30 10.37 - 10.46 - 10.51 10.56 - 11.01 - 11.06 11.17')),
('3364', '3364', 'Sun', 'a', 'passenger', '', SRC, C(4, '11.55 - - 12.09 - 12.14 12.20 12.22 12.27 12.29 12.33 12.44')),
('3366', '3366', 'Sun', 'p', 'passenger', '', SRC, C(0, '12.40 1.03 1.25 b1.33 1.44 1.51 - 2.00 - - 2.10 - 2.16 - - 2.30')),
('3368', '3368', 'Sun', 'p', 'passenger', '', SRC, C(4, '3.47 - - 4.01 - 4.06 4.12 - 4.19 4.21 4.25 4.36')),
('3372', '3372', 'Sun', 'p', 'passenger', '', SRC, C(7, '5.03 - 5.09 5.13 5.15 5.20 - 5.26 5.38')),
('332', '332', 'Sun', 'p', 'passenger', '', SRC, E.format('4.00', '4.27', '4.53', '5.15', '5.50')),
('3374', '3374', 'Sun', 'p', 'passenger', '', SRC + NB, C(4, '5.45 - - 5.59 - 6.04 6.08 - 6.14 - 6.19 6.30')),
('20', '20', 'Sun', 'p', 'passenger', '', SRC, E.format('4.50', '5.16', '5.38', '6.00', '6.35')),
('3376', '3376', 'Sun', 'p', 'passenger', '', SRC, C(4, '7.35 7.41 7.48 7.51 - 7.56 8.02 - 8.09 8.11 8.15 8.26')),
('4', '4', 'Sun', 'p', 'passenger', 'Winnipesaukee', SRC + ' Sundays June 20 - Sept. 5.', E.format('7.00', '7.24', '7.45', '8.05', '8.40')),
('26', '26', 'Sun', 'p', 'passenger', '', SRC + ' Woburn 9.12 printed between the Woburn and Woburn Highlands rows: read as Woburn.', C(0, '7.35 8.01 8.25 - 8.47 - - - - - 9.12 - 9.20 - - 9.35')),
]

# Winchester Highlands (main line) printed before the Woburn loop rows: moved after them so the miles run in order
_O = list(range(0, 8)) + [9, 10, 11, 8] + list(range(12, len(_N)))
ROWS = [ROWS[i] for i in _O]
T = [t[:7] + (' '.join(t[7].split()[i] for i in _O),) for t in T]
