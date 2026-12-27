"""traces/rock/rock_links.geojson: the stretches where the Rock Island ran over other railways and into union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est: a trace is missing). Run after ri_import.py: python3 tools/ri_hosts.py"""
import csv, json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('ri_')]; N.L = {l['key']: l for l in N.VL}
cut = N.cut
def link(name, *P, est=True, own='rock'): return N.link(name, *P, est=est, own=own)
if __name__ == '__main__':
    F = cut('La Salle Street Station - Englewood', 'nycust005', (-87.632009, 41.876315), (-87.627013, 41.779579))
    F += cut('Council Bluffs - Omaha Union Station', 'milwmw6', (-95.863997, 41.249732), (-95.928703, 41.25119))
    F += link('South Omaha - Omaha, Union Pacific', (-95.947481, 41.20051), (-95.9440, 41.2140), (-95.9385, 41.2330), (-95.9335, 41.2470), (-95.928703, 41.25119), own='up')
    F += cut('Newport - St. Paul', 'milwmw1', (-92.999713, 44.866578), (-93.084986, 44.947035)) + cut('St. Paul - Minneapolis', 'milwmw14', (-93.084986, 44.947035), (-93.262425, 44.980053))
    F += cut('Rosemount - Comus', 'milwmw14', (-93.12269, 44.73925), (-93.26088, 44.38601))
    F += cut('Birmingham - Kansas City', 'milwmw8', (-94.452611, 39.168885), (-94.585725, 39.085712))
    F += cut('Topeka - Muncie, Union Pacific', 'upmw6a', (-95.671866, 39.067401), (-94.69123, 39.1039)) + cut('Limon - Denver, Union Pacific', 'upmw6a', (-103.689623, 39.260877), (-104.994913, 39.757822))
    F += [dict(f, properties=dict(name='Kansas City Terminal: ' + f['properties']['name'], own='union')) for f in json.load(open(os.path.join(H, 'traces', 'kct', 'kct.geojson')))['features']]
    F += link('Kansas City, Leeds Junction - Sheffield', (-94.501619, 39.06954), (-94.5010, 39.0900), (-94.4935, 39.1113), own='union')
    F += cut('Memphis', 'sswt001m', (-90.103971, 35.146483), (-90.055597, 35.132453))
    F += link('St. Louis, by Carrie Avenue Yard (Terminal Railroad)', (-90.207959, 38.629009), (-90.1935, 38.6235), (-90.1850, 38.6310), (-90.1830, 38.6450), (-90.1950, 38.6640), (-90.2195, 38.6760), (-90.2430, 38.6950), (-90.2670, 38.7010), (-90.2900, 38.6950), (-90.3200, 38.6880), (-90.35258, 38.683795), own='union')
    F += link('Fort Worth Union Station', (-97.32201, 32.75736), (-97.32379, 32.74945), est=False, own='union') + link('Fort Worth, Union Station - Texas & Pacific Station', (-97.321395, 32.74754), (-97.32379, 32.74945), est=False, own='union')
    F += link('Fort Worth, Texas & Pacific Station', (-97.321395, 32.74754), (-97.3262, 32.7462), est=False, own='mp')
    F += link('Kent - Camden', (-92.813977, 33.623419), (-92.824703, 33.59963)) + link('Malvern', (-92.814458, 34.365533), (-92.81853, 34.367), est=False) + link('Winnfield', (-92.63434, 31.92397), (-92.63435, 31.920925), est=False)
    F += link('El Dorado', (-92.663053, 33.205054), (-92.66403, 33.20334), est=False) + link('Iowa City', (-91.530783, 41.651553), (-91.5300, 41.6530), est=False)
    F += link('Keokuk Union Station', (-91.397887, 40.387071), (-91.3880, 40.3868), (-91.378655, 40.391888))
    F += link('St. Joseph Union Depot', (-94.85926, 39.75359), (-94.8521, 39.7588), est=False) + link('St. Joseph Union Depot, from Atchison', (-94.85059, 39.73911), (-94.850643, 39.745324), (-94.8521, 39.7588))
    F += link('Topeka, on to the Union Pacific', (-95.673614, 39.067331), (-95.671866, 39.067401), est=False)
    F += link('Lecompte - Alexandria', (-92.433419, 31.244707), (-92.4365, 31.2750), (-92.4440, 31.3080), own='mp')
    C = {}                                                         # towns by the U.S. Cities file
    for r in csv.DictReader(open(os.path.join(H, 'places', 'us', 'us_cities.csv'))): C[r['CITY'], r['STATE_CODE']] = (float(r['LONGITUDE']), float(r['LATITUDE']))
    import geonamescache
    for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
        if c['countrycode'] == 'US' and c['admin1code'] in ('IA', 'TX'): C[c['name'], c['admin1code']] = (c['longitude'], c['latitude'])
    F += link('Des Moines - Gowrie, Minneapolis & St. Louis, by the towns', (-93.62137, 41.58385), *[C[t, 'IA'] for t in ('Waukee', 'Dallas Center', 'Minburn', 'Perry', 'Rippey', 'Grand Junction', 'Paton')], (-94.289979, 42.284642), own='')
    BR = [t for t in ('Waxahachie', 'Bardwell', 'Emhouse', 'Corsicana', 'Streetman', 'Kirvin', 'Teague', 'Donie', 'Flynn', 'Normangee', 'North Zulch', 'Iola', 'Shiro', 'Richards', 'Dobbin', 'Tomball')]
    print('no point:', [t for t in BR if (t, 'TX') not in C])
    F += link('Dallas - Waxahachie, Missouri-Kansas-Texas, by the towns', (-96.808732, 32.776839), (-96.8230, 32.7050), (-96.8570, 32.5890), (-96.8560, 32.5200), (-96.8480, 32.3830), own='') + link('Burlington-Rock Island, by the towns', (-96.8480, 32.3830), *[C[t, 'TX'] for t in BR[1:] if (t, 'TX') in C], (-95.4100, 29.8400), (-95.3700, 29.7900), (-95.35671, 29.75679))
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'rock', 'rock_links.geojson'), 'w')); print(len(F), 'pieces')
