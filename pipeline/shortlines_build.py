"""Short lines from the Official Guide, May 1948 (Brendan's images and Mississippi Rails KMZs, 4 Dec 2026): Valley & Siletz (Independence - Valsetz, Ore.),
Yreka Western (Yreka - Montague, Calif.), Virginia & Truckee (Reno - Carson City - Minden, Nev.; mixed trains only, the rest are auto stages) and California Western
(Fort Bragg - Willits, Calif.); Quincy Railroad (Quincy - Quincy Junction, on the WP) and the Tidewater
Southern (a WP subsidiary, drawn as WP; Ortega - Escalon - Modesto mixed train; Brendan, 4 Dec 2026). Timetables in timetables_shortlines/, track in traces/shortlines/. Montague, Reno and Willits share the SP station (gid). Pacific time.
Added 5 Dec 2026 (Brendan's images and KMZs, the first U.S. railways of the Official Guide's alphabetical list): Tucson, Cornelia & Gila Bend (Ajo - Gila, Ariz., mixed; Gila
shares the SP station; Mountain time), Manistee & Northeastern (Manistee - Kaleva - Traverse City and the Northport and Cedar City branches, Mich.; Eastern time), Manchester &
Oneida (Manchester - Oneida, Ia.; Oneida shares the Milwaukee Road station; Central time), Stewartstown (New Freedom - Stewartstown, Pa., the mixed train only; Eastern time).
Times are entered as printed (tz column) and moved to the Pacific clock. Track pieces with an 'own' property (tools/shortlines_import.py EXTRA) are another railway's track.
Colours are Claude's picks.
Added 14 Dec 2026 (Brendan's image and KMZ): the Detroit & Mackinac (Bay City - Alpena - Cheboygan, the Rogers City branch; independent, using the NYC stations at Bay City and Cheboygan;
Eastern time); it replaces the D&M Nos. 1 / 12 drawn from NYC Table 36 by nyc_build.
Added 20 Dec 2026 (Brendan's image and KML): the Lake Superior & Ishpeming (Munising - Lawson - Princeton, Lawson - Marquette, the Big Bay Branch; Central time),
and the Duluth, Missabe & Iron Range (Duluth - Hibbing, Duluth - Two Harbors - Ely - Winton, the Coleraine and Eveleth - Virginia branches; Central time),
the Fonda, Johnstown & Gloversville steam train Gloversville - Broadalbin, the Grasse River (Childwold - Conifer) and the Norwood & St. Lawrence (Norwood - Waddington).
Added 21 Dec 2026 (Brendan's images and KMZ): the Narragansett Pier (Kingston - Narragansett Pier, R.I.) and the Suncook Valley (Concord - Pittsfield, N.H.; over the B&M to Suncook).
Added 23 Dec 2026 (Brendan's image and KMZ): the Huntingdon & Broad Top Mountain (Huntingdon - Mt. Dallas, Pa.; on to Bedford by the Pennsylvania); the Monongahela, the Ligonier Valley and the Unity Railways (images, KMLs, an OpenStreetMap export).
Added 24 Dec 2026 (Brendan's image and KMZs): the Bessemer & Lake Erie (Erie - Greenville - Butler - North Bessemer; into Erie over the Nickel Plate) and the Detroit, Toledo & Ironton (Springfield - Jackson, Ohio); the Western Maryland (Baltimore - Cumberland - Elkins - Durbin) and
the Monon (Chicago - Indianapolis, - Louisville, French Lick): tools/wm_monon_gen.py, tools/wm_monon_import.py.
Added 27 Dec 2026 (Brendan's images and KMZs): the Maryland & Pennsylvania (Baltimore - York), the Sumter & Choctaw (Lilita - Choctaw City, Ala.), the Trans Florida Central (Fellsmere - Sebastian), the Live Oak, Perry & Gulf (Live Oak - Perry, Mayo), the Birmingham & Southeastern (Milstead - Tallassee): tools/sct_tfc_mpa_gen.py; the Tremont & Gulf, the Hampton & Branchville, the Sandersville, the Talbotton: tools/tg_hb_gen.py; the Washington & Old Dominion: tools/wod_gen.py.
Added 26 Dec 2026 (Brendan's images and KMZs): the East Broad Top (Mount Union - Alvan, Pa., narrow gauge) and the Piedmont & Northern, an electric interurban (Charlotte - Gastonia, Spartanburg - Greenwood): tools/ebt_pn_gen.py; the Tennessee Central (Nashville - Harriman): tools/tc_gen.py; the Virginian (Norfolk - Roanoke - Charleston, over the New York Central from D. B. Tower): tools/vgn_gen.py."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=38 +lat_2=45 +lon_0=-121 +lat_0=41 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
R = {'fcin': ('FC', 'Frankfort & Cincinnati', 'FCRR', '8A5A12', 'Frankfort & Cincinnati Railway', 'https://en.wikipedia.org/wiki/Frankfort_and_Cincinnati_Railroad', 'KY'), 'onw': ('OE', 'Oneida & Western', 'OWRR', '8C3F2B', 'Oneida & Western Railroad', 'https://en.wikipedia.org/wiki/Oneida_and_Western_Railroad', 'TN'),   # bronze, brick: Claude's picks (V562)
     'wod': ('WO', 'Washington & Old Dominion', 'WOD', '7D3C78', 'Washington & Old Dominion Railroad', 'https://en.wikipedia.org/wiki/Washington_and_Old_Dominion_Railway', 'VA'),   # plum: Claude's pick
     'tg': ('TR', 'Tremont & Gulf', 'TGLF', '55712B', 'Tremont & Gulf Railway', 'https://en.wikipedia.org/wiki/Tremont_and_Gulf_Railway', 'LA'), 'hbr': ('HA', 'Hampton & Branchville', 'HBR', '2B5C8A', 'Hampton & Branchville Railroad', 'https://en.wikipedia.org/wiki/Hampton_and_Branchville_Railroad', 'SC'),
     'snd': ('SN', 'Sandersville Railroad', 'SNDV', '9C3D54', 'Sandersville Railroad', 'https://en.wikipedia.org/wiki/Sandersville_Railroad', 'GA'), 'talb': ('TB', 'Talbotton Railroad', 'TALB', 'B0621A', 'Talbotton Railroad', 'https://en.wikipedia.org/wiki/Talbotton,_Georgia', 'GA'),   # colours: Claude's picks
     'lop': ('LP', 'Live Oak, Perry & Gulf', 'LOPG', '1F6F73', 'Live Oak, Perry & Gulf Railroad', 'https://en.wikipedia.org/wiki/Live_Oak,_Perry_and_Gulf_Railroad', 'FL'), 'bhse': ('BS', 'Birmingham & Southeastern', 'BHSE', '6F4596', 'Birmingham & Southeastern Railroad', 'https://en.wikipedia.org/wiki/Birmingham_and_Southeastern_Railroad', 'AL'),   # teal, violet: Claude's picks
     'mpa': ('MP', 'Maryland & Pennsylvania', 'MPA', '4B5E1E', 'Maryland & Pennsylvania Railroad', 'https://en.wikipedia.org/wiki/Maryland_and_Pennsylvania_Railroad', 'PA'), 'sct': ('SC', 'Sumter & Choctaw', 'SCT', '96502D', 'Sumter & Choctaw Railway', 'https://en.wikipedia.org/wiki/Sumter_and_Choctaw_Railway', 'AL'),
     'tfc': ('TF', 'Trans Florida Central', 'TFC', 'C4661F', 'Trans Florida Central Railroad', 'https://en.wikipedia.org/wiki/Trans_Florida_Central_Railroad', 'FL'),   # olive, sienna, orange: Claude's picks (V545)
     'lsr': ('LU', 'Louisiana Southern', 'LSR', '9A3F6F', 'Louisiana Southern Railway', 'https://en.wikipedia.org/wiki/Louisiana_Southern_Railway', 'LA'), 'nlg': ('NG', 'North Louisiana & Gulf', 'NLG', '7A7320', 'North Louisiana & Gulf Railroad', 'https://en.wikipedia.org/wiki/North_Louisiana_and_Gulf_Railroad', 'LA'),      # V533; colours: Claude's picks
     'vgn': ('VG', 'Virginian', 'VGN', '0B0C10', 'Virginian Railway', 'https://en.wikipedia.org/wiki/Virginian_Railway', 'VA'),   # gloss black, a bright yellow stripe (Brendan, 26 Dec 2026)
     'tc': ('TC', 'Tennessee Central', 'TC', '8E2F6E', 'Tennessee Central Railway', 'https://en.wikipedia.org/wiki/Tennessee_Central_Railway', 'TN'),   # magenta: Claude's pick
     'ebt': ('EB', 'East Broad Top', 'EBT', '2F6B3C', 'East Broad Top Railroad & Coal Company', 'https://en.wikipedia.org/wiki/East_Broad_Top_Railroad_and_Coal_Company', 'PA'),   # green: Claude's pick; 3 ft. gauge
     'pn': ('PI', 'Piedmont & Northern', 'PN', 'C8621B', 'Piedmont & Northern Railway', 'https://en.wikipedia.org/wiki/Piedmont_and_Northern_Railway', 'SC'),   # an electric interurban; orange: Claude's pick
     'wm': ('WM', 'Western Maryland', 'WM', 'C8741A', 'Western Maryland Railway', 'https://en.wikipedia.org/wiki/Western_Maryland_Railway', 'MD'),   # amber: Claude's pick
     'monon': ('MX', 'Monon', 'MON', 'B08900', 'Chicago, Indianapolis & Louisville Railway (Monon)', 'https://en.wikipedia.org/wiki/Monon_Railroad', 'IN'),   # the Monon's gold: Claude's pick
     'dti': ('TI', 'Detroit, Toledo & Ironton', 'DTI', 'A3262A', 'Detroit, Toledo & Ironton Railroad', 'https://en.wikipedia.org/wiki/Detroit,_Toledo_and_Ironton_Railroad', 'OH'),   # controlled by the Pennsylvania: the Lehigh Valley's and Wabash's red (Brendan, 24 Dec 2026)
     'ble': ('BE', 'Bessemer & Lake Erie', 'BLE', '5A6068', 'Bessemer & Lake Erie Railroad', 'https://en.wikipedia.org/wiki/Bessemer_and_Lake_Erie_Railroad', 'PA'),   # U.S. Steel's, as the D.M.&I.R.: the same livery (Brendan, 24 Dec 2026)
     'mga': ('MR', 'Monongahela Railway', 'MGA', '9C5A2C', 'Monongahela Railway', 'https://en.wikipedia.org/wiki/Monongahela_Railway', 'PA'),   # copper: Claude's pick
     'lgv': ('LG', 'Ligonier Valley', 'LGV', '7B4FA0', 'Ligonier Valley Railroad', 'https://en.wikipedia.org/wiki/Ligonier_Valley_Railroad', 'PA'),   # violet: Claude's pick
     'bcg': ('BG', 'Buffalo Creek & Gauley', 'BCGR', '3B7A57', 'Buffalo Creek and Gauley Railroad', 'https://en.wikipedia.org/wiki/Buffalo_Creek_and_Gauley_Railroad', 'WV'),   # green: Claude's pick
     'ccr': ('CX', "Campbell's Creek", 'CCRR', '8A5A83', "Campbell's Creek Railroad", 'https://en.wikipedia.org/wiki/List_of_West_Virginia_railroads', 'WV'),   # mauve: Claude's pick
     'unity': ('UY', 'Unity Railways', 'UNITY', 'A8437A', 'Unity Railways Company', 'https://en.wikipedia.org/wiki/List_of_Pennsylvania_railroads', 'PA'),   # rose: Claude's pick
     'vs': ('VS', 'Valley & Siletz', 'VS', '8A4B6E', 'Valley & Siletz Railroad', 'https://en.wikipedia.org/wiki/Valley_and_Siletz_Railroad', 'OR'),
     'yw': ('YW', 'Yreka Western', 'YW', 'B0412E', 'Yreka Western Railroad', 'https://en.wikipedia.org/wiki/Yreka_Western_Railroad', 'CA'),
     'vt': ('VT', 'Virginia & Truckee', 'VT', '3F6E6A', 'Virginia & Truckee Railway', 'https://en.wikipedia.org/wiki/Virginia_and_Truckee_Railroad', 'NV'),
     'qrr': ('QU', 'Quincy Railroad', 'QRR', 'B03A5B', 'Quincy Railroad', 'https://en.wikipedia.org/wiki/Quincy_Railroad', 'CA'),
     'tsr': ('WP', 'Tidewater Southern', 'TSR', 'EE7F2D', 'Tidewater Southern Railway', 'https://en.wikipedia.org/wiki/Tidewater_Southern_Railway', 'CA'),
     'cwr': ('CA', 'California Western', 'CWR', 'C99A1E', 'California Western Railroad', 'https://en.wikipedia.org/wiki/California_Western_Railroad', 'CA'),
     'tcgb': ('TG', 'Tucson, Cornelia & Gila Bend', 'TCGB', 'B8692E', 'Tucson, Cornelia & Gila Bend Railroad', 'https://en.wikipedia.org/wiki/Tucson,_Cornelia_and_Gila_Bend_Railroad', 'AZ'),
     'mne': ('MN', 'Manistee & Northeastern', 'MNE', '2E6B5E', 'Manistee & Northeastern Railway', 'https://en.wikipedia.org/wiki/Manistee_and_Northeastern_Railroad', 'MI'),
     'mo': ('MO', 'Manchester & Oneida', 'MO', 'A8324F', 'Manchester & Oneida Railway', 'https://en.wikipedia.org/wiki/Manchester_and_Oneida_Railway', 'IA'),
     'ssr': ('ST', 'Stewartstown Railroad', 'SSR', '4F6D2A', 'Stewartstown Railroad', 'https://en.wikipedia.org/wiki/Stewartstown_Railroad', 'PA'),
     'bar': ('AR', 'Bangor & Aroostook', 'BAR', '3A5FA0', 'Bangor & Aroostook Railroad', 'https://en.wikipedia.org/wiki/Bangor_and_Aroostook_Railroad', 'ME'),   # B&A blue: Claude's pick
     'sjlc': ('SJ', 'St. Johnsbury and Lake Champlain', 'SJLC', 'B8901C', 'St. Johnsbury and Lake Champlain Railroad', 'https://en.wikipedia.org/wiki/St._Johnsbury_and_Lake_Champlain_Railroad', 'VT'),   # a Boston & Maine subsidiary in 1948 (Brendan): drawn as B&M
     'bml': ('BF', 'Belfast & Moosehead Lake', 'BML', 'A0522D', 'Belfast & Moosehead Lake Railroad Company', 'https://en.wikipedia.org/wiki/Belfast_and_Moosehead_Lake_Railroad', 'ME'),   # sienna: Claude's pick
     'aa': ('AT', 'Arcade & Attica', 'AA', 'C9661A', 'Arcade & Attica Railroad Corporation', 'https://en.wikipedia.org/wiki/Arcade_and_Attica_Railroad', 'NY'),   # orange (it was teal, too near the Erie's green; Brendan, 24 Dec 2026)
     'dm': ('DK', 'Detroit & Mackinac', 'DM', 'C0472B', 'Detroit & Mackinac Railway', 'https://en.wikipedia.org/wiki/Detroit_and_Mackinac_Railway', 'MI'),   # burnt orange: Claude's pick
     'lsi': ('LS', 'Lake Superior & Ishpeming', 'LSI', '7A5C1E', 'Lake Superior & Ishpeming Railroad', 'https://en.wikipedia.org/wiki/Lake_Superior_and_Ishpeming_Railroad', 'MI'),   # iron-ore brown: Claude's pick
     'dmir': ('DI', 'Duluth, Missabe & Iron Range', 'DMIR', '5A6068', 'Duluth, Missabe & Iron Range Railway', 'https://en.wikipedia.org/wiki/Duluth,_Missabe_and_Iron_Range_Railway', 'MN'),   # iron grey (Brendan's suggestion, 20 Dec 2026)
     'fjg': ('FJ', 'Fonda, Johnstown & Gloversville', 'FJG', '2E6E6A', 'Fonda, Johnstown & Gloversville Railroad', 'https://en.wikipedia.org/wiki/Fonda,_Johnstown_and_Gloversville_Railroad', 'NY'),   # teal: Claude's pick
     'grsr': ('GV', 'Grasse River', 'GRSR', '4F7A4A', 'Grasse River Railroad Corporation', 'https://en.wikipedia.org/wiki/Grasse_River_Railroad', 'NY'),   # forest green: Claude's pick
     'nstl': ('NS', 'Norwood & St. Lawrence', 'NSTL', '8A4F7D', 'Norwood & St. Lawrence Railroad Company', 'https://en.wikipedia.org/wiki/Norwood_and_St._Lawrence_Railroad', 'NY'),   # plum: Claude's pick
     'npr': ('NA', 'Narragansett Pier', 'NPR', '2F7FA3', 'Narragansett Pier Railroad', 'https://en.wikipedia.org/wiki/Narragansett_Pier_Railroad', 'RI'),   # sea blue: Claude's pick
     'sv': ('SU', 'Suncook Valley', 'SV', '6A4C93', 'Suncook Valley Railroad', 'https://en.wikipedia.org/wiki/Suncook_Valley_Railroad', 'NH'),   # purple: Claude's pick; independent of the B&M since 1924 (Brendan)
     'hbt': ('HB', 'Huntingdon & Broad Top Mountain', 'HBT', '46688C', 'Huntingdon & Broad Top Mountain Railroad', 'https://en.wikipedia.org/wiki/Huntingdon_and_Broad_Top_Mountain_Railroad_and_Coal_Company', 'PA'),   # steel blue: Claude's pick
     'mec': ('A', 'Maine Central', 'MEC', 'B8901C', 'Maine Central Railroad', 'https://en.wikipedia.org/wiki/Maine_Central_Railroad', 'ME')}   # the Gull's kind and colour (on_build)
TZ = {'fcin': 'America/Chicago', 'onw': 'America/Chicago', 'wod': 'America/New_York', 'tg': 'America/Chicago', 'hbr': 'America/New_York', 'snd': 'America/New_York', 'talb': 'America/New_York', 'lop': 'America/New_York', 'bhse': 'America/Chicago', 'mpa': 'America/New_York', 'tfc': 'America/New_York', 'sct': 'America/Chicago', 'lsr': 'America/Chicago', 'nlg': 'America/Chicago', 'vgn': 'America/New_York', 'tc': 'America/Chicago', 'ebt': 'America/New_York', 'pn': 'America/New_York', 'bcg': 'America/New_York', 'ccr': 'America/New_York', 'wm': 'America/New_York', 'monon': 'America/Chicago', 'dti': 'America/New_York', 'ble': 'America/New_York', 'mga': 'America/New_York', 'lgv': 'America/New_York', 'unity': 'America/New_York', 'hbt': 'America/New_York', 'npr': 'America/New_York', 'sv': 'America/New_York', 'nstl': 'America/New_York', 'grsr': 'America/New_York', 'fjg': 'America/New_York', 'lsi': 'America/Chicago', 'dmir': 'America/Chicago', 'tcgb': 'America/Phoenix', 'mne': 'America/Detroit', 'dm': 'America/Detroit', 'mo': 'America/Chicago', 'ssr': 'America/New_York', 'bar': 'America/New_York', 'sjlc': 'America/New_York', 'bml': 'America/New_York', 'mec': 'America/New_York', 'aa': 'America/New_York'}    # feed agency time zones (the rest Pacific)
ab_lines.TZ_SHIFT['E'] = -10800                                    # Eastern time printed: three hours earlier on the Pacific clock (ab_table knows P, M, C)
TIE = {'mne': 300}                                                 # the Provemont branch starts 230 m off the main line at Solon
# M&NE Kaleva - Traverse City runs over the Chesapeake & Ohio (Mississippi Rails trace, sent by Brendan 5 Dec 2026), drawn in C&O colour (own 'co', Claude's pick of shade)
SHARED = {'Sebastian, Fla.': ('ACL_SEBASTIAN_FL', (-80.470529, 27.816697)), 'Frankfort, Ky.': ('CO_FRANKFORT_KY', (-84.874617, 38.198554)), 'Georgetown (Southern), Ky.': ('SOU_GEORGETOWN_KY', (-84.547006, 38.208886)), 'Paris, Ky.': ('LN_PARIS_KY', (-84.259989, 38.202457)), 'Oneida, Tenn.': ('SOU_ONEIDA_TN', (-84.51347, 36.498253)), 'Tremont, La.': ('IC_TREMONT_LA', (-92.46361, 32.520497)), 'Norfolk (Terminal Station), Va.': ('NW_NORFOLK_TERMINAL_STATION_VA', (-76.2819, 36.8431)), 'Charleston (N.Y.C. Station), W. Va.': ('NYC_CHARLESTON_W_VA', (-81.62528, 38.35115)),
          'Dundon, W. Va.': ('BO_DUNDON_WV', (-81.072307, 38.463177)), 'Baltimore (Pennsylvania Station), Md.': ('NH_BALTIMORE_PENNSYLVANIA_STATION_MD', (-76.615837, 39.307715)), 'Chicago (Dearborn Station), Ill.': ('CN_CHICAGO_DEARBORN_ILL', (-87.629208, 41.871672)),
          'Englewood, Ill.': ('WAB_ENGLEWOOD_63D_ST_IL', (-87.639635, 41.77985)), 'Indianapolis (Union Station), Ind.': ('NYC_INDIANAPOLIS_UNION_STATION_IND', (-86.15989, 39.762092)),
          'Louisville (Union Station), Ky.': ('PRR_LOUISVILLE_10TH_AND_BROADWAY_KY', (-85.769, 38.247)),
          'Unity Junction, Pa.': ('UNITY_UNITY_JUNCTION_PA', (-79.786287, 40.498132)), 'Brownsville, Pa.': ('NYC_BROWNSVILLE_PA', (-79.893398, 40.020926)), 'Latrobe, Pa.': ('PRR_LATROBE_PA', (-79.385449, 40.317841)),      # the station shared with the P. & L. E. and the Pennsylvania; the Pennsylvania's
          'Huntingdon, Pa.': ('PRR_HUNTINGDON_PA', (-78.0121, 40.4837)), 'Mt. Dallas, Pa.': ('PRR_MT_DALLAS_PA', (-78.39756, 40.01151)),      # the Pennsylvania's stations
          'Kingston, R.I.': ('NH_KINGSTON_R_I', (-71.560486, 41.484304)), 'Concord, N.H.': ('CP_CONCORD_N_H', (-71.536384, 43.210558)),      # the New Haven's and the Boston & Maine's stations
          'Montague, Calif.': ('SP_MONTAGUE_CA', (-122.5266009, 41.7281912)),     # the SP depot (Brendan); sp_lines HAND has the same point
          'Willits, Calif.': ('SP_WILLITS_CA', (-123.3506, 39.4103)),           # Willits depot (NWP; Claude, approximate); sp_lines HAND has the same point
          'Quincy Junction, Calif.': ('WP_QUINCY_JCT_CA', (-120.8898, 39.9597)),  # the WP station
          'Reno, Nev.': ('SP_RENO_NV', (-119.812208, 39.528795)),               # "at the R.R. station": the SP station
          'Gila, Ariz.': ('SP_GILA_AZ', (-112.725702, 32.944401)),              # the SP station (sp_build's point)
          'Oneida, Iowa': ('MILW_ONEIDA_IA', (-91.35551, 42.546139)),
          'Bangor, Me.': ('MEC_BANGOR_ME', (-68.76698, 44.79889)),            # Bangor Union Station (Maine Central): the B&A trains run in over the Maine Central
          'Brownville Junction, Me.': ('CP_BROWNVILLE_JUNCTION', (-69.06012, 45.34972)),
          # Maine Central (7 Dec 2026): the stations the Gull (on_build) and the CP already have, at their points
          'Boston (North Station), Mass.': ('CP_BOSTON_NORTH', (-71.061813, 42.365808)), 'Portland (Union Station), Me.': ('MEC_PORTLAND_UNION_ME', (-70.280786, 43.65258)),
          'Waterville, Me.': ('MEC_WATERVILLE_ME', (-69.628862, 44.557722)), 'Brunswick, Me.': ('MEC_BRUNSWICK_ME', (-69.966251, 43.911501)),
          'Oldtown, Me.': ('MEC_OLDTOWN_ME', (-68.643564, 44.932508)), 'Lincoln, Me.': ('MEC_LINCOLN_ME', (-68.505635, 45.36814)),
          'Mattawamkeag, Me.': ('CP_MATTAWAMKEAG', (-68.351646, 45.515745)), 'Danforth, Me.': ('MEC_DANFORTH_ME', (-67.867415, 45.657112)),
          'Forest, Me.': ('MEC_FOREST_ME', (-67.725211, 45.57094)), 'Lambert Lake, Me.': ('MEC_LAMBERT_LAKE_ME', (-67.525439, 45.543776)),
          'Vanceboro, Me.': ('CP_VANCEBORO', (-67.428709, 45.563546)), 'Lewiston, Me.': ('MEC_LEWISTON_ME', (-70.2195, 44.1003)),   # on_build GULL_PLACES
          'Danville Junction, Me.': ('CN_DANVILLE_JUNCTION', (-70.267529, 44.023554)),   # where the Grand Trunk (CN) crosses: one station (Claude; to confirm)
          'Northern Maine Junction, Me.': ('BAR_NORTHERN_MAINE_JUNCTION_ME', (-68.85786709958252, 44.78963632957481)),   # one station for the MEC and the B&A, where Brendan's connecting track meets the MEC (Brendan, 7 Dec 2026)
          'Dover, N.H.': ('MEC_DOVER_N_H', (-70.86374, 43.20803)),   # the Gull's Dover (on_build)
          'Yarmouth Junction, Me.': ('CN_YARMOUTH_JUNCTION', (-70.194349, 43.814418)),   # an official shared station, MEC and Grand Trunk (Brendan, 7 Dec 2026)
          'Burnham Junction, Me.': ('MEC_BURNHAM_JUNCTION_ME', (-69.42909, 44.69319)),   # joint MEC / B&ML station at the B&ML trace start (Brendan, 7 Dec 2026)
          'St. Johnsbury, Vt.': ('CP_ST_JOHNSBURY_VT', (-72.01512843651041, 44.41714455524072)),   # Union Station: CPR, MEC and StJ&LC, StJ&LC-owned (Brendan, 7 Dec 2026)
          # Detroit & Mackinac (Brendan, 14 Dec 2026): Bay City, the NYC station (the D&M used it; reached over Brendan's NYC connecting track); Cheboygan, a joint NYC - D&M station at the end of the D&M trace
          'Bay City, Mich.': ('NYC_BAY_CITY_MICH', (-83.88774, 43.604802)), 'Cheboygan, Mich.': ('NYC_CHEBOYGAN_MICH', (-84.48542021046163, 45.63996613808672)),
          'Eben, Mich.': ('CP_EBEN_JUNCTION_MICH', (-86.974, 46.3545)),   # LS&I: where the Soo Line crosses ("with Minneapolis, St. Paul & Sault Ste. Marie"): the Soo's Eben Junction station (Claude)
          'Duluth (Union Depot), Minn.': ('CN_DULUTH', (-92.1059, 46.7808)),   # Duluth Union Depot (the DW&P, GN, NP, Soo station)
          'Hibbing, Minn.': ('GN_HIBBING_MN', (-92.937847, 47.429447)),   # a Great Northern station, shared; the 1948 station at Brendan's point (Brendan, 20 Dec 2026). GN Mesabi trains: buses in 1948
          'Childwold, N.Y.': ('NYC_CHILDWOLD_N_Y', (-74.595079, 44.216548)),   # the NYC Adirondack Division station (Grasse River connection)
          'Norwood, N.Y.': ('RUT_NORWOOD_N_Y', (-74.984621, 44.75249)),   # the Rutland station (N&StL: connections with the NYC and the Rutland)
          'St. Johnsbury (Union Station), Vt.': ('CP_ST_JOHNSBURY_VT', (-72.01512843651041, 44.41714455524072))}   # the CP junction (B&A: freight service only, no calls)          # the Milwaukee Road station (milw_build's point); the CGW crossed there too
FE = {}
for k, (kind, label, agency, col, *_ ) in R.items():
    ab_lines.RAILS[k] = dict(kind=kind, label=label, own={'tsr': 'wp', 'sjlc': 'bm'}.get(k, k), agency=agency, color=col, pfx=agency)   # the Tidewater Southern: a WP subsidiary, drawn as WP (Brendan); the St. J. & L.C. a B&M subsidiary, drawn as B&M (Brendan, 7 Dec 2026)
    FE[k] = json.load(open(os.path.join(HERE, 'traces', 'shortlines', k + '.geojson')))['features']
    def _feed(add, k=k):
        for f in FE[k]: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', f['properties'].get('own'))
    ab_lines.EXT_GRAPH['sk:' + k] = (lambda f, te: lambda: ab_lines.make_graph(f, tie_end=te, tie_loose=60, tie_each=True))(_feed, TIE.get(k, 150))
def _c(k, i, j): return FE[k][i]['geometry']['coordinates'][j]
def _p(name, j, k='mec'): return [f for f in FE[k] if f['properties']['name'].startswith(name + ' (')][0]['geometry']['coordinates'][j]
# D.T.&I.: the track starts about a mile short of the printed mile 204.2, so three towns are pinned
ENDS = {'wod': {'Rosslyn, Va.': _c('wod', 0, 0), 'Bluemont Junction, Va.': _c('wod', 1, 0), 'Herndon, Va.': (-77.385893, 38.970479), 'Hamilton, Va.': (-77.65031, 39.144045), 'Purcellville, Va.': _c('wod', 2, -1)},      # Herndon, Hamilton: the depots stand (markers)
        'tg': {'Wood Junction, La.': _c('tg', 1, 0), 'Winnfield, La.': _c('tg', 1, -1)}, 'hbr': {'Hampton, S. C.': _c('hbr', 0, 0), 'H. & B. Junction, S. C.': _c('hbr', 1, 0), 'Cannadys, S. C.': (-80.619459, 33.054557)},      # Cannadys by the printed miles
        'fcin': {'Georgetown (F&C), Ky.': _c('fcin', 0, -1)}, 'onw': {'Gernt, Tenn.': _c('onw', 1, -1), 'East Jamestown, Tenn.': _c('onw', 5, -1), 'Jamestown, Tenn.': _c('onw', 5, 0)},
        'snd': {'Sandersville, Ga.': _c('snd', 0, -1), 'Tennille, Ga.': _c('snd', 0, 0)}, 'talb': {'Talbotton, Ga.': _c('talb', 0, 0), 'Junction City, Ga.': _c('talb', 0, -1)},
        'lop': {'Live Oak, Fla.': _c('lop', 0, 0), 'Mayo Junction, Fla.': _c('lop', 4, 0), 'Mayo, Fla.': (-83.183107, 30.051192), 'Foley Junction, Fla.': _c('lop', 5, 0), 'Foley, Fla.': _c('lop', 5, -1), 'Perry, Fla.': _c('lop', 3, -1)},      # Mayo by the printed miles
        'bhse': {'Milstead, Ala.': _c('bhse', 0, 0), 'Tallassee, Ala.': _c('bhse', 0, -1)},
        'mpa': {'Baltimore, Md.': _c('mpa', 0, 0), 'Delta, Pa.': _c('mpa', 1, -1), 'Dallastown, Pa.': _c('mpa', 3, -1), 'Yoe, Pa.': (-76.632909, 39.908258), 'York, Pa.': (-76.713941, 39.962414)},      # Baltimore: the end of Brendan's trace; Yoe and York by the printed miles
        'sct': {'Lilita, Ala.': _c('sct', 0, 0), 'Choctaw City, Ala.': _c('sct', 0, -1)}, 'tfc': {'Fellsmere, Fla.': _c('tfc', 0, -1)},      # the trace's ends
        'lsr': {'New Orleans, La.': (-90.056642, 29.968656), 'Poydras Junction, La.': (-89.891911, 29.86871), 'Paris Road Spur, La.': (-89.977104, 29.941177), 'Meraux, La.': (-89.952161, 29.930213), 'Story, La.': (-89.917798, 29.919592), 'Violet, La.': (-89.901811, 29.89952), 'Braithwaite, La.': (-89.95017, 29.86951)},      # New Orleans: Elysian Fields and St. Claude (Brendan, 26 Dec 2026): some 13.9 miles of track from Poydras Junction, printed 11.2; the stops between by their miles back from Poydras Junction
        'nlg': {'Hodge, La.': _c('nlg', 0, 0), 'Danville, La.': _c('nlg', 0, -1), 'Bienville, La.': _c('nlg', 1, -1)},
        'vgn': {'Carolina, Va.': (-76.25882, 36.819516), 'Roanoke, Va.': (-79.938589, 37.260869), 'D. B. Tower, W. Va.': _c('vgn', 7, -1)},   # Carolina by the miles from Suffolk; Roanoke: the Virginian's own station at Jefferson Street (Claude, approximate)
        'tc': {'Nashville, Tenn.': _c('tc', 0, -1), 'Lebanon, Tenn.': _c('tc', 1, -1), 'Harriman, Tenn.': _c('tc', 7, -1)},   # the trace's piece ends (Claude: the stations there)
        'ebt': {'Mount Union, Pa.': _c('ebt', 0, 0), 'Orbisonia, Pa.': _c('ebt', 0, -1), 'Robertsdale, Pa.': _c('ebt', 1, -1), 'Alvan, Pa.': _c('ebt', 2, -1)},   # the trace's piece ends (Claude: the stations there)
        'pn': {'Charlotte, N.C.': _c('pn', 4, -1), 'Gastonia, N.C.': _c('pn', 0, 0), 'Spartanburg, S.C.': _c('pn', 5, -1), 'Belton, S.C.': (-82.49025, 34.52862), 'Greenwood, S.C.': _c('pn', 6, 0)},   # the trace ends; Belton: where the Anderson line left
        'wm': {'Baltimore (Hillen Station), Md.': _c('wm', 12, -1), 'Hagerstown, Md.': (-77.7288, 39.6447), 'Cumberland, Md.': _c('wm', 7, -1), 'Durbin, W. Va.': _c('wm', 9, 0), 'Elkins, W. Va.': _c('wm', 9, -1)},   # Hagerstown by the printed miles (Claude)
        'monon': {'New Albany, Ind.': (-85.807632, 38.290769), 'Hammond, Ind.': (-87.520264, 41.619244), 'Louisville (Union Station), Ky.': (-85.769, 38.247), 'French Lick, Ind.': _c('monon', 13, 0), 'Orleans, Ind.': _c('monon', 13, -1), 'Bloomington, Ind.': (-86.5378, 39.1655)},
        'dti': {'Springfield, Ohio': _c('dti', 0, 0), 'South Charleston, Ohio': (-83.6344, 39.8236), 'Washington C. H., Ohio': (-83.4463, 39.5370), 'Greenfield, Ohio': (-83.3830, 39.3560), 'Jackson, Ohio': _c('dti', 1, -1)}, 'ble': {'Erie, Pa.': _c('ble', 0, -1), 'Osgood, Pa.': _c('ble', 3, 0), 'Greenville, Pa.': _c('ble', 5, -1), 'Mercer, Pa.': _c('ble', 8, -1), 'Pardoe, Pa.': (-80.134664, 41.21294),      # Pardoe: 5.0 printed miles from Mercer Junction
                'Branchton, Pa.': _c('ble', 11, 0), 'Butler, Pa.': _c('ble', 13, 0), 'North Bessemer, Pa.': (-79.788239, 40.494268)},      # 0.3 printed miles beyond Unity Junction (Claude; the others the Mississippi Rails piece ends)
        'bcg': {'Widen, W. Va.': _c('bcg', 0, -1)}, 'ccr': {'Reed, W. Va.': _c('ccr', 0, 0), 'Point Lick Junction, W. Va.': _c('ccr', 0, -1), 'Putney, W. Va.': _c('ccr', 1, -1), 'Rensford, W. Va.': _c('ccr', 2, -1)},
        'hbt': {}, 'mga': {'Fairmont, W. Va.': _c('mga', 4, -1)}, 'lgv': {'Ligonier, Pa.': _c('lgv', 0, -1)}, 'unity': {'Unity Junction, Pa.': _c('unity', 0, 0), 'Renton, Pa.': _c('unity', 0, -1)}, 'vs': {'Independence, Ore.': _c('vs', 0, 0), 'Valsetz, Ore.': _c('vs', 0, -1)},
        'yw': {'Yreka, Calif.': (-122.6300, 41.7315)},                            # Yreka depot (Claude, approximate; the track runs on south of town)
        'vt': {'Carson City, Nev.': _c('vt', 0, 0), 'Minden, Nev.': _c('vt', 4, -1)},
        'qrr': {'Quincy, Calif.': _c('qrr', 1, 0)},                                 # the downtown end (piece abandoned later)
        'tsr': {'Ortega, Calif.': (-(121 + 16 / 60 + 20.73 / 3600), 37 + 54 / 60 + 16.30 / 3600),   # the Ortega place name, by the line: the old stop (Brendan, 4 Dec 2026)
                'Escalon, Calif.': (-120.9974699, 37.7971034),                             # the trace nearest the town (Claude, approximate)
                'Modesto (9th & D St.), Calif.': (-(120 + 59 / 60 + 39.79 / 3600), 37 + 38 / 60 + 2.46 / 3600)},   # 9th and D Street (Brendan, 4 Dec 2026)
        'cwr': {'Fort Bragg, Calif.': _c('cwr', 0, 0), 'Alpine, Calif.': _c('cwr', 0, -1)},
        'tcgb': {'Ajo, Ariz.': _c('tcgb', 0, 0)},                                  # the trace end in Ajo (Claude: the depot, approximate)
        'mne': {'Manistee (River St.), Mich.': _c('mne', 0, 0),                    # the trace end (Claude, approximate: River Street station wanted)
                'Kaleva, Mich.': (-86.01197375637108, 44.375022122931256),          # the C&O / M&NE crossing (Claude: the station there, approximate)
                'Traverse City, Mich.': _c('mne', 0, -1),                          # the trace end (printed: the C&O station; Claude, approximate)
                "Hatch's, Mich.": _c('mne', 1, 0), 'Northport, Mich.': _c('mne', 1, -1),
                'Solon, Mich.': (-85.7622469108093, 44.80836507455414),             # the main line at the Provemont branch
                'Cedar City, Mich.': (-85.79294409809815, 44.84819920931114)},      # the Provemont branch nearest Cedar (Claude, approximate)
        'mo': {'Manchester, Iowa': _c('mo', 0, 0)},
        'dm': {'Pinconning, Mich.': (-83.952631, 43.853192),   # the D&M's own station (Brendan, 14 Dec 2026; the NYC's is separate)
               'National City, Mich.': _c('dm', 2, -1), 'Black River, Mich.': _c('dm', 6, -1), 'La Rocque, Mich.': _c('dm', 8, -1), 'Onaway, Mich.': _c('dm', 9, -1),
               'Rogers City, Mich.': _c('dm', 11, -1),
               'Posen, Mich.': (-83.703699, 45.264548)},   # 1.2 printed miles before Rogers City Junc. (the branch's start) on the main line (Claude)   # Mississippi Rails piece ends (Claude: the stations there, approximate); the rest by printed mileage
        'lsi': {'Munising, Mich.': _c('lsi', 0, -1), 'Princeton, Mich.': _c('lsi', 4, 0), 'Big Bay, Mich.': _c('lsi', 6, -1),
                'Little Lake, Mich.': _c('lsi', 4, -1), 'Lawson, Mich.': (-87.1461, 46.3274),   # Little Lake: piece end; Lawson: at the wye (Claude, approximate)
                'Marquette, Mich.': _c('lsi', 5, 0)},   # the trace's Marquette end, where the Big Bay and Lawson lines meet (Claude, approximate: the LS&I station wanted)
        'dmir': {'Two Harbors, Minn.': _c('dmir', 4, 0), 'Winton, Minn.': _c('dmir', 5, -1), 'Tower, Minn.': _c('dmir', 6, 0), 'Tower Junction, Minn.': _c('dmir', 3, -1),
                 'Allen Junction, Minn.': _c('dmir', 8, 0), 'Alborn, Minn.': _c('dmir', 65, 0), 'Coleraine, Minn.': _c('dmir', 67, 0), 'Eveleth, Minn.': _c('dmir', 93, -1),
                 'Virginia, Minn.': (-92.56226, 47.51592)},   # Mississippi Rails piece ends (Claude: the stations there, approximate); Virginia near the DW&P station (Claude)
        'fjg': {'Gloversville, N.Y.': _c('fjg', 0, -1), 'Broadalbin, N.Y.': _c('fjg', 2, -1)},   # Mississippi Rails piece ends (Claude, approximate)
        'grsr': {'Conifer, N.Y.': (-74.631630, 44.217007)},   # 2.0 printed miles along the trace (Claude)
        'npr': {'Narragansett Pier, R.I.': _c('npr', 0, -1)}, 'sv': {'Pittsfield, N.H.': _c('sv', 2, -1), 'Suncook, N.H.': _c('sv', 2, 0)},   # the trace ends (Claude, approximate)
        'nstl': {'Waddington, N.Y.': _c('nstl', 2, -1)},   # the trace end (Claude, approximate)
        'ssr': {'New Freedom, Pa.': _c('ssr', 0, 0), 'Stewartstown, Pa.': _c('ssr', 0, -1)},
        'bml': {'Belfast, Me.': _c('bml', 0, -1)},
        'aa': {'Attica, N.Y.': _c('aa', 1, -1), 'Curriers, N.Y.': _c('aa', 0, -1), 'Arcade, N.Y.': _c('aa', 0, 0)},   # Mississippi Rails piece ends
        'mec': {**{k: _p(*v) for k, v in {'Farmington, Me.': ('Livermore Falls ME to Farmington ME', -1), 'Livermore Falls, Me.': ('Leeds Jct to Livermore Falls ME', -1),
                'Leeds Junction, Me.': ('Leeds Jct to Livermore Falls ME', 0), 'Mechanic Falls, Me.': ('Mechanic Falls ME to Buckfield', 0),
                'Rumford Junction, Me.': ('Rumford Jct to Mechanic Falls ME', -1), 'Buckfield, Me.': ('Buckfield ME to Canton ME', 0), 'Canton, Me.': ('Canton ME to Chisholm ME', 0),
                'Rumford, Me.': ('Canton ME to Rumford ME', -1), 'Bath, Me.': ('Brunswick to Bath ME', -1), 'Rockland, Me.': ('Bath ME to Rockland ME', -1),
                'Washington Junction, Me.': ('Brewer ME to Washington Jct', 0), 'Ayers Junction, Me.': ('Ayers Jct ME to Washington Jct', -1), 'Calais, Me.': ('Calais ME to Milltown', 0),
                'Milltown, Me.': ('Calais ME to Milltown', -1), 'Intervale, N.H.': ('North Conway NH to Intervale NH', -1), 'Littleton and Bethlehem, N.H.': ('Littleton NH to Groveton VT', 0),
                'Lunenburg, Vt.': ('St. Johnsbury VT to Lunenburg VT', -1)}.items()},
        # Bangor (Brendan, 7 Dec 2026): no wye from the station towards the Penobscot bridge: the Brewer trains run out east to the end of the Bucksport line's stub and reverse
        'Bangor East (reversing point), Me.': (-68.75779, 44.80331),
        # North Conway (Brendan, 7 Dec 2026): the B&M station (the Mountaineer's "No. Conway") and the MEC station (approximate), two stations
        **{'No. Conway, N.H.': (-71.128931, 44.051878), 'North Conway, N.H.': (-71.124453, 44.054283)}},   # Mississippi Rails piece ends (Claude: the stations there, approximate)   # Mississippi Rails piece ends (Claude)
        'sjlc': {'St. Johnsbury, Vt.': _c('sjlc', 0, 0), 'Hardwick, Vt.': _c('sjlc', 1, -1), 'Morrisville, Vt.': _c('sjlc', 2, -1), 'Johnson, Vt.': _c('sjlc', 3, -1),
                 'Swanton, Vt.': (-73.143453, 44.919926)},   # Swanton: 39.7 printed miles along the Johnson - Maquam piece (Claude)   # Mississippi Rails piece ends (Claude)
        'bar': {'Northern Maine Junction, Me.': _c('bar', 25, -1),                 # Brendan's connecting track, its B&A end
                'Brownville, Me.': _c('bar', 5, -1), 'Houlton, Me.': _c('bar', 11, -1), 'Caribou, Me.': _c('bar', 12, -1), 'Limestone, Me.': _c('bar', 8, -1),
                'Phair, Me.': _c('bar', 13, 0), 'Fort Fairfield, Me.': _c('bar', 13, -1), 'Oakfield, Me.': _c('bar', 14, 0), 'Van Buren, Me.': _c('bar', 15, -1),
                'Fort Kent, Me.': _c('bar', 17, -1), 'St. Francis, Me.': _c('bar', 19, -1), 'Squa Pan, Me.': _c('bar', 20, 0), 'Stockholm, Me.': _c('bar', 20, -1),
                'Milo, Me.': _c('bar', 5, 0), 'Derby, Me.': (-68.94425476381859, 45.22721818551952),   # Milo: the Brownville piece's start; Derby: 1.4 printed miles before it (Claude)
                'Millinocket, Me.': _c('bar', 10, 0), 'East Millinocket, Me.': (-68.591217, 45.629169),   # 9.2 printed miles along the Medway line (Claude)
                'Greenville, Me.': _c('bar', 4, -1)}}   # Mississippi Rails piece ends (Claude: the stations there, approximate)
for k in R:
    ab_lines.EXT_PLACE[k] = (lambda k: lambda name: (SHARED[name][1][0], SHARED[name][1][1], 'the SP station' if SHARED[name][0].startswith('SP_') else 'the junction station', 400) if name in SHARED
                             else ((ENDS[k][name][0], ENDS[k][name][1], 'piece end', 300) if name in ENDS[k] else None))(k)
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, key, d=None):
        if key[0] not in R: return _G0(key, d)
        if key[1] in SHARED: return SHARED[key[1]][0]
        return R[key[0]][2] + '_' + re.sub(r'[^A-Z0-9]+', '_', key[1].split(' (')[0].split(',')[0].upper()).strip('_') + '_' + R[key[0]][6]
ab_lines.EXT_GID = _G()
DMIR_PTS = {'Tower, Minn.': tuple(_c('dmir', 6, 0)), 'Tower Junction, Minn.': tuple(_c('dmir', 3, -1)), 'Iron Junction, Minn.': (-92.603456, 47.418153),   # Brendan's approximate point (20 Dec 2026)
           
            'Hibbing, Minn.': (-92.937847, 47.429447), 'Virginia, Minn.': (-92.555945, 47.518695)}   # Virginia: the DM&IR track nearest the DW&P station (Claude, approximate)   # Mississippi Rails piece ends at the junctions (Claude, approximate); Hibbing: the 1948 station (Brendan, 20 Dec 2026)
TZNOTE = {**{k: ' Central time as printed (shown two hours earlier, on the Pacific clock).' for k in ('lsr', 'nlg', 'sct', 'bhse', 'tg', 'fcin', 'onw')}, **{k: ' Eastern time as printed (shown three hours earlier, on the Pacific clock).' for k in ('wod', 'mpa', 'tfc', 'lop', 'hbr', 'snd', 'talb')}, 'tc': ' Central time as printed (shown two hours earlier, on the Pacific clock).', 'wm': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).', 'monon': ' Central time as printed (shown two hours earlier, on the Pacific clock).', **{k: ' Eastern time as printed (shown three hours earlier, on the Pacific clock).' for k in ('vgn', 'ebt', 'pn', 'dti', 'ble', 'mga', 'lgv', 'unity', 'bcg', 'ccr')}, 'hbt': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).', 'npr': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).', 'sv': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).', 'nstl': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).', 'grsr': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).', 'fjg': ' Eastern time (shown three hours earlier, on the Pacific clock).', 'dmir': ' Central time as printed (shown two hours earlier, on the Pacific clock).', 'lsi': ' Central time as printed (shown two hours earlier, on the Pacific clock).', 'tcgb': ' Mountain time as printed (shown an hour earlier, on the Pacific clock).', 'mo': ' Central time as printed (shown two hours earlier, on the Pacific clock).',
          'aa': ' Eastern time as printed (shown three hours earlier, on the Pacific clock).',
          'mec': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'bml': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'sjlc': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'bar': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'dm': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'mne': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).', 'ssr': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).'}
def spec(k, short, long, dirs, rail=None, csv_='t001'):
    rail = rail or k
    return dict(key=k, rail=rail, graph='sk:' + rail, legs=[dict(csv=f'timetables_shortlines/{rail}_{csv_}.csv')], dirs=dirs, short=short, long=long,
                src=f'{R[rail][4]} (Official Guide, May 1948)', cols=None, shift=0, tzrows=True, tznote=TZNOTE.get(rail, ' Pacific time.'),
                names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
_WM = 'Western Maryland Railway (Official Guide, May 1948, tables dated April 25, 1948)'; _MX = 'Chicago, Indianapolis & Louisville Railway, the Monon (Official Guide, May 1948, table dated April 25, 1948)'
SPECS = [dict(spec('wod', 'W&OD', 'Rosslyn – Bluemont Junction – Purcellville', ['to Purcellville', 'to Rosslyn']), src='Washington & Old Dominion Railroad (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('tg', 'T&G', 'Tremont – Winnfield', ['to Winnfield', 'to Tremont']), src='Tremont & Gulf Railway (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('hbr', 'H&B', 'Hampton – Cannadys', ['to Cannadys', 'to Hampton']), src='Hampton & Branchville Railroad (Official Guide, May 1948, note dated January, 1948)'),
         dict(spec('snd', 'Sandersville', 'Sandersville – Tennille', ['to Tennille', 'to Sandersville']), src='Sandersville Railroad (Official Guide, May 1948, note dated April, 1948)'),
         dict(spec('fcin', 'F&C', 'Frankfort – Georgetown – Paris', ['to Paris', 'to Frankfort']), src='Frankfort & Cincinnati Railway (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('onw', 'O&W', 'Oneida – Jamestown', ['to Jamestown', 'to Oneida']), src='Oneida & Western Railroad (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('talb', 'Talbotton', 'Talbotton – Junction City', ['to Junction City', 'to Talbotton']), src='Talbotton Railroad (Official Guide, May 1948, note dated March, 1948)'),
         dict(spec('lop', 'LOP&G', 'Live Oak – Mayo Junction – Perry', ['to Perry', 'to Live Oak']), src='Live Oak, Perry & Gulf Railroad (Official Guide, May 1948, table dated April, 1948)'),
         dict(spec('lop_my', 'LOP&G', 'Mayo Junction – Mayo', ['to Mayo', 'to Mayo Junction'], rail='lop', csv_='t002'), src='Live Oak, Perry & Gulf Railroad (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('bhse', 'B&SE', 'Milstead – Tallassee', ['to Tallassee', 'to Milstead']), src='Birmingham & Southeastern Railroad (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('mpa', 'M&P', 'Baltimore – Bel Air – Delta – York', ['to York', 'to Baltimore']), force=[('Red Lion, Pa.', 'Dallastown, Pa.'), ('Dallastown, Pa.', 'Yoe, Pa.')], src='Maryland & Pennsylvania Railroad (Official Guide, May 1948, table dated April 25, 1948)'),
         dict(spec('sct', 'S&C', 'Lilita – Bellamy – Choctaw City', ['to Choctaw City', 'to Lilita']), src='Sumter & Choctaw Railway (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('tfc', 'TFC', 'Fellsmere – Sebastian', ['to Sebastian', 'to Fellsmere']), src='Trans Florida Central Railroad (Official Guide, May 1948, note dated March, 1948)'),
         dict(spec('wm', 'WM', 'Baltimore – Hagerstown – Cumberland', ['to Hagerstown and Cumberland', 'to Baltimore']), src=_WM),
         dict(spec('wm_el', 'WM', 'Cumberland – Thomas – Elkins', ['to Elkins', 'to Cumberland'], rail='wm', csv_='t003'), src=_WM),
         dict(spec('wm_du', 'WM', 'Elkins – Durbin', ['to Durbin', 'to Elkins'], rail='wm', csv_='t004'), src=_WM),
         dict(spec('monon', 'Monon', 'Chicago – Monon – Indianapolis', ['to Indianapolis', 'to Chicago']), src=_MX),
         dict(spec('monon_lv', 'Monon', 'Chicago – Lafayette – Bloomington – Louisville', ['to Louisville', 'to Chicago'], rail='monon', csv_='t002'), src=_MX),
         dict(spec('monon_fl', 'Monon', 'Bloomington – Orleans – French Lick', ['to French Lick', 'to Bloomington'], rail='monon', csv_='t003'), src=_MX),
         spec('vs', 'V&S', 'Independence – Valsetz', ['to Valsetz', 'to Independence']),
         spec('yw', 'YW', 'Yreka – Montague', ['to Montague', 'to Yreka']),
         spec('vt', 'V&T', 'Reno – Carson City – Minden', ['to Minden', 'to Reno']),
         spec('qrr', 'Quincy RR', 'Quincy – Quincy Junction', ['to Quincy Junction', 'to Quincy']),
         spec('tsr', 'Tidewater Southern', 'Ortega – Escalon – Modesto', ['to Modesto', 'to Ortega']),
         spec('cwr', 'CWR', 'Fort Bragg – Willits', ['to Willits', 'to Fort Bragg']),
         spec('tcgb', 'TC&GB', 'Ajo – Gila', ['to Gila', 'to Ajo']),
         spec('mne', 'M&NE', 'Manistee – Kaleva – Traverse City', ['to Traverse City', 'to Manistee']),
         spec('mne_np', 'M&NE', 'Traverse City – Northport', ['to Northport', 'to Traverse City'], rail='mne', csv_='t002'),
         spec('mne_cc', 'M&NE', 'Traverse City – Cedar City', ['to Cedar City', 'to Traverse City'], rail='mne', csv_='t003'),
         dict(spec('dm', 'D&M', 'Bay City – Alpena – Posen – Cheboygan', ['to Alpena and Cheboygan', 'to Alpena and Bay City']), src='Detroit & Mackinac Railway, Main Line (Official Guide page, table dated February 1, 1948)'),
         dict(spec('dm_rc', 'D&M', 'Posen – Rogers City (Rogers City Branch)', ['to Rogers City', 'to Posen'], rail='dm', csv_='t002'), src='Detroit & Mackinac Railway, Rogers City Branch (Official Guide page, table dated February 1, 1948)'),
         dict(spec('lsi', 'LS&I', 'Munising – Lawson – Little Lake – Princeton', ['to Princeton', 'to Munising']), src='Lake Superior & Ishpeming Railroad (Official Guide page, table dated March, 1948)'),
         dict(spec('lsi_mq', 'LS&I', 'Lawson – Marquette', ['to Marquette', 'to Lawson'], rail='lsi', csv_='t002'), src='Lake Superior & Ishpeming Railroad (Official Guide page, table dated March, 1948)'),
         dict(spec('lsi_bb', 'LS&I', 'Marquette – Big Bay (Big Bay Branch)', ['to Big Bay', 'to Marquette'], rail='lsi', csv_='t003'), src='Lake Superior & Ishpeming Railroad, Big Bay Branch (Official Guide page, table dated March, 1948)'),
         dict(spec('dmir', 'DM&IR', 'Duluth – Proctor – Iron Junction – Hibbing', ['to Hibbing', 'to Duluth']), places=DMIR_PTS, src='Duluth, Missabe & Iron Range Railway (Official Guide page, table dated November 30, 1947)'),
         dict(spec('dmir_vr', 'DM&IR', 'Duluth – Two Harbors – Tower – Ely – Winton', ['to Ely and Winton', 'to Duluth'], rail='dmir', csv_='t002'), places=DMIR_PTS, force=[('Tower, Minn.', 'Winton, Minn.')], src='Duluth, Missabe & Iron Range Railway (Official Guide page, table dated November 30, 1947)'),
         dict(spec('dmir_co', 'DM&IR', 'Alborn – Coleraine (Coleraine Branch)', ['to Coleraine', 'to Alborn'], rail='dmir', csv_='t003'), src='Duluth, Missabe & Iron Range Railway (Official Guide page, table dated November 30, 1947)'),
         dict(spec('dmir_ev', 'DM&IR', 'Iron Junction – Eveleth – Virginia', ['to Virginia', 'to Iron Junction'], rail='dmir', csv_='t004'), places=DMIR_PTS, src='Duluth, Missabe & Iron Range Railway (Official Guide page, table dated November 30, 1947)'),
         dict(spec('fjg', 'FJ&G', 'Gloversville – Broadalbin', ['to Broadalbin', 'to Gloversville']), src='Fonda, Johnstown & Gloversville Railroad (Official Guide note, Between Gloversville and Broadalbin)'),
         dict(spec('grsr', 'GRR', 'Childwold – Conifer', ['to Conifer', 'to Childwold']), src='Grasse River Railroad Corporation (Official Guide page, table dated April 25, 1948)'),
         dict(spec('nstl', 'N&StL', 'Norwood – Norfolk – Waddington', ['to Waddington', 'to Norwood']), src='Norwood & St. Lawrence Railroad Company (Official Guide page, table dated April, 1948)'),
         dict(spec('npr', 'NPier', 'Kingston – Narragansett Pier', ['to Narragansett Pier', 'to Kingston']), src='Narragansett Pier Railroad (Official Guide, May 1948, table dated April 25, 1948)'),
         dict(spec('sv', 'Suncook Valley', 'Concord – Suncook – Pittsfield', ['to Pittsfield', 'to Concord']), src='Suncook Valley Railroad (Official Guide, May 1948; stops from the B&M timetable of April 1949)'),
         dict(spec('dti', 'DT&I', 'Springfield – Waverly – Jackson', ['to Jackson', 'to Springfield']), src='Detroit, Toledo & Ironton Railroad (Official Guide, May 1948, table dated August 1, 1942)'),
         dict(spec('ble', 'B&LE', 'Erie – Greenville – Butler – North Bessemer', ['to North Bessemer', 'to Erie']), force=[('Mercer, Pa.', 'Pardoe, Pa.')], src='Bessemer & Lake Erie Railroad (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('mga', 'Monongahela', 'Brownsville – Morgantown – Fairmont', ['to Fairmont', 'to Brownsville']), src='Monongahela Railway (Official Guide, May 1948, table dated September, 1947)'),
         dict(spec('lgv', 'Ligonier Valley', 'Latrobe – Ligonier', ['to Ligonier', 'to Latrobe']), src='Ligonier Valley Railroad (Official Guide, May 1948, table dated April 25, 1948)'),
         dict(spec('bcg_w', 'BC&G', 'Dundon – Widen', ['to Widen', 'to Dundon'], rail='bcg'), src='Buffalo Creek & Gauley Railroad (Official Guide, May 1948, note dated March, 1948)'),
         dict(spec('ccr', 'CCRR', 'Reed – Putney', ['to Putney', 'to Reed']), src="Campbell's Creek Railroad (Official Guide, May 1948, table dated November, 1947)"),
         dict(spec('ccr_rn', 'CCRR', 'Reed – Rensford', ['to Rensford', 'to Reed'], rail='ccr', csv_='t002'), src="Campbell's Creek Railroad (Official Guide, May 1948, table dated November, 1947)"),
         dict(spec('ccr_rp', 'CCRR', 'Rensford – Putney', ['to Putney', 'to Rensford'], rail='ccr', csv_='t003'), src="Campbell's Creek Railroad (Official Guide, May 1948, table dated November, 1947)"),
         dict(spec('unity', 'Unity', 'Unity Junction – Renton', ['to Renton', 'to Unity Junction']), src='Unity Railways Company (Official Guide, May 1948, note dated March, 1948)'),
         dict(spec('hbt', 'H&BTM', 'Huntingdon – Saxton – Mt. Dallas', ['to Mt. Dallas', 'to Huntingdon']), src='Huntingdon & Broad Top Mountain Railroad (Official Guide, May 1948, table dated April 25, 1948)'),
         dict(spec('vgn', 'VGN', 'Norfolk – Victoria – Roanoke', ['to Roanoke', 'to Norfolk']), src='Virginian Railway (Official Guide, May 1948, table dated May 4, 1945)'),
         dict(spec('vgn_w', 'VGN', 'Roanoke – Mullens – Charleston', ['to Charleston', 'to Roanoke'], rail='vgn', csv_='t002'), src='Virginian Railway (Official Guide, May 1948, table dated August 5, 1945)'),
         dict(spec('tc', 'TC', 'Nashville – Lebanon – Cookeville – Harriman', ['to Harriman', 'to Nashville']), src='Tennessee Central Railway (Official Guide, May 1948, table dated July 13, 1947)'),
         dict(spec('lsr', 'LSRR', 'New Orleans – Braithwaite', ['to Braithwaite', 'to New Orleans']), force=[('New Orleans, La.', 'Paris Road Spur, La.'), ('New Orleans, La.', 'Meraux, La.'), ('Paris Road Spur, La.', 'Meraux, La.')], src='Louisiana Southern Railway (Official Guide, May 1948, table dated March, 1948)'),
         dict(spec('nlg', 'NL&G', 'Hodge – Danville – Bienville', ['to Bienville', 'to Hodge']), src='North Louisiana & Gulf Railroad (Official Guide, May 1948, table dated October, 1947)'),
         dict(spec('ebt', 'EBT', 'Mount Union – Orbisonia – Robertsdale – Alvan', ['to Robertsdale and Alvan', 'to Orbisonia and Mount Union']), src='East Broad Top Railroad & Coal Co. (Official Guide, May 1948, table dated April 26, 1948)'),
         dict(spec('pn', 'P&N', 'Charlotte – Gastonia', ['to Gastonia', 'to Charlotte']), src='Piedmont & Northern Railway (Official Guide, May 1948, table dated June 1, 1947)'),
         dict(spec('pn_sc', 'P&N', 'Spartanburg – Greenville – Greenwood', ['to Greenwood', 'to Spartanburg'], rail='pn', csv_='t002'), src='Piedmont & Northern Railway (Official Guide, May 1948, table dated June 1, 1947)'),
         spec('mo', 'M&O', 'Manchester – Oneida', ['to Oneida', 'to Manchester']),
         spec('ssr', 'Stewartstown RR', 'New Freedom – Stewartstown', ['to Stewartstown', 'to New Freedom']),
         spec('bar', 'B&A', 'Bangor – Houlton – Caribou – Van Buren', ['to Van Buren', 'to Bangor']),
         spec('bar_fk', 'B&A', 'Van Buren – Fort Kent', ['to Fort Kent', 'to Van Buren'], rail='bar', csv_='t002'),
         spec('bar_li', 'B&A', 'Caribou – Limestone', ['to Limestone', 'to Caribou'], rail='bar', csv_='t003'),
         spec('bar_as', 'B&A', 'Oakfield – Ashland – Fort Kent – St. Francis', ['to Fort Kent and St. Francis', 'to Oakfield'], rail='bar', csv_='t004'),
         spec('bar_sp', 'B&A', 'Squa Pan – Washburn – Van Buren', ['to Van Buren', 'to Squa Pan'], rail='bar', csv_='t005'),
         spec('bar_gv', 'B&A', 'Derby – Dover-Foxcroft – Greenville', ['to Greenville', 'to Derby'], rail='bar', csv_='t006'),
         spec('bar_ff', 'B&A', 'Phair – Fort Fairfield', ['to Fort Fairfield', 'to Phair'], rail='bar', csv_='t007'),
         spec('bar_em', 'B&A', 'Millinocket – East Millinocket', ['to East Millinocket', 'to Millinocket'], rail='bar', csv_='t009'),
         spec('sjlc', 'StJ&LC', 'St. Johnsbury – Cambridge Junction – Swanton', ['to Swanton', 'to St. Johnsbury']),
         spec('bml', 'B&ML', 'Burnham Junction – Belfast', ['to Belfast', 'to Burnham Junction']),
         spec('aa', 'A&A', 'Attica – Arcade', ['to Arcade', 'to Attica']),
         spec('mec', 'MEC', 'Boston – Portland – Brunswick – Augusta – Waterville – Bangor', ['to Bangor', 'to Portland and Boston'], csv_='t002'),
         spec('mec_bv', 'MEC', 'Bangor – Mattawamkeag – Vanceboro', ['to Vanceboro', 'to Bangor'], rail='mec', csv_='t002v'),
         dict(spec('mec_ca', 'MEC', 'Bangor – Ellsworth – Machias – Calais', ['to Calais', 'to Bangor'], rail='mec', csv_='t007'), via=[('Bangor, Me.', 'Bangor East (reversing point), Me.', 0.4)]),
         spec('mec_lw', 'MEC', 'Boston – Portland – Lewiston – Waterville – Bangor', ['to Bangor', 'to Portland and Boston'], rail='mec', csv_='t004'),
         spec('mec_fa', 'MEC', 'Portland – Lewiston – Leeds Junction – Farmington', ['to Farmington', 'to Portland'], rail='mec', csv_='t001'),
         spec('mec_ru', 'MEC', 'Lewiston – Mechanic Falls – Canton – Rumford', ['to Rumford', 'to Lewiston'], rail='mec', csv_='t006'),
         spec('mec_lr', 'MEC', 'Livermore Falls – Canton – Rumford', ['to Rumford', 'to Livermore Falls'], rail='mec', csv_='t006b'),
         spec('mec_ro', 'MEC', 'Portland – Brunswick – Bath – Rockland', ['to Rockland', 'to Portland'], rail='mec', csv_='t005'),
         dict(spec('mec_md', 'MEC', 'Portland – Crawford Notch – St. Johnsbury', ['to St. Johnsbury', 'to Portland'], rail='mec', csv_='t010'), force=[('Portland (Union Station), Me.', 'North Conway, N.H.'), ('North Conway, N.H.', 'Intervale, N.H.')]),   # North Conway at Brendan's point
         dict(spec('mec_mt', 'MEC', 'Boston – Conway – Crawford Notch – Littleton and Bethlehem (the Mountaineer)', ['to Littleton and Bethlehem', 'to Boston'], rail='mec', csv_='t008'), force=[('Boston (North Station), Mass.', 'Dover, N.H.'), ('Dover, N.H.', 'No. Conway, N.H.')])]
if __name__ == '__main__':
    if os.environ.get('SL_DRY'):
        for S in SPECS: rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] not in {S['key'] for S in SPECS}]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        vd = json.load(open(vp))
        for L in vd['lines']:
            if L['key'] in ('vgn', 'vgn_w'): L['livery'] = 'vgn'         # the yellow stripe along the cars
        open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for k, (kind, label, agency, col, full, url, st) in R.items():
                if not any(r[0] == agency for r in rows): csv.writer(fh).writerow([agency, full, url, TZ.get(k, 'America/Los_Angeles'), 'en', ''])
