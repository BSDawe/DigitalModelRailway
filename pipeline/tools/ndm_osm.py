"""Lifted Mexican lines from OpenStreetMap (Brendan's Overpass exports, raw: private traces/ndm/*_osm_export.geojson): the National's old main line San Luis Potosi - San Felipe - Rio Laja - Dolores Hidalgo - San Miguel Allende, the Rio Verde branch, Torreon - Matamoros - Gregorio Garcia, the way into the station at San Luis Potosi and the way into Guanajuato -> traces/ndm/ndm_osm.geojson. Run after ndm_import.py."""
import json, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(H, 'traces', 'ndm')
BOX = [('old main line', (-101.20, 20.905, -100.765, 21.86)), ('Rio Verde branch', (-100.08, 21.90, -99.95, 22.32)), ('San Luis Potosi station', (-100.975, 22.150, -100.9705, 22.1585)), ('Torreon - Matamoros', (-103.475, 25.530, -103.200, 25.545)), ('Guanajuato', (-101.33, 20.96, -101.24, 21.05))]
out = []; seen = set()
for fn in sorted(os.listdir(T)):
    if not fn.endswith('_osm_export.geojson'): continue
    for f in json.load(open(os.path.join(T, fn)))['features']:
        g, p = f['geometry'], f['properties']; r = p.get('railway')
        if g['type'] == 'LineString' and not p: out.append(dict(type='Feature', properties=dict(name='Matamoros - Coyote - Gregorio Garcia (Brendan)', own='ndem'), geometry=dict(type='LineString', coordinates=[[round(v, 6) for v in q[:2]] for q in g['coordinates']]))); continue      # drawn by him in the same file
        if g['type'] != 'LineString' or p['@id'] in seen or not (r in ('abandoned', 'disused', 'razed', 'dismantled') or p.get('abandoned:railway') or p.get('disused:railway')): continue
        for n, (x0, y0, x1, y1) in BOX:
            if all(x0 <= q[0] <= x1 and y0 <= q[1] <= y1 for q in g['coordinates']):
                seen.add(p['@id']); out.append(dict(type='Feature', properties=dict(name=f"{n} (OpenStreetMap {p['@id']})", own='ndem'), geometry=dict(type='LineString', coordinates=[[round(v, 6) for v in q[:2]] for q in g['coordinates']]))); break
json.dump(dict(type='FeatureCollection', features=out), open(os.path.join(T, 'ndm_osm.geojson'), 'w'), ensure_ascii=False); print(len(out), 'pieces')
