"""Where trains that run off the map really start and end (Brendan, 8 October 2026, from the 1948 timetables). Nothing is added to the
timetable: the trip keeps its calls on the map, and gains 'from' / 'to' (the real ends beyond the map), which the page shows when the train is
selected ("Vancouver to Montreal", then "on this map: Vancouver – Wainwright"). In the GTFS feed the trip_headsign becomes the real destination.
Applied by build.py when the page and feed are put together (finish)."""
import csv, io

BEYOND = set()      # chains whose end is a railway not on the map yet: the end in REAL is kept
# trip id -> (real origin or None, real destination or None); None = the end on the map is the real one
REAL = {
    'SOU-23-050': (None, 'Jacksonville'), 'SOU-24-050': ('Jacksonville', None),      # with 7 and 8 between Jesup and Jacksonville, one train (V541)
    'CN-1': ('Montreal', None), 'CN-2': (None, 'Montreal'),
    'CN-3': ('Toronto', None), 'CN-4': (None, 'Toronto'),
    'CN-5': ('Winnipeg', None), 'CN-6': (None, 'Winnipeg'),
    'CN-9': ('Winnipeg', None), 'CN-10': (None, 'Winnipeg'),
    'CN-11': ('Winnipeg', None), 'CN-12': (None, 'Winnipeg'),
    'CN-M267': ('Loverna', None), 'CN-M268': (None, 'Loverna'),
    'CP-1': ('Montreal', None), 'CP-2': (None, 'Montreal'), 'CP-2E': ('Vancouver', 'Montreal'),
    'CP-3': ('Toronto', None), 'CP-4': (None, 'Toronto'),
    'CP-7': ('Montreal', None), 'CP-8': (None, 'Montreal'),
    'CP-13': ('Chicago', None), 'CP-14': (None, 'Chicago'),
    'CP-51': ('Winnipeg', None), 'CP-52': (None, 'Winnipeg'),
    'CP-M419': ('Wilkie', None), 'CP-M420': (None, 'Wilkie'),
    'CP-M481': ('Macklin', None), 'CP-M480': (None, 'Macklin'),
    'CP-M617': ('Kerrobert', None), 'CP-M618': (None, 'Kerrobert'),
    'CP-M643': ('Shaunavon', None), 'CP-M644': (None, 'Shaunavon'),
    # Washington (Brendan, 9 October 2026). Odd numbers come from the far end, even numbers go to it.
    **{f'{p}-{n}{sfx}': (('Chicago', None) if int(n) % 2 else (None, 'Chicago'))
       for p, ns, sfxs in (('NP', ('1', '2', '3', '4'), ('', '-TAC')), ('GN', ('1', '2', '3', '4'), ('', '-GN')), ('MILW', ('15', '16', '17', '18'), ('', '-TAC')),
                           ('UP', ('17', '18', '105', '106', '11', '12'), ('',)))
       for n in ns for sfx in sfxs if (p, sfx) != ('NP', '-TAC') or n in '12'},       # the Tacoma sections of 3 and 4 are unnumbered trains (V497)
    'GN-27': ('St. Paul', None), 'GN-28': (None, 'St. Paul'),
    'NP-311': (None, 'Lewiston'), 'NP-313': (None, 'Lewiston'), 'NP-312': ('Lewiston', None), 'NP-314': ('Lewiston', None),
    'UP-67': (None, 'Wallace'), 'UP-68': ('Wallace', None),
    'CPRR-74': (None, 'Lewiston'), 'CPRR-73': ('Lewiston', None),
}
# train names the trips carry beyond those in the tables (Brendan: CN 3 and 4 are also the Continental Limited)
NAMES = {'CN-3': 'The Continental Limited', 'CN-4': 'The Continental Limited',
         # Brendan, 9 October 2026: NP 1 and 2 are always the North Coast Limited; 3 and 4 at this time "The Alaskan" (and their Tacoma sections)
         **{f'NP-{n}{sfx}': nm for n, nm in (('1', 'The North Coast Limited'), ('2', 'The North Coast Limited'), ('3', 'The Alaskan'), ('4', 'The Alaskan'))
            for sfx in ('', '-TAC') if not sfx or n in '12'}}

def apply(viz, gt):
    seen = set()
    for L in viz.get('lines', []):
        for t in L.get('trips', []):
            if t['id'] in REAL:
                o, d = REAL[t['id']]; seen.add(t['id'])
                if o: t['from'] = o
                if d: t['to'] = d
            if t['id'] in NAMES and not t.get('name'): t['name'] = NAMES[t['id']]
    _auto_chain(viz, gt)
    # Through trains in pieces (Brendan, 15 October 2026): a train shown as two or more trips, one ending where the next of the same number
    # begins (the Saskatchewan and Alberta parts at the boundary; CP No. 2 lying over at Calgary as 2E): the pieces are linked ('next' /
    # 'prev', which the page shows and follows as one train) and each takes the real ends of the whole run, and its name.
    import re as _re
    first = lambda L, t: L['stations'][t['stops'][0][0]]
    last = lambda L, t: L['stations'][t['stops'][-1][0]]
    groups = {}
    for L in viz.get('lines', []):
        if L.get('water'): continue
        for t in L.get('trips', []):
            k = _re.sub(r'(\d)E$', r'\1', _re.sub(r'(-SK[A-Z0-9]+)+$', '', t['id']))
            groups.setdefault(k, []).append((L, t))
    extra = {}
    for k, ps in groups.items():
        if len(ps) < 2: continue
        for XL, x in ps:
            for YL, y in ps:
                if x is y or x.get('next') or y.get('prev') or last(XL, x)['gid'] != first(YL, y)['gid']: continue
                if (y['stops'][0][2] - x['stops'][-1][1]) % 86400 > 20 * 3600: continue        # it must leave within the day (2E: next morning)
                x['next'], y['prev'] = y['id'], x['id']
        byid = {t['id']: (L, t) for L, t in ps}
        for L, t in ps:
            if not (t.get('next') or t.get('prev')): continue
            h = (L, t)
            while h[1].get('prev') in byid and h[1]['prev'] != t['id']: h = byid[h[1]['prev']]
            e = (L, t)
            while e[1].get('next') in byid and e[1]['next'] != t['id']: e = byid[e[1]['next']]
            F = h[1].get('from') or first(*h)['name']; T = e[1].get('to') or last(*e)['name']
            extra[t['id']] = (F, T)
            nm = next((q.get('name') or NAMES.get(q['id']) for _, q in ps if q.get('name') or NAMES.get(q['id'])), None)
            if nm and not t.get('name'): t['name'] = nm
        for L, t in ps:
            if t['id'] in extra: t['from'], t['to'] = extra[t['id']]
    _spread(viz, extra)
    if 'trips.txt' in gt:
        rows = list(csv.reader(io.StringIO(''.join(gt['trips.txt']))))
        h = rows[0]; it, ih, isn = h.index('trip_id'), h.index('trip_headsign'), h.index('trip_short_name') if 'trip_short_name' in h else None
        for r in rows[1:]:
            if r[it] in REAL and REAL[r[it]][1]: r[ih] = REAL[r[it]][1]
            if r[it] in extra and extra[r[it]][1]: r[ih] = extra[r[it]][1]
            if isn is not None and r[it] in NAMES and NAMES[r[it]] not in r[isn]: r[isn] = (r[isn] + ' ' + NAMES[r[it]]).strip()
        out = io.StringIO(); csv.writer(out, lineterminator='\r\n' if gt['trips.txt'][0].endswith('\r\n') else '\n').writerows(rows)
        gt['trips.txt'] = out.getvalue().splitlines(keepends=True)
    return sorted(set(REAL) - seen)


# Through trains across timetable files (Brendan, 11 November 2026): a piece that ends where another piece of the same number begins is the same
# train, "same-numbered trains at non-major stations are highly unlikely to not be the same train"; at Montreal and Toronto numbers are reused (CN 1 / 2 are
# both The Maritime Express and The Continental Limited at Montreal), so joins there wait for his rulings (HUB_JOINS). Sections: a train keeps its
# number through a split; a section under a new number is a new train from the split (as Amtrak shows the Empire Builder and its Portland section).
# A join needs: the same number (an M prefix ignored), the same stop, the next piece leaving within 3 hours, the days agreeing (allowing for midnight),
# names that do not differ (no name matches any), not a turnaround (back to where the first came from), and one partner only on each side.
HUBS = ('Montreal',)   # Brendan, 11 Nov 2026: Toronto - Montreal the only same-number places; then the Toronto candidates "are all Toronto through trains".
# Montreal stays held: CN 16 Montreal - Portland, Me. is a different train from No. 16 The Maple Leaf (Detroit - Toronto - Montreal).
NO_JOINS = {('TP-32', 'MP-32'),      # one number, two trains at Texarkana (V585)
            ('MP-512-052', 'MP-512'), ('MP-519', 'MP-519-052'),      # the Stockton motor car and the Atchison train: one number, two trains (V582)
            ('MKT-25-012', 'MKT-25-009'), ('MKT-26-009', 'MKT-26-012'), ('MKT-28-009', 'MKT-28-012'),      # the Katy at Parsons (SPLIT_OFF, PUT_ON, V581)
            ('WAB-201', 'PRR-201'),      # its cars go on to the Southland (PUT_ON, V580)
            ('CO-142-043', 'CO-142-054'), ('CO-144', 'CO-144-054'), ('WAB-3', 'WAB-3-T015'), ('WAB-11', 'WAB-11-T018'),      # St. Louis: Detroit's No. 3 and the City of Kansas City, the Banner Blue and the Omaha train: one number, two trains (Claude, 22 Dec 2026)
            ('NH-348', 'NH-348-T012O'), ('NH-351-T012I', 'NH-351')}      # one number, two trains: Table 12 prints New York - Norwalk 'by connecting train' (Claude, 21 Dec 2026)
HUB_JOINS = set()          # (first trip id, next trip id) ruled by Brendan at the hubs
TURN = {('201', '204', 'Plainview'), ('203', '202', 'Plainview')}      # out and back, the car going on beyond
# Trains that change number but run through (Brendan, 20 Nov 2026): CN Table 79 prints each pair in one column, the number changing at Hamilton where the
# subdivision changes direction (Toronto - Hamilton odd south, the Niagara line even south). (first number, next number, station name prefix)
NUM_JOINS = {('1', '23', 'Oelwein'), ('26', '2', 'Oelwein'), ('24', '15', 'Oelwein'), ('16', '25', 'Oelwein'), ('3', '35', 'Oelwein'), ('28', '33', 'Hayfield'), ('22', '31', 'Hayfield'), ('32', '27', 'Hayfield'), ('34', '21', 'Hayfield'),       # the Chicago Great Western: one train with two numbers (Tables 1, 2, 3 and 6)
             *((a, b, p) for a, b in (('21', '201'), ('25', '15'), ('202', '22'), ('16', '26'), ('238', '38')) for p in ('Texarkana', 'Union Station, Texarkana')), *((a, b, 'Longview') for a, b in (('201', '21'), ('22', '202'), ('237', '37'), ('38', '238'))), *((a, b, p) for a, b in (('99', '11'), ('12', '98')) for p in ('Evansville', 'Union Station, Evansville')), ('9', '123', 'Danville'), ('124', '10', 'Danville'), *((a, b, p) for a, b in (('715', '116'), ('103', '716')) for p in ('Alexandria', 'Union Station, Alexandria')),      # the Sunshine Special, the Texan and the Louisiana Limited, Missouri Pacific - Texas & Pacific: the T. & P.'s 'Condensed schedules of thru sleeping car lines', Guide page 759 (V585)
             *((a, b, p) for a, b in (('11', '4'), ('3', '12')) for p in ('Pueblo', 'Union Depot, Pueblo')),      # the Colorado Eagle, Missouri Pacific - Rio Grande (Brendan, 30 Dec 2026)
             *((a, b, p) for a, b in (('5', '105'), ('106', '6'), ('110', '10'), ('19', '119')) for p in ('Kansas City', 'Union Station, Kansas City')), *((a, b, 'Pleasant Hill') for a, b in (('210', '221'), ('212', '231'), ('206', '205'), ('232', '211'))), ('221', '321', 'Carthage'), ('306', '206', 'Carthage'),
             ('231', '232', 'Newport'), ('790', '795', 'Fort Smith'), ('796', '797', 'Fort Smith'),      # the Missouri Pacific's Missouri River Eagle, Missourian, Sunflower and Southern Scenic, and trains that change number (V582)
             *((a, b, p) for a, b in (('105', '8'), ('7', '106')) for p in ('Birmingham', 'Terminal Station, Birmingham')),      # the Kansas City-Florida Special, Frisco - Southern (Brendan, 30 Dec 2026)
             ('27', '7', 'Parsons'), ('8', '28', 'Parsons'), ('4', '24', 'Parsons'),      # the Katy's Bluebonnet (V581)
             *((a, b, p) for a, b in (('3', '403'), ('404', '4')) for p in ('Oklahoma City', 'Union Station, Oklahoma City')), *((a, b, p) for a, b in (('107', '223'),) for p in ('Memphis', 'Central Station, Memphis')), ('223', '207', 'Amory'),      # the Frisco: The Will Rogers' cars for Lawton and Quanah; the Sunnyland's column 107-223, and on to Pensacola (V580)
             *((a, b, p) for p in ('Macon', 'Terminal Station, Macon') for a, b in (('94', '95'), ('32', '33'), ('92', '93'))), *((a, b, p) for p in ('Atlanta', 'Union Station, Atlanta') for a, b in (('33', '32'), ('95', '94'), ('93', '92'))), ('70', '73', 'Gordon'), ('72', '71', 'Gordon'), ('10', '9', 'Americus'), ('7', '1', 'Dothan'), ('4', '8', 'Dothan'),
             *((a, b, 'Albany') for a, b in (('95', '95'), ('94', '94'), ('33', '33'), ('32', '32'), ('93', '17'), ('18', '92'), ('9', '93'), ('90', '10'), ('52', '15'), ('14', '53'))), *((a, b, p) for a, b in (('9', '10'), ('53', '52')) for p in ('Birmingham', 'Terminal Station, Birmingham')),      # the Central of Georgia's Florida trains, renumbered at Macon and Americus, with the Atlantic Coast Line and the Illinois Central (Guide page 666; V578)
             *((a, b, p) for a, b in (('95', '5'), ('93', '3'), ('107', '7'), ('6', '96'), ('8', '108'), ('10', '110'), ('4', '94')) for p in ('Richmond', 'Main Street Station, Richmond')), *((a, b, 'Chattahoochee') for a, b in (('37', '62'), ('39', '60'), ('61', '38'), ('63', '36'))), ('28', '427', 'Plant City'), ('428', '27', 'Plant City'),
             ('26', '257', 'Durant'), ('258', '25', 'Durant'), ('30', '321', 'Valrico'), ('322', '29', 'Valrico'),      # the Seaboard: R. F. & P. numbers, L. & N., Cross Florida and Tampa trains (V574)
             *((a, b, p) for a, b in (('403', '13'), ('14', '404')) for p in ('Minneapolis', 'Milwaukee Station, Minneapolis', 'Milwaukee Road')),      # the Mountaineer, C. & N. W. - Soo Line (V572)
             ('77', '71', 'Crooked River'), ('71', '75', 'Prince Albert'), ('5', '3', 'Jacksonville'), ('4', '6', 'Jacksonville'),      # the Dixie Flagler, City of Miami and South Wind, Coast Line - Florida East Coast (V569)
             *((a, b, 'Guadalajara') for a, b in (('301', '6'), ('9', '94'), ('93', '10'), ('313', '334'))), ('33', '3', 'Tultenango'), ('4', '34', 'Tultenango'), ('202', '204', 'Ixtepec'), ('203', '201', 'Ixtepec'),
             ('273', '504', 'Hipolito'), ('503', '274', 'Hipolito'), ('46', '48', 'Cuernavaca'), ('6', '4', 'Oriental'), ('3', '5', 'Oriental'),      # the National Railways of Mexico's columns 301-6, 33-3, 202-204 ... (V556)
             *((a, b, 'Bowling Green') for a, b in (('3', '103'), ('1', '101'), ('99', '199'), ('198', '98'), ('102', '2'), ('104', '4'))), *((a, b, p) for a, b in (('55', '155'), ('51', '151'), ('152', '52'), ('156', '56')) for p in ('Evansville', 'Union Station, Evansville')),
             *((a, b, p) for a, b in (('11', '5'), ('12', '5'), ('15', '5'), ('6', '11'), ('6', '12'), ('6', '14')) for p in ('Waycross',)), *((a, b, p) for a, b in (('15', '12'), ('11', '16')) for p in ('Montgomery', 'Union Station, Montgomery')),      # the Dixie Flagler, South Wind and City of Miami on the Coast Line (V566)
             ('276', '97', 'Lake Alfred'), ('96', '275', 'Lake Alfred'), ('176', '101', 'Haines City'), ('102', '175', 'Haines City'), ('31', '1', 'Chattahoochee'), ('2', '34', 'Chattahoochee'),
             *((a, b, 'Bruceton') for a, b in (('6', '106'), ('105', '5'))),      # the City of Memphis (V565)
             ('46', '85', 'Anniston'), ('86', '47', 'Anniston'), ('164', '166', 'Shelbyville'), ('M164', 'M166', 'Shelbyville'), ('167', '169', 'Shelbyville'), ('M167', 'M169', 'Shelbyville'),      # the Louisville & Nashville's trains that change number (V562)
             *((a, b, p + c) for a, b, c in (('308', '15', 'Louisville'), ('16', '309', 'Louisville')) for p in ('', 'Union Station, ')), *((a, b, p) for a, b in (('200', '33'), ('32', '201')) for p in ('Cincinnati', 'Union Terminal, Cincinnati')),      # the South Wind and the Southland with the Pennsylvania (V562)
             ('5', '42', 'Burlington'), ('41', '2', 'Burlington'),      # the Burlington's Hannibal train with Nos. 5 and 2 (V550)
             *((a, b, p) for a, b in (('49', '1'), ('53', '3'), ('51', '1'), ('2', '44'), ('4', '54'), ('2', '50')) for p in ('St. Paul', 'Union Depot, St. Paul')),      # the Empire Builder, the Oriental Limited and the North Coast Limited, Burlington - Great Northern / Northern Pacific
             *((a, b, p) for a, b in (('39', '5'), ('6', '40')) for p in ('Denver', 'Union Station, Denver')), ('15', '61', 'Burlington'), ('62', '8', 'Burlington'),      # the Exposition Flyer, Burlington - Rio Grande; the Zephyr Rocket, Burlington - Rock Island
             ('27', '7', 'Texline'), ('21', '1', 'Texline'), ('2', '22', 'Texline'), ('8', '28', 'Texline'),      # Colorado & Southern - Fort Worth & Denver City
             *TURN, ('102', '201', 'Sterley'), ('204', '101', 'Sterley'), ('102', '203', 'Sterley'), ('202', '101', 'Sterley'),      # one motor car, Childress - Sterley - Plainview - Sterley - Lubbock and back (Table 75)
             ('34', '7', 'Viele'), ('8', '31', 'Viele'), ('92', '95', 'De Witt'), ('96', '99', 'De Witt'), ('55', '57', 'Palmer'), ('55', '59', 'Palmer'), ('58', '56', 'Palmer'), ('60', '56', 'Palmer'),
             ('2', '5', 'Mayo Junction'), ('5', '6', 'Mayo'), ('6', '2', 'Mayo Junction'),      # Live Oak, Perry & Gulf: No. 2 to Mayo and back as 5 and 6 (V545)
             *((a, b, 'Cincinnati') for a, b in (('410', '3'), ('4', '437'), ('303', '1'), ('2', '312'), ('406', '27'))),      # the Royal Palm and the Ponce de Leon with the New York Central (Brendan, 27 Dec 2026); the Carolina Special southbound, one name in both tables (V542)
             *((a, b, 'Washington') for a, b in (('149', '37'), ('157', '47'), ('139', '29'), ('38', '118'), ('48', '148'),
                                                      ('127', '107'), ('197', '33'), ('195', '91'), ('113', '57'), ('105', '1'), ('133', '7'), ('141', '75'), ('58', '114'), ('2', '104'), ('78', '122'), ('92', '194'), ('34', '196'), ('8', '106'), ('108', '2d176'), ('76', '110'))),      # the Atlantic Coast Line's and the Seaboard's trains, by the Pennsylvania's Table 20 (V561); Nos. 7 and 77 both meet 133, which goes on as No. 7
                  # the Crescent, the Southerner and the Peach Queen to and from New York, the Pennsylvania's numbers (V541)
             ('27', '28', 'Oakdale'), ('8', '7', 'Atlanta'),      # the Carolina Special's columns 27-28; the Kansas City-Florida Special 8-7, Birmingham - Jacksonville (V541)
             ('15', '115', 'Pueblo'), ('116', '16', 'Pueblo'), ('115', '215', 'Alamosa'), ('216', '116', 'Alamosa'), ('19', '320', 'Grand Junction'), ('319', '20', 'Grand Junction'),      # the Rio Grande's columns 15-115-215, 19-320 (V540)
             ('5', '39', 'Salt Lake City'), ('40', '6', 'Salt Lake City'),      # the Exposition Flyer, Chicago - Oakland Pier: Burlington, Rio Grande, Western Pacific (Brendan, 27 Dec 2026)
             ('561', '62', 'Manly'), ('61', '562', 'Manly'), ('48', '44', 'Union Station, Tucumcari'),      # the Rock Island's Zephyr Rocket, columns 561-62 and 61-562 (V533)
             ('3', '103', 'D. B. Tower'), ('104', '4', 'D. B. Tower'), ('36', '55', 'Hellier'), ('55', '36', 'Marrowbone'), ('114', '123', 'W. Va. No. 2'), ('123', '114', 'Cherokee'), ('141', '113', 'Red Warrior'), ('113', '122', 'Cherokee'), ('122', '113', 'Decota'), ('118', '125', 'Decota'), ('125', '118', 'Cherokee'),
             ('114', '142', 'Kayford'), ('118', '144', 'Kayford'), ('143', '142', 'Jarrolds'), ('145', '144', 'Jarrolds'), ('142', '131', 'Ameagle'), ('144', '133', 'Ameagle'), ('130', '141', 'Ameagle'), ('54', '55', 'West Gilbert'),      # the Chesapeake & Ohio's mine-branch trains, renumbered where they turn (V517)
             *((a, b, 'Youngstown') for a, b in (('21', '623'), ('79', '679'), ('85', '685'), ('87', '687'), ('624', '22'), ('626', '26'), ('686', '86'), ('688', '88'))),
             *((a, b, 'New York Central Sta') for a, b in (('5', '282'), ('33', '284'), ('7', '272'), ('279', '38'), ('251', '10'), ('283', '34'))),      # Buffalo - Pittsburgh by the N.Y.C. and the P. & L. E. (Table 45)      # Cleveland - Pittsburgh by the Erie and the P. & L. E. (V503)
             ('170', '117', 'Matthie'), ('118', '181', 'Matthie'), ('114', '13', 'Cherryvale'), ('13', '14', 'Winfield'), ('14', '113', 'Cherryvale'), ('80', '87', 'Ripley'), ('88', '79', 'Ripley'), ('86', '85', 'Byars'),      # the Santa Fe's columns headed 170-117, 114-13-14, 80-87 ... (V514)
             ('124', '263', 'New Glasgow'),      # C.N. Table 29's column 124-263 (V514)
             ('645', '1', 'Hagerstown'), ('2', '638', 'Hagerstown'),      # Harrisburg - Roanoke by the Pennsylvania and the Norfolk & Western (V509)
             ('3', '9', 'Cumberland'), ('10', '2', 'Cumberland'),      # the Western Maryland's columns 3-9 and 10-2, Baltimore - Elkins (V505)
             ('833', '815', 'Brownsville'),      # the Monongahela's No. 833 on to Pittsburgh as the Pennsylvania's 815 (V496)
             ('158', '70', 'Connellsville'),      # B. & O. Table 8: 158 goes on as 70 to Fairmont (V493)
             ('2193', '193', 'Allentown'), ('194', '2194', 'Allentown'),      # New York - Harrisburg by the Jersey Central and the Reading (V488)
             ('9', '2109', 'Pottsville'), ('114', '14', 'Pottsville'),      # the Reading (V484)
             ('110', '831', 'Taunton'), ('108', '843', 'Taunton'), ('104', '835', 'Taunton'), ('106', '839', 'Taunton'), ('846', '113', 'Taunton'), ('832', '105', 'Taunton'), ('836', '107', 'Taunton'), ('840', '109', 'Taunton'), ('842', '111', 'Taunton'),     # the Cape Codders and the Neptune (Table 38)
             ('384', '64', 'New Haven'), ('52', '62', 'New Haven'), ('48', '58', 'New Haven'), ('124', '81', 'Worcester'), ('126', '83', 'Worcester'), ('88', '125', 'Worcester'),     # (and the State of Maine, New Haven / B&M at Worcester) one train renumbered at New Haven (N.Y.N.H.&H. Table 9: 384-64, 52-62, 48-58)
             ('101', '102', 'Hamilton (James St.)'), ('89', '90', 'Hamilton (James St.)'), ('187', '184', 'Hamilton (James St.)'),
             ('93', '94', 'Hamilton (James St.)'), ('91', '92', 'Hamilton (James St.)'), ('107', '108', 'Hamilton (James St.)'),
             ('59', '16', 'Sacramento'), ('1', '4301', 'Concord, N.H.'), ('4308', '24', 'Concord, N.H.'), ('6056', '26', 'Woodsville'),
             ('14', '4', 'Fort Wayne'), 
             ('586', '585', 'Delaware, N'), *((a, b, 'Mt. Dallas') for a, b in (('2', '776'), ('22', '780'), ('777', '3'), ('779', '23'))),      # Bedford: the Huntingdon & Broad Top's trains under the Pennsylvania's numbers
            
             *((n, n, 'Worcester') for n in ('192', '193', '184', '185', '122', '123')), *((a, b, p) for a, b in (('184', '85'), ('84', '185'), ('84', '123')) for p in ('Portland', 'Union Station, Portland'))}     # Philadelphia - Scranton: the Pennsylvania's Belvidere train is 586 out and 585 on the Lackawanna, and the other way     # SP West Coast: No. 59 Los Angeles - Sacramento, No. 16 on to Portland (Brendan, 3 Dec 2026)
CGF = {'Central of Georgia', 'Atlantic Coast Line'}, {'Central of Georgia', 'Illinois Central'}, {'Central of Georgia', 'Louisville & Nashville'}, {'Central of Georgia', 'Nashville, Chattanooga & St. Louis'}      # NUM_JOINS only
CPF = {'Canadian Pacific', 'Dominion Atlantic', 'Quebec Central'}
SPF = {'Southern Pacific', 'Texas & New Orleans', 'Southern Pacific of Mexico', 'San Diego & Arizona Eastern', 'Northwestern Pacific', 'Inter-California', 'Cotton Belt', 'Nacozari Railroad'}
# the SP family runs through between its labels (Brendan, 15 Dec 2026: the Argonaut and the Sunset Limited through El Paso, T&NO east, SP west)
CBQF = 'Burlington', 'Colorado & Southern', 'Fort Worth & Denver City', 'Great Northern', 'Northern Pacific', 'Rio Grande', 'Rock Island'
# a part of a train that runs on: (the train, the part cut off it) and (the part put on, the train); the train keeps its own way, the part shows the whole journey
SPLIT_OFF = (('MP-7', 'TP-237'), ('TP-15', 'MP-25'), ('TP-16', 'TP-26'), ('TP-4', 'TP-24'), ('TP-8', 'TP-20'), ('SP-44-SPSYS868IDOUGLAS', 'TP-2'), ('SP-2-SPSYS868JLORDSBURG', 'TP-8'), ('DRG-2-RG', 'MP-16'), ('LN-92', 'CEI-92'), ('LN-54', 'CEI-96'), ('LN-52', 'CEI-8'),      # through cars: Guide page 759; the Royal Gorge by its name (V585)
             ('CBQ-51', 'CBQ-47'), ('CGA-10-004', 'CGA-10'), ('CGA-93', 'LN-18'),
             ('PRR-200', 'WAB-44'), ('KCS-15', 'LNA-5'), *((f'MKT-{a}', f'MKT-{b}') for a, b in (('25-012', '25-009'), ('23-012', '3'), ('6', '26-012'), ('5', '25'), ('7', '27'), ('1', '11'))), *((f'SLSF-{a}', f'SLSF-{b}') for a, b in (('111', '103'), ('117', '121'), ('6', '112'), ('3', '303'), ('5', '705'), ('108', '808'), ('106', '806'))))      # the Black Hawk's cars, St. Paul - Minneapolis, off and on the train it makes with the North Coast Limited (columns 47-51 and 48-50, Burlington Table 2; Brendan, 27 Dec 2026)
PUT_ON = (('MP-26', 'TP-16'), ('TP-23', 'TP-15'), ('TP-21', 'TP-11'), ('CEI-93', 'LN-93'), ('CEI-97', 'LN-53'), ('TP-27', 'TP-7'), ('TP-7', 'SP-1-SPSYS867ALORDSBURG'), ('TP-11', 'SP-43-SPSYS867ALORDSBURG'), ('MP-15', 'DRG-1-RG'),
          ('CBQ-48', 'CBQ-50'), ('CGA-9', 'CGA-9-004'), ('LN-17', 'CGA-92'), ('WAB-201', 'PRR-201'), ('LNA-6', 'KCS-16'),
          *((f'MKT-{a}', f'MKT-{b}') for a, b in (('25-012', '5'), ('26-009', '26-012'), ('28-009', '28-012'), ('26', '6'), ('28', '8'), ('12', '2'))),
          *((f'SLSF-{a}', f'SLSF-{b}') for a, b in (('104', '118'), ('124', '118'), ('111', '5'), ('304', '4'), ('704', '4'), ('805', '105'), ('208', '108'))))      # and the Seminole's cars Columbus - Macon - Savannah (V578); the Flamingo joins the Dixie Limited at Atlanta (V579)
CARS = {'TP-20', 'TP-24', 'TP-27', 'TP-237'}
JOINT = ({'Chicago & Eastern Illinois', 'Louisville & Nashville'}, {'Missouri Pacific', 'Texas & Pacific'}, {'Missouri Pacific', 'Rio Grande'}, {'Texas & Pacific', 'Southern Pacific'}, CPF, *CGF, {'Frisco', 'Southern'}, {'Frisco', 'Katy'}, {'Kansas City Southern', 'Louisiana & Arkansas'}, {'Seaboard Air Line', 'Louisville & Nashville'}, {'Chicago & North Western', 'Union Pacific'}, {'Chicago & North Western', 'Canadian Pacific'}, {'Chicago & North Western', 'Soo Line'}, {'Atlantic Coast Line', 'Florida East Coast'}, {'Atlantic Coast Line', 'Louisville & Nashville'}, {'Atlantic Coast Line', 'Nashville, Chattanooga & St. Louis'}, {'Atlantic Coast Line', 'Apalachicola Northern'}, {'Southern', 'West Point Route'}, {'Louisville & Nashville', 'West Point Route'}, {'Louisville & Nashville', 'Nashville, Chattanooga & St. Louis'}, {'Pennsylvania', 'Louisville & Nashville'}, *({CBQF[0], x} for x in CBQF[1:]), {'Colorado & Southern', 'Fort Worth & Denver City'}, {'New York Central', 'Southern'}, {'Southern', 'Norfolk & Western'}, {'Rio Grande', 'Western Pacific'}, {'Rock Island', 'Southern Pacific'}, {'Rock Island', 'Burlington-Rock Island'}, {'Pennsylvania', 'Norfolk & Western'}, {'Pennsylvania', 'Atlantic Coast Line'}, {'Erie', 'Pittsburgh & Lake Erie'}, {'New York Central', 'Pittsburgh & Lake Erie'}, {'Erie', 'Baltimore & Ohio'}, {'Reading', 'Jersey Central'}, {'Pennsylvania', 'Huntingdon & Broad Top Mountain'}, {'Pennsylvania', 'Monongahela Railway'}, {'Atlanta & St. Andrews Bay', 'Central of Georgia'}, {'Union Pacific', 'Southern Pacific'}, {'United Railways of Havana', 'Cuba Railroad'}, SPF, {'New York, New Haven & Hartford', 'Boston & Maine'}, {'Wabash', 'Union Pacific'}, {'Wabash', 'Pennsylvania'}, {'Maine Central', 'Boston & Maine'}, {'Pennsylvania', 'Delaware, Lackawanna & Western'})   # railways whose trains run through each other's pieces (UP - SP at Ogden, Brendan 2 Dec 2026)
GENERIC = {'', 'local', 'mixed', 'motor train', 'train', 'motor', 'mixed train', 'gas-electric car', 'quebec central', 'dominion atlantic'}

def _cal(gt):
    import csv as _csv, io as _io
    days = {}
    if 'calendar.txt' in gt:
        for r in _csv.DictReader(_io.StringIO(''.join(gt['calendar.txt']))):
            days[r['service_id']] = frozenset(i for i, d in enumerate(('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')) if r[d] == '1')
    return days

def _nm(t):
    import re as _re
    n = (t.get('name') or '').strip()
    return '' if n.lower() in GENERIC or n.lower().startswith('canadian ') or n.lower().endswith(' mixed') else _re.sub(r'^the (new (?=empire))?', '', n, flags=_re.I).lower()

def _auto_chain(viz, gt):
    import re as _re
    cal = _cal(gt); ends, starts = {}, {}
    for L in viz.get('lines', []):
        if L.get('water') or L.get('kind') == 'v': continue
        st = L['stations']
        for t in L.get('trips', []):
            if not t.get('stops') or t.get('svc') not in cal: continue
            num = _re.sub(r'^M', '', str(t.get('num') or ''))
            if not _re.match(r'^(2d)?\d+$', num): continue
            a, b = st[t['stops'][0][0]], st[t['stops'][-1][0]]
            p = dict(L=L, t=t, num=num, nm=_nm(t), days=cal[t['svc']], a=a, b=b)
            ends.setdefault(b['gid'], []).append(p); starts.setdefault(a['gid'], []).append(p)
    cand = []
    for g, E in ends.items():
        for x in E:
            for y in starts.get(g, []):
                if x['t'] is y['t'] or (x['num'] != y['num'] and not any(x['num'] == p and y['num'] == q and x['b']['name'].startswith(h) for p, q, h in NUM_JOINS)): continue
                if x['L']['label'] != y['L']['label'] and not any({x['L']['label'], y['L']['label']} <= J for J in JOINT): continue
                if x['L']['label'] != y['L']['label'] and {x['L']['label'], y['L']['label']} == {'Union Pacific', 'Southern Pacific'} and 'Ogden' not in x['b']['name']: continue     # UP - SP only at Ogden (Brendan, 4 Dec 2026: UP No. 19 Spokane - Portland is not the Klamath)
                if {x['L']['label'], y['L']['label']} == {'United Railways of Havana', 'Cuba Railroad'} and not (x['num'] in ('1', '2') and x['b']['name'].startswith('Santa Clara')): continue   # Havana - Santiago de Cuba Nos. 1 / 2 only (Brendan, 6 Dec 2026)
                if {x['L']['label'], y['L']['label']} in CGF and not any(x['num'] == p and y['num'] == q for p, q, _ in NUM_JOINS): continue
                if {x['L']['label'], y['L']['label']} == {'Frisco', 'Southern'} and x['num'] == y['num']: continue       # NUM_JOINS only
                if {x['L']['label'], y['L']['label']} == {'New York Central', 'Southern'} and x['num'] == y['num']: continue       # NUM_JOINS only
                if x['L']['label'] != y['L']['label'] and {x['L']['label'], y['L']['label']} <= set(CBQF) and x['num'] == y['num'] and not x['b']['name'].startswith('Wendover'): continue       # the Burlington with its neighbours: NUM_JOINS only, but Nos. 29 and 30 at Wendover
                if {x['L']['label'], y['L']['label']} == {'Pennsylvania', 'Louisville & Nashville'} and x['num'] == y['num']: continue       # NUM_JOINS only
                if {x['L']['label'], y['L']['label']} == {'Wabash', 'Union Pacific'} and not (x['num'] in ('9', '10') and 'Kansas City' in x['b']['name']): continue       # the City of St. Louis runs through
                if {x['L']['label'], y['L']['label']} == {'Maine Central', 'Boston & Maine'} and x['num'] == y['num']: continue       # only the Bar Harbor Express and the Down Easter (NUM_JOINS); handoffs.py joins the others
                if {x['L']['label'], y['L']['label']} == {'New York, New Haven & Hartford', 'Boston & Maine'} and x['num'] == y['num'] and not any(x['num'] == p == q for p, q, _ in NUM_JOINS): continue       # only the State of Maine's pairs (NUM_JOINS)
                if x['nm'] and y['nm'] and x['nm'] != y['nm'] and not (x['num'] == y['num'] == '23' and x['L']['label'] == 'Katy') and {x['L']['label'], y['L']['label']} not in CGF and not (x['nm'].startswith('southland') and y['nm'].startswith('southland')) and not (x['nm'] + ' and ').startswith(y['nm'] + ' and ') and not (y['nm'] + ' and ').startswith(x['nm'] + ' and '): continue
                if x['L']['label'] == y['L']['label'] == 'Live Oak, Perry & Gulf' and x['num'] == y['num']: continue       # No. 2 by way of Mayo (NUM_JOINS)
                if y['b']['gid'] == x['a']['gid'] and x['L']['label'] != 'Live Oak, Perry & Gulf' and not any((x['num'], y['num']) == q[:2] for q in TURN): continue                                    # a turnaround
                ta, td = x['t']['stops'][-1][1], y['t']['stops'][0][2]; gap = (td - ta) % 86400
                if gap > (4 if x['num'] != y['num'] and x['num'] in ('303', '46') else 6 if (x['num'], y['num']) == ('39', '5') else 4 if (x['num'], y['num']) == ('71', '75') else 3) * 3600: continue       # the Exposition Flyer's cars stand in Denver from 8.20 a.m. to 2 p.m.;       # the Ponce de Leon stands 3 1/2 hours at Cincinnati
                sh = ((ta + gap) // 86400) - (td // 86400)
                xd = frozenset((d + sh) % 7 for d in x['days'])
                if not (xd <= y['days'] or y['days'] <= xd): continue                          # the days agree, or one piece runs on some of the other's
                if (x['t']['id'], y['t']['id']) in NO_JOINS: continue
                x['xd'] = xd
                hub = any(x['b']['name'].startswith(h) for h in HUBS)
                if hub and (x['t']['id'], y['t']['id']) not in HUB_JOINS: continue
                cand.append((x, y))
    # One partner on each side, or several whose days do not overlap (Brendan, 11 Nov 2026, CP 39 / 41 / 42 at Sherbrooke: the daily train from
    # Montreal is No. 42 to Saint John six days a week and No. 42s to Brownville Jct. on Saturday). Each piece follows on to its partner ('next');
    # a piece with several before it points back ('prev') to the one running on most days.
    byx, byy = {}, {}
    for x, y in cand: byx.setdefault(id(x['t']), []).append((x, y)); byy.setdefault(id(y['t']), []).append((x, y))
    def disjoint(ds):
        seen = set()
        for d in ds:
            if seen & d: return False
            seen |= d
        return True
    n = 0
    import re as _re2
    plain = lambda t: bool(_re2.match(r'^[A-Z]+-M?\d+$', t['id']))
    def main_only(L, side):                                              # a split where both sections keep the number (the Empire Builder's Seattle and
        ps = [pq for pq in L if plain(pq[side]['t'])]                    # Portland sections at Spokane): the one under the plain number is the train
        return ps if len(ps) == 1 else L
    for k in byx: byx[k] = main_only(byx[k], 1)
    for k in byy: byy[k] = main_only(byy[k], 0)
    cand = [(x, y) for x, y in cand if any(q is y for _, q in byx[id(x['t'])]) and any(p is x for p, _ in byy[id(y['t'])])]
    for x, y in cand:
        if not disjoint([q['days'] for _, q in byx[id(x['t'])]]) or not disjoint([p['xd'] for p, _ in byy[id(y['t'])]]): continue
        if len(byx[id(x['t'])]) > 1 and len(byy[id(y['t'])]) > 1: continue
        best = max(byy[id(y['t'])], key=lambda pq: len(pq[0]['xd']))[0]
        if best is x and not y['t'].get('prev'): y['t']['prev'] = x['t']['id']       # a later piece on some days only (42s Saturday) still points back
        if x['t'].get('next') and x['t']['next'] != y['t']['id']: continue
        if not x['t'].get('next'): x['t']['next'] = y['t']['id']; n += 1
    print(f'  real_ends: {n} through-train joins across pieces (same number, not at a hub)')

def _spread(viz, extra):
    """Every linked chain: each piece takes the ends of the whole run and its name. The ends are the chain's own first and last stations; a 'from' /
    'to' set earlier (REAL, or by a file) is kept only where the chain runs off the map at an International Boundary (Brendan, 11 Nov 2026: the
    old Prairie guesses, CP 4 'to Montreal' and CP 8 'to Toronto', had them the wrong way round once the pieces were joined)."""
    byid = {t['id']: (L, t) for L in viz.get('lines', []) for t in L.get('trips', [])}
    for a, b in SPLIT_OFF:
        if a in byid and b in byid: byid[b][1]['prev'] = a
    for a, b in PUT_ON:
        if a in byid and b in byid: byid[a][1]['next'] = b
    first = lambda L, t: L['stations'][t['stops'][0][0]]['name']
    last = lambda L, t: L['stations'][t['stops'][-1][0]]['name']
    done = set()
    branch = lambda t: t['id'] in {a for a, _ in PUT_ON} or t.get('prev') in byid and byid[t['prev']][1].get('next') != t['id']      # a some-days piece off a train that runs on (42s Saturday)
    main = {a for a, _ in SPLIT_OFF} | {b for _, b in PUT_ON}
    done |= {i for i in main if i in byid and not byid[i][1].get('next') and not byid[i][1].get('prev')}      # a train that only gives off or takes on cars keeps its own ends (V580)
    putters = {a for a, _ in PUT_ON}
    for L, t in sorted(byid.values(), key=lambda Lt: 2 * branch(Lt[1]) - (branch(Lt[1]) and Lt[1]['id'] in putters and Lt[1]['id'] in main)):
        if not (t.get('next') or t.get('prev')) or t['id'] in done: continue
        chain = [(L, t)]; seen = {t['id']}
        while chain[0][1].get('prev') in byid and chain[0][1]['prev'] not in seen: chain.insert(0, byid[chain[0][1]['prev']]); seen.add(chain[0][1]['id'])
        while chain[-1][1].get('next') in byid and chain[-1][1]['next'] not in seen: chain.append(byid[chain[-1][1]['next']]); seen.add(chain[-1][1]['id'])
        f0, l0 = first(*chain[0]), last(*chain[-1])
        import re as _re
        def _past(n): m = _re.search(r'to ([^)]+)\)$', n); return m.group(1) if m else n      # 'International Boundary (..., to Port Huron, Mich.)'
        F = (chain[0][1].get('from') or _past(f0)) if f0.startswith('International Boundary') or chain[0][1]['id'] in BEYOND else f0
        T = (chain[-1][1].get('to') or _past(l0)) if l0.startswith('International Boundary') or chain[-1][1]['id'] in BEYOND else l0
        nm = next((q.get('name') for _, q in chain if _nm(q)), None)
        for QL, q in chain:
            if q['id'] in done: continue                                                         # the main train keeps its own ends
            done.add(q['id']); extra[q['id']] = (F, T); q['from'], q['to'] = F, T
            if nm and q['id'] in CARS and not _nm(q): continue                                     # cars of a named train under a number of their own
            if nm and not _nm(q) and not str(q.get('num', '')).startswith('M'): q['name'] = nm   # a mixed piece keeps its own (B&A: The Potatoland Special only to Van Buren; Brendan, 6 Dec 2026)
