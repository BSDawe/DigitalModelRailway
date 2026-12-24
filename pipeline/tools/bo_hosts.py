"""traces/bo/bo_hosts.geojson: the stretches where the Baltimore & Ohio ran over other railways and union terminals, cut from the routes already on the map (viz_data.json), in the owner's colour. Run: python3 tools/bo_hosts.py"""
import json, math, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L = {l['key']: l for l in json.load(open(os.path.join(H, 'viz_data.json')))['lines']}
CUT = [('Pittsburgh & Lake Erie, Pittsburgh - Youngstown', 'nycust172', 'NYC_PITTSBURGH_PA', 'NYC_YOUNGSTOWN_OHIO', 'nyc'), ('Pittsburgh & Lake Erie, Pittsburgh - McKeesport', 'nycust173', 'NYC_PITTSBURGH_PA', 'NYC_MCKEESPORT_PA', 'nyc'),
       ('Michigan Central, Toledo - Detroit', 'nycust019', 'NYC_TOLEDO_OHIO', 'NYC_DETROIT_MICH', 'nyc'), ('Relay Depot - St. Louis Union Station', 'ict004s', 'IC_EAST_ST_LOUIS_RELAY_DEPOT_IL', 'NYC_ST_LOUIS_UNION_STATION_MO', 'union'),
       ('Cincinnati Union Terminal, north', 'nycust018', 'NYC_CINCINNATI_UNION_TERMINAL_OHIO', 8500, 'union'), ('Cleveland Union Terminal, west', 'nycust005', 'NYC_CLEVELAND_UNION_TERMINAL_OHIO', 2500, 'union'), ('Washington Union Station', 'prr_005', 'CN_WASHINGTON_UNION_D_C', 2600, 'union'),
       ('Columbus Union Station', 'prr_001', 'NYC_COLUMBUS_UNION_STATION_OHIO', 5000, 'prr'), ('Toledo Union Station', 'nycust005', 'NYC_TOLEDO_OHIO', 4000, 'nyc'), ('Buffalo, Lackawanna Depot', 'dlw_t001wm', 'PORT_BUFFALO_LACKAWANNA_DEPOT', 6500, 'dlw')]
F = []
for name, k, a, b, own in CUT:
    l = L[k]; c = {s['gid']: s['chain'] for s in l['stations']}; x = c[a]
    for y in ([c[b]] if isinstance(b, str) else [x - b, x + b]):
        r = [p[:2] for p in l['route'] if min(x, y) <= p[2] <= max(x, y)]
        if name.endswith('Pittsburgh - Youngstown'):                    # trackage rights McKeesport - New Castle Junction (Brendan, 23 Dec 2026); beyond it only the Washingtonian, so that stretch costs more
            i = min(range(len(r)), key=lambda i: (r[i][0] + 80.3789) ** 2 + (r[i][1] - 40.9742) ** 2); w = r[i:] if r[0][1] < r[-1][1] else r[:i + 1]
            F.append(dict(type='Feature', properties=dict(name='Pittsburgh & Lake Erie, New Castle Junction - Youngstown', own=own, cost=1.3), geometry=dict(type='LineString', coordinates=w))); r = r[:i + 1] if r[0][1] < r[-1][1] else r[i:]
            name = 'Pittsburgh & Lake Erie, Pittsburgh - New Castle Junction'
        if len(r) > 1: F.append(dict(type='Feature', properties=dict(name=name, own=own), geometry=dict(type='LineString', coordinates=r)))
json.dump(dict(type='FeatureCollection', source='cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'bo', 'bo_hosts.geojson'), 'w')); print(len(F), 'pieces')
