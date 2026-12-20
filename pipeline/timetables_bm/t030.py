HEAD = ["# Boston & Maine Table 30, Nashua - Worcester / Worcester - Nashua, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's images). EASTERN STANDARD TIME.",
        '# Rail trains only (the buses left out): the State of Maine (Nos. 81 / 83 / 88, New York - Portland by Worcester and Lowell; No. 82, last trip June 17, left out) and the',
        "# motor coaches Nos. 3318 / 3327. The State of Maine runs on from Lowell to Lawrence and Table 8: the Lawrence row (mile Claude\\'s estimate, by Lowell Jct.: the Lowell & Lawrence was gone by 1944, Brendan from a 1944 USGS topo) carries Table 8\\'s",
        '# Lawrence time so the pieces join. Signs: * daily; † ex Sun; § Sun only. No. 88: first trip June 18.']
ROWS = [(0, 'Worcester, Mass.', 1, 'MA'),
        (16.8, 'Clinton, Mass.', 1, 'MA'),
        (19.2, 'Lancaster, Mass.', 1, 'MA'),
        (28.0, 'Ayer, Mass.', 1, 'MA'),
        (41.2, 'North Chelmsford, Mass.', 1, 'MA'),
        (44.2, 'Lowell, Mass.', 1, 'MA'),
        (58.8, 'Lawrence, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 30, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('81', '81', 'ex Sun', 'a', '1.55 - - 2.41 - 3.07 3.46', ' From New York by the New Haven to Worcester; on to Portland (Table 8).', 'State of Maine'),
t('83', '83', 'Sun', 'a', '2.50 - - 3.38 - 4.04 4.40', ' From New York by the New Haven to Worcester; on to Portland (Table 8).', 'State of Maine'),
t('3318', '3318', 'ex Sun', 'a', '5.25 6.09 6.16 6.46 7.14 7.30 -', ' Motor coach.'),
]
