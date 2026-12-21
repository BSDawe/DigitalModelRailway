SRC = 'Lehigh Valley; Official Guide, May 1948 (Table {t}, April 25, 1948).'
HEAD0 = ["# Lehigh Valley Railroad, Official Guide, May 1948 (tables dated April 25, 1948; Brendan's images, 21 Dec 2026; private repo scans/og1948_lv/).",
         "# EASTERN STANDARD TIME. Signs: * daily; dagger ex Sun; section Sun only; k Sat only; i Sun only (except July 4); x Mon only; paragraph daily except Mon;",
         "# check-mark daily except Sat, Sun and May 31, July 5, Sept. 6 (Tue. - Fri. this week); z daily except Sun and May 31, July 5, Sept. 6 (Tue. - Sat.); Psi runs Sun and",
         "# May 31, July 5, Sept. 6 (Sun., Mon.); f flag; n, h, g, r, y, p, c, d, b, e, j, l, m, q stop conditions (stops). Not entered: the H&M rapid transit (Hudson Terminal,",
         "# Exchange Place, Journal Square), Reading and B&O connections (Philadelphia, Wilmington, Baltimore, Washington), the Flemington Junction - Flemington connections,",
         "# No. 53 and No. 52 (last trips May 28 / 29)."]
def mk(src):
    def t(col, num, days, mer, cells, note='', name='', kind='passenger'): return (col, num, days, mer, kind, name, src + note, cells)
    return t
