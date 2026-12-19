HEAD = ['# Boston & Maine Table 14, Boston, Salem and Danvers, Official Guide, May 1948, page 103 (April 25, 1948; Brendan\'s image, 18 Dec 2026; private repo scans/og1948_bm/).',
        '# EASTERN STANDARD TIME. Boston - Salem times (Chelsea, Lynn, Swampscott) from Table 12, where these trains are printed too. Signs as Table 12; c change trains at Salem',
        '# (Nos. 2403, 2400, 2418: entered Salem - Danvers only); o stops to receive passengers. Both directions in one file: outbound Boston - Danvers, inbound Danvers - Boston.']
_N = ['Danvers, Mass.', 'Danversport, Mass.', 'Peabody, Mass.', 'Salem, Mass.', 'Swampscott, Mass.', 'Lynn, Mass.', 'Chelsea, Mass.', 'Boston, Mass.']
_M = [21.4, 20.2, 18.3, 16.3, 12.8, 11.6, 4.6, 0]
ROWS = [(m, n, 1, 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Tables 12 and 14, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NB = ' No checked baggage.'
X, D = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri'
T = [
('2400', '2400', X, 'a', 'passenger', '', SRC + NX + ' Passengers for Boston change at Salem.', C(0, '4.52 4.55 5.02 5.11')),
('2404', '2404', X, 'a', 'passenger', '', SRC + NX, C(0, '6.03 6.06 6.14 6.22 6.28 6.33 6.46 7.00')),
('2406', '2406', D, 'a', 'passenger', '', SRC + NX + NB, C(0, '6.33 6.36 6.45 6.53 7.00 7.05 7.18 7.33')),
('2418', '2418', X, 'p', 'passenger', '', SRC + NX + ' Passengers for Boston change at Salem.', C(0, '4.38 o4.41 4.53 5.00')),
('2420', '2420', X, 'p', 'passenger', '', SRC + NX, C(0, '5.30 f5.33 5.41 6.29 6.36 6.50 6.59 7.17')),
]
