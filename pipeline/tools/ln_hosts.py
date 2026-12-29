"""traces/ln/ln_links.geojson: the stretches where the Louisville & Nashville ran over other railways and into union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est, dashed) where a trace is missing. Run after ln_import.py: python3 tools/ln_hosts.py"""
import json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('ln_')]; N.L = {l['key']: l for l in N.VL}
S = {int(f['properties']['name'].split('#')[-1]): f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'ln', 'ln.geojson')))['features']}
AT = json.load(open(os.path.join(H, 'traces', 'ln', 'atlanta_brendan.geojson')))['features'][0]['geometry']['coordinates']
LX = json.load(open(os.path.join(H, 'traces', 'ln', 'lexington_brendan.geojson')))['features'][0]['geometry']['coordinates']
def link(name, *P, est=True, own='ln'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def cut(name, key, a, b):
    """the stretch, tied to the two points asked for"""
    F = N.cut(name, key, a, b); c = [F[0]['geometry']['coordinates'][0], F[-1]['geometry']['coordinates'][-1]]
    for p in (a, b):
        x = min(c, key=lambda q: N.D(q, p))
        if N.D(x, p) > 3: F += link(name + ', tie', x, p, est=N.D(x, p) > 400)
    return F
if __name__ == '__main__':
    F = cut('Cincinnati Union Terminal - Covington, Chesapeake & Ohio', 'co_002', (-84.53851, 39.1096), S[780][-1])
    F += link('Lexington, through tracks (Brendan, 29 Dec 2026)', S[828][-1], *LX, S[827][0], est=False)
    F += link('South Louisville, line to Lagrange', S[779][0], min(S[1369], key=lambda q: N.D(q, S[779][0])), est=False)
    F += cut('St. Louis Union Station - East St. Louis', 'cbq_007', (-90.20796, 38.629009), (-90.164282, 38.627801))
    F += link('Memphis, Aulon - the Southern', min(S[1820], key=lambda q: N.D(q, (-89.9841, 35.1618))), (-89.9855, 35.1470), (-89.9848, 35.1158)) + cut('Memphis Union Station', 'sou_005', (-89.9848, 35.1158), (-90.0556, 35.13245))
    F += cut('Decatur, the Tennessee River bridge of the Southern', 'sou_005', S[1442][0], S[1662][-1])
    F += link('Attalla, west', S[1014][-1], (-86.0965, 34.0245), (-86.086912, 34.021414)) + cut('Attalla - Gadsden, Southern', 'sou_020', (-86.086912, 34.021414), (-86.006749, 34.017893)) + link('Gadsden', (-86.006749, 34.017893), S[1586][-1], est=False)
    F += link('Boyles', S[1007][-1], min(S[1662], key=lambda q: N.D(q, S[1007][-1])), est=False) + link('Boyles, line to Anniston', S[1014][0], min(S[1662], key=lambda q: N.D(q, S[1014][0])), est=False)
    F += link('Anniston', S[1586][0], min(S[1585], key=lambda q: N.D(q, S[1586][0])), est=False) + link('Calera', S[1585][0], min(S[1663], key=lambda q: N.D(q, S[1585][0])), est=False)
    F += link('Jena', S[759][0], min(S[769], key=lambda q: N.D(q, S[759][0])), est=False) + link('Park City', S[1371][0], min(S[1372], key=lambda q: N.D(q, S[1371][0])), est=False) + link('Guthrie, Elkton branch', S[1812][0], min(S[734], key=lambda q: N.D(q, S[1812][0])), est=False)
    F += link('Madisonville', S[704][0], min(S[734], key=lambda q: N.D(q, S[704][0])), est=False) + link('Madisonville, Providence branch', S[713][0], min(S[734], key=lambda q: N.D(q, S[713][0])), est=False)
    F += link('Atlanta, the Nashville, Chattanooga & St. Louis to Union Station (Brendan, 29 Dec 2026)', S[747][0], *AT, est=False)
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'ln', 'ln_links.geojson'), 'w')); print(len(F), 'pieces')
