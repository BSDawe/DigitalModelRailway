HEAD = ['# Boston & Maine Table 14, Boston, Salem and Danvers, Official Guide, May 1948, page 103 (April 25, 1948; Brendan\'s image, 18 Dec 2026; private repo scans/og1948_bm/).',
        '# EASTERN STANDARD TIME. Boston - Salem times (Chelsea, Lynn, Swampscott) from Table 12, where these trains are printed too. Signs as Table 12; c change trains at Salem',
        '# (Nos. 2403, 2400, 2418: entered Salem - Danvers only); o stops to receive passengers. Both directions in one file: outbound Boston - Danvers, inbound Danvers - Boston.']
_N = ['Boston, Mass.', 'Chelsea, Mass.', 'Lynn, Mass.', 'Swampscott, Mass.', 'Salem, Mass.', 'Peabody, Mass.', 'Danversport, Mass.', 'Danvers, Mass.']
_M = [0, 4.6, 11.6, 12.8, 16.3, 18.3, 20.2, 21.4]
ROWS = [(m, n, 1, 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
def R(start, s):                                   # inbound: tokens given Danvers first, stored reversed (the generator reads the file order)
    t = s.split(); t = ['-'] * start + t + ['-'] * (len(_N) - start - len(t)); return ' '.join(t[::-1])
SRC = 'Boston & Maine; Official Guide, May 1948 (Tables 12 and 14, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
X, D = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri'
T = [
('2401', '2401', D, 'a', 'passenger', '', SRC + NX, C(4, '4.20 4.27 - 4.38')),
('2403', '2403', D, 'a', 'passenger', '', SRC + NX + ' From Boston 4.35 a.m. by No. 2501, changing at Salem.', C(4, '5.45 5.52 5.58 6.02')),
('2407', '2407', 'Sat', 'a', 'passenger', '', SRC, C(0, '11.06 11.17 11.28 11.32 11.42 11.51 11.56 12.01')),
('2413', '2413', D, 'p', 'passenger', '', SRC + NX, C(0, '3.18 3.27 3.38 3.41 3.48 3.56 4.02 4.06')),
('2415', '2415', X, 'p', 'passenger', '', SRC + NX, C(0, '4.19 - 4.37 - 4.49 4.59 5.05 5.11')),
]
