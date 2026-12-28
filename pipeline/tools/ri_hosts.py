"""traces/rock/rock_links.geojson: the stretches where the Rock Island ran over other railways and into union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est: a trace is missing). Run after ri_import.py: python3 tools/ri_hosts.py"""
import csv, json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('ri_')]; N.L = {l['key']: l for l in N.VL}
cut = N.cut
def link(name, *P, est=True, own='rock'): return N.link(name, *P, est=est, own=own)
if __name__ == '__main__':
    # La Salle Street - Englewood: the Rock Island's own track beside the New York Central's all the way in (Brendan, 26 Dec 2026), 14 m west of it (its trace in the KMZ wanders 1 - 13 m from the other)
    R = [p for f in cut('La Salle Street Station - Englewood', 'nycust005', (-87.632009, 41.876315), (-87.627013, 41.779579)) for p in f['geometry']['coordinates']]; R = R if R[0][1] > R[-1][1] else R[::-1]; W = []
    for i, p in enumerate(R):
        if p[1] < 41.784: break
        a, b = R[max(0, i - 1)], R[i + 1]; k = math.cos(math.radians(p[1])); x, y = (b[0] - a[0]) * k, b[1] - a[1]; l = math.hypot(x, y)
        if l and p[1] < 41.8755: W.append((round(p[0] + 14 * y / l / 111195 / k, 6), round(p[1] - 14 * x / l / 111195, 6)))
    F = link('La Salle Street Station - Englewood, the Rock Island\'s', (-87.632009, 41.876315), *W, (-87.62832, 41.7850), (-87.62812, 41.78078), est=False)
    F += cut('Council Bluffs - Omaha Union Station', 'milwmw6', (-95.863997, 41.249732), (-95.928703, 41.25119))
    F += link('South Omaha - Omaha, Union Pacific', (-95.947481, 41.20051), (-95.9440, 41.2140), (-95.9385, 41.2330), (-95.9335, 41.2470), (-95.928703, 41.25119), own='up')
    F += cut('Newport - St. Paul', 'milwmw1', (-92.999713, 44.866578), (-93.084986, 44.947035)) + cut('St. Paul - Minneapolis', 'milwmw14', (-93.084986, 44.947035), (-93.262425, 44.980053))
    F += cut('Rosemount - Comus', 'milwmw14', (-93.12269, 44.73925), (-93.26088, 44.38601))
    F += cut('Birmingham - Kansas City', 'milwmw8', (-94.452611, 39.168885), (-94.585725, 39.085712))
    F += cut('Topeka - Muncie, Union Pacific', 'upmw6a', (-95.671866, 39.067401), (-94.69123, 39.1039)) + cut('Limon - Denver, Union Pacific', 'upmw6a', (-103.689623, 39.260877), (-104.994913, 39.757822))
    F += [dict(f, properties=dict(name='Kansas City Terminal: ' + f['properties']['name'], own='union')) for f in json.load(open(os.path.join(H, 'traces', 'kct', 'kct.geojson')))['features']]
    F += json.load(open(os.path.join(H, 'traces', 'rock', 'kansas_city_mopac_brendan.geojson')))['features']       # Leeds Junction - the Kansas City Terminal on the Missouri Pacific
    F += cut('Memphis', 'sswt001m', (-90.103971, 35.146483), (-90.0625, 35.12711)) + link('Memphis, round to the Illinois Central', (-90.0625, 35.12711), (-90.0606, 35.1273), (-90.05995, 35.1280), (-90.05983, 35.1290), est=False, own='union') + cut('Memphis Central Station', 'ict040', (-90.05983, 35.1290), (-90.0596, 35.13232))      # Central Station, not Union (Brendan, 26 Dec 2026)
    TR = ('McArthur Bridge to Union Station to Rankin Ave', 'Gratiot St to Merchants Bridge', 'West Approach to Harlem', 'Wellston to Harlem', 'Rock Island Jct to Wellston', 'St. Louis Union Station / NYC bridge side access (Brendan)')       # by Carrie Avenue Yard (Brendan, 26 Dec 2026)
    F += [dict(f, properties=dict(name='Terminal Railroad: ' + f['properties']['name'], own='union')) for f in json.load(open(os.path.join(H, 'traces', 'nyc', 'trra_stlouis.geojson')))['features'] if f['properties']['name'] in TR]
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
        if c['countrycode'] == 'US' and c['admin1code'] == 'IA': C[c['name'], c['admin1code']] = (c['longitude'], c['latitude'])
    F += link('Des Moines - Gowrie, Minneapolis & St. Louis, by the towns', (-93.621265, 41.583578), *[C[t, 'IA'] for t in ('Waukee', 'Dallas Center', 'Minburn', 'Perry', 'Rippey', 'Grand Junction', 'Paton')], (-94.289979, 42.284642), own='')
    F += json.load(open(os.path.join(H, 'traces', 'hbt', 'hbt.geojson')))['features'] + link('Houston Belt & Terminal, West Belt at Belt Junction', (-95.350313, 29.819751), (-95.350372, 29.812577), own='union') + link('Houston Belt & Terminal, across Buffalo Bayou', (-95.34479, 29.77147), (-95.3452, 29.7600), (-95.34625, 29.74787), own='union') + link('Houston Union Station', (-95.35609, 29.75702), (-95.35671, 29.75679), est=False, own='union')
    F += cut('Colorado Springs, Roswell - the Denver & Rio Grande Western station', 'drg_ds', (-104.832384, 38.863606), (-104.829288, 38.833847)) + link('Roswell', (-104.832384, 38.863606), (-104.832464, 38.863616), est=False)      # a joint station (Brendan, 27 Dec 2026)
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'rock', 'rock_links.geojson'), 'w')); print(len(F), 'pieces')
