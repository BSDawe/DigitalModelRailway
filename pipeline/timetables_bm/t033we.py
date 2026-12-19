HEAD = ['# Boston & Maine Table 33, the Wolfeboro mixed trains (Rochester - Sanbornville - Wolfeboro), Official Guide, May 1948, page 107 (April 25, 1948). EASTERN STANDARD TIME.',
        '# The mixed trains print no number: entered unnumbered. Signs: † ex Sun.']
ROWS = [(0, 'Wolfeboro, N.H.', 1, 'NH'),
        (12.0, 'Sanbornville, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 33, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name='', kind='passenger'): return (col, num, days, mer, kind, name, SRC + note, cells)
T = [
t('Mixed', 'Mixed', 'ex Sun', 'a', '8.30 9.20', '', '', 'mixed'),
]
