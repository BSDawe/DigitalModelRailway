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
# Broad Street Station (Brendan, 29 Dec 2026): a loop, by which through trains run on without backing. The R. F. & P.'s trains come in by its west side (traces/rfp/rfp.geojson), the Coast Line's leave by the east side and the wye toward the James River bridge
LP, WY = (f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'rfp', 'broad_street_brendan.geojson')))['features']); BS = (-77.465287, 37.561566); LP = N.put(LP, BS); k = N.near(LP, BS)
F += link('Richmond, Broad Street Station loop, east side', *LP[k:], LP[1], LP[0], RF[6]['geometry']['coordinates'][-1], own='rfp') + link('Richmond, wye', RF[6]['geometry']['coordinates'][0], *WY, own='rfp')
F += link('Fayetteville, Wilmington line', S['A13'][0], to(S['A13'][0], 'A10')) + link('Bartow', S['A39'][0], to(S['A39'][0], 'A104')) + link('Waycross, Albany line', S['A47'][0], to(S['A47'][0], 'A62'))
F += link('Fort Myers', S['A94'][0], to(S['A94'][0], 'A95')) + link('Albany, the Georgia Northern and the Albany & Northern', S['G282'][0], to(S['G282'][0], 'G65'), own='cofg')
F += N.cut('Montgomery Union Station', 'ln_001', tuple(S['A60'][-1]), (-86.314283, 32.380886)) + N.cut('Columbia Union Station', 'sou_006', tuple(S['A146'][-1]), (-81.03256, 33.989271)) + N.cut('Atlanta Union Station', 'nc_001', tuple(S['A189'][-1]), (-84.392525, 33.75488))
F += N.cut('Birmingham Terminal Station', 'sou_009', (-86.8174, 33.5074), (-86.798216, 33.5222)) + AUG + link('Augusta', S['A32' if 'A32' in S else 'A31'][-1], (-81.965017, 33.467268), own='cwc')
F += N.cut('Albany Union Station', 'cofg', (-84.1499, 31.583), (-84.152424, 31.58151)) + link('Albany', S['A47'][-1], (-84.1499, 31.583)) + link('Spartanburg Union Station', S['C0'][0], (-81.935405, 34.954832), own='sou') + link('Elkhorn City', S['C11'][-1], (-82.3513, 37.30603), own='cln')
F += link('Grimes - Abbeville', to((-85.443727, 31.306301), 'A60'), (-85.3422, 31.3512), (-85.3377, 31.4216), (-85.2505, 31.5716), est=True) + link('Havelock - Cherry Point', to((-76.9013, 34.8791), 'N101'), (-76.8920, 34.9030), est=True, own='aec')
F += link('Drifton', S['F64'][0], to(S['F64'][0], 'A137')) + link('Drifton', to(S['F64'][0], 'A137'), S['A77'][0])
F += link('Cordele, the Albany & Northern', S['G282'][-1], to(S['G282'][-1], 'A184'), own='aln')
json.dump(dict(type='FeatureCollection', source='links', features=F), open(os.path.join(H, 'traces', 'acl', 'acl_links.geojson'), 'w')); print(len(F), 'pieces')
