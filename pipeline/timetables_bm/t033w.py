HEAD = ['# Boston & Maine Table 33, the Wolfeboro mixed trains (Rochester - Sanbornville - Wolfeboro), Official Guide, May 1948, page 107 (April 25, 1948). EASTERN STANDARD TIME.',
        '# The mixed trains print no number: entered unnumbered. Signs: † ex Sun.']
ROWS = [(79.1, 'Rochester, N.H.', 1, 'NH'),
        (84.1, 'Hayes, N.H.', 1, 'NH'),
        (87.0, 'Milton, N.H.', 1, 'NH'),
        (92.6, 'Union, N.H.', 1, 'NH'),
        (97.0, 'Sanbornville, N.H.', 1, 'NH'),
        (97.0, 'Sanbornville, N.H.', 1, 'NH'),
        (109.0, 'Wolfeboro, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 33, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name='', kind='passenger'): return (col, num, days, mer, kind, name, SRC + note, cells)
T = [
t('Mixed', 'Mixed', 'ex Sun', 'a', '6.00 6.15 6.30 6.50 7.05 7.40 8.15', '', '', 'mixed'),
]
