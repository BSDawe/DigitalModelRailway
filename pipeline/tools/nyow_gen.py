"""New York, Ontario & Western Railway, Official Guide, May 1948 (tables dated April 25, 1948; Brendan's image, 22 Dec 2026; private repo scans/og1948_nyow/): transcribed here (Claude) and
written as ab_table CSVs in timetables_nyow/. Eastern STANDARD time, as printed ("STANDARD-Eastern time"). Light type a.m., bold p.m. Signs: dagger daily, except Sunday; section Sunday only;
f stops only on flag; z stops to take or leave New York passengers only. Table 1 north of Walton and Tables 3 - 8 are freight service only. Monticello is by taxi: not drawn. The connecting
ferry sailings (New York - Weehawken) are in nyc_ferry_build.py. Weehawken and Cornwall print no miles: 2 and 54, from the O&W Railway Historical Society's mileposts.
It also writes traces/nyow/points.json: the stations put on the track at those mileposts (owrhs.org, "O&W by the Mile": miles from Weehawken), scaled between Cornwall, Middletown
(the station, Wikipedia), Walton (the Delhi junction) and Delhi (the end of the trace)."""
import json, math, os
from pyproj import Transformer
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(HERE, 'timetables_nyow')
# station, printed miles, major (bold), No. 11, No. 37, No. 12, No. 6 (arrive/leave where two are printed)
T1 = '''Weehawken|2|1|7.25a|7.10a|8.04p|9.20p
Cornwall|54|1|8.50a|8.33a|6.44p|8.00p
Firthcliffe|57|0|9.00a|z8.41a|f6.37p|f7.54p
Meadow Brook|59|0|z9.05a|z8.46a|z6.33p|z7.50p
Rock Tavern|66|0|z9.15a|-|-|-
Burnside|67|1|9.19a|-|z6.17p|z7.34p
Campbell Hall|70|1|9.24a|-|z6.12p|z7.29p
Crystal Run|74|0|-|-|-|-
Middletown|80|1|9.40a/9.55a|9.17a/9.27a|5.51p/5.58p|7.08p/7.15p
Winterton|87|0|-|-|-|-
High View|90|0|10.15a|9.45a|5.36p|6.53p
Mamakating|91|0|10.20a|9.50a|5.31p|6.47p
Summitville|95|1|10.26a/10.33a|10.00a|5.24p|6.29p/6.39p
Mountain Dale|103|0|10.54a|10.19a|5.10p|6.15p
Woodridge|106|0|11.04a|10.26a|5.03p|6.07p
Fallsburgh|109|1|11.18a|10.36a|4.54p|5.58p
Luzon (Loch Sheldrake)|113|0|11.29a|10.45a|4.44p|5.34p
Ferndale (Swan Lake)|118|0|11.41a|10.55a|4.34p|5.24p
Liberty|120|0|11.56a|11.02a|4.26p|5.13p
Parksville|125|0|12.08p|11.13a|4.14p|4.53p
Livingston Manor|131|0|12.21p|11.25a|4.03p|4.41p
Roscoe|137|0|12.33p|11.36a|3.50p|4.26p
Cooks Falls|142|0|12.42p|11.45a|3.40p|4.16p
Trout Brook|150|0|f12.53p|f11.56a|f3.29p|f4.04p
East Branch|152|1|12.58p|12.01p|3.25p|4.00p
Fish's Eddy|156|0|f1.04p|f12.07p|f3.18p|f3.52p
Cadosia|161|1|1.16p|12.18p|3.09p|3.43p
Apex|169|0|f1.28p|f12.30p|f2.52p|f3.22p
Rock Rift|173|0|f1.35p|f12.37p|f2.45p|f3.13p
Beerston|176|0|f1.40p|f12.42p|f2.40p|f3.07p
Walton|181|1|1.47p|12.49p|2.32p|2.59p'''
T2 = '''Walton|0|1|9.15a|12.02p
Walton (Bridge St.)|1|0|9.18a|11.57a
Colchester|4|0|f9.28a|f11.47a
Hamden|9|0|9.40a|11.35a
DeLancey|11|0|9.55a|11.20a
Frasers|14|0|f10.08a|f11.10a
Delhi|17|1|10.18a|11.00a'''
SRC = 'New York, Ontario & Western, Official Guide, May 1948 (tables dated April 25, 1948).'
SIG = " West Point - Little Ferry: also stopped on signal {} New York, Ontario & Western stations."
TR1 = [('11', 'down', 'ex Sun', ''), ('37', 'down', 'Sun', SIG.format('to take passengers for')), ('12', 'up', 'Sun', SIG.format('to let off passengers from')), ('6', 'up', 'ex Sun', SIG.format('to let off passengers from'))]
TR2 = [('801', 'down', 'ex Sun', ' No baggage car service.'), ('802', 'up', 'ex Sun', ' No baggage car service.')]
SGN = {'f': ' f: stops only on flag.', 'z': ' z: stops only to take or leave New York passengers.'}
def cell(c):
    if c == '-': return '-'
    if '/' in c: a, b = c.split('/'); return f'ar {a} / lv {b}'
    return c[1:] + f'[{c[0]}]' if c[0] in 'fz' else c
def write(fn, title, T, TR):
    R = [r.split('|') for r in T.split('\n')]; L = [f'# {SRC} Written by tools/nyow_gen.py (notes and signs there).', '# ' + title]
    for n, d, days, note in TR: L.append(f'#train col=No{n} num={n} dir={d} days="{days}" kind=passenger note="{note.strip() or "Baggage car service on this train."}"')
    L.append('mile,station,principal,prov,tz,' + ','.join('No' + t[0] for t in TR))
    for r in R: L.append(','.join([r[1], r[0] + (', N.J.' if r[0] == 'Weehawken' else ', N.Y.') if ',' in r[0] else f'"{r[0]}, {"N.J." if r[0] == "Weehawken" else "N.Y."}"', r[2], 'NY', 'E'] + [cell(c) for c in r[3:]]))
    open(os.path.join(OUT, fn), 'w').write('\n'.join(L) + '\n')
# milepost from Weehawken (owrhs.org)
MP = {'Firthcliffe': 55.53, 'Meadow Brook': 57.81, 'Rock Tavern': 64.64, 'Burnside': 65.91, 'Campbell Hall': 68.29, 'Crystal Run': 72.79, 'Middletown': 77.78, 'Winterton': 85.72, 'High View': 88.16,
      'Mamakating': 89.78, 'Summitville': 93.11, 'Mountain Dale': 101.79, 'Woodridge': 104.36, 'Fallsburgh': 107.97, 'Luzon (Loch Sheldrake)': 111.34, 'Ferndale (Swan Lake)': 116.34, 'Liberty': 118.58,
      'Parksville': 123.86, 'Livingston Manor': 129.13, 'Roscoe': 135.38, 'Cooks Falls': 140.82, 'Trout Brook': 148.24, 'East Branch': 150.31, "Fish's Eddy": 154.33, 'Cadosia': 159.90, 'Apex': 167.25,
      'Rock Rift': 171.58, 'Beerston': 174.58, 'Walton': 179.45, 'Walton (Bridge St.)': 180.01, 'Colchester': 183.12, 'Hamden': 188.46, 'DeLancey': 190.17, 'Frasers': 192.88, 'Delhi': 196.06}
def points():
    from shapely.geometry import LineString, Point
    from shapely.ops import substring
    P = '+proj=lcc +lat_1=41 +lat_2=43 +lon_0=-75 +lat_0=41.8 +datum=WGS84'; F = Transformer.from_crs(4326, P, always_xy=True).transform; I = Transformer.from_crs(P, 4326, always_xy=True).transform
    G = {f['properties']['name']: LineString([F(*p) for p in f['geometry']['coordinates']]) for f in json.load(open(os.path.join(HERE, 'traces', 'nyow', 'nyow.geojson')))['features']}
    C, M, N, D = (G[k] for k in ('Middletown NY to Cornwell NY', 'Middletown NY to Four Story Jct', 'Four Story Jct NY to Fulton NY', 'Walton NY to Delhi NY'))
    mid = M.project(Point(F(-74.41528, 41.45222))); corn = Point(F(-74.014971, 41.450371))                 # Middletown: Wikipedia; Cornwall: the N.Y.C. station on the map
    a = LineString(list(C.coords)[::-1] + list(substring(M, M.project(Point(C.coords[0])), mid).coords)); wal = N.project(Point(D.coords[0]))
    b = LineString(list(substring(M, mid, M.project(Point(N.coords[0]))).coords) + list(substring(N, 0, wal).coords)); lead = corn.distance(Point(a.coords[0])); out = {}
    for ln, m0, m1, pre in ((a, 52.28, 77.78, lead), (b, 77.78, 179.45, 0), (D, 179.45, 196.06, 0)):
        for n, m in MP.items():
            if m0 < m <= m1 or (n == 'Middletown' and m0 == m): x = (m - m0) / (m1 - m0) * (ln.length + pre) - pre; p = ln.interpolate(x); out.setdefault(n, [round(v, 6) for v in I(p.x, p.y)])
        print(f'{m0} - {m1}: {m1 - m0:.2f} mi by the mileposts, {(ln.length + pre) / 1609.344:.2f} traced')
    json.dump(out, open(os.path.join(HERE, 'traces', 'nyow', 'points.json'), 'w'), indent=0)
if __name__ == '__main__':
    write('nyow_t001.csv', 'Table 1, Main Line: Weehawken - Walton (freight only beyond)', T1, TR1); write('nyow_t002.csv', 'Table 2, Walton and Delhi', T2, TR2); points()
