"""The Louisiana Southern and the North Louisiana & Gulf (Official Guide, May 1948, page 931; Brendan's image and Mississippi Rails KMZs, 26 Dec 2026): writes timetables_shortlines/lsr_t001.csv, nlg_t001.csv and, given the two doc.kml files, the traces.
A stop printed "f -" without a time gets one by the miles (estimated, '~', flag).   python3 tools/la_short_gen.py [LSRR.kml NLG.kml]"""
import json, os, sys, xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ebt_pn_gen as G
LS = '''0 +New Orleans|1.00p|6.00p
3.1 Paris Road Spur|1.22p|5.38p
4.9 Meraux|1.26p|5.34p
7.2 Story|1.31p|5.29p
8.9 Violet|1.37p|5.23p
11.2 Poydras Junction|1.45p|5.15p
14.6 +Braithwaite|1.54p|5.04p'''
NL = '''0 +Hodge|9.35a|1.46p
1.1 Advance|9.40a|1.40p
3.0 Quarles|-|-
5.0 English|-|-
6.0 Camp|-|-
6.8 Loe|-|-
10.0 +Danville|10.20a|1.01p
12.0 New Friendship|-|-
14.3 Cox Crossing|-|-
15.3 Hunt|-|-
19.0 Liberty Hill|10.50a|12.31p
22.0 Walsh|-|-
25.7 +Bienville|11.20a|12.01p'''
def fix(fn, motor=False):
    p = os.path.join(G.H, fn); t = open(p).read().replace('Eastern time)', 'Central time)').replace(',E,', ',C,')
    if motor: t = t.replace('kind=passenger', 'kind=motor')
    open(p, 'w').write(t)
if __name__ == '__main__':
    G.write('lsr_t001.csv', LS, [(1, 0), (2, 1)], ('La.', 'LA'), 'daily', 'Louisiana Southern', "# Louisiana Southern Railway, New Orleans - Braithwaite (Official Guide, May 1948, page 931, table dated March, 1948; Brendan's image, 26 Dec 2026). Central time. Motor trains, daily.\n"); fix('lsr_t001.csv', True)
    G.write('nlg_t001.csv', NL, [(9, 0), (10, 1)], ('La.', 'LA'), 'ex Sun', 'North Louisiana & Gulf', "# North Louisiana & Gulf Railroad, Hodge - Bienville (Official Guide, May 1948, page 931, table dated October, 1947; Brendan's image, 26 Dec 2026). Central time. dagger daily except Sunday; 'f -' (stops on signal, no time printed): estimated by the miles.\n"); fix('nlg_t001.csv')
    if len(sys.argv) == 3:
        def pieces(fn):
            for e in ET.parse(fn).getroot().iter():
                if e.tag.endswith('}Placemark'):
                    ns = e.tag.split('}')[0] + '}'
                    for q in e.iter(ns + 'coordinates'): yield (e.findtext(ns + 'name') or '').strip(), [[round(float(x), 6) for x in p.split(',')[:2]] for p in q.text.split()]
        for k, fn, keep in (('lsr', sys.argv[1], ('Arabi to New Orleans', 'Arabi existing', 'Chalmette existing', 'Chalmette abandoned', 'Chalmette LA to Poydras LA', 'Poydras LA to Port Nickel LA')), ('nlg', sys.argv[2], ('Hodge LA to Danville LA', 'Bienville LA to Danville LA'))):
            P = dict(pieces(fn)); F = [(n, P[n]) for n in keep]
            if k == 'lsr':                                      # one line, New Orleans - Port Nickel: each piece up to where the next begins
                d = lambda a, b: (a[0] - b[0]) ** 2 * .75 + (a[1] - b[1]) ** 2; L = []
                for n in keep:
                    c = P[n] if n in ('Chalmette LA to Poydras LA', 'Poydras LA to Port Nickel LA') else P[n][::-1]
                    if L: L = L[:min(range(len(L)), key=lambda i: d(L[i], c[0])) + 1]
                    L += c
                F = [('New Orleans to Port Nickel', L)]
            json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'name': n}, 'geometry': {'type': 'LineString', 'coordinates': c}} for n, c in F]}, open(os.path.join(G.B, 'traces', 'shortlines', k + '.geojson'), 'w'))
