HEAD = ["# Boston & Maine Table 30, Nashua - Worcester / Worcester - Nashua, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's images). EASTERN STANDARD TIME.",
        '# Rail trains only (the buses left out): the State of Maine (Nos. 81 / 83 / 88, New York - Portland by Worcester and Lowell; No. 82, last trip June 17, left out) and the',
        "# motor coaches Nos. 3318 / 3327. The State of Maine runs on from Lowell to Lawrence and Table 8: the Lawrence row (mile Claude\\'s estimate, by Lowell Jct.: the Lowell & Lawrence was gone by 1944, Brendan from a 1944 USGS topo) carries Table 8\\'s",
        '# Lawrence time so the pieces join. Signs: * daily; † ex Sun; § Sun only. No. 88: first trip June 18.']
ROWS = [(0.0, 'Lawrence, Mass.', 1, 'MA'),
        (14.6, 'Lowell, Mass.', 1, 'MA'),
        (17.6, 'North Chelmsford, Mass.', 1, 'MA'),
        (30.8, 'Ayer, Mass.', 1, 'MA'),
        (39.6, 'Lancaster, Mass.', 1, 'MA'),
        (42.0, 'Clinton, Mass.', 1, 'MA'),
        (58.8, 'Worcester, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 30, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('88', '88', 'daily', 'p', '10.57 11.35 - 12.07 - - 12.55', ' From Portland (Table 8); on to New York by the New Haven. First trip June 18.', 'State of Maine'),
t('3327', '3327', 'ex Sun', 'p', '- 4.50 4.57 5.32 5.48 6.05 6.35', ' Motor coach.'),
]
