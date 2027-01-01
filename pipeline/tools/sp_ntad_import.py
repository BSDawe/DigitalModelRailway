"""Southern Pacific Overland Route, Roseville - Lucin, from NTAD (Brendan's export, 2 Dec 2026; private repo traces/msrails/SP_Exports_NTAD.geojson; NTAD is U.S. public
domain) -> traces/sp/sp_ntad.geojson, read by up_lines.py for the SP lines (Table 15). Each piece carries dir: 'w' (westbound only), 'e' (eastbound only) or 'b' (both), and own.
Directional running (Brendan, 2 Dec 2026): Weso - Alazon on paired track, westbound on the former SP (NTAD ELKO / SHAFTER TRACK 1), eastbound on the former Western Pacific
(TRACK 2: matched to the Western Pacific KML, 155 mi on it, none on the SP), own 'wp'. Over Donner, eastbound on the newer (1925) line, the NTAD main between Soda Springs and
the east end of the Summit Tunnel No. 1 line (FRAARCIDs 328707, 337941, 344850); westbound on the older line through Summit Tunnel No. 1 (Brendan's trace,
traces/sp/summit_tunnel_1.geojson). Left out: the WP through Winnemucca, west of the Weso crossover. Kept: main-line pieces (NET M) of the Roseville, Nevada, Elko, Shafter, Lakeside and Winnemucca subdivisions.
Usage: python3 tools/sp_ntad_import.py <SP_Exports_NTAD.geojson>"""
import json, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBS = {'ROSEVILLE', 'NEVADA', 'ELKO', 'SHAFTER', 'LAKESIDE', 'WINNEMUCCA', 'ELKO TRACK 1', 'ELKO TRACK 2', 'SHAFTER TRACK 1', 'SHAFTER TRACK 2'}
DONNER_NEW = {328707, 337941, 344850}
# Roseville - Colfax and beyond: the original Central Pacific line (track 1, westbound) and the Harriman line of 1909-15 (track 2, eastbound) (Brendan asked for both, 1 Jan 2027).
# Told apart by the 1888 Central Pacific line of Mississippi Rails: the original line is within a few metres of it. West of Colfax: the westbound by Loomis, Penryn and East Auburn,
# the eastbound by the easier grade west of Loomis and Nevada Street, Auburn. At Cape Horn the westbound takes the tunnels (HAER CA-206: Tunnel 34 carries only westbound trains),
# the eastbound the old ledge; near Cisco and Verdi by right-hand running. CROSSOVERS: short links between the two, left out.
HARRIMAN_E = {345605, 344206, 330183, 345603, 342442, 343570, 341478, 345602, 331852, 343566, 326402, 329122, 335824}
ORIGINAL_W = {536135, 536134, 345604, 336000, 342826, 333914, 534380, 345892, 343372, 329755, 329234, 326981, 337503, 340609, 343985, 336551, 343599}
CROSSOVERS = {345893, 343351}
CARLIN_SP = {329943, 330329, 330842, 337051, 337226, 337972, 343845}   # through Carlin, NTAD's plain ELKO pieces (the SP side): westbound only (Brendan, 2 Dec 2026)
CARLIN_WP = {324817, 330764, 338391}      # TRACK 2 through Carlin: Brendan's WP trace instead (traces/sp/wp_carlin.geojson)
WP_WINNEMUCCA = {326715, 332943, 335317, 335173, 340841}     # the WP west of the Weso crossover (ELKO 342476), through Winnemucca: SP trains used the SP depot there
# Elko, consolidated after 1948 (Brendan, 2 Dec 2026): NTAD's tracks through the town are cut out between the ends of the 1948 lines, Brendan's SP trace
# (traces/sp/sp_elko.geojson, westbound) and Mississippi Rails' "WP Elko original line" (traces/sp/wp_elko.geojson, eastbound)
CUT = {'w': (-115.7889725, -115.7409553), 'e': (-115.7796573, -115.7423511)}
def clip(l, a, b):
    """the parts of l outside a < lon < b, ended exactly at a and b"""
    runs, cur = [], []
    for i, p in enumerate(l):
        if i:
            q = l[i - 1]
            for x in (a, b):
                if (q[0] - x) * (p[0] - x) < 0:
                    t = (x - q[0]) / (p[0] - q[0]); m = [x, q[1] + t * (p[1] - q[1])]
                    if a < q[0] < b: cur = [m]
                    else: cur.append(m); runs.append(cur); cur = []
        if not (a < p[0] < b): cur.append(p)
    runs.append(cur)
    return [r for r in runs if len(r) > 1]
out = []
for f in json.load(open(sys.argv[1]))['features']:
    p = f['properties']
    if p['NET'] != 'M' or p['SUBDIV'] not in SUBS or p['FRAARCID'] in WP_WINNEMUCCA | CARLIN_WP | CROSSOVERS: continue
    sub = p['SUBDIV']
    d, own = ('e', 'wp') if sub.endswith('TRACK 2') else ('w', 'sp') if sub.endswith('TRACK 1') else ('e', 'sp') if p['FRAARCID'] in DONNER_NEW | HARRIMAN_E else ('w', 'sp') if p['FRAARCID'] in CARLIN_SP | ORIGINAL_W else ('b', 'sp')
    for l in [r for l0 in f['geometry']['coordinates'] for r in (clip(l0, *CUT[d]) if sub.endswith(('TRACK 1', 'TRACK 2')) else [l0])]:
        out.append(dict(type='Feature', properties=dict(dir=d, own=own, sub=sub, arc=p['FRAARCID'], src='NTAD (U.S. DOT), North American Rail Network Lines'),
                        geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in l])))
json.dump(dict(type='FeatureCollection', features=out), open(os.path.join(HERE, 'traces', 'sp', 'sp_ntad.geojson'), 'w'))
print(len(out), 'pieces')
