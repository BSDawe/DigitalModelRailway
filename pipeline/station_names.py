"""Station names by zoom, and who owns a station (Brendan, 22 Nov 2026). Applied at assembly, after names.py.

Every station gets three names:
  city   the place, shown on the map when zoomed out (one label per city): "Montreal", "Toronto", "Vancouver".
  zname  the station, shown on the map when zoomed in: a station with a 1948 name is that name ("Windsor Station", "Union Station", "Grand Central Terminal",
         "North Western Terminal"; a street name alone: "Park Avenue", "125th Street", "James Street Station"); a station with no particular name in a place with more than one
         station is "Town (RR)" ("Vancouver (CPR)", "Vancouver (CN)", "Alliston (CN)"); a place with one station keeps its own name.
  name   the full name for panels, boards, search and the GTFS feed: zname, with ", city" added when zname does not already say where it is ("Union Station, Toronto").
Names that are places in their own right (West Toronto, Montreal Nord, Montreal West, North Edmonton) stay as they are. Alternative names in brackets
(St. Annes (Ste. Anne de Bellevue)), ferry slips, steamer landings and the interurban stop numbers are not station designators and are left alone.

Owner: the railway whose track is under the station (Brendan: "assume that the line under the station is the owner"; New York Penn Station: PRR). Joint terminal
companies' track (own 'union') gives the union-station owner; who actually owned each union station is still to check (TODO). 'served' lists the railways whose trains
call. No colour on main-line station markers (Brendan, 22 Nov 2026).

CPR (Brendan, 22 Nov 2026): the period abbreviation for the Canadian Pacific is CPR, everywhere the railway is abbreviated; CN stays CN."""
import math, re
from collections import Counter, defaultdict

STN_NAME = re.compile(r'^(?!(Lower|Upper) Station$).+ (Station|Terminal|Depot)$')
def INNER(n):
    m = re.search(r'\((.*)\)', tagless(n)); return m.group(1) if m else ''
# 1948 names of named stations (gid -> (zoomed-in name, city)); Brendan's list of 22 Nov 2026 and the terminals already on the map
NAMED = {
    'BO_NEW_CASTLE_PA': ('New Castle Junction', 'New Castle'), 'IC_LOUISVILLE_KY': ('Central Station', 'Louisville'), 'PRR_AKRON_OH': ('Union Depot', 'Akron'), 'NYC_PITTSBURGH_PA': ('P. & L. E. Station', 'Pittsburgh'), 'BO_PITTSBURGH_B_O_STATION_PA': ('B. & O. Station', 'Pittsburgh'),
    'SP_AUBURN_CA': ('Auburn', 'Auburn'), 'SP_AUBURN_NEVADA_STREET_CA': ('Nevada Street', 'Auburn'),   # Auburn, Calif.: westbound on the original line, eastbound on the Harriman line (1 Jan 2027)
    'PORT_NORFOLK_COMMERCIAL_PLACE': ('Commercial Place', 'Norfolk'),
    'PORT_NORFOLK_C_O_PIER': ('Brooke Avenue', 'Norfolk'),   # the C. & O.'s and the Pennsylvania's joint landing (2 Jan 2027)
    'CNJ_COMMUNIPAW_NJ': ('Communipaw', 'Communipaw'),   # the Jersey Central's terminal (customary names: Brendan, 21 Dec 2026)
    'CNJ_NEWARK_BROAD_STREET_NJ': ('Broad Street', 'Newark'), 'CNJ_NEWARK_FERRY_STREET_NJ': ('Ferry Street', 'Newark'), 'CNJ_NEWARK_EAST_FERRY_STREET_NJ': ('East Ferry Street', 'Newark'),
    'RDG_READING_PA': ('Outer Station', 'Reading'),   # beside the Franklin Street station and the P.R.R.'s at Front and Penn Streets
    'RDG_PHILADELPHIA_READING_TERMINAL_PA': ('Reading Terminal', 'Philadelphia'), 'RDG_PHILADELPHIA_24TH_AND_CHESTNUT_STREETS_PA': ('24th and Chestnut Streets', 'Philadelphia'),   # the B. & O.'s
    'NYC_ENGLEWOOD_ILL': ('Englewood Union Station', 'Englewood'),   # the Pennsylvania, New York Central, Rock Island and Nickel Plate together (Brendan, 22 Dec 2026)
    'ICS_CHICAGO_87TH_STREET_SOUTH_CHICAGO': ('87th Street', 'South Chicago'), 'ICS_CHICAGO_91ST_STREET_SOUTH_CHICAGO': ('91st Street', 'South Chicago'),   # Brendan, 18 Dec 2026
    'GBW_WINONA_MN': ('Winona (GB&W)', 'Winona'),   # joint with the Burlington (Brendan, 22 Dec 2026)
    'NYC_TOLEDO_OHIO': ('Union Station', 'Toledo'), 'ANN_TOLEDO_OH': ('Cherry Street Station', 'Toledo'),   # Brendan, 22 Dec 2026
    'UP_KANSAS_CITY_KS': ('Kansas City, Kansas', 'Kansas City, Kansas'),   # its own row in U.P. Table 6, across the state line from Union Station
    'WAB_DETROIT_MI': ('Fort Street Union Depot', 'Detroit'),   # owned by the C&O and the Wabash, used by the Pennsylvania too (Brendan, 22 Dec 2026)
    'ATSF_HOUSTON_TX': ('Union Station', 'Houston'), 'ATSF_ST_JOSEPH_MO': ('Union Depot', 'St. Joseph'), 'ATSF_ATCHISON_U_D_KS': ('Union Depot', 'Atchison'), 'ATSF_JOLIET_IL': ('Union Station', 'Joliet'),
    'NYC_NEW_YORK_CENTRAL_STA_OHIO': ('New York Central Station', 'Youngstown'), 'NYC_YOUNGSTOWN_OHIO': ('Commerce Street', 'Youngstown'), 'NYC_MARION_OHIO': ('Union Station', 'Marion'), 'BO_CLEVELAND_ERIE_STATION_OH': ('Erie Station', 'Cleveland'), 'BO_CLEVELAND_93D_STREET_OH': ('East 93rd Street', 'Cleveland'), 'ERIE_55TH_STREET_CLEVELAND_OH': ('East 55th Street', 'Cleveland'),   # the Erie (Brendan, 24 Dec 2026)
    'ERIE_JERSEY_CITY_N_J': ('Pavonia Terminal', 'Pavonia Terminal'),   # the Erie's Jersey City terminal. The Jersey terminals go by their customary names, at every zoom, not "Jersey City" as the timetables print (Brendan, 21 Dec 2026): Pavonia, Exchange Place, Communipaw ...
    # North Shore Line (25 Nov 2026)
    'CNSM_ROOSEVELT': ('Roosevelt Road', 'Chicago'),
    'CNSM_ADAMS_WABASH': ('Adams & Wabash', 'Chicago'),
    'CNSM_MADISON_WABASH': ('Madison & Wabash', 'Chicago'),
    'CNSM_RANDOLPH_WABASH': ('Randolph & Wabash', 'Chicago'),
    'CNSM_CLARK_LAKE': ('Clark & Lake', 'Chicago'),
    'CNSM_MERCHANDISE_MART': ('Merchandise Mart', 'Chicago'),
    'CNSM_GRAND': ('Grand Avenue', 'Chicago'),
    'CNSM_CHICAGO_AVE': ('Chicago Avenue', 'Chicago'),
    'CNSM_BELMONT': ('Belmont Avenue', 'Chicago'),
    'CNSM_WILSON': ('Wilson Avenue', 'Chicago'),
    'CNSM_HOWARD': ('Howard Street', 'Chicago'),
    'CNSM_RANDOLPH_WELLS': ('Randolph & Wells', 'Chicago'),
    'CNSM_MADISON_WELLS': ('Madison & Wells', 'Chicago'),
    'CNSM_QUINCY_WELLS': ('Quincy & Wells', 'Chicago'),
    'CNSM_LASALLE_VB': ('LaSalle & Van Buren', 'Chicago'),
    'CNSM_DEARBORN_STATE_VB': ('Dearborn-State-Van Buren', 'Chicago'),
    'CNSM_MKE_HARRISON': ('Harrison Street', 'Milwaukee'),
    'CNSM_MKE_MITCHELL': ('Mitchell Street', 'Milwaukee'),
    'CNSM_MKE_GREENFIELD': ('Greenfield Avenue', 'Milwaukee'),
    'CNSM_MKE_NATIONAL': ('National Avenue', 'Milwaukee'),
    'CNSM_MILWAUKEE': ('6th & Michigan', 'Milwaukee'),
    'CNSM_DEMPSTER': ('Dempster Street', 'Skokie'),
    'CNSM_SCRANTON_AVE': ('Scranton Avenue', 'Lake Bluff'),
    'CNSM_DOWNEYS_WEST': ("Downey's (West)", 'Great Lakes'),
    'CNSM_EDISON_COURT': ('Edison Court', 'Waukegan'),
    'BNA_BALTIMORE_CAMDEN': ('Camden Station', 'Baltimore'), 'BNA_ANNAPOLIS': ('Bladen Street', 'Annapolis'),   # Baltimore & Annapolis ends (Brendan, 25 Nov 2026)
    'CN_PORTLAND_ME': ('Portland (Grand Trunk)', 'Portland'),   # Brendan, 23 Nov 2026
    'MEC_PORTLAND_UNION_ME': ('Union Station', 'Portland'),   # Portland, Maine (Brendan's point; V213)
    'NYC_UTICA_N_Y': ('Union Station', 'Utica'),   # N.Y.C., tenants D.L.&W. and N.Y.O.&W. (Brendan, 22 Nov 2026)
    'NYC_CHICAGO_CENTRAL_ILL': ('Central Station', 'Chicago'), 'NYC_CHICAGO_LA_SALLE_STREET_ILL': ('La Salle Street Station', 'Chicago'),   # V210 (Brendan, 22 Nov 2026)
    'IT_ST_LOUIS_MO': ('Midwest Terminal', 'St. Louis'),   # Illinois Terminal (Brendan, 29 Nov 2026)
    'NYC_DETROIT_MICH': ('Michigan Central Station', 'Detroit'), 'NYC_BUFFALO_CENTRAL_TERMINAL_N_Y': ('Central Terminal', 'Buffalo'), 'NYC_BUFFALO_TERRACE_STA_N_Y': ('Terrace Station', 'Buffalo'),
    'CP_MONTREAL_WINDSOR': ('Windsor Station', 'Montreal'), 'CN_MONTREAL_CENTRAL': ('Central Station', 'Montreal'),
    'CN_MONTREAL_BONAVENTURE': ('Bonaventure Station', 'Montreal'),
    'CP_MONTREAL_PLACE_VIGER': ('Place Viger Station', 'Montreal'), 'CP_MONTREAL_PARK_AVENUE': ('Park Avenue', 'Montreal'),
    'MSC_MONTREAL': ('Montreal (M&SC)', 'Montreal'),
    'BUTTE_UNION_MT': ('Union Depot', 'Butte'), 'GN_CHICAGO_IL': ('Union Station', 'Chicago'), 'GN_SUPERIOR_WI': ('Union Station', 'Superior'), 'GN_SIOUX_CITY_IA': ('Union Depot', 'Sioux City'),
    'MILW_KANSAS_CITY_MO': ('Union Station', 'Kansas City'), 'CP_CHAMPION_MICH': ('Union Depot', 'Champion'), 'MILW_OMAHA_NE': ('Union Station', 'Omaha'), 'MILW_DES_MOINES_IA': ('Union Station', 'Des Moines'),   # V273 (Brendan, 30 Nov 2026)   # V233 (Brendan, 27 Nov 2026)
    'TORONTO_UNION': ('Union Station', 'Toronto'), 'OTTAWA_UNION': ('Union Station', 'Ottawa'), 'CN_OTTAWA_BANK_STREET': ('Bank Street', 'Ottawa'),
    'NYC_OTTAWA_N_Y_C': ('Ottawa (NYC)', 'Ottawa'),
    'CN_QUEBEC_PALAIS': ('Palais Station', 'Quebec'), 'QRL_QUEBEC_ST_PAUL_STREET': ('St. Paul Street', 'Quebec'),
    'CN_NEW_YORK_GRAND_CENTRAL_N_Y': ('Grand Central Terminal', 'New York'), 'CN_NEW_YORK_PENNSYLVANIA_N_Y': ('Pennsylvania Station', 'New York'),
    'DH_NEW_YORK_125TH_STREET_N_Y': ('125th Street', 'New York'),
    'CN_CHICAGO_DEARBORN_ILL': ('Dearborn Station', 'Chicago'), 'CP_CHICAGO_GRAND_CENTRAL_ILL': ('Grand Central Station', 'Chicago'),
    'CP_CHICAGO': ('North Western Terminal', 'Chicago'),
    'CN_WASHINGTON_UNION_D_C': ('Union Station', 'Washington'), 'CP_BOSTON_NORTH': ('North Station', 'Boston'),
    'CN_DETROIT_BRUSH_STREET': ('Brush Street', 'Detroit'),
    'GN_SEATTLE': ('King Street Station', 'Seattle'), 'WA_SEATTLE_UNION_STATION': ('Union Station', 'Seattle'),
    'WA_SPOKANE_UNION_STATION': ('Union Station', 'Spokane'), 'WA_TACOMA_UNION_STATION': ('Union Station', 'Tacoma'),
    'WA_TACOMA_MILW_STATION': ('Tacoma (CMSt.P&P)', 'Tacoma'),
    'MILW_BUTTE_MT': ('Butte (CMSt.P&P)', 'Butte'),   # Milwaukee depot, also the BA&P's (Brendan, 30 Nov 2026); the BA&P table prints "Butte (Union Depot)"
    'CN_WINNIPEG': ('Union Station', 'Winnipeg'),
    'CN_DULUTH': ('Union Depot', 'Duluth'), 'CP_DULUTH_MINN': ('Duluth (Soo Line)', 'Duluth'),
    'CP_ST_PAUL': ('Union Depot', 'St. Paul'),
    'CP_MINNEAPOLIS': ('Minneapolis (CMSt.P&P)', 'Minneapolis'), 'GN_MINNEAPOLIS': ('Great Northern Station', 'Minneapolis'),
    'DH_TROY_N_Y': ('Union Station', 'Troy'), 'DH_ALBANY_N_Y': ('Union Station', 'Albany'),
    'CN_BUFFALO_LEHIGH_VALLEY_N_Y': ('Buffalo (LV)', 'Buffalo'),
    'CN_NIAGARA_FALLS': ('Niagara Falls, ON (CN)', 'Niagara Falls, ON'), 'NYC_NIAGARA_FALLS': ('Niagara Falls, ON (NYC)', 'Niagara Falls, ON'),
    'CN_NIAGARA_FALLS_N_Y': ('Niagara Falls, NY', 'Niagara Falls, NY'),
    'CN_HAMILTON_JAMES_ST': ('James Street Station', 'Hamilton'),
    'CP_FREDERICTON': ('Union Station', 'Fredericton'),
    'CN_SAINT_JOHN': ('Union Station', 'Saint John'),                 # CN and CPR (Brendan, 22 Nov 2026)
    'S00': ('Carrall Street', 'Vancouver'),
    # Union Pacific union stations (Brendan, 2 Dec 2026)
    'PORTLAND_UNION_STATION': ('Union Station', 'Portland'), 'UP_OGDEN_UT': ('Union Station', 'Ogden'), 'UP_DENVER_CO': ('Union Station', 'Denver'), 'UP_LOS_ANGELES_CA': ('Union Station', 'Los Angeles'), 'SP_NEW_ORLEANS_UNION_STATION_LA': ('Union Station', 'New Orleans'), 'SP_FORT_WORTH_UNION_STATION_TX': ('Union Station', 'Fort Worth'), 'SP_TUCUMCARI_NM': ('Union Station', 'Tucumcari'), 'SP_OAKLAND_PIER_CA': ('Oakland Pier', 'Oakland'),
}
BY_NAME = {'Davie Street': ('Davie Street', 'Vancouver'), 'Vancouver': ('Carrall Street', 'Vancouver')}   # gid-less: the B.C. Electric     # B.C. Electric stations without ids on the page
# railway abbreviations, by the label of the line that owns the track (CPR subsidiaries keep their own) and then by track owner
ABBR_LABEL = {'Chicago & Western Indiana': 'C&WI', 'National Railways of Mexico': 'NdeM', 'Mexican Railway': 'Mexican Ry', 'Mexico North-Western': 'MN-W', 'Tehuantepec National': 'TNR', 'Veracruz to Alvarado': 'V to A', 'Mexican Northern': 'Mex. Nor.', 'Coahuila & Zacatecas': 'C&Z', 'Camargo & Western': 'Camargo', 'Minatitlan al Carmen': 'M al C', 'Canadian Pacific': 'CPR', 'Soo Line': 'Soo Line', 'Duluth, South Shore & Atlantic': 'DSS&A', 'Esquimalt & Nanaimo': 'E&N', 'Quebec Central': 'QC',
              'Dominion Atlantic': 'DAR', 'Saratoga & Encampment Valley': 'SE&V', 'Laramie, North Park & Western': 'LNP&W', 'Spokane International': 'SI', 'Central Vermont': 'CV', 'Grand Trunk Western': 'GTW', 'Canadian National': 'CN',
              'Colorado & Southern': 'C&S', 'Fort Worth & Denver City': 'FW&DC', 'Wichita Valley': 'WV', 'Cuba Railroad': 'Cuba RR', 'Cuba Northern Railways': 'Cuba Northern', 'Guantanamo & Western': 'G&W', 'St. Johnsbury and Lake Champlain': 'StJ&LC'}
ABBR_OWN = {'nrcr': 'Northern Ry.', 'fcm': 'Mexican Ry', 'mnw': 'MN-W', 'tnr': 'TNR', 'valv': 'V to A', 'mxn': 'Mex. Nor.', 'cyz': 'C&Z', 'cow': 'Camargo', 'mac': 'M al C', 'cbq': 'CB&Q', 'sou': 'Southern', 'acl': 'ACL', 'rfp': 'RF&P', 'sal': 'SAL', 'mp': 'MP', 'it': 'IT', 'itsd': 'IT', 'pe': 'PE', 'bam': 'Bamberger', 'hf': 'H&F', 'fddm': 'FDDM&S', 'dmci': 'DM&CI', 'wcfn': 'WCF&N', 'crandic': 'CRANDIC', 'ccw': 'CCW', 'irca': 'IRCA', 'drg': 'D&RGW', 'mkt': 'MKT', 'mi': 'MI', 'bslw': 'BSL&W', 'mstl': 'M&StL', 'els': 'E&LS', 'mtw': 'MtW', 'ris': 'RIS', 'wfs': 'WF&S', 'rsp': 'RS&P', 'dnr': 'D&R', 'edw': 'ED&W', 'mcs': 'MC&SA', 'apa': 'Apache', 'pmt': 'P&MtP', 'toe': 'TO&E', 'dqe': 'DQ&E', 'nez': 'Nezperce', 'wbt': 'WBT&S', 'fom': 'W of M', 'cei': 'C&EI', 'tp': 'T&P', 'anr': 'A&NR', 'wov': 'W&OV', 'mpp': 'M&PP', 'fer': 'Ferdinand', 'lnac': 'LNA&C', 'dks': 'DK&S', 'rgs': 'RGS', 'lsr': 'LSRR', 'nlg': 'NL&G', 'nsr': 'NS', 'vgn': 'Virginian', 'wod': 'W&OD', 'tg': 'T&G', 'hbr': 'H&B', 'snd': 'Sandersville', 'talb': 'Talbotton', 'fcin': 'F&C', 'onw': 'Oneida', 'lop': 'LOP&G', 'bhse': 'B&SE', 'mpa': 'M&P', 'sct': 'S&C', 'tfc': 'TFC', 'tc': 'TC', 'ebt': 'EBT', 'pn': 'P&N', 'arpr': 'ARR of P.R.', 'png': 'P&G', 'fajd': 'Fajardo Development', 'feste': 'FC del Este', 'bcg': 'BC&G', 'ccr': 'CCRR', 'ln': 'L&N', 'nc': 'NC&StL', 'tag': 'TA&G', 'nal': 'N&A', 'awn': 'A&W', 'fec': 'FEC', 'cwc': 'C&WC', 'cnl': 'CN&L', 'cln': 'Clinchfield', 'gnr': 'Georgia Northern', 'gas': 'GAS&C', 'aln': 'A&N', 'aec': 'A&EC', 'apn': 'AN', 'stm': 'St. Marys', 'mal': 'M&A', 'mds': 'MD&S', 'sna': 'S&A', 'arf': 'A&R', 'cadz': 'Cadiz', 'smk': 'Smoky Mt.', 'fcg': 'FC&G', 'rss': 'RS&S', 'atn': 'AT&N', 'tnrr': 'Tenn. RR', 'gmo': 'GM&O', 'gaf': 'G&F', 'cgr': 'C&G', 'slsf': 'Frisco', 'qap': 'QA&P', 'fer': 'Ferdinand', 'kcs': 'KCS', 'lna': 'L&A', 'nse': 'N&SE', 'lnw': 'L&NW', 'msv': 'M&SV', 'kog': 'KO&G', 'sylc': 'Sylvania C.', 'lwad': 'L&W', 'wads': 'Wadley So.', 'wrt': 'W&T', 'cim': 'C&IM', 'wpr': 'A&WP', 'gar': 'Georgia Railroad', 'dti': 'DT&I', 'ble': 'B&LE', 'wm': 'WM', 'monon': 'Monon', 'nkp': 'Nickel Plate', 'mga': 'Monongahela', 'lgv': 'Ligonier Valley', 'unity': 'Unity', 'lwv': 'Laurel Line', 'sirt': 'SIRT', 'hm': 'H&M', 'rdg': 'Reading', 'cnj': 'CNJ', 'hbt': 'H&BTM', 'prsl': 'PRSL', 'lirr': 'LIRR', 'lm': 'L&M', 'ndem': 'NdeM', 'cssb': 'CSS&SB', 'lvt': 'LVT', 'pw': 'P&W', 'ptc': 'PTC', 'ter': 'TER', 'bna': 'B&A', 'cae': 'CA&E', 'cnsm': 'North Shore', 'cta': 'CTA', 'ic': 'IC', 'cp': 'CPR', 'cn': 'CN', 'gn': 'GN', 'np': 'NP', 'milw': 'CMSt.P&P', 'rock': 'CRI&P', 'mp': 'MP', 'cgw': 'CGW', 'wim': 'WI&M', 'bap': 'BA&P', 'panrr': 'Panama RR', 'fnh': 'FNH',   # Brendan, 30 Nov 2026 (was Milwaukee)
            'up': 'UP', 'sp': 'SP', 'wp': 'WP', 'cks': 'CK&S', 'qrr': 'Quincy RR', 'hcr': 'Hershey', 'gtr': 'Guantanamo RR', 'crr': 'Cuba RR', 'bar': 'BAR', 'bml': 'B&ML', 'aa': 'A&A', 'dm': 'D&M', 'lsi': 'LS&I', 'dmir': 'DM&IR', 'fjg': 'FJ&G', 'grsr': 'Grasse River', 'nstl': 'N&StL', 'npr': 'Narragansett Pier', 'sv': 'Suncook Valley', 'asab': 'A&StAB', 'cofg': 'C of Ga', 'urh': 'URH', 'gw': 'G&W', 'co': 'C&O', 'tcgb': 'TC&GB', 'mne': 'M&NE', 'mo': 'M&O', 'ssr': 'Stewartstown RR', 'tsr': 'Tidewater Southern', 'vs': 'V&S', 'yw': 'Yreka Western', 'vt': 'V&T', 'cwr': 'California Western', 'atsf': 'Santa Fe', 'sps': 'SP&S', 'cprr': 'Camas Prairie', 'nyc': 'NYC', 'dh': 'D&H', 'rut': 'Rutland', 'bm': 'B&M',
            'nh': 'NYNH&H', 'nysw': 'NYS&W', 'nyow': 'O&W', 'dlw': 'DL&W', 'tpw': 'TP&W', 'gbw': 'GB&W', 'wab': 'Wabash', 'ann': 'Ann Arbor', 'erie': 'Erie', 'kcmo': 'KCM&O', 'nw': 'N&W', 'nkp': 'Nickel Plate', 'prr': 'PRR', 'bo': 'B&O', 'lv': 'LV', 'thb': 'TH&B', 'onr': 'ONR', 'nar': 'NAR', 'pge': 'PGE', 'msc': 'M&SC', 'grr': 'GRR', 'len': 'LE&N',
            'lps': 'L&PS', 'nst': 'NS&T', 'qrl': 'QRL&P', 'tem': 'Temiscouata', 'si': 'SI', 'acr': 'ACR', 'snl': 'S&L', 'cnw': 'C&NW', 'wpy': 'WP&Y', 'arr': 'Alaska RR',
            'mec': 'Maine Central', 'cwi': 'C&WI', 'nfr': 'Nfld. Ry.', 'aj': 'A&J', 'cgt': 'C&GT', 'crc': 'CR&C', 'mcrp': 'MCR&P', 'rs': 'R&S', 'tir': 'TIR',
            'gwwd': 'GWWD', 'bc': 'B&C', 'union': 'Union', 'bcer': 'BCER'}
OWNER_NAME = {'Northern Ry.': 'Northern Railway of Costa Rica', 'M&StL': 'Minneapolis & St. Louis', 'E&LS': 'Escanaba & Lake Superior', 'MtW': 'Montana Western', 'RIS': 'Rock Island Southern', 'WF&S': 'Wichita Falls & Southern', 'RS&P': 'Roscoe, Snyder & Pacific', 'D&R': 'Dardanelle & Russellville', 'ED&W': 'El Dorado & Wesson', 'MC&SA': 'Moscow, Camden & San Augustine', 'P&MtP': 'Paris & Mt. Pleasant', 'TO&E': 'Texas, Oklahoma & Eastern', 'DQ&E': 'De Queen & Eastern', 'WBT&S': 'Waco, Beaumont, Trinity & Sabine', 'W of M': 'Western Railway of Mexico', 'MI': 'Missouri-Illinois', 'T&P': 'Texas & Pacific', 'A&NR': 'Angelina & Neches River', 'W&OV': 'Warren & Ouachita Valley', 'M&PP': "Manitou & Pike's Peak", 'LNA&C': 'Louisville, New Albany & Corydon', 'C&EI': 'Chicago & Eastern Illinois', 'BSL&W': 'Beaumont, Sour Lake & Western', 'DK&S': 'Doniphan, Kensett & Searcy', 'RGS': 'Rio Grande Southern', 'RF&P': 'Richmond, Fredericksburg & Potomac', 'Mexican Ry': 'Mexican Railway', 'MN-W': 'Mexico North-Western', 'TNR': 'Tehuantepec National', 'V to A': 'Veracruz to Alvarado', 'Mex. Nor.': 'Mexican Northern', 'C&Z': 'Coahuila & Zacatecas', 'Camargo': 'Camargo & Western', 'M al C': 'Minatitlan al Carmen', 'CB&Q': 'Chicago, Burlington & Quincy', 'C&S': 'Colorado & Southern', 'FW&DC': 'Fort Worth & Denver City', 'WV': 'Wichita Valley', 'Southern': 'Southern Railway', 'ACL': 'Atlantic Coast Line', 'SAL': 'Seaboard Air Line', 'MP': 'Missouri Pacific', 'IT': 'Illinois Terminal', 'PE': 'Pacific Electric', 'Bamberger': 'Bamberger Railroad', 'H&F': 'Hagerstown & Frederick', 'FDDM&S': 'Fort Dodge, Des Moines & Southern', 'DM&CI': 'Des Moines & Central Iowa', 'WCF&N': 'Waterloo, Cedar Falls & Northern', 'CRANDIC': 'Cedar Rapids & Iowa City', 'CCW': 'Charles City Western', 'IRCA': 'International Railways of Central America', 'Alaska RR': 'Alaska Railroad', 'GWWD': 'Greater Winnipeg Water District', 'A&J': 'Alma & Jonquiere', 'B&C': 'Barre & Chelsea', 'C&GT': 'Canada & Gulf Terminal', 'CR&C': 'Cumberland Railway & Coal', 'MCR&P': 'Maritime Coal, Railway & Power', 'Nfld. Ry.': 'Newfoundland Railway', 'R&S': 'Roberval & Saguenay', 'S&L': 'Sydney & Louisburg', 'TIR': 'Thousand Islands Railway', 'CK&S': 'Condon, Kinzua & Southern', 'URH': 'United Railways of Havana', 'Hershey': 'Hershey Cuban Railway', 'Guantanamo RR': 'Guantanamo Railroad', 'WM': 'Western Maryland', 'V&S': 'Valley & Siletz', 'V&T': 'Virginia & Truckee', 'Quincy RR': 'Quincy Railroad', 'TC&GB': 'Tucson, Cornelia & Gila Bend', 'M&NE': 'Manistee & Northeastern', 'DT&I': 'Detroit, Toledo & Ironton', 'B&LE': 'Bessemer & Lake Erie', 'H&BTM': 'Huntingdon & Broad Top Mountain', 'M&O': 'Manchester & Oneida', 'Stewartstown RR': 'Stewartstown Railroad', 'N&W': 'Norfolk & Western', 'KCM&O': 'Kansas City, México y Oriente', 'D&W': 'Danville & Western', 'LNP&W': 'Laramie, North Park & Western', 'SE&V': 'Saratoga & Encampment Valley', 'D&RGW': 'Denver & Rio Grande Western', 'MKT': 'Missouri-Kansas-Texas', 'LSRR': 'Louisiana Southern', 'NL&G': 'North Louisiana & Gulf', 'NS': 'Norfolk Southern', 'Virginian': 'Virginian Railway', 'W&OD': 'Washington & Old Dominion', 'T&G': 'Tremont & Gulf', 'H&B': 'Hampton & Branchville', 'Sandersville': 'Sandersville Railroad', 'Talbotton': 'Talbotton Railroad', 'LOP&G': 'Live Oak, Perry & Gulf', 'B&SE': 'Birmingham & Southeastern', 'M&P': 'Maryland & Pennsylvania', 'S&C': 'Sumter & Choctaw', 'TFC': 'Trans Florida Central', 'TC': 'Tennessee Central', 'EBT': 'East Broad Top', 'P&N': 'Piedmont & Northern', 'ARR of P.R.': 'American Railroad of Porto Rico', 'P&G': 'Ponce & Guayama', 'Fajardo Development': 'Fajardo Development Co.', 'FC del Este': 'Ferrocarriles del Este', 'C&O': 'Chesapeake & Ohio', 'BC&G': 'Buffalo Creek & Gauley', 'CCRR': "Campbell's Creek Railroad", 'L&N': 'Louisville & Nashville', 'Monongahela': 'Monongahela Railway', 'Ligonier Valley': 'Ligonier Valley', 'Unity': 'Unity Railways', 'Laurel Line': 'Lackawanna & Wyoming Valley (Laurel Line)', 'SIRT': 'Staten Island Rapid Transit', 'H&M': 'Hudson & Manhattan', 'CNJ': 'Central Railroad of New Jersey', 'hbt': 'Huntingdon & Broad Top Mountain', 'PRSL': 'Pennsylvania-Reading Seashore Lines', 'LIRR': 'Long Island Rail Road', 'N&StL': 'Norwood & St. Lawrence', 'FJ&G': 'Fonda, Johnstown & Gloversville', 'DM&IR': 'Duluth, Missabe & Iron Range', 'LS&I': 'Lake Superior & Ishpeming', 'L&M': 'Litchfield & Madison', 'NdeM': 'National Railways of Mexico', 'FNH': 'National Railroad of Honduras', 'D&M': 'Detroit & Mackinac', 'A&StAB': 'Atlanta & St. Andrews Bay', 'C of Ga': 'Central of Georgia', 'LVT': 'Lehigh Valley Transit', 'P&W': 'Philadelphia & Western', 'A&A': 'Arcade & Attica', 'B&ML': 'Belfast & Moosehead Lake', 'StJ&LC': 'St. Johnsbury and Lake Champlain', 'BAR': 'Bangor & Aroostook', 'KEY': 'Key System', 'WP': 'Western Pacific', 'CRI&P': 'Rock Island', 'CGW': 'Chicago Great Western', 'CSS&SB': 'South Shore Line', 'CA&E': 'Chicago Aurora & Elgin', 'B&A': 'Baltimore & Annapolis', 'PTC': 'Portland Traction', 'TER': 'Texas Electric', 'M&SC': 'Montreal & Southern Counties',
              'NS&T': 'Niagara, St. Catharines & Toronto', 'L&PS': 'London & Port Stanley', 'QRL&P': 'Quebec Railway, Light & Power', 'GRR': 'Grand River Railway',
              'LE&N': 'Lake Erie & Northern', 'BCER': 'B.C. Electric', 'WP&Y': 'White Pass & Yukon', 'SI': 'Spokane International', 'ACR': 'Algoma Central',
              'IC': 'Illinois Central', 'CPR': 'Canadian Pacific Railway', 'CN': 'Canadian National', 'GN': 'Great Northern', 'NP': 'Northern Pacific', 'Milwaukee': 'Milwaukee Road', 'CMSt.P&P': 'Milwaukee Road', 'WI&M': 'Washington, Idaho & Montana', 'Panama RR': 'Panama Railroad', 'BA&P': 'Butte, Anaconda & Pacific',
              'UP': 'Union Pacific', 'SP': 'Southern Pacific', 'SP&S': 'Spokane, Portland & Seattle', 'NYC': 'New York Central', 'D&H': 'Delaware & Hudson', 'Rutland': 'Rutland Railroad',
              'B&M': 'Boston & Maine', 'NYNH&H': 'New York, New Haven & Hartford', 'PRR': 'Pennsylvania Railroad', 'B&O': 'Baltimore & Ohio', 'LV': 'Lehigh Valley', 'NYS&W': 'New York, Susquehanna & Western', 'O&W': 'New York, Ontario & Western', 'DL&W': 'Delaware, Lackawanna & Western', 'TP&W': 'Toledo, Peoria & Western', 'GB&W': 'Green Bay & Western', 'Erie': 'Erie Railroad',
              'TH&B': 'Toronto, Hamilton & Buffalo', 'ONR': 'Ontario Northland', 'NAR': 'Northern Alberta Railways', 'PGE': 'Pacific Great Eastern', 'Union': 'a joint terminal company',
              'Soo Line': 'Soo Line', 'DSS&A': 'Duluth, South Shore & Atlantic', 'E&N': 'Esquimalt & Nanaimo', 'QC': 'Quebec Central', 'DAR': 'Dominion Atlantic',
              'CV': 'Central Vermont', 'GTW': 'Grand Trunk Western', 'Cuba RR': 'Cuba Railroad', 'Cuba Northern': 'Cuba Northern Railways', 'G&W': 'Guantanamo & Western', 'C&NW': 'Chicago & North Western', 'C&WI': 'Chicago & Western Indiana'}
TAG = re.compile(r',\s*(Vt|N\.\s?H|Me|Mass|Mich|N\.\s?Y|Conn|R\.\s?I|Ont|Que|N\.\s?B|N\.\s?S|Man|Sask|Alta|B\.\s?C|Wis|Minn|Ind|Ill|Ohio|Pa|Wash|Ore|Mont|Idaho|N\.\s?D|N\.\s?Dak|S\.\s?Dak|Iowa|Md|D\.\s?C|Tex|Alaska|Guat|Salv|C\.\s?R|Utah|Mo|Nebr|Neb|Kan|Colo|Wyo|Nev|Baja\s?Calif|Calif|Ariz|La|N\.\s?Mex|Mex|Chih|Son|Sin|Nay|Jal|S\.\s?D|Cuba|Ark|Tenn|N\.\s?J|Del|Va|W\.\s?Va|N\.\s?C|S\.\s?C|Ga|Fla|Ala|Miss|Ky|Okla|P\.\s?E\.\s?I|Nfld|N\.\s?W\.\s?T|Y\.\s?T|NY|ON|NJ|PA|QC|BC|N\.\s?L|Tamps|Coah|Dgo|Zac|Ags|Gto|Qro|D\.\s?F|Hgo|Pue|Tlax|Ver|Oax|Chis|Mor|Gro|S\.\s?L\.\s?P|Col|Mich|Camp|Tab)\.?$')
STREET = re.compile(r'\b(St\.|Street|Avenue|Ave\.|Road|Rd\.)$')
import os as _os
_KB = {}
try:
    _m = re.search(r"const KIND_BADGE = \{([^}]*)\}", open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'page_template.html')).read())
    _KB = dict(re.findall(r"(\w+): '([^']*)'", _m.group(1))) if _m else {}
except OSError: pass
def served_by(L):
    """The railway serving a station by this line, named once per railway (Brendan, 26 Nov 2026: not every line and direction)."""
    lab = L.get('label', '')
    if lab in ABBR_LABEL: return ABBR_LABEL[lab]
    for k in (L.get('owner'), L.get('livery')):
        if k and k != 'none' and k in ABBR_OWN: return ABBR_OWN[k]
    return _KB.get(L.get('kind'), lab)
PLACEMENT = re.compile(r'polygon|placed|approximate|approx\.|estimat|names file|\bpoint\b|position|by mileage|printed mile|Brendan|Mississippi|\bfile\b|trace|nearest|snapped|moved|Claude', re.I)
def panel_note(old):
    """The station note without the placement and source remarks (Brendan, 26 Nov 2026: they stay in the feed's stop description)."""
    parts = [p.strip() for p in re.split(r'(?<=[.;])\s+|,\s+(?=station polygon|placed|approximate)', old) if p.strip()]
    keep = [p for p in parts if not PLACEMENT.search(p) and not re.fullmatch(r"'L' (station|terminal)[.;,]?", p)]
    return ' '.join(keep).strip(' ;,')
def cpr(s):    # the Canadian Pacific's period abbreviation
    if not isinstance(s, str): return s
    s = re.sub(r'\(C\.P\.R?\.\)', '(CPR)', s); s = re.sub(r'\bC\.P\.R\.(?= Station| station)', 'CPR', s)
    return re.sub(r'\bCP\b(?!_)', 'CPR', s)
def tagless(n): return TAG.sub('', n)
def base(n): return tagless(n).split(' (')[0].strip()
OWNER_FIX = {'SLSF_DENISON_TX': 'Frisco', 'SOU_COLUMBUS_GA': 'Central of Georgia', 'SOU_MOBILE_AL': 'GM&O', 'CNW_DULUTH_MN': 'C&NW', **{f'CO_{x}_VA': 'Southern' for x in ('ALEXANDRIA', 'MANASSAS', 'CALVERTON', 'CULPEPER', 'ORANGE', 'CHARLOTTESVILLE_UNION_STA')}, 'NW_LYNCHBURG_KEMPER_STREET_STATION_VA': 'Southern', 'SOU_BIRMINGHAM_AL': 'Union', 'SOU_JASPER_AL': 'Southern', 'ATSF_HOUSTON_TX': 'Union', 'ATSF_ST_JOSEPH_MO': 'Union', 'ATSF_ATCHISON_U_D_KS': 'Union', 'ATSF_JOLIET_IL': 'Union', 'RI_FORT_WORTH_TEXAS_PACIFIC_STATION_TX': 'MP', 'NYC_BRADDOCK_PA': 'NYC', 'CNJ_ELIZABETH_NJ': 'CNJ', 'CNJ_PLAINFIELD_NJ': 'CNJ', 'CNJ_BOUND_BROOK_NJ': 'CNJ', 'CNJ_COMMUNIPAW_NJ': 'CNJ', 'CP_ST_JOHNSBURY_VT': 'StJ&LC', 'MEC_BANGOR_ME': 'Maine Central', 'MEC_LAWRENCE_MASS': 'B&M', 'MEC_HAVERHILL_MASS': 'B&M', 'NYC_CHICAGO_CENTRAL_ILL': 'IC', 'CN_SOUTH_BEND_IND': 'NYC', 'PW_VILLANOVA_PA': 'P&W', 'PW_BRYN_MAWR_PA': 'P&W', 'PW_69TH_STREET_PA': 'P&W',
             # 28 Dec 2026, when the marks took the owners' colours (Claude): union stations of joint terminal companies, and stations that had come out under a tenant
             **{g: 'Union' for g in ('GN_CHICAGO_IL', 'NYC_CINCINNATI_UNION_TERMINAL_OHIO', 'NYC_INDIANAPOLIS_UNION_STATION_IND', 'NYC_COLUMBUS_UNION_STATION_OHIO', 'NYC_DAYTON_OHIO', 'NYC_PEORIA_UNION_STATION_ILL', 'NYC_MARION_OHIO', 'NYC_ENGLEWOOD_ILL', 'SP_DALLAS_UNION_STATION_TX', 'SP_EL_PASO_UNION_STATION_TX', 'SP_PHOENIX_AZ', 'CGA_ATLANTA_GA', 'CGA_MACON_GA',
                                     'IC_MERIDIAN_MS', 'NW_DURHAM_NC', 'NW_WINSTON_SALEM_NC', 'NW_NORFOLK_TERMINAL_STATION_VA', 'PRR_AKRON_OH', 'ATSF_PUEBLO_CO', 'MILW_KANSAS_CITY_MO', 'NYC_CLEVELAND_UNION_TERMINAL_OHIO')},
             'CP_FREDERICTON': 'CPR', 'RI_KANSAS_CITY_KANSAS_ROCK_ISLAND_STATION_KS': 'CRI&P', 'CN_NEW_YORK_GRAND_CENTRAL_N_Y': 'NYC', 'DH_NEW_YORK_125TH_STREET_N_Y': 'NYC', 'CN_SPRINGFIELD_MASS': 'NYC', 'NYC_WORCESTER_MASS': 'NYC', 'MEC_PORTLAND_UNION_ME': 'Maine Central', 'CP_CHICAGO': 'C&NW', 'GBW_EAST_WINONA_WI': 'CB&Q',
             # Brendan, 23 Nov 2026: owners of the union stations
             'CN_SAINT_JOHN': 'CN', 'OTTAWA_UNION': 'CN', 'CN_NORTON': 'CN', 'WA_SPOKANE_UNION_STATION': 'UP', 'WA_SEATTLE_UNION_STATION': 'UP', 'WA_TACOMA_UNION_STATION': 'NP',
             'WP_SALT_LAKE_CITY_UT': 'D&RGW', 'SP_SAN_DIEGO_CA': 'Santa Fe', 'MILW_CEDAR_RAPIDS_IA': 'CMSt.P&P', 'MILW_OMAHA_NE': 'UP', 'PORTLAND_UNION_STATION': 'Union', 'SP_WELLS_NV': 'SP', 'SP_NEW_ORLEANS_UNION_STATION_LA': 'IC', 'SP_FORT_WORTH_UNION_STATION_TX': 'Union', 'SP_TUCUMCARI_NM': 'Union', 'UP_OGDEN_UT': 'Union', 'UP_DENVER_CO': 'Union', 'UP_LOS_ANGELES_CA': 'Union'}   # the Milwaukee station on Rock Island track (Brendan, 30 Nov 2026)
# the owner as the station note gives it (Brendan, 23 Nov 2026), where it is a joint company or the tenants are worth naming; the "also served by" list follows as usual
PIER = re.compile(r'\b(dock|docks|pier|wharf|terminal|building|ferry|ferries|cove|landing|depot|bridge)\b|^foot of', re.I)
MARK = {'SP_SAN_DIEGO_CA': (-117.170028, 32.717059), 'IC_EAST_ST_LOUIS_RELAY_DEPOT_IL': (-90.164133, 38.627956), 'NYC_TOLEDO_OHIO': (-83.541460, 41.638012)}     # where the station's mark stands, for every line calling there (Brendan, 22 Dec 2026)
OWNER_DESC = {'ATSF_HOUSTON_TX': 'Houston Belt & Terminal Railway station (owned by the Santa Fe, the Missouri Pacific and the Burlington-Rock Island)', 'GN_CHICAGO_IL': 'Chicago Union Station Company station (Pennsylvania, Burlington and Milwaukee Road jointly)', 'NYC_CINCINNATI_UNION_TERMINAL_OHIO': 'Cincinnati Union Terminal Company station (a joint terminal of seven railways)', 'NYC_INDIANAPOLIS_UNION_STATION_IND': 'Indianapolis Union Railway station (New York Central and Pennsylvania jointly)',
              'NYC_DAYTON_OHIO': 'Dayton Union Railway station (New York Central, Pennsylvania and Baltimore & Ohio jointly)', 'NYC_PEORIA_UNION_STATION_ILL': 'Peoria & Pekin Union Railway station (owned by the Illinois Central, Peoria & Eastern, Nickel Plate, Chicago & North Western, Pennsylvania and Chicago & Illinois Midland jointly)', 'CGA_ATLANTA_GA': 'Atlanta Terminal Company station (a joint terminal company)', 'CGA_MACON_GA': 'Macon Terminal Company station (a joint terminal company)',
              'NW_NORFOLK_TERMINAL_STATION_VA': 'Norfolk Terminal Railway station (a joint terminal company)', 'SP_DALLAS_UNION_STATION_TX': 'Union Terminal Company station (a joint terminal company)', 'PRR_LOUISVILLE_10TH_AND_BROADWAY_KY': 'Louisville & Nashville station',
              'SOU_BIRMINGHAM_AL': 'Birmingham Terminal Company station (a joint terminal company)', 'SP_TUCUMCARI_NM': 'Tucumcari Union Station (Southern Pacific and Rock Island jointly)', 'SP_FORT_WORTH_UNION_STATION_TX': 'Fort Worth Union Station (Santa Fe and Southern Pacific jointly; Rock Island and Frisco tenants)', 'SP_NEW_ORLEANS_UNION_STATION_LA': 'Illinois Central station (Union Station, New Orleans)', 'PORTLAND_UNION_STATION': 'Portland Terminal Railroad station (a joint terminal company)', 'UP_OGDEN_UT': 'Ogden Union Railway & Depot Company station (Union Pacific and Southern Pacific jointly)', 'UP_DENVER_CO': 'Denver Union Terminal Railway station (a joint terminal company)', 'UP_LOS_ANGELES_CA': 'Los Angeles Union Passenger Terminal (Santa Fe, Southern Pacific and Union Pacific jointly)',
              'MILW_KANSAS_CITY_MO': 'Kansas City Terminal Railway station (Union Station)', 'MILW_DES_MOINES_IA': 'Des Moines Union Railway station (Milwaukee Road and Wabash jointly; Burlington and CGW tenants)', 'TORONTO_UNION': 'Toronto Terminals Railway station (CN and CPR jointly)',
              'OTTAWA_UNION': 'Canadian National station (CPR tracks run through it)',
              'CP_ST_PAUL': 'St. Paul Union Depot Company station (a joint terminal of nine railways)',
              'DH_TROY_N_Y': 'Troy Union Railroad station (New York Central 50%, Delaware & Hudson 25%, Boston & Maine 25%)',
              'WA_SPOKANE_UNION_STATION': 'Union Pacific station (the Milwaukee Road a tenant)',
              'WA_SEATTLE_UNION_STATION': 'Union Pacific station (the Milwaukee Road a tenant)',
              'WA_TACOMA_UNION_STATION': 'Northern Pacific station (Great Northern and Union Pacific tenants)',
              'CN_WASHINGTON_UNION_D_C': 'Washington Terminal Company station (Pennsylvania Railroad and Baltimore & Ohio, half each)',
              'CN_CHICAGO_DEARBORN_ILL': 'Chicago & Western Indiana station (a union terminal railroad)',
              'CN_SAINT_JOHN': 'Canadian National station (the CPR a tenant)',
              'NYC_TOLEDO_OHIO': 'New York Central station (Union Station; Wabash, Baltimore & Ohio and Chesapeake & Ohio tenants)',
              'GBW_MERRILLAN_WI': 'Green Bay & Western and Chicago & North Western joint station, at the crossing',
              'IC_EAST_ST_LOUIS_RELAY_DEPOT_IL': 'Terminal Railroad Association station (the Relay Depot, a union station)',
              'GBW_WINONA_MN': 'Green Bay & Western and Burlington joint station',
              'UP_KANSAS_CITY_KS': 'Stop on the Kansas City Terminal Railway',
              'WAB_DETROIT_MI': 'Fort Street Union Depot (Chesapeake & Ohio and Wabash jointly; the Pennsylvania a tenant)',
              'CP_ST_JOHNSBURY_VT': 'St. Johnsbury and Lake Champlain station (Union Station)'}   # Illinois Central property, the Michigan Central by trackage rights (Brendan, 22 Nov 2026); its approach is a dashed estimate
JOINT_DESC = re.compile(r'joint|half each|50%|Union Railway station|union station\)|union terminal railroad|Louisville & Nashville')      # drawn in the joint colour; the L. & N. until it is on the map
NYLB = 'New York & Long Branch station (Pennsylvania and Jersey Central jointly)'
def owner_at(L, chain):
    for s in L.get('segments', []):
        if s['a'] - 1 <= chain <= s['b'] + 1 and s.get('owner') not in (None, 'none'): return s['owner']
    return L.get('owner') if L.get('owner') not in (None, 'none') else None
def apply(viz, gt):
    lines = [L for L in viz['lines']]
    owners, labels, served, pos, names_of = defaultdict(Counter), defaultdict(Counter), defaultdict(set), {}, {}
    for L in lines:
        for s in L['stations']:
            g = s.get('gid') or ('NAME:' + s['name'])
            o = owner_at(L, s.get('chain', 0))
            if o and o != 'water': owners[g][o] += 1; labels[g][(o, L.get('label', ''))] += 1
            served[g].add(served_by(L))
            pos.setdefault(g, (s['lon'], s['lat'])); names_of.setdefault(g, s['name'])
    for L in lines:                                          # the New York & Long Branch: its stations are the two owners' together
        for s in L['stations']:
            g = s.get('gid') or ''
            if g.startswith(('PRR_', 'CNJ_')) and g.endswith('_NJ') and g not in OWNER_DESC and any(q['a'] - 1 <= s['chain'] <= q['b'] + 1 and q.get('owner') == 'union' for q in L.get('segments', [])): OWNER_DESC[g] = NYLB
    TOKEN = {v: k for k, v in reversed(list(ABBR_OWN.items()))}
    TOKEN['StJ&LC'] = 'bm'                                   # a Boston & Maine subsidiary, in its colour
    def token(g):                                            # the colour of the station's mark (Brendan, 28 Dec 2026): the owner's, the joint colour for a station owned jointly
        if g in OWNER_FIX and OWNER_FIX[g] in TOKEN and OWNER_FIX[g] != 'Union': return TOKEN[OWNER_FIX[g]]
        if g in OWNER_FIX and OWNER_FIX[g] == 'Union' or JOINT_DESC.search(OWNER_DESC.get(g, '')): return 'union'
        return owners[g].most_common(1)[0][0] if owners[g] else None
    def abbr(g):
        if g in OWNER_FIX: return OWNER_FIX[g]
        if not owners[g]: return None
        o = owners[g].most_common(1)[0][0]
        L_ = [(n, l) for (oo, l), n in labels[g].items() if oo == o]                   # the lines on the owner's track; a tenant's label (Canadian Pacific trains on CN track at Kingston and Oshawa) does not name the owner
        if o == 'cn' and g.startswith('CN_'): L_ = [x for x in L_ if x[1] != 'Canadian Pacific'] or L_
        lab = max(L_)[1]
        return ABBR_LABEL.get(lab) if o in ('cp', 'cn', 'crr', 'bm') and lab in ABBR_LABEL else ABBR_OWN.get(o, o.upper())
    # places with more than one station: same base name within 25 km, different ids (steam railways only; landings and the B.C. Electric keep their names)
    km = lambda a, b: math.hypot((a[0] - b[0]) * 111.3 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 111.0)
    water = {s.get('gid') for L in lines if L.get('water') or L.get('kind') in ('v', 'O') for s in L['stations']}
    groups = defaultdict(list)
    for g, n in names_of.items():
        if g in water or g.startswith('NAME:'): continue
        groups[base(n)].append(g)
    multi = set()
    for b, gs in groups.items():
        for g in gs:
            if any(h != g and km(pos[g], pos[h]) < 25 for h in gs): multi.add(g)
    out = {}
    for g, n in names_of.items():
        n0 = cpr(n)
        if g in NAMED: z, c = NAMED[g]
        elif g.startswith('NAME:') and n in BY_NAME: z, c = BY_NAME[n]
        elif g in water:                                                  # a landing in a city with a railway station: the pier alone at close zoom, as for named stations (Brendan, 2 Dec 2026)
            z, c = n0, base(n0); i = INNER(n0) or ''
            if PIER.search(i) and (i[0].isupper() or i.startswith('foot of')) and any(km(pos[g], pos[h]) < 25 for h in groups.get(c, ())): z = i[0].upper() + i[1:]
        elif STN_NAME.search(INNER(n0)) and not g.startswith('NAME:'): z, c = INNER(n0), base(n0)     # a named station: its name at close zoom (Brendan, 3 Dec 2026: "Grand Central Station", the general rule)
        elif g.startswith('ICS_') and INNER(n0):                         # the IC electric suburban stations in Chicago: "Chicago (39th Street, Oakland)" -> "39th Street (Oakland)", as the folder prints them
            i = INNER(n0); z = (lambda a, b: f'{a} ({b})')(*i.split(', ', 1)) if ', ' in i else i; c = base(n0)
        elif g in multi:
            b = base(n0); inner = re.search(r'\((.*)\)', tagless(n0))
            if inner and STREET.search(inner.group(1)): z = re.sub(r'\bSt\.$', 'Street', re.sub(r'\bAve\.$', 'Avenue', inner.group(1)))
            elif inner and inner.group(1) in ('CPR', 'C.N. Station', 'C.N.', 'N.Y.C. Station'): z = f"{b} ({'CN' if 'C.N' in inner.group(1) else 'NYC' if 'N.Y.C' in inner.group(1) else 'CPR'})"
            elif inner: z = tagless(n0)                     # other designators (Lower Station, North Sta., ferry): as printed
            else:
                a = abbr(g); z = f'{b} ({a})' if a else tagless(n0)
            c = b
        else: z, c = n0, base(n0)
        full = z if (c in z or z == c) else f'{z}, {c}'
        o = abbr(g)
        if g in water and g not in NAMED: full = n0
        out[g] = dict(zname=z, city=c, name=full, owner=o, served=sorted(x for x in served[g] if x))
    # one 'Town (RR)' per railway: if two stations of one place come out the same, keep their printed names
    seen = defaultdict(list)
    for g, d in out.items():
        if g in multi and g not in NAMED: seen[(d['zname'], d['city'])].append(g)
    for k, gs in seen.items():
        if len(gs) > 1:
            for g in gs:
                if any(km(pos[g], pos[h]) < 25 for h in gs if h != g):
                    z = tagless(cpr(names_of[g])); out[g].update(zname=z, name=z if out[g]['city'] in z else f"{z}, {out[g]['city']}")
    n = 0
    for L in lines:
        for k in ('label', 'long', 'short', 'src'):
            if isinstance(L.get(k), str): L[k] = cpr(L[k])
        for t in L.get('trips', []):
            for k in ('note', 'name'):
                if isinstance(t.get(k), str): t[k] = cpr(t[k])
        for s in L['stations']:
            d = out.get(s.get('gid') or ('NAME:' + s['name']))
            if not d: continue
            if s.get('gid') in MARK: s['xy'] = list(MARK[s['gid']])
            oc = token(s.get('gid') or ('NAME:' + s['name']))
            if oc: s['oc'] = oc
            keep = s['name']; s.update(name=d['name'], zname=d['zname'], city=d['city']); n += keep != d['name']
            if d['owner'] and s.get('gid') not in water and not s.get('gid', '').startswith('PORT_'):
                on = OWNER_NAME.get(d['owner'], d['owner']); others = [x for x in d['served'] if x != d['owner']]
                old = s.get('note') or ''
                if s.get('gid') in OWNER_DESC and old.startswith(OWNER_DESC[s['gid']]): old = re.sub(r"^([;,] also served by [^;.]*)?[;.,]?\s*", '', old[len(OWNER_DESC[s['gid']]):])
                old = re.sub(r"^(Canadian National|Canadian Pacific|Ontario Northland|Delaware & Hudson|New York Central|Rutland|Soo Line|Great Northern|Northern Pacific|Butte, Anaconda & Pacific|Washington, Idaho & Montana|[A-Z][\w&.,' -]{0,40}) station[;.,]?\s*", '', old)   # the default "<railway> station"
                while old.startswith(f'{on} station'): old = re.sub(r'^[;.,]?\s*', '', old[len(on) + 8:])      # the builder's own '<railway> station', where its name is too long for the rule above
                old = panel_note(old)
                s['note'] = OWNER_DESC.get(s.get('gid'), f"{on} station") + (f", also served by {', '.join(OWNER_NAME.get(x, x) for x in others)}" if others else '') + (f". {old}" if old else '')
    for s in viz.get('stations', []):                    # the Chilliwack line's base data (B.C. Electric): the Vancouver terminal is Carrall Street
        if s.get('id') == 'S00': s.update(name='Carrall Street, Vancouver', zname='Carrall Street', city='Vancouver')
        else: s.setdefault('zname', s['name']); s.setdefault('city', s['name'])
    for s in viz.get('bl', {}).get('stations', []):       # the Burnaby Lake line starts at the same terminal
        if s.get('name') == 'Vancouver': s.update(name='Carrall Street, Vancouver', zname='Carrall Street', city='Vancouver')
    if 'stops.txt' in gt:
        rows = gt['stops.txt']; outr = [rows[0]]
        import csv, io
        for l in rows[1:]:
            r = next(csv.reader([l])); d = out.get(r[0])
            if r[0] == 'S00': d = dict(name='Carrall Street, Vancouver', owner=None)
            if d:
                r[1] = d['name']
                if d['owner'] and len(r) > 4 and not r[0].startswith('PORT_') and r[0] not in water:
                    on = OWNER_NAME.get(d['owner'], d['owner']); others = [OWNER_NAME.get(x, x) for x in d.get('served', []) if x != d['owner']]
                    rest = r[4]
                    if r[0] in OWNER_DESC and rest.startswith(OWNER_DESC[r[0]]):   # a rebuild: the description from the last run
                        rest = re.sub(r"^(; also served by [^;.]*)?[;.,]?\s*", '', rest[len(OWNER_DESC[r[0]]):])
                    while True:                              # drop the old "<railway> station" / "<railway> trains" lead-ins
                        m = re.match(r"^[A-Z][\w&.',() -]{0,60}:? (station|trains)(; also served by [^;.]*)?[;.,]?\s*", rest)
                        if not m: break
                        rest = rest[m.end():]
                    r[4] = OWNER_DESC.get(r[0], f"{on} station") + (f"; also served by {', '.join(others)}" if others else '') + (f"; {rest}" if rest else '')
            b = io.StringIO(); csv.writer(b, lineterminator='\n').writerow(r); outr.append(b.getvalue())
        gt['stops.txt'] = outr
    return n
