"""traces/acl/acl_links.geojson: joins between the pieces of acl.geojson, the ways into union stations over other railways' track (cut from the lines on the map), and the dashed pieces: Grimes - Abbeville, Cherry Point. Run after acl_import.py: python3 tools/acl_hosts.py"""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'acl', 'acl.geojson')))['features']}
def link(name, *P, est=False, own='acl'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    """the point of piece k nearest p (made on the line)"""
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
F = []
HB = N.put(next(f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'wpr', 'wpr.geojson')))['features'] if f['properties']['name'].endswith('#S170')), (-81.962659, 33.472004)); AUG = link('Augusta Union Station', *HB[:N.near(HB, (-81.962659, 33.472004)) + 1], own='sou')
RF = json.load(open(os.path.join(H, 'traces', 'rfp', 'rfp.geojson')))['features']
for i in (5, 6):
    c = [p for p in RF[i]['geometry']['coordinates'] if p[1] < 37.60]; F += link('Richmond', *c, own='rfp')
# Broad Street Station: a loop, which every train goes round counterclockwise (Brendan, 29 Dec 2026): the Coast Line's southbound trains leave by the east side, the northbound come in by the west ('side': acl_track.graph), without backing; the wye leads toward the James River bridge
for f in RF:
    if f['properties'].get('side'): F += [f]
F += link('Richmond, wye', RF[6]['geometry']['coordinates'][0], *json.load(open(os.path.join(H, 'traces', 'rfp', 'broad_street_brendan.geojson')))['features'][1]['geometry']['coordinates'], own='rfp')
F += link('Fayetteville, Wilmington line', S['A13'][0], to(S['A13'][0], 'A10')) + link('Bartow', S['A39'][0], to(S['A39'][0], 'A104')) + link('Waycross, Albany line', S['A47'][0], to(S['A47'][0], 'A62'))
F += link('Fort Myers', S['A94'][0], to(S['A94'][0], 'A95')) + link('Albany, the Georgia Northern and the Albany & Northern', S['G282'][0], to(S['G282'][0], 'G65'), own='cofg')
F += N.cut('Montgomery Union Station', 'ln_001', tuple(S['A60'][-1]), (-86.314283, 32.380886)) + N.cut('Columbia Union Station', 'sou_006', tuple(S['A146'][-1]), (-81.03256, 33.989271)) + N.cut('Atlanta Union Station', 'nc_001', tuple(S['A189'][-1]), (-84.392525, 33.75488))
F += N.cut('Birmingham Terminal Station', 'sou_009', (-86.8174, 33.5074), (-86.798216, 33.5222)) + AUG + link('Augusta', S['A32' if 'A32' in S else 'A31'][-1], (-81.965017, 33.467268), own='cwc')
F += N.cut('Albany Union Station', 'cga_008', (-84.1499, 31.583), (-84.152424, 31.58151)) + link('Albany', S['A47'][-1], (-84.1499, 31.583)) + link('Spartanburg Union Station', S['C0'][0], (-81.935405, 34.954832), own='sou') + link('Elkhorn City', S['C11'][-1], (-82.3513, 37.30603), own='cln')
F += link('Grimes - Abbeville', to((-85.443727, 31.306301), 'A60'), (-85.3422, 31.3512), (-85.3377, 31.4216), (-85.2505, 31.5716), est=True) + link('Havelock - Cherry Point', to((-76.9013, 34.8791), 'N101'), (-76.8920, 34.9030), est=True, own='aec')
F += link('Drifton', S['F64'][0], to(S['F64'][0], 'A137')) + link('Drifton', to(S['F64'][0], 'A137'), S['A77'][0])
F += link('Cordele, the Albany & Northern', S['G282'][-1], to(S['G282'][-1], 'A184'), own='aln')
_c = next(f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'nc', 'nc.geojson')))['features'] if f['properties']['name'].endswith('#181')); _t = min((to(_c[0], k) for k in ('T80', 'T81')), key=lambda q: N.D(q, _c[0])); print('Chattanooga', round(N.D(_t, _c[0])), 'm')
F += link('Chattanooga Union Station (Brendan, 29 Dec 2026)', _t, *_c, (-85.31054, 35.045015), own='nc')
for _a, _i, _b in (('E23', 0, 'E4'), ('E23', -1, 'E6'), ('E7', 0, 'E4'), ('E7', -1, 'E6'), ('E23', 0, 'E6'), ('E23', -1, 'E4'), ('E7', 0, 'E6'), ('E7', -1, 'E4')):      # the Florida East Coast's junctions: East Palatka, Bunnell, Tocoi Junction, Moultrie Junction
    _p = S[_a][_i]; _q = to(_p, _b); _d = N.D(_p, _q)
    print(_a, _i, _b, round(_d, 1))
    if _d < 300: F += link('Florida East Coast junction', _p, _q, own='fec')
json.dump(dict(type='FeatureCollection', source='links', features=F), open(os.path.join(H, 'traces', 'acl', 'acl_links.geojson'), 'w')); print(len(F), 'pieces')
