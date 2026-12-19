HEAD = ['# Boston & Maine Table 12, Boston - Hamilton and Wenham local trains (by Chelsea, Lynn, Salem), Official Guide, May 1948, page 103 (April 25, 1948; Brendan\'s image,',
        '# 18 Dec 2026; private repo scans/og1948_bm/). EASTERN STANDARD TIME. Signs: * daily; dagger daily except Sunday; section Sunday only; natural (sharp-like) sign stops / runs',
        '# daily except Saturday and Sunday; k Saturday only; x stops Saturday and the holidays (entered); r stops only on the holidays (left out); triangle will not run May 31,',
        '# June 17, July 5, Sept. 6, Oct. 12; square no checked baggage. The Danvers trains (24xx) are in bm_t014 (their Boston - Salem times from this table).',
        '# Additional trains printed with the Boston time only (Swampscott k11.35 a.m., Salem Sun. 8.45 a.m., Beverly 5.55 p.m.): arrivals estimated (Claude).']
_N = ['Boston, Mass.', 'Chelsea, Mass.', 'Lynn, Mass.', 'Swampscott, Mass.', 'Salem, Mass.', 'Beverly, Mass.', 'Hamilton and Wenham, Mass.']
_M = [0, 4.6, 11.6, 12.8, 16.3, 18.3, 22.7]
ROWS = [(m, n, 1, 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 12, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NB = ' No checked baggage.'
X, D, MF = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri', 'Mon,Tue,Wed,Thu,Fri'
def t(c, d, m, s, note=''): return (c, c, d, m, 'passenger', '', SRC + note, C(0, s))
T = [
t('2501', 'ex Sun', 'a', '4.35 4.47 5.14 5.17 5.32 5.41'),
t('2509', 'ex Sun', 'a', '7.19 7.33 7.49 7.52 8.01 8.08'),
t('2203', D, 'a', '8.15 - 8.35 8.38', NX),
t('2515', 'ex Sun', 'a', '8.45 - 9.08 9.12 9.21 9.30'),
t('213', 'ex Sun', 'a', '9.45 - 10.06 10.09 10.17 10.23'),
t('2205', 'ex Sun', 'a', '10.20 - 10.40 10.44'),
t('2517', 'ex Sun', 'a', '10.45 10.55 11.07 11.10 11.21 11.28'),
t('2519', 'Sat', 'a', '11.25 - 11.43 - 11.52 11.57'),
t('2521', 'Sat', 'p', '12.15 - - - - 12.43'),
t('2525', 'ex Sun', 'p', '12.45 - 1.11 1.14 1.26 1.31'),
t('2527', 'ex Sun', 'p', '1.45 - 2.05 2.08 2.19 2.24'),
t('2529', 'Sat', 'p', '2.45 - 3.05 3.08 3.16 3.22'),
t('2217', 'ex Sun', 'p', '2.55 - 3.15 3.20'),
t('2531', MF, 'p', '3.30 - - - 3.54 3.59'),
t('239', X, 'p', '3.32 - 3.51 3.54 4.01 4.07 4.18', NX),
t('2219', D, 'p', '4.00 - 4.20 4.24', NX + NB),
t('2537', X, 'p', '4.03 - 4.25 - 4.37 4.43', NX),
t('245', D, 'p', '4.05 4.18 4.33', NX + NB),
t('2221', MF, 'p', '4.22 - 4.42 4.46'),
t('2539', 'ex Sun', 'p', '4.33 - x4.50 x4.52 4.58 5.04', NB),
t('2223', X, 'p', '4.54 - 5.12 5.17', NX),
t('2541', 'ex Sun', 'p', '5.25 - 5.44 5.47 5.55 6.01'),
t('2545', 'ex Sun', 'p', '6.55 - 7.16 7.19 7.28 7.34'),
t('2547', 'ex Sun', 'p', '8.45 - 9.09 9.12 9.22 9.27'),
t('2549', 'daily', 'p', '10.55 - 11.15 11.18 11.26 11.31'),
t('2555', 'Sun', 'a', '7.00 - 7.27 7.31 7.43 7.49'),
t('2557', 'Sun', 'a', '9.25 - 9.45 9.48 9.56 10.02'),
t('2559', 'Sun', 'a', '11.30 - 11.51 11.53 12.01 12.07'),
t('2561', 'Sun', 'p', '1.45 - 2.03 2.06 2.12 2.18'),
t('2563', 'Sun', 'p', '2.45 - 3.03 3.06 3.13 3.18'),
t('2565', 'Sun', 'p', '3.45 - 4.07 - 4.16 4.22'),
t('2567', 'Sun', 'p', '4.45 - 5.06 5.09 5.17 5.22'),
t('2569', 'Sun', 'p', '7.10 - 7.33 7.35 7.46 7.51'),
t('2023', 'Sun', 'p', '8.00 - 8.18 8.21 8.28 8.33'),
('A1135', 'Train', 'Sat', 'a', 'passenger', '', SRC + ' Additional train: Boston 11.35 a.m. for Swampscott, Saturday only (arrival estimated).' + NB, C(0, '11.35 - - 11.59')),
('A0845', '2007', 'Sun', 'a', 'passenger', '', SRC + ' Additional train: Boston 8.45 a.m. for Salem, Sunday only.'+' Times and the number from the B&M April 1949 timetable (No. 2007, the same Boston departure).', C(0, '8.45 - 9.05 9.08 9.15')),
('A0555', 'Train', D, 'p', 'passenger', '', SRC + ' Additional train: Boston 5.55 p.m. for Beverly, daily except Saturday and Sunday (arrival estimated).' + NX, C(0, '5.55 - - - - 6.34')),
]
