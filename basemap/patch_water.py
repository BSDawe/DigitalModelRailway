#!/usr/bin/env python3
"""Lay the shapes of sources/water_patches.json over the water of the finished tiles (see sources/water_patches/README.md).

  python3 basemap/patch_water.py [name ...]     all of them, or the ones named (northeast, yukon, tanana, nenana)

Run it once after build_tiles.py has rebuilt the tiles from a water layer. Running it again on patched tiles does no harm.
A patch with an "area" replaces all water inside the area; one without is added to the water there is."""
import json, os, sys
import numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import STRtree
import build_tiles as bt

def load(polys):
    out = []
    for q in polys:
        r = [np.cumsum(np.array(a).reshape(-1, 2), axis=0) for a in q]; p = Polygon(r[0], r[1:]); out += bt.polys(p if p.is_valid else p.buffer(0))
    return unary_union(out)

def patch(idx, new, area=None, zmin=0):
    x0, y0 = idx['origin']; n = 0
    for z in range(zmin, idx['zmax'] + 1):
        s = idx['side'] / 2 ** z; tol = idx['tol'][z]; ov = max(2.0, 2 * tol); small = (6 * tol) ** 2
        g = new.simplify(tol) if tol else new; parts = []
        for p in bt.polys(g):
            if tol and p.area < small: continue
            if tol: p = Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area >= small])
            parts += bt.polys(p if p.is_valid else p.buffer(0))
        tree = STRtree(parts); cut = area.buffer(-ov) if area is not None else g; reach = area if area is not None else g.envelope
        names = set(idx['tiles'][str(z)]); b = reach.bounds
        for tx in range(max(0, int((b[0] - x0) // s)), min(2 ** z - 1, int((b[2] - x0) // s)) + 1):
            for ty in range(max(0, int((b[1] - y0) // s)), min(2 ** z - 1, int((b[3] - y0) // s)) + 1):
                bx = box(x0 + tx * s - ov, y0 + ty * s - ov, x0 + (tx + 1) * s + ov, y0 + (ty + 1) * s + ov)
                hit = tree.query(bx, predicate='intersects')
                if not (bx.intersects(area) if area is not None else len(hit)): continue
                nm = f'{tx}_{ty}'; f = os.path.join(bt.OUT, str(z), nm + '.json')
                t = json.load(open(f)) if nm in names else {'w': [], 'b': []}; w = []; mix = []
                for q in t['w']:
                    r = [np.cumsum(np.array(a).reshape(-1, 2), axis=0) for a in q]; p = Polygon(r[0], r[1:])
                    if not p.intersects(cut): w.append(q); continue
                    mix += bt.polys(p.buffer(0).difference(cut))
                for i in hit: mix += bt.polys(parts[i].intersection(bx))
                for h in bt.polys(unary_union(mix)):                      # one shape: the page fills a tile even-odd, so an overlap would show as land
                    e = [bt.enc(c.coords) for c in (h.exterior, *h.interiors)]
                    if e[0] and len(e[0]) >= 6: w.append([c for c in e if c])
                t['w'] = w; n += 1
                if not w and not t['b']:
                    if nm in names: os.remove(f); names.discard(nm)
                    continue
                os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(json.dumps(t, separators=(',', ':'))); names.add(nm)
        idx['tiles'][str(z)] = sorted(names)
    return n

if __name__ == '__main__':
    P = json.load(open(os.path.join(bt.SRC, 'water_patches.json'))); ip = os.path.join(bt.OUT, 'index.json'); idx = json.load(open(ip))
    for name in sys.argv[1:] or P:
        q = P[name]; print(name, patch(idx, load(q['water']), load(q['area']) if q.get('area') else None, q.get('zmin', 0)), 'tiles')
        if q['source'] not in idx['sources']: idx['sources'].append(q['source'])
    json.dump(idx, open(ip, 'w'), separators=(',', ':'))
