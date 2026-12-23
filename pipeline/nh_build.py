"""New York, New Haven & Hartford (Brendan, 21 Dec 2026): Official Guide, May 1948, pages 118 - 121, Tables 9, 10 and 11 (April 25, 1948; his images, private repo scans/og1948_nh/),
transcribed in tools/nh_gen.py (timetables_nh/*.csv): New York (Grand Central, Pennsylvania Station) - Stamford - New Haven - Hartford - Springfield, and the Stamford locals. Held: the Boston
trains (Table 1; no track east of New London yet) and the branches (Tables 12 - 16: no track yet).
Track: Brendan's Northeast Corridor file and New York pieces (traces/maritimes/nec.geojson: New Haven, the N.Y.C. from Woodlawn into Grand Central, the Hell Gate route), as the Central
Vermont's New York trains used it. Those trains are these (handoffs.py): the Ambassador Nos. 66 / 59, the Montrealer / Washingtonian Nos. 168 / 169.
Stations: Grand Central, 125th Street, Pennsylvania Station and Springfield shared; PT points are stations still in use at the same places (Claude); the rest by printed miles.
Eastern Standard Time, shown three hours earlier. July 5 is named in the tables: Monday runs the holiday service."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines, handoffs, prr_track
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=40.7 +lat_2=42 +lon_0=-73 +lat_0=41.3 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['nh'] = dict(kind='NN', label='New York, New Haven & Hartford', own='nh', agency='NH', color='B5651D', pfx='NH')
G = json.load(open(os.path.join(HERE, 'traces', 'maritimes', 'nec.geojson')))
FE = [f for f in G['features'] if f['properties'].get('status', 'ok') == 'ok' and any(-77.1 < c[0] < -71.8 and 38.8 < c[1] < 42.15 for c in f['geometry']['coordinates'])]
for p in (('nh', 'springfield_link'), ('nh', 'nh'), ('nh', 'providence_union_station_brendan'), ('nyc', 'boston_south_station_approach_brendan')): FE += json.load(open(os.path.join(HERE, 'traces', p[0], p[1] + '.geojson')))['features']
FE += [f for f in prr_track.features() if (f['properties'].get('name') or '').startswith('Philadelphia Broad St Station')]
PT = {'New York (Grand Central Terminal), N.Y.': (-73.97725, 40.7527), 'New York (Pennsylvania Station), N.Y.': (-73.99362, 40.75034), 'New York (125th Street), N.Y.': (-73.938876, 40.805348),
      'Springfield, Mass.': (-72.593118, 42.106276), 'Mount Vernon, N.Y.': (-73.8325, 40.9122), 'New Rochelle, N.Y.': (-73.7843, 40.9115), 'Mamaroneck, N.Y.': (-73.7361, 40.9542), 'Rye, N.Y.': (-73.6823, 40.9859),
      'Port Chester, N.Y.': (-73.6647, 41.0009), 'Greenwich, Conn.': (-73.6249, 41.0212), 'Stamford, Conn.': (-73.5422, 41.0469), 'Darien, Conn.': (-73.4729, 41.0768), 'Norwalk and South Norwalk, Conn.': (-73.4218, 41.0957),
      'Westport and Saugatuck, Conn.': (-73.3714, 41.1189), 'Bridgeport, Conn.': (-73.1871, 41.1784), 'Stratford, Conn.': (-73.1315, 41.1942), 'Milford, Conn.': (-73.0577, 41.2231), 'New Haven, Conn.': (-72.9267, 41.2977),
      'Wallingford, Conn.': (-72.8253, 41.4567), 'Meriden, Conn.': (-72.8010, 41.5389), 'Berlin, Conn.': (-72.7655, 41.6353), 'Hartford, Conn.': (-72.6815, 41.7688), 'Windsor, Conn.': (-72.6423, 41.8521)}
PT.update({'Washington (Union Station), D.C.': (-77.006271, 38.897568), 'Baltimore (Pennsylvania Station), Md.': (-76.6157, 39.3075), 'Wilmington, Del.': (-75.5511, 39.7367), 'Philadelphia (Broad Street Station), Pa.': (-75.165469, 39.953025),
      'Philadelphia (30th Street Station), Pa.': (-75.1820, 39.9557), 'North Philadelphia, Pa.': (-75.1547, 39.9970), 'Trenton, N.J.': (-74.7550, 40.2187), 'Newark (Pennsylvania Station), N.J.': (-74.164207, 40.73448),
      'Branford, Conn.': (-72.8173, 41.2745), 'Guilford, Conn.': (-72.6735, 41.2756), 'Madison, Conn.': (-72.5993, 41.2836), 'Clinton, Conn.': (-72.5283, 41.2795), 'Old Saybrook, Conn.': (-72.3769, 41.3004), 'New London, Conn.': (-72.0931, 41.3542),
      'Mystic, Conn.': (-71.9631, 41.3509), 'Westerly, R.I.': (-71.8305, 41.3814), 'Kingston, R.I.': (-71.5607, 41.4840), 'Wickford Junction, R.I.': (-71.4911, 41.5813), 'Providence, R.I.': (-71.4125, 41.8272), 'Pawtucket and Central Falls, R.I.': (-71.3920, 41.8782),
      'Attleboro, Mass.': (-71.2846, 41.9406), 'Mansfield, Mass.': (-71.2199, 42.0325), 'Sharon, Mass.': (-71.1842, 42.1246), 'Canton Junction, Mass.': (-71.1536, 42.1633), 'Readville, Mass.': (-71.1332, 42.2381), 'Hyde Park, Mass.': (-71.1253, 42.2550),
      'Boston (Back Bay Station), Mass.': (-71.0757, 42.3473), 'Boston (South Station), Mass.': (-71.054746, 42.351465), 'Worcester, Mass.': (-71.793147, 42.261393), 'Woonsocket, R.I.': (-71.5139, 42.0003)})
PT.update({'Wilton, Conn.': (-73.4327, 41.1953), 'Cannondale, Conn.': (-73.4268, 41.2168), 'Branchville, Conn.': (-73.4410, 41.2660), 'Redding, Conn.': (-73.4348, 41.3257), 'Bethel, Conn.': (-73.4131, 41.3712), 'Danbury, Conn.': (-73.4498, 41.3966),
      'New Milford, Conn.': (-73.4120, 41.5772), 'Kent, Conn.': (-73.4795, 41.7245), 'Cornwall Bridge, Conn.': (-73.3722, 41.8202), 'West Cornwall, Conn.': (-73.3635, 41.8716), 'Falls Village, Conn.': (-73.3625, 41.9571), 'Canaan, Conn.': (-73.3290, 42.0263),
      'Great Barrington, Mass.': (-73.3653, 42.1949), 'Housatonic, Mass.': (-73.3663, 42.2590), 'Stockbridge, Mass.': (-73.3131, 42.2796), 'Lee, Mass.': (-73.2533, 42.3090), 'Lenox, Mass.': (-73.2461, 42.3498), 'Pittsfield, Mass.': (-73.247589, 42.452408),
      'Springdale, Conn.': (-73.5178, 41.0876), 'New Canaan, Conn.': (-73.4957, 41.1463), 'Derby-Shelton, Conn.': (-73.0838, 41.3195), 'Ansonia, Conn.': (-73.0799, 41.3441), 'Seymour, Conn.': (-73.0725, 41.3952), 'Beacon Falls, Conn.': (-73.0635, 41.4418),
      'Naugatuck, Conn.': (-73.0526, 41.4941), 'Waterbury, Conn.': (-73.0470, 41.5549), 'Torrington, Conn.': (-73.1200, 41.8007), 'Winsted, Conn.': (-73.0641, 41.9181), 'Bristol, Conn.': (-72.9465, 41.6727),
      'New Britain, Conn.': (-72.7826, 41.6680), 'Manchester, Conn.': (-72.5245, 41.7956), 'Willimantic, Conn.': (-72.2160, 41.7120), 'Putnam, Conn.': (-71.9083, 41.9162), 'Endicott, Mass.': (-71.1588, 42.2333),
      'Islington, Mass.': (-71.1838, 42.2210), 'Norwood Central, Mass.': (-71.1997, 42.1888), 'Walpole, Mass.': (-71.2579, 42.1451), 'Norfolk, Mass.': (-71.3253, 42.1189), 'Franklin, Mass.': (-71.3961, 42.0832)})
PT.update({'Providence, R.I.': (-71.413608, 41.826011), 'Taunton, Mass.': (-71.1008, 41.9019), 'New Bedford, Mass.': (-70.92534, 41.64551), 'New Bedford Wharf, Mass.': (-70.9228, 41.639), 'Fall River, Mass.': (-71.15302, 41.71571), 'Dedham, Mass.': (-71.172, 42.2464),
      'Canton, Mass.': (-71.1455, 42.1577), 'Stoughton, Mass.': (-71.1026, 42.1240), 'North Easton, Mass.': (-71.10343, 42.06839), 'Needham Junction, Mass.': (-71.2374, 42.2731), 'Needham Heights, Mass.': (-71.2360, 42.2936), 'West Medway, Mass.': (-71.42186, 42.14075),
      'Quincy, Mass.': (-71.0050, 42.2513), 'Braintree, Mass.': (-71.0017, 42.2222), 'Cohasset, Mass.': (-70.8031, 42.2401), 'Greenbush, Mass.': (-70.7466, 42.1776), 'North Abington, Mass.': (-70.9413, 42.1280), 'Plymouth, Mass.': (-70.6688, 41.9609),
      'West Hanover, Mass.': (-70.88202, 42.11861), 'Brockton, Mass.': (-71.0165, 42.0846), 'Middleboro, Mass.': (-70.9190, 41.8887), 'Buzzards Bay, Mass.': (-70.6167, 41.7446), 'Yarmouth, Mass.': (-70.2599, 41.6995), 'Hyannis, Mass.': (-70.2802, 41.6550), 'Woods Hole, Mass.': (-70.6707, 41.5227)})
GID = {'New York (Grand Central Terminal), N.Y.': 'CN_NEW_YORK_GRAND_CENTRAL_N_Y', 'New York (Pennsylvania Station), N.Y.': 'CN_NEW_YORK_PENNSYLVANIA_N_Y', 'New York (125th Street), N.Y.': 'DH_NEW_YORK_125TH_STREET_N_Y',
       'Springfield, Mass.': 'CN_SPRINGFIELD_MASS', 'Washington (Union Station), D.C.': 'CN_WASHINGTON_UNION_D_C', 'Newark (Pennsylvania Station), N.J.': 'PRR_NEWARK_N_J', 'Boston (South Station), Mass.': 'NYC_BOSTON_SOUTH_STATION_MASS',
       'Worcester, Mass.': 'NYC_WORCESTER_MASS', 'Pittsfield, Mass.': 'NYC_PITTSFIELD_MASS'}
ab_lines.EXT_PLACE['nh'] = lambda name, own=None: (*PT[name], 'hand', 600) if name in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return _G0(k, d) if k[0] != 'nh' else GID.get(k[1]) or 'NH_' + re.sub(r'\W+', '_', k[1].replace("'", '').upper()).strip('_')
ab_lines.EXT_GID = _G()
_FN = []
def _feed(add):
    _FN.clear()
    for f in FE: _FN.append(f['properties'].get('name') or ''); add(ab_lines._xy([c[:2] for c in f['geometry']['coordinates']]), f['properties'].get('cost', 1.0), 'b', f['properties']['own'])
ab_lines.EXT_GRAPH['sk:nh'] = lambda: prr_track.levels(ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True), _FN, None, _T)       # 30th Street's two levels
ab_lines.IGNORE_DRAWN |= set(handoffs.HANDOFF) | set(handoffs.MID)
GC, PS = 'New York (Grand Central Terminal), N.Y.', 'New York (Pennsylvania Station), N.Y.'
FORCE = tuple(x for a, b in ((GC, 'New York (125th Street), N.Y.'), ('New York (125th Street), N.Y.', 'Mount Vernon, N.Y.'), (PS, 'New Rochelle, N.Y.'), (PS, 'Stamford, Conn.')) for x in ((a, b), (b, a)))
LINES = [('t009o', 'New York (Grand Central) – New Haven – Hartford – Springfield', 'to Springfield'), ('t009i', 'Springfield – Hartford – New Haven – New York (Grand Central)', 'to New York'),
         ('t009op', 'New York (Pennsylvania Station) – New Haven – Springfield', 'to Springfield'), ('t009ip', 'Springfield – New Haven – New York (Pennsylvania Station)', 'to New York'),
         ('t011o', 'New York (Grand Central) – Port Chester – Stamford – Norwalk', 'to Stamford'), ('t011i', 'Norwalk – Stamford – Port Chester – New York (Grand Central)', 'to New York'),
         ('t001e', 'New York (Grand Central) – New Haven – Providence – Boston', 'to Boston'), ('t001w', 'Boston – Providence – New Haven – New York (Grand Central)', 'to New York'),
         ('t004e', 'Washington – New York (Pennsylvania Station) – Boston', 'to Boston'), ('t004w', 'Boston – New York (Pennsylvania Station) – Washington', 'to Washington'),
         ('t004ep', 'Philadelphia (Broad Street) – New York – Boston', 'to Boston'), ('t004wp', 'Boston – New York – Philadelphia (Broad Street)', 'to Philadelphia'),
         ('t007e', 'New York (Grand Central) – Providence – Worcester', 'to Worcester'), ('t007w', 'Worcester – Providence – New York (Grand Central)', 'to New York'),
         ('t019e', 'New Haven – New London – Providence – Boston', 'to Boston'), ('t019w', 'Boston – Providence – New London – New Haven', 'to New Haven'),
         ('t032e', 'Providence – Woonsocket – Worcester', 'to Worcester'), ('t032w', 'Worcester – Woonsocket – Providence', 'to Providence'),
         ('t012o', 'New York (Grand Central) – Danbury – Pittsfield', 'to Pittsfield'), ('t012i', 'Pittsfield – Danbury – New York (Grand Central)', 'to New York'),
         ('t014o', 'Stamford – New Canaan', 'to New Canaan'), ('t014i', 'New Canaan – Stamford', 'to Stamford'), ('t016o', 'Bridgeport – Waterbury – Winsted', 'to Winsted'), ('t016i', 'Winsted – Waterbury – Bridgeport', 'to Bridgeport'),
         ('t015o', 'Bridgeport – Waterbury – New Britain – Hartford', 'to Hartford'), ('t015i', 'Hartford – New Britain – Waterbury – Bridgeport', 'to Bridgeport'),
         ('t031w', 'Boston – Willimantic – Hartford – Waterbury', 'to Hartford'), ('t031e', 'Waterbury – Hartford – Willimantic – Boston', 'to Boston'),
         ('t024o', 'Boston – Taunton – New Bedford', 'to New Bedford'), ('t024i', 'New Bedford – Taunton – Boston', 'to Boston'), ('t024fo', 'Taunton – Fall River', 'to Fall River'), ('t024fi', 'Fall River – Taunton', 'to Taunton'),
         ('t025o', 'Boston – Readville – Dedham', 'to Dedham'), ('t025i', 'Dedham – Readville – Boston', 'to Boston'), ('t027o', 'Canton Junction – North Easton', 'to North Easton'), ('t027i', 'North Easton – Canton Junction', 'to Canton Junction'),
         ('t028o', 'Boston – Needham Heights', 'to Needham Heights'), ('t028i', 'Needham Heights – Boston', 'to Boston'), ('t028mo', 'Needham Junction – West Medway', 'to West Medway'), ('t028mi', 'West Medway – Needham Junction', 'to Needham Junction'),
         ('t042o', 'Boston – Quincy – Braintree', 'to Braintree'), ('t042i', 'Braintree – Quincy – Boston', 'to Boston'), ('t035o', 'Boston – Braintree – Greenbush', 'to Greenbush'), ('t035i', 'Greenbush – Braintree – Boston', 'to Boston'),
         ('t037o', 'Boston – Whitman – Plymouth', 'to Plymouth'), ('t037i', 'Plymouth – Whitman – Boston', 'to Boston'), ('t037ho', 'North Abington – West Hanover', 'to West Hanover'), ('t037hi', 'West Hanover – North Abington – Braintree', 'to North Abington'),
         ('t040o', 'Boston – Middleboro – Hyannis', 'to Hyannis'), ('t040i', 'Hyannis – Middleboro – Boston', 'to Boston'), ('t045o', 'Boston – Buzzards Bay – Woods Hole', 'to Woods Hole'), ('t045i', 'Woods Hole – Buzzards Bay – Boston', 'to Boston'),
         ('t038o', 'New York (Grand Central) – Providence – Taunton', 'to Cape Cod'), ('t038i', 'Taunton – Providence – New York (Grand Central)', 'to New York'), ('t038ho', 'Taunton – Buzzards Bay – Hyannis', 'to Hyannis'), ('t038hi', 'Hyannis – Buzzards Bay – Taunton', 'to Taunton'),
         ('t038wo', 'Buzzards Bay – Woods Hole', 'to Woods Hole'), ('t038wi', 'Woods Hole – Buzzards Bay', 'to Buzzards Bay'),
         ('t284e', 'Philadelphia – New York (Pennsylvania Station) – Providence – Worcester', 'to Maine'), ('t284w', 'Worcester – Providence – New York (Pennsylvania Station) – Philadelphia', 'to New York')]
if os.environ.get('NH_ONLY'): LINES = [x for x in LINES if re.match(os.environ['NH_ONLY'], x[0])]
SPECS = [dict(key='nh_' + k, rail='nh', graph='sk:nh', legs=[dict(csv=os.path.join('timetables_nh', f'nh_{k}.csv'))], dirs=[d, d], short='NH', label='New York, New Haven & Hartford', long=lg,
              src='New York, New Haven & Hartford, Official Guide, May 1948 (Tables 9, 10 and 11, April 25, 1948)', cols=None, shift=-10800, tzrows=True,
              tznote=' Eastern Standard Time printed; shown in Pacific time, three hours earlier.', names={}, notes={}, via=(), noplace=(), force=FORCE, ends=True, realends=True, **(dict(places={'Philadelphia (30th Street Station), Pa.': (-75.1802, 39.9564)}) if k in ('t004ep', 't004wp') else {})) for k, lg, d in LINES]
if __name__ == '__main__':
    if os.environ.get('NH_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('nh_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'NH' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['NH', 'New York, New Haven & Hartford Railroad', 'https://en.wikipedia.org/wiki/New_York,_New_Haven_and_Hartford_Railroad', 'America/Vancouver', 'en', ''])
