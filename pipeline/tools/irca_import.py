"""International Railways of Central America (Brendan, 28 Nov 2026) -> traces/irca/irca.geojson (track) and traces/irca/irca_stations.geojson (his station points).
Source (private repo): traces/irca/IRCA_SRy_Tracks.gpkg and IRCA_SRy_Station_Points.gpkg (OpenStreetMap ways of the old 914 mm lines in Guatemala and El Salvador, nearly all
tagged abandoned / disused today; (c) OpenStreetMap contributors, ODbL). All ways are kept (the railbed of 1948). Usage: python3 tools/irca_import.py <tracks.gpkg> <points.gpkg>"""
import json, os, sqlite3, struct, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def geom(b):
    env = (b[3] >> 1) & 7; w = b[8 + [0, 32, 48, 48, 64][env]:]; bo = '<' if w[0] == 1 else '>'; t = struct.unpack(bo + 'I', w[1:5])[0]
    if t == 1: return [list(struct.unpack(bo + 'dd', w[5:21]))]
    n = struct.unpack(bo + 'I', w[5:9])[0]; return [list(struct.unpack(bo + 'dd', w[9 + 16 * i:25 + 16 * i])) for i in range(n)]
c = sqlite3.connect(sys.argv[1]); F = []
for fid, g, oid, name in c.execute('select fid, geom, id, name from "IRCA SRy Tracks"'):
    if g: F.append(dict(type='Feature', properties=dict(own='irca', name=name or '', osm=oid or '', src='OpenStreetMap (ODbL)'), geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in geom(g)])))
json.dump(dict(type='FeatureCollection', features=F), open(os.path.join(HERE, 'traces', 'irca', 'irca.geojson'), 'w'))
s = sqlite3.connect(sys.argv[2]); P = []
for fid, g, i, name in s.execute('select * from "IRCA SRy Station Points"'):
    x, y = geom(g)[0]; P.append(dict(type='Feature', properties=dict(name=name or 'Ayutla'), geometry=dict(type='Point', coordinates=[round(x, 7), round(y, 7)])))
json.dump(dict(type='FeatureCollection', features=P), open(os.path.join(HERE, 'traces', 'irca', 'irca_stations.geojson'), 'w'))
print(len(F), 'ways;', len(P), 'points')
