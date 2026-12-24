"""traces/nkp/nkp_links.geojson: the stretches where the Nickel Plate ran over other railways, cut from the routes on the map in the owner's colour: the New York Central into La Salle Street, Chicago, the Cleveland Union Terminal, the Lackawanna
into its Buffalo terminal, the Terminal Railroad by the Merchants Bridge into St. Louis Union Station, the Peoria & Pekin Union; dashed, the Nickel Plate's own way from 95th Street to Grand Crossing, Chicago (no trace). Run: python3 tools/nkp_hosts.py"""
import json, os
from nw_hosts import H, L, cut, link
F = cut('La Salle Street - Grand Crossing', 'nycust005', (-87.632009, 41.876315), (-87.5990, 41.7625))
e = F[0]['geometry']['coordinates'][0] if F[0]['geometry']['coordinates'][0][1] < 41.80 else F[-1]['geometry']['coordinates'][-1]
F += link('Grand Crossing - Stony Island', (-87.585657, 41.721025), tuple(e), own='nkp')
F += cut('Cleveland Union Terminal', 'nycust005', (-81.7027, 41.47796), (-81.6606, 41.4833))
F += cut('Lackawanna Terminal, Buffalo', 'dlw_t001wm', (-78.87727, 42.874319), (-78.8473, 42.8626))
F += cut('Peoria & Pekin Union', 'nycust024', (-89.60702, 40.65867), (-89.5925, 40.688))
F += link('East Peoria', (-89.604288, 40.658079), (-89.60702, 40.65867), est=False, own='union')
T = json.load(open(os.path.join(H, 'traces', 'nyc', 'trra_stlouis.geojson')))['features']
for f in T:
    if f['properties']['name'] in ('McArthur Bridge to Union Station to Rankin Ave', 'Gratiot St to Merchants Bridge', 'GC Cutoff Jct to Merchants Bridge', 'East Madison Jct to G C Cutoff Jct', 'St. Louis Union Station / NYC bridge side access (Brendan)'):
        F.append(dict(type='Feature', properties=dict(name='Terminal R.R. of St. Louis, ' + f['properties']['name'], own='union'), geometry=f['geometry']))
F += link('Madison', (-90.144553, 38.677348), (-90.1475056, 38.6754069), est=False, own='union')
json.dump(dict(type='FeatureCollection', source='cut from lines on the map; Terminal R.R. of St. Louis from traces/nyc', features=F), open(os.path.join(H, 'traces', 'nkp', 'nkp_links.geojson'), 'w')); print(len(F), 'pieces')
