"""traces/co/co_links.geojson: the stretches where the Chesapeake & Ohio and the Pere Marquette ran over other railways and union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est, dashed) where a trace is
missing. The Southern Railway Alexandria - Orange, the Pere Marquette New Buffalo - Porter (Indiana, not in its KMZ) and the L.&N. Anchorage - Louisville are Natural Earth's railways (public domain, some 100s of metres out), kept in traces/co/ne_lines.json.
Run after co_import.py: python3 tools/co_hosts.py"""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('co_')]; N.L = {l['key']: l for l in N.VL}
def cut(name, key, a, b):
    """the host's track from the point of it nearest a to that nearest b, tied to a and b themselves"""
    F = N.cut(name, key, a, b); e = [F[0]['geometry']['coordinates'][0], F[-1]['geometry']['coordinates'][-1]]
    if N.D(e[0], a) > N.D(e[1], a): e = e[::-1]
    for x, p in zip(e, (a, b)):
        if N.D(x, p) > 3: F += N.link(name + ', tie', x, p, est=N.D(x, p) > 400, own='co')
    return F
def link(name, *P, est=True, own='co'): return N.link(name, *P, est=est, own=own)
if __name__ == '__main__':
    E = json.load(open(os.path.join(H, 'traces', 'co', 'ne_lines.json')))
    F = []
    # Washington Union Station - Long Bridge is the Pennsylvania's (Brendan, 23 Dec 2026), electrified to Potomac Yard
    F += link('Washington, Union Station - Long Bridge', *E['washington'], est=False, own='prr')
    F += link('Long Bridge - Potomac Yard - Alexandria', *E['yard'], own='prr') + link('Southern Railway, Alexandria - Orange', *E['southern'], (-78.1080, 38.2475), E['orange'], own='sou')
    F += json.load(open(os.path.join(H, 'traces', 'co', 'covington_brendan.geojson')))['features'] + link('Cincinnati, the C. & O. bridge', (-84.518733, 39.088379), (-84.5205, 39.0933), (-84.5215, 39.096), (-84.5233, 39.0973), (-84.527454, 39.097521))
    F += cut('Cincinnati Union Terminal, north', 'bo_001', (-84.53851, 39.1096), (-84.539612, 39.116402)) + link('Brighton', (-84.542119, 39.120985), (-84.54404, 39.122183), est=False)
    F += link('Lexington, Union Station', (-84.490407, 38.041078), (-84.4945, 38.0450), (-84.502724, 38.050376))
    F += link('Louisville & Nashville, Anchorage - Louisville', (-85.533229, 38.262573), *E['anch'][1:], (-85.7450, 38.2560), (-85.7618, 38.2585), own='ln')
    F += cut('Columbus Union Station', 'nycust018', (-83.010001, 39.970381), (-83.00061, 39.97133))
    F += link('Columbus, to Union Station', (-83.018835, 39.971297), (-83.010001, 39.970381), est=False)
    F += link('Toledo, to the New York Central', (-83.512234, 41.62276), (-83.518222, 41.626891), est=False)
    F += cut('Toledo Union Station', 'nycust005', (-83.518222, 41.626891), (-83.541689, 41.637203))
    F += cut('Chicago, Baltimore & Ohio', 'bo_014', (-87.334465, 41.605174), (-87.633711, 41.874256))
    F += cut('Porter - Gary, New York Central', 'nycust005', (-87.080189, 41.614023), (-87.331701, 41.605599))
    F += link('Gary, New York Central - Baltimore & Ohio', (-87.331701, 41.605599), (-87.334465, 41.605174), est=False)
    F += link('New Buffalo - Porter', (-86.781182, 41.762019), *E['pm'][1:], (-87.080189, 41.614023))
    F += cut('Detroit, Fort Street Union Depot', 'wab_t012', (-83.0547, 42.327264), (-83.131608, 42.292265))
    F += cut('Monroe - Detroit', 'prr_089', (-83.0547, 42.327264), (-83.414516, 41.914791))
    F += cut('Toledo - Alexis', 'prr_089', (-83.5278, 41.6298), (-83.521413, 41.708325))
    F += [dict(type='Feature', properties=dict(name='Chillicothe, beside the B. & O. Musselman - Wellston line', own='co'), geometry=dict(type='LineString', coordinates=E['chillicothe']))]
    F += link('Wheelwright', (-82.71675, 37.349727), (-82.7210, 37.3325))
    F += link('Richmond, Main Street Station', (-77.427264, 37.530759), (-77.4290, 37.5346), (-77.425022, 37.539415), est=False) + link('Richmond, the viaduct', (-77.414028, 37.519718), (-77.4215, 37.5290), (-77.4290, 37.5346))
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; Natural Earth; links', features=F), open(os.path.join(H, 'traces', 'co', 'co_links.geojson'), 'w')); print(len(F), 'pieces')
