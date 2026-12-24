"""Cuba (Official Guide, May 1948, pages 76 - 78; Brendan's images and OSM exports, 5 Dec 2026). First build (Version 350): the tables that read cleanly.
  United Railways of Havana: Northern Line main division Havana - Matanzas - Santo Domingo - Santa Clara (urh_t001); Western Line Havana - Pinar del Rio - Guane (urh_t003);
  Southern Line Havana - Guines - Union (urh_t002a); Sagua - Santa Clara and Carreno - Cienfuegos (urh_t005b); Cienfuegos - Cruces - Santa Clara Nos. 29 / 30 (urh_t005a).
  Guantanamo & Western: San Luis - Guantanamo and Guantanamo - Boqueron (gw_t001, gw_t002; kilometres).
Not built yet (transcribed in timetables_cuba/, see its notes): the Southern Line beyond Union (urh_t002b, urh_t002c: the Alacranes / Jaguey rows do not read as one line),
the Eastern Division block (urh_t004), Nos. 23 / 24, the Batabano and Alquizar footnote services, the Consolidated Railroads of Cuba (crc_*: raw positional transcriptions to
interpret), the Hershey interurban (hershey_p78_raw.csv) and the Guantanamo Railroad (departures only).
Track: Brendan's OSM export (traces/cuba/Cuba_OSM_Export.geojson, private; since V361 his second, fuller export Cuba_Export_2.kml converted; rail, abandoned, disused, narrow gauge and razed ways; yards, sidings and crossovers at a higher cost). Stations: the OSM place of that name
inside the line's box (towns before hamlets), else printed mileage; Havana Central Station at Brendan's point. Cuban time = U.S. Eastern Standard: shown three hours earlier.
Colours are Claude's picks."""
import csv, json, os, re, unicodedata
from pyproj import Transformer
import ab_lines, ab_table
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('CUBA_SRC', os.path.join(HERE, 'traces', 'cuba'))
_P = '+proj=lcc +lat_1=20 +lat_2=23 +lon_0=-79 +lat_0=21.5 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
KM = {'timetables_cuba/gw_t001.csv', 'timetables_cuba/gw_t002.csv', 'timetables_cuba/crc_t_ponupo.csv'} | {f'timetables_cuba/hcr_t00{i}.csv' for i in range(1, 6)} \
     | {f'timetables_cuba/crc_t{i:03d}.csv' for i in range(1, 12) if i != 6} | {f'timetables_cuba/cnr_t00{i}.csv' for i in range(1, 6)}         # tables printed in kilometres
_load = ab_table.load
def _load_km(fn):
    t = _load(fn)
    if os.path.relpath(fn, HERE) in KM:
        for r in t['rows']: r['mile'] = r['mile'] / 1.609344
    return t
ab_table.load = _load_km; ab_lines.ab_table.load = _load_km
AG = {'URH': ('United Railways of Havana', 'https://en.wikipedia.org/wiki/United_Railways_of_Havana_and_Regla_Warehouses'),
      'GW': ('Guantanamo & Western Railroad', 'https://en.wikipedia.org/wiki/Guantanamo_and_Western_Railroad'),
      'HCR': ('Hershey Cuban Railway', 'https://en.wikipedia.org/wiki/Hershey_Electric_Railway'),
      'GTR': ('Guantanamo Railroad', 'https://en.wikipedia.org/wiki/Guant%C3%A1namo'),
      'CRR': ('The Cuba Railroad Company (Consolidated Railroads of Cuba)', 'https://en.wikipedia.org/wiki/Cuba_Railroad'),
      'CNR': ('Cuba Northern Railways (Consolidated Railroads of Cuba)', 'https://en.wikipedia.org/wiki/Consolidated_Railroads_of_Cuba')}
KIND = {'URH': ('UH', 'United Railways of Havana', 'urh', '8E2B3A'), 'GW': ('KC', 'Guantanamo & Western', 'crr', '6A3D9A'),   # a Consolidated subsidiary (Brendan, 6 Dec 2026)
       
        'HCR': ('HC', 'Hershey Cuban Railway', 'hcr', '5C3317'),          # an interurban; Hershey chocolate brown (Brendan, 6 Dec 2026)
        'GTR': ('GT', 'Guantanamo Railroad', 'gtr', '456990'),
        'CRR': ('KC', 'Cuba Railroad', 'crr', '6A3D9A'), 'CNR': ('KC', 'Cuba Northern Railways', 'crr', '6A3D9A')}   # one livery for the Consolidated Railroads of Cuba, labels by subsidiary (Brendan, 6 Dec 2026; the purple is Claude's pick)
norm = lambda s: re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip()
RANK = {'city': 0, 'town': 1, 'village': 2, 'suburb': 3, 'hamlet': 4, 'locality': 5, 'neighbourhood': 6}
PL = {}
for f in json.load(open(os.path.join(SRC, 'Cuba_OSM_Export_Placenames.geojson')))['features']:
    p = f['properties']; n = p.get('name')
    if not n or f['geometry']['type'] != 'Point' or p.get('place') not in RANK: continue
    lo, la = f['geometry']['coordinates']
    PL.setdefault(norm(n), []).append((RANK[p['place']], lo, la))
HAND = {'Havana (Central Station), Cuba': (-82.355286, 23.129673),          # Havana Central Station (Brendan, 5 Dec 2026)
        'Woodin, Cuba': (-78.11253, 21.84942),        # the junction of the Florida branch at Esmeralda (OSM track; Claude)
        'Puerto Tarafa, Cuba': (-77.2458563, 21.5599627),   # OSM place Tarafa, at the port of Nuevitas (Claude)
        'Casa Blanca (Havana), Cuba': (-82.3448, 23.1424)}                  # OSM station Casablanca (Brendan's station export)          # the west end of the OSM Hershey line (Casablanca terminal; Claude, approximate)                          # the station yard on the Cienfuegos - Santa Clara line (Claude, approximate)
ALIAS = {'cunagua': 'bolivia', 'melena': 'melena del sur', 'litoral sta cruz': 'santa cruz del sur', 'santiago de cuba': 'santiago de cuba', 'jaguey': 'jaguey grande', 'gabriel': 'el gabriel', 'san nicolas': 'san nicolas de bari', 'aguada': 'aguada de pasajeros', 'zulueta del sur': 'zulueta sur',
         'miranda': 'mella miranda', 's antonio rio blanco': 'san antonio de rio blanco', 'cristo': 'el cristo', 'cecilia': 'santa cecilia', 'union': 'union de reyes', 'sagua': 'sagua la grande', 'consolacion': 'consolacion del sur', 'salud': 'la salud', 'canas': 'las canas', 'mangas': 'paradero de mangas', 'sta cruz del norte': 'santa cruz del norte'}   # today's names
# stations: Brendan's Overpass export of Cuban railway stations, current and former (6 Dec 2026): preferred to the place names
_strip = lambda n: re.sub(r'\s+central$', '', re.sub(r'^(estacion( de)?( ferrocarriles?)?( de)?|apeadero( de)?|paradero( de)?|terminal( de)?)\s+', '', norm(n)))
ST = {}
for f in json.load(open(os.path.join(SRC, 'Cuba_OSM_Stations.geojson')))['features']:
    p = f['properties']; lo, la = f['geometry']['coordinates'][:2]
    for k in ('name', 'old_name', 'alt_name', 'official_name'):
        if p.get(k): ST.setdefault(_strip(p[k]), []).append((lo, la))
def finder(box, hand={}):
    def f(name):
        if name in hand: return (*hand[name], 'hand', 400)
        if name in HAND: return (*HAND[name], 'hand', 400)
        n = norm(name.split(',')[0].split(' (')[0].replace('-', ' ')); n = ALIAS.get(n, n)
        s = [x for x in ST.get(n, []) if box[0] <= x[0] <= box[1] and box[2] <= x[1] <= box[3]]
        if s: return (s[0][0], s[0][1], 'OSM station', 800)
        n = norm(name.split(',')[0].split(' (')[0].replace('-', ' ')); n = ALIAS.get(n, n)
        c = [x for x in PL.get(n, []) if box[0] <= x[1] <= box[1] and box[2] <= x[2] <= box[3]]
        if not c: return None
        c.sort(); return (c[0][1], c[0][2], 'OSM place', 2500 if c[0][0] <= 1 else 1500)
    return f
# track
_F = [f for f in json.load(open(os.path.join(SRC, 'Cuba_OSM_Export.geojson')))['features']
      if f['properties'].get('railway') in ('rail', 'abandoned', 'disused', 'narrow_gauge', 'razed', 'preserved')
      or (f['properties'].get('railway') is None and 'rail' in (f['properties'].get('abandoned:railway'), f['properties'].get('disused:railway')))]
_B = json.load(open(os.path.join(HERE, 'traces', 'cuba', 'brendan_links.geojson')))['features']   # Brendan's traces (public): Cojimar branch, gap pieces
def _feed(add):
    for f in _B: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    for f in _F: add(ab_lines._xy(f['geometry']['coordinates']), (1.0 if f['properties'].get('railway') == 'rail' else 1.05) * (1.3 if f['properties'].get('service') in ('yard', 'siding', 'crossover', 'alley') else 1.0), 'b', None)
ab_lines.EXT_GRAPH['sk:cuba'] = lambda: ab_lines.make_graph(_feed, tie_end=60, tie_loose=30, tie_each=False)
_G0 = ab_lines.EXT_GID.get
RAILS = {}
SHARE = {'Santa Clara': 'URH_SANTA_CLARA_CU',                         # one station for the three railways (connections)
         'San Luis': 'GW_SAN_LUIS_CU', 'Ciego de Avila': 'CRR_CIEGO_DE_AVILA_CU', 'Florida': 'CRR_FLORIDA_CU'}
class _G(dict):
    def get(self, key, d=None):
        if key[0] not in RAILS: return _G0(key, d)
        n = key[1].split(',')[0]
        if RAILS[key[0]] in ('CRR', 'CNR') and n in SHARE: return SHARE[n][RAILS[key[0]]] if isinstance(SHARE[n], dict) else SHARE[n]
        return RAILS[key[0]] + '_' + re.sub(r'[^A-Z0-9]+', '_', norm(key[1].split(',')[0].split(' (')[0]).upper()).strip('_') + '_CU'
ab_lines.EXT_GID = _G()
def spec(key, ag, csv_, box, short, long, dirs, cols=None, a=None, b=None, drop=None, force=(), hand={}):
    rail = 'cu_' + key; RAILS[rail] = ag
    kind, label, own, col = KIND[ag]
    ab_lines.RAILS[rail] = dict(kind=kind, label=label, own=own, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[rail] = finder(box, hand)
    return dict(key=key, rail=rail, graph='sk:cuba', legs=[dict(csv=f'timetables_cuba/{csv_}.csv', **({'a': a, 'b': b} if a else {}))], dirs=dirs, **({'drop': drop} if drop else {}), short=short, long=long,
                src=f'{AG[ag][0]} (Official Guide, May 1948)', cols=cols, shift=0, tzrows=True,
                tznote=' Cuban time (U.S. Eastern Standard) as printed, shown three hours earlier on the Pacific clock.',
                names={}, notes={}, via=(), noplace=(), force=force, ends=True, realends=False)
SPECS = [spec('urhn', 'URH', 'urh_t001', (-82.5, -79.8, 22.2, 23.3), 'URH', 'Havana – Matanzas – Santa Clara', ['to Santa Clara', 'to Havana']),
         spec('urhw', 'URH', 'urh_t003', (-84.3, -82.2, 22.0, 23.2), 'URH', 'Havana – Pinar del Rio – Guane', ['to Guane', 'to Havana']),
         spec('urhs', 'URH', 'urh_t002s', (-82.5, -81.1, 22.6, 23.2), 'URH', 'Havana – Guines – Navajas – Cardenas', ['to Cardenas', 'to Havana'],
              force=[('Havana (Central Station), Cuba', 'Guines, Cuba'), ('Bermeja, Cuba', 'Union, Cuba'), ('Union, Cuba', 'Navajas, Cuba'), ('Navajas, Cuba', 'Jovellanos, Cuba')],   # "Via Guines Line" = the direct line (Brendan, 6 Dec 2026; the miles are printed by Rincon); through the Union and Navajas stations
              hand={'Union, Cuba': (-81.537, 22.798), 'Navajas, Cuba': (-81.3294813, 22.7286599), 'Jovellanos, Cuba': (-81.1765, 22.8094)}),   # OSM stations Union de Reyes and Navajas (node/2834328923; Brendan)
         spec('urhm', 'URH', 'urh_t002m', (-81.4, -80.3, 22.0, 22.8), 'URH', 'Navajas – Aguada – Cienfuegos', ['to Cienfuegos', 'to Navajas'],
              force=[('Guareiras, Cuba', 'Aguada, Cuba'), ('Carreno, Cuba', 'Rodas, Cuba'), ('Rodas, Cuba', 'Palmira, Cuba'), ('Palmira, Cuba', 'Cienfuegos, Cuba')]),
         spec('urhj', 'URH', 'urh_t002j', (-81.4, -81.0, 22.45, 22.8), 'URH', 'Navajas – Jaguey', ['to Jaguey', 'to Navajas'], hand={'Jaguey, Cuba': (-81.1385, 22.533)}),   # Jaguey Grande: the OSM track there (Claude, approximate; no station mapped). Torriente - Jaguey Grande (11.7 km) wanted: dashed meanwhile
         spec('urhk', 'URH', 'urh_t002k', (-81.3, -80.8, 22.6, 23.1), 'URH', 'Cardenas – Guareiras', ['to Guareiras', 'to Cardenas'], force=[('Cardenas, Cuba', 'Guareiras, Cuba')]),
         spec('urhe', 'URH', 'urh_t004', (-80.5, -79.4, 22.1, 22.9), 'URH', 'Cienfuegos – Santo Domingo – Sagua – Caibarien', ['to Caibarien', 'to Cienfuegos'],
              cols=['25', '115', '3', '23', '27', '26', '116', '4', '28'], drop=['Placetas, Cuba'],
              hand={'Camajuani, Cuba': (-79.7240761, 22.468747)}, force=[('Sagua, Cuba', 'Camajuani, Cuba'), ('Camajuani, Cuba', 'Remedios, Cuba')]),   # the OSM station, south of the triangle: in and out (Claude, 24 Dec 2026)
                # Santo Domingo - Sagua: Brendan's pieces reach Sagua, but 4.2 km at the Santo Domingo end is still missing (dashed); forcing finds a 45 mi detour     # 29 / 30 are in urhcs
         spec('urhp', 'URH', 'urh_t004p', (-79.8, -79.4, 22.2, 22.5), 'URH', 'Camajuani – Placetas', ['to Placetas', 'to Camajuani'], force=[('Camajuani, Cuba', 'Placetas, Cuba')]),
         spec('urhb', 'URH', 'urh_t006b', (-82.5, -82.2, 22.6, 23.2), 'URH', 'Havana – Batabano', ['to Batabano', 'to Havana'], force=[('Havana (Central Station), Cuba', 'Batabano, Cuba')]),
         spec('urha', 'URH', 'urh_t006a', (-82.7, -82.3, 22.7, 23.2), 'URH', 'Havana – Alquizar (gas cars)', ['to Alquizar', 'to Havana']),   # "Via Guines Line": not by San Felipe
         spec('urhsc', 'URH', 'urh_t005b', (-80.2, -79.8, 22.3, 22.9), 'URH', 'Sagua – Santa Clara', ['to Santa Clara', 'to Sagua'], cols=['393', '391', '389', '390', '392', '394'], a='Sagua, Cuba', b='Santa Clara, Cuba'),
         spec('urhcr', 'URH', 'urh_t005b', (-80.9, -80.3, 22.0, 22.45), 'URH', 'Carreno – Cienfuegos', ['to Cienfuegos', 'to Carreno'], cols=['113', '114'], a='Carreno, Cuba', b='Cienfuegos, Cuba', force=[('Rodas, Cuba', 'Cienfuegos, Cuba')]),   # 21 / 22: urh_t002m
         spec('urhcs', 'URH', 'urh_t005a', (-80.6, -79.8, 22.0, 22.6), 'URH', 'Cienfuegos – Cruces – Santa Clara', ['to Santa Clara', 'to Cienfuegos'], cols=['29', '30'], force=[('Cienfuegos, Cuba', 'Cruces, Cuba')]),
         spec('gw', 'GW', 'gw_t001', (-75.95, -75.1, 20.05, 20.35), 'G&W', 'San Luis – Guantanamo', ['to Guantanamo', 'to San Luis'], force=[('San Luis, Cuba', 'Jutinicu, Cuba')]),
         spec('hcr', 'HCR', 'hcr_t001', (-82.4, -81.5, 22.95, 23.25), 'Hershey', 'Casa Blanca – Hershey – Matanzas', ['to Matanzas', 'to Casa Blanca'],
              hand={'Matanzas, Cuba': (-81.574, 23.052)}),   # the Hershey station, Matanzas (Versalles), OSM station
         spec('hcrj', 'HCR', 'hcr_t002', (-82.2, -81.85, 22.95, 23.2), 'Hershey', 'Hershey – Jaruco', ['to Jaruco', 'to Hershey'],
              hand={'Jaruco, Cuba': (-82.0065413, 23.0420528)}),   # the Hershey station (OSM), north of the diamond with the URH; no connection used (Brendan, 6 Dec 2026)
         spec('hcrb', 'HCR', 'hcr_t003', (-82.2, -81.7, 22.85, 23.2), 'Hershey', 'Hershey – Bainoa – Central San Antonio', ['to Bainoa and Central San Antonio', 'to Hershey'], a='Hershey, Cuba', b='Central San Antonio, Cuba',
              hand={'Central San Antonio, Cuba': (-81.874275, 22.907169)}),   # Central San Antonio: Brendan's point (22 54 25.81 N, 81 52 27.39 W; renamed after the revolution)
         spec('hcrs', 'HCR', 'hcr_t004', (-82.2, -81.85, 22.95, 23.2), 'Hershey', 'Jibacoa – Sta. Cruz del Norte', ['to Sta. Cruz del Norte', 'to Jibacoa']),
         spec('hcrc', 'HCR', 'hcr_t005', (-82.4, -82.25, 23.1, 23.2), 'Hershey', 'Casa Blanca – Cojimar', ['to Cojimar', 'to Casa Blanca'],
              hand={'Cojimar, Cuba': (-82.29787163152567, 23.16772638376112)}, force=[('Casa Blanca (Havana), Cuba', 'Cojimar, Cuba')]),   # the end of Brendan's Cojimar trace
         spec('urhal', 'URH', 'urh_t002al', (-81.7, -81.4, 22.65, 22.85), 'URH', 'Union – Alacranes', ['to Alacranes', 'to Union'],
              hand={'Union, Cuba': (-81.537, 22.798)}),
         spec('gtr2', 'GTR', 'gtr_t002', (-75.3, -75.0, 19.95, 20.3), 'Guantanamo RR', 'Guantanamo – Jamaica – Isabel', ['to Isabel', 'to Guantanamo'],
              force=[('Guantanamo, Cuba', 'Jamaica, Cuba'), ('Jamaica, Cuba', 'Isabel, Cuba')],   # Jamaica's mile is Claude's (not printed): accept the track
              hand={'Isabel, Cuba': (-75.1278334, 20.2095771), 'Jamaica, Cuba': (-75.1437819, 20.191567)}),   # Isabel = Honduras today (Brendan): OSM station Honduras; Jamaica: OSM station node/5301245956 (Brendan)
         spec('gtr', 'GTR', 'gtr_t001', (-75.3, -75.0, 19.85, 20.2), 'Guantanamo RR', 'Guantanamo – Caimanera', ['to Caimanera', 'to Guantanamo']),
         spec('crr', 'CRR', 'crc_t001', (-80.1, -75.6, 19.9, 22.7), 'Cuba RR', 'Santa Clara – Camaguey – Santiago de Cuba', ['to Santiago', 'to Santa Clara']),
         spec('crrt', 'CRR', 'crc_t002', (-80.1, -79.7, 21.7, 22.5), 'Cuba RR', 'Santa Clara – Trinidad – Casilda', ['to Casilda', 'to Santa Clara']),
         spec('crrs', 'CRR', 'crc_t003', (-79.6, -79.2, 21.6, 22.1), 'Cuba RR', 'Zaza del Medio – Sancti Spiritus – Tunas de Zaza', ['to Tunas de Zaza', 'to Zaza del Medio']),
         spec('crrm', 'CRR', 'crc_t004', (-78.0, -76.5, 20.2, 21.5), 'Cuba RR', 'Camaguey – Bayamo – Manzanillo', ['to Bayamo and Manzanillo', 'to Camaguey']),
         spec('crrb', 'CRR', 'crc_t007', (-77.0, -75.7, 20.0, 20.5), 'Cuba RR', 'Bayamo – Palma Soriano – San Luis', ['to San Luis', 'to Bayamo']),
         spec('crrn', 'CRR', 'crc_t008', (-78.0, -77.2, 21.3, 21.6), 'Cuba RR', 'Camaguey – Nuevitas – Pastelillo', ['to Nuevitas', 'to Camaguey'],
              force=[('Nuevitas, Cuba', 'Pastelillo, Cuba')],
              hand={'Lugareno, Cuba': (-77.4747928, 21.5124706), 'Pastelillo, Cuba': (-77.2224, 21.5397)}),   # Pastelillo: Claude's approximate point at the wharf tracks east of Nuevitas
         spec('crrc', 'CRR', 'crc_t005', (-78.2, -77.6, 20.6, 21.5), 'Cuba RR', 'Camaguey – Santa Cruz del Sur', ['to Santa Cruz', 'to Camaguey']),
         spec('crrp', 'CRR', 'crc_t_ponupo', (-76.0, -75.5, 19.9, 20.3), 'Cuba RR', 'Ponupo – La Maya – Santiago de Cuba', ['to Santiago', 'to Ponupo'],
              force=[('La Maya, Cuba', 'Cristo, Cuba')],
              hand={'La Maya, Cuba': (-75.6475838, 20.1684214),   # OSM station La Maya, where Brendan's pieces meet
                    'Ponupo, Cuba': (-75.62757048624137, 20.15643194565814)}),   # Ponupo at the end of Brendan's trace (the Ponupo mine)
         spec('crrh', 'CRR', 'crc_t009', (-78.0, -76.0, 20.6, 21.5), 'Cuba RR', 'Camaguey – Cacocum – Holguin', ['to Holguin', 'to Camaguey']),
         spec('crrl', 'CRR', 'crc_t010', (-76.5, -75.6, 19.9, 21.0), 'Cuba RR', 'Holguin – Alto Cedro – San Luis – Santiago de Cuba', ['to Santiago', 'to Holguin']),
         spec('crra', 'CRR', 'crc_t011', (-76.1, -75.6, 20.4, 20.9), 'Cuba RR', 'Alto Cedro – Antilla', ['to Antilla', 'to Alto Cedro'], force=[('Alto Cedro, Cuba', 'Antilla, Cuba')]),
         spec('cnrc', 'CNR', 'cnr_t005', (-78.5, -78.2, 21.8, 22.2), 'Cuba Northern', 'Velasco – Cunagua', ['to Cunagua', 'to Velasco'], force=[('Velasco, Cuba', 'Cunagua, Cuba')]),
         spec('cnrm', 'CNR', 'cnr_t001', (-80.1, -77.0, 21.3, 22.7), 'Cuba Northern', 'Santa Clara – Moron – Puerto Tarafa', ['to Puerto Tarafa', 'to Santa Clara']),
         spec('cnrj', 'CNR', 'cnr_t002', (-79.0, -78.4, 21.5, 22.2), 'Cuba Northern', 'Moron – Ciego de Avila – Jucaro', ['to Jucaro', 'to Moron']),
         spec('cnrf', 'CNR', 'cnr_t003', (-78.5, -78.0, 21.4, 21.9), 'Cuba Northern', 'Woodin – Florida', ['to Florida', 'to Woodin']),
         spec('cnrs', 'CNR', 'cnr_t004', (-78.9, -78.4, 21.9, 22.3), 'Cuba Northern', 'Moron – San Fernando', ['to San Fernando', 'to Moron']),
         spec('gwb', 'GW', 'gw_t002', (-75.25, -75.0, 19.9, 20.2), 'G&W', 'Guantanamo – Boqueron', ['to Boqueron', 'to Guantanamo'])]
if __name__ == '__main__':
    if os.environ.get('CU_DRY'):
        for S in SPECS:
            if os.environ['CU_DRY'] in ('1', S['key']): rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp)); keys = {S['key'] for S in SPECS}
        vd['lines'] = [L for L in vd['lines'] if L['key'] not in keys]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for ag, (full, url) in AG.items():
                if not any(r[0] == ag for r in rows): csv.writer(fh).writerow([ag, full, url, 'America/Havana', 'en', ''])
