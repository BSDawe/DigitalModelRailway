"""traces/atsf/atsf_links.geojson: the stretches where the Santa Fe ran over other railways and union terminals, cut from the routes already on the map or taken from their traces (each piece in its owner's colour), and links (est: straight, where a
trace is missing). Run after atsf_import.py: python3 tools/atsf_hosts.py"""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('atsf')]; N.L = {l['key']: l for l in N.VL}
cut = N.cut
def link(name, *P, est=True, own='atsf'): return N.link(name, *P, est=est, own=own)
if __name__ == '__main__':
    F = cut('Dearborn Station, Chicago', 'nkp_001', (-87.63026, 41.860384), (-87.62921, 41.87167)) if 0 else []
    F += cut('Dearborn Station, Chicago & Western Indiana', next(k for k in N.L if any(s['gid'] == 'CN_CHICAGO_DEARBORN_ILL' for s in N.L[k]['stations'])), (-87.6302, 41.8600), (-87.62921, 41.87167))
    F += [dict(f, properties=dict(name='Kansas City Terminal: ' + f['properties']['name'], own='union')) for f in json.load(open(os.path.join(H, 'traces', 'kct', 'kct.geojson')))['features']]
    F += link('Kansas City, Big Blue Junction - Sheffield', (-94.496027, 39.110989), (-94.4935, 39.1113), est=False)
    F += link('Wichita Union Station', (-97.328885, 37.672935), (-97.33002, 37.6757), (-97.3301, 37.6821), (-97.33035, 37.6893), (-97.330282, 37.695094), est=False)       # by the sidings folder of the same KMZ
    F += cut('Los Angeles Union Station', 'upmw3a', (-118.229866, 34.061923), (-118.23494, 34.05538))
    F += link('Denver Union Depot', (-104.996417, 39.761748), (-104.99491, 39.75782), est=False, own='union')
    F += json.load(open(os.path.join(H, 'traces', 'sp', 'fort_worth_atsf_approach.geojson')))['features']
    F += cut('Galveston causeway', 'spsys054', (-94.899902, 29.304222), (-94.869912, 29.289532))
    F += cut('Galveston Union Station', 'spsys054', (-94.869912, 29.289532), (-94.80058, 29.30265))
    F += [f for f in json.load(open(os.path.join(H, 'traces', 'hbt', 'hbt.geojson')))['features'] if f['properties']['name'][-1] in '235'] + link('Houston Union Station', (-95.35609, 29.75702), (-95.35671, 29.75679), est=False, own='union')       # Brendan's KMZ, 26 Dec 2026
    F += cut('Rosenberg - Houston, Texas & New Orleans', 'spsys007a', (-95.8060, 29.5610), (-95.36535, 29.76718))
    F += link('Houston, T. & N. O. - Union Station', (-95.36535, 29.76718), (-95.35671, 29.75679), own='union')
    F += link('Fort Worth - Dallas, Texas & Pacific', (-97.32379, 32.74945), (-97.2150, 32.7370), (-97.1080, 32.7380), (-96.9980, 32.7460), (-96.8084, 32.7769), own='mp')
    F += link('Fort Worth, from the Rio Grande Division', (-97.345455, 32.725649), (-97.3300, 32.7180))
    F += link('St. Joseph Union Depot', (-94.850643, 39.745324), (-94.8521, 39.7588)) + link('St. Joseph, from Atchison', (-94.850586, 39.739113), (-94.850643, 39.745324), est=False)
    F += link('Enid - Blanton Junction', (-97.873591, 36.406704), (-97.925811, 36.426692))
    F += cut('Alpine - Paisano, Southern Pacific', 'spsys007a', (-103.6590, 30.3580), (-103.8200, 30.2800))
    F += link('Geuda Springs - Anthony, towns by the U.S. Cities file', (-97.179504, 37.08093), (-97.404228, 37.049997), (-97.624659, 37.045241), (-97.875412, 37.083846), (-98.036759, 37.154187))       # no trace on file
    F += link('El Paso Union Depot', (-106.487151, 31.749822), (-106.4966, 31.7577), own='union')
    for f in F: f['properties'].setdefault('own', 'atsf'); f['properties'].setdefault('name', 'Fort Worth Union Station')
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'atsf', 'atsf_links.geojson'), 'w')); print(len(F), 'pieces')
