"""Wabash Railroad, Official Guide, May 1948 (tables dated April 25, 1948; Brendan's images, 22 Dec 2026; private repo scans/og1948_wab/), transcribed here (Claude) and written as ab_table CSVs. Central standard time; light a.m., bold p.m.
Every lettered sign on page 249 (a b f h i j n r t u y z and the square, sharp, natural) is a stop on signal: entered [f]. q Tuesday, Thursday, Saturday; the check mark Monday, Wednesday, Friday.
FREIGHT: the columns headed "Fht." (Nos. 70, 71, 74, 75, 76, 99) are transcribed but left out: freight trains, with no sign or note that they carry passengers (Brendan, 22 Dec 2026). Printed 'Roddick' is Reddick. Table 11, p. 249: Nos. 1, 2, 3, 4 go on to and from Detroit by Table 12 and are entered there, whole.
Page 250 (Tables 13 and 14 dated September 28, 1947): Eastern time from Montpelier and Antwerp east. Table 12's Toledo row is Nos. 12 and 13 of Table 14 (Fort Wayne - Toledo). Table 13 (Detroit - Chicago) repeats Table 12 to Fort Wayne; its
Pennsylvania part (Fort Wayne - Chicago Union Station) is wab_t013prr.csv. The condensed Tables 1, 2, 3 and 10 (Brendan, 22 Dec 2026) agree with these at every time they print, and give the names: No. 4 Detroit Special, 2 Detroit Limited, 1 St. Louis Special, 3 St. Louis Limited, 7 and 8 The Red Bird; Nos. 1 and 4 are also
The Chicago Arrow and The Detroit Arrow (Detroit - Chicago): the through train goes to the larger city (Brendan, 7 Dec 2026), Chicago, and the St. Louis train of the same number is drawn from and to Fort Wayne. Champaign and Urbana are reached by the Illini Coach Company's bus: left out. Page 251: No. 9's stop at St. Charles (4.36 p.m., on signal Fridays only, for Mexico and west) and No. 11's at Salisbury (signs only, no time) are left out; Nos. 11 and 14 are
in Tables 17 and 18 (page 252), whole; No. 14's calls at Moravia and Salisbury's signs without a time are left out; Table 19 is a bus; the Union Pacific's trains west of Kansas City (Nos. 9 and 10, the City of St. Louis, run through) are on file with the Union Pacific; the Excelsior Springs motor service is a bus. Oakley's mile is 121.0 in Table 11, 118.2 in Table 12."""
import os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FREIGHT = False
S = """0 St. Louis|5.6 Delmar Boulevard|8.3 Granite City|11.3 Nameoki|13.8 Mitchell|21.8 Edwardsville|32.6 Worden|38.5 Staunton|44.2 Mt. Olive|52.3 Litchfield|63.3 Raymond|66.6 Harvel|72.6 Morrisonville|76.4 Palmer|84.8 Taylorville|93.5 Stonington|99.0 Blue Mound|104.9 Boody|113.2 Decatur|
114.3 East Decatur|121.0 Oakley|125.1 Cerro Gordo|133.4 Bement|140.7 Monticello|146.4 Lodge|149.6 Galesville|154.5 Mansfield|158.4 Blue Ridge|160.6 Osman|162.3 Lotus|165.5 Foosland|173.6 Gibson City|181.7 Sibley|186.3 Strawn|193.3 Forrest|198.3 Wing|203.3 Saunemin|209.1 Emington|213.5 Campus|
219.7 Reddick|225.9 Essex|231.5 Custer Park|232.8 Ritchie|238.7 Symerton|246.1 Manhattan|251.1 Brisbane|252.1 Steele|255.6 Marley|262.5 Orland Park|264.5 Southmoor|265.8 Palos Park|267.9 Worth|269.3 Chicago Ridge|270.9 Oak Lawn|273.5 Ashburn|274.9 Landers|275.6 Western Avenue|276.6 Ashland Avenue|
277.1 Racine Avenue|277.6 Halsted Street|279.1 Englewood (63d St.)|281.1 Forty-seventh Street|285.7 Chicago"""
S = [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in S.replace('\n', '').split('|')]; N = [n for _, n in S]
MAJOR = {'St. Louis', 'Granite City', 'Litchfield', 'Taylorville', 'Decatur', 'Bement', 'Monticello', 'Gibson City', 'Forrest', 'Englewood (63d St.)', 'Chicago'}
# number, direction, days, name, first station, cells in the train's order ('x/y' arrive / leave, 'f' on signal, '-' passes); a time takes the half of the day by running on from the first
T = [(12, 'down', 'ex Sun', '', 'Decatur', '12.45a - - f12.59 1.10 1.25 f1.33 f1.38 1.48 f1.54 f1.57 f2.00 f2.06 2.24 f2.36 f2.44 2.56/3.06 f3.17 f3.28 f3.39 f3.49 f4.00 f4.11 f4.22 f4.26 f4.37 4.59 f5.09 f5.11 f5.19 5.55 - 6.01 6.05 6.08 6.16 6.22 6.25 6.27 6.30 6.32 6.35 6.39 6.44 6.57'),
     (18, 'down', 'daily', '', 'St. Louis', '11.30p 11.46 f12.14 - - f12.32 - - - 1.15 - - - - 1.59 - - - 2.35/2.45 - - - - f3.22 - - - - - - - f4.05 - - 4.32/4.36 - - - - - - - - - - - - - f6.18 - - - - - - - - - - - 6.54 f6.59 7.10'),
     (24, 'down', 'daily', 'Blue Bird', 'St. Louis', '4.45p 4.58 f5.22 - - - - - - f6.04 - - - - f6.33 - - - 7.02/7.05' + ' -' * 41 + ' 9.55 - 10.10'),
     (10, 'down', 'daily', 'Banner Blue', 'St. Louis', '12.00p 12.13 f12.37 - - f12.50 - - - f1.19 - - - - f1.49 - - - 2.17/2.22 - - - - f2.53' + ' -' * 10 + ' 3.50' + ' -' * 25 + ' 5.25 - 5.40'),
     (11, 'up', 'daily', 'Banner Blue', 'Chicago', '11.15a - 11.29' + ' -' * 25 + ' 12.57' + ' -' * 10 + ' f1.49 - - - - 2.22/2.27 - - - f2.55 - - - - f3.25 - - - f3.56 - - f4.10 4.37 4.55'),
     (21, 'up', 'daily', 'Blue Bird', 'Chicago', '4.35p - f4.49' + ' -' * 41 + ' 7.34/7.37 - - - f8.05 - - - - f8.34 - - - - - - f9.16 9.42 10.00'),
     (13, 'up', 'ex Sun', '', 'Chicago', '4.40p 4.49 4.54 4.57 4.59 5.03 5.06 5.08 5.12 5.16 5.19 5.22 5.26 - 5.32 f5.41 - f5.46 f5.52 f6.00 f6.06 f6.08 f6.14 f6.20 f6.26 f6.30 f6.36 f6.41 6.46/6.49 f7.00 f7.07 7.18 f7.38 f7.42 f7.53 f7.56 f8.00 f8.05 f8.09 8.17 8.27 f8.36 - - 8.50'),
     (17, 'up', 'daily', '', 'Chicago', '11.15p - 11.29' + ' -' * 25 + ' 1.15/1.22 - - 1.49 - - - - - - - 2.44 - - - - 3.35/3.45 - - - 4.25 - - - - 5.11 f5.22 f5.33 - 6.02 - - f6.23 6.51 7.15')]
F = [('76', 'down', 'Tue,Thu,Sat', 'Mt. Olive', '8.10a 9.00 9.45 10.00 10.20 10.30 12.15 12.50 1.15 1.30 2.00'),
     ('74', 'down', 'Mon,Wed,Fri', 'Bement', '7.50a 8.20 8.35 8.50 9.05 9.20 9.30 9.40 9.55 10.35 11.05 11.20 11.50'),
     ('74', 'down', 'Tue,Thu,Sat', 'Forrest', '6.00a 6.30 6.45 6.59 7.15 7.30 7.45 f7.59 8.05 8.25 8.45 9.05 - f9.25 9.55 - 10.05 10.15 10.30 f10.40 10.50 11.15'),
     ('99', 'up', 'ex Sun', 'Decatur', '6.00a 6.16 6.26 6.36 6.52 7.08 7.18 7.30 7.40 8.10 8.30 8.42 8.52 10.35 f10.50 f10.58 11.05'),
     ('75', 'up', 'Mon,Wed,Fri', 'Landers', '8.00a 8.05 8.15 8.20 8.25 8.30 - 8.38 f8.50 - 9.20 9.45 10.08 10.27 f10.35 10.50 11.05 11.25 11.35 11.45 11.55 12.30'),
     ('75', 'up', 'Tue,Thu,Sat', 'Forrest', '7.30a 7.55 8.31 9.20 9.40 9.46 9.50 9.56 10.30 10.40 10.50 11.05 11.45')]
# Table 12 (with the Table 11 stations west of Decatur, whose signal stops Nos. 1, 3 and 4 print there)
S12 = S[:19] + [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in """114.3 East Decatur|118.2 Oakley|125.1 Cerro Gordo|133.4 Bement|140.2 Ivesdale|146.3 Sadorus|150.8 Tolono|156.6 Philo|161.2 Sidney|167.3 Homer|174.1 Fairmount|181.0 Catlin|184.9 Tilton|187.1 Danville|194.5 State Line|199.9 Marshfield|
203.8 West Lebanon|209.0 Williamsport|211.9 Attica|216.5 Riverside|223.4 West Point|233.3 Lafayette|241.3 Buck Creek|244.9 Colburn|250.1 Delphi|256.6 Rockfield|260.9 Burrows|270.3 Logansport|279.5 New Waverly|286.2 Peru|294.5 Rich Valley|299.9 Wabash|305.5 Lagro|312.5 Andrews|318.3 Huntington|
327.1 Roanoke|342.3 Fort Wayne|348.5 New Haven|373.9 Butler|391.9 Montpelier|399.0 Kunkle|402.7 Alvordton|408.8 Munson|415.2 North Morenci|418.6 Seneca|422.8 Sand Creek|429.6 Adrian|436.4 Holloway|441.5 Britton|446.2 Cone|451.1 Milan|456.9 Whittaker|460.2 Willis|464.6 Belleville|469.4 Romulus|
481.8 Oakwood|488.8 Detroit""".replace('\n', '').split('|')]
# the stations a train calls at, by name: 'Station=time'
T12 = [(2, 'down', 'daily', 'Detroit Limited', '', 'St. Louis=6.15p; Delmar Boulevard=6.30; Granite City=f6.56; Edwardsville=7.14; Litchfield=7.53; Taylorville=8.30; Decatur=9.05/9.20; Tolono=10.11; Danville=11.10; Attica=f11.45; Lafayette=12.21; Logansport=1.32; Peru=2.00/2.10; Wabash=2.37; Huntington=3.10; '
                          'Fort Wayne=3.52/4.14; Montpelier=6.17/6.20; Adrian=7.04; Milan=f7.29; Detroit=8.30'),
       ('4:s', 'down', 'daily', 'Detroit Special', '', 'St. Louis=9.15a; Delmar Boulevard=9.29; Granite City=f9.54; Edwardsville=10.10; Staunton=f10.27; Litchfield=10.44; Taylorville=11.19; Decatur=11.52/11.57; Tolono=12.47; Homer=f1.09; Danville=1.45; Williamsport=2.14; Attica=2.21; Lafayette=2.55; Delphi=3.20; Logansport=3.49; '
                          'Peru=4.12/4.20; Wabash=4.44; Andrews=5.03; Huntington=5.20; Fort Wayne=6.02'),
       ('4', 'down', 'daily', 'The Detroit Arrow', '', 'Fort Wayne=6.36p; Adrian=9.03; Detroit=10.25'),
       (8, 'down', 'daily', 'The Red Bird', '', 'Fort Wayne=11.41a; Montpelier=1.28/1.29; Adrian=2.08; Detroit=3.25'),
       (44, 'down', 'daily', 'Fort Wayne=2.30a; Butler=f3.14; Montpelier=4.40/4.45; Alvordton=f5.01; Adrian=5.45; Britton=f6.05; Milan=f6.20; Belleville=f6.45; Romulus=f7.00; Detroit=7.35'),
       ('1', 'up', 'daily', 'The Chicago Arrow', '', 'Detroit=8.05a; Adrian=9.14; Montpelier=9.54/9.55; Fort Wayne=9.50'),
       ('1:s', 'up', 'daily', 'St. Louis Special', '', 'Fort Wayne=10.05a; Huntington=10.40; Wabash=11.03; Peru=11.20/11.28; Logansport=11.52; Delphi=12.17; Lafayette=12.43; Attica=1.07; Williamsport=1.13; Danville=1.50; Catlin=f2.10; Fairmount=f2.20; Homer=f2.30; Sidney=f2.40; '
                        'Philo=f2.48; Tolono=2.58; Sadorus=f3.06; Ivesdale=f3.15; Bement=f3.26; Decatur=3.52/3.57; Taylorville=4.33; Litchfield=5.12; Mt. Olive=f5.22; Staunton=f5.29; Edwardsville=f5.51; Granite City=f6.08; Delmar Boulevard=6.34; St. Louis=7.00'),
       (3, 'up', 'daily', 'St. Louis Limited', '', 'Detroit=8.00p; Milan=f8.50; Adrian=9.12; Montpelier=9.47/9.48; Fort Wayne=9.40/10.02; Huntington=10.45; Wabash=11.10; Peru=11.30/11.40; Logansport=12.19; Lafayette=1.33; Danville=3.05; Tolono=4.03; Decatur=4.55/5.05; Taylorville=f5.42; Litchfield=6.27; Mt. Olive=f6.38; '
                        'Staunton=f6.45; Edwardsville=f7.05; Granite City=f7.23; Delmar Boulevard=7.51; St. Louis=8.15'),
       (201, 'up', 'daily', 'Detroit=11.59p; Milan=f12.45; Adrian=1.12; Montpelier=1.55/1.56; Fort Wayne=1.55'), (7, 'up', 'daily', 'The Red Bird', '', 'Detroit=5.00p; Adrian=6.07; Fort Wayne=6.38')]
F12 = [('70', 'down', 'Mon,Wed,Fri', 'East Decatur', '7.20a 7.40 7.48 8.10 8.20 8.40 9.20 9.45 10.10 10.30 11.00 11.40 12.20'), ('74', 'down', 'ex Sun', 'Tilton', '6.00a f6.05 f6.25 f6.35 f6.45 f7.00 7.35 f7.50 f8.05 8.35 f9.05 f9.20 9.35 f10.00 f10.10 11.52 f12.15 12.45'),
       ('72', 'down', 'ex Sun', 'Peru', '6.00a f6.15 6.45 f7.00 f7.20 10.00 f10.40 11.25'), ('70', 'down', 'Tue,Thu,Sat', 'Montpelier', '8.10a 8.25 8.40 f9.02 9.23 f9.33 9.58 10.25 f10.55 11.25 f11.45 12.10 f12.37 f12.59 1.18 1.36 2.30'),
       ('71', 'up', 'Tue,Thu,Sat', 'Tilton', '7.30a 7.40 7.55 8.16 8.35 8.45 9.00 9.15 9.30 10.15 11.20 11.40 12.20'), ('75', 'up', 'ex Sun', 'Peru', '6.00a f6.20 6.57 f7.50 f8.25 8.40 f8.55 f9.05 9.25 f9.55 f10.20 11.20 f11.30 f11.45 f11.55 f12.15 f12.45 1.05'),
       ('73', 'up', 'ex Sun', 'Fort Wayne', '7.00a f7.35 10.00 f10.20 f11.10 11.45 f12.05 1.00'), ('71', 'up', 'Mon,Wed,Fri', 'Oakwood', '7.55a 8.14 8.24 f8.32 f8.38 8.50 f9.24 9.33 f9.43 10.20 f10.32 f10.41 f10.47 f10.58 11.17 11.25 12.00')]
S14 = [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in '342 Fort Wayne|348 New Haven|354 Gar Creek|358 Woodburn|365 Antwerp|373 Cecil|386 Defiance|391 Jewell|395 Okolona|401 Napoleon|408 Liberty Center|411 Colton|416 Neapolis|420 White House|428 Maumee|436 Toledo Yard|437 Toledo'.split('|')]
T14 = [(12, 'down', 'daily', '', 'Fort Wayne', '4.20a f4.32 - 4.48 5.59 6.12 6.38 f6.48 f6.56 7.07 7.19 f7.25 f7.32 7.40 7.56 - 8.20'), (13, 'up', 'daily', '', 'Toledo', '7.45p - f8.02 f8.16 f8.23 - 8.35 8.46 - - 9.15 9.38 9.51 - - - 9.30')]
F14 = [('70', 'down', 'ex Sun', 'Fort Wayne', '6.10a f6.25 f6.40 f6.55 f8.20 f8.50 10.25 f10.40 f10.50 11.10 f11.50 f12.14 f12.45 f1.00 f1.30 2.00'), ('71', 'up', 'ex Sun', 'Toledo Yard', '8.15a f8.45 f9.05 f9.15 f9.25 f9.35 9.50 f10.02 f10.10 10.25 f11.00 f11.25 f10.50 f11.13 f12.10 12.23')]
S15 = [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in """0 St. Louis|5.6 Delmar Boulevard|12.1 Ferguson|16.2 Robertson|22.8 St. Charles|30.9 St. Peter's|35.4 O'Fallon|41.1 Gilmore|43.6 Wentzville|49.4 Foristell|52.9 Wright City|59.0 Truesdale-Warrenton|64.7 Pendleton|69.2 Jonesburg|73.8 High Hill|77.8 New Florence|
83.3 Montgomery|90.9 Wellsville|95.6 Martinsburg|102.3 Benton City|109.1 Mexico|114.7 Thompson|123.2 Centralia|131.0 Sturgeon|135.8 Clark|141.3 Renick|147.1 Moberly|153.9 Huntsville|160.6 Clifton Hill|168.1 Salisbury|175.1 Keytesville|179.0 Dalton|186.1 Brunswick|192.9 De Witt|196.3 Miami|202.8 Wakenda|
209.8 Carrollton|219.8 Norborne|228.4 Hardin|234.5 Henrietta|240.1 Camden|245.7 Orrick|255.6 Missouri City|261.1 South Liberty|272.3 North Kansas City|278.1 Kansas City""".replace('\n', '').split('|')]
CK, CS = 'City of Kansas City', 'City of St. Louis'
T15 = [(17, 'down', 'daily', 'St. Louis=11.59p; Delmar Boulevard=12.14; St. Charles=f12.40; Truesdale-Warrenton=f1.19; Wellsville=f1.52; Mexico=2.21; Centralia=2.45; Moberly=3.20/3.35; Huntsville=f3.45; Clifton Hill=f3.55; Salisbury=4.04; Keytesville=f4.18; Dalton=f4.24; Brunswick=4.40; Carrollton=5.18; '
                             'Norborne=f5.33; Hardin=f5.43; Henrietta=5.56; Orrick=f6.19; Missouri City=f6.33; Kansas City=7.35'),
       (9, 'down', 'daily', CS, '', 'St. Louis=4.00p; Delmar Boulevard=4.13; Mexico=5.53; Centralia=6.09; Moberly=6.32/6.35; Kansas City=9.00'),
       (3, 'down', 'daily', CK, '', 'St. Louis=9.10a; Delmar Boulevard=9.23; St. Charles=f9.45; Mexico=11.01; Centralia=11.18; Moberly=11.45/11.48; Salisbury=f12.12; Brunswick=f12.30; Carrollton=12.58; Henrietta=f1.24; Kansas City=2.30'),
       (23, 'down', 'ex Sun', '', 'St. Louis', '7.20a 7.33 7.45 7.52 8.06 8.17 8.26 8.35 8.41 8.50 8.57 9.09 9.18 9.25 9.35 9.44 9.54 10.06 10.14 10.23 10.38 - 11.03 11.15 11.31 11.43 11.50'),
       (10, 'up', 'daily', CS, '', 'Kansas City=8.00a; Moberly=10.17/10.20; Centralia=10.43; Mexico=11.01; St. Charles=f12.16; Delmar Boulevard=12.36; St. Louis=1.00'),
       (22, 'up', 'ex Sun', 'Moberly=4.40p; Clark=4.53; Sturgeon=4.59; Centralia=5.20; Mexico=5.53; Martinsburg=f6.11; Wellsville=6.18; Montgomery=6.27; Truesdale-Warrenton=6.54; St. Charles=7.34; Ferguson=7.52; Delmar Boulevard=8.04; St. Louis=8.25'),
       (12, 'up', 'daily', CK, '', 'Kansas City=4.50p; Henrietta=f5.42; Carrollton=6.09; Brunswick=f6.36; Salisbury=6.58; Moberly=7.22/7.27; Centralia=7.55; Mexico=8.12; St. Charles=f9.32; Delmar Boulevard=9.55; St. Louis=10.20'),
       (18, 'up', 'daily', 'Kansas City=11.55p; Missouri City=f12.29; Orrick=f12.42; Henrietta=12.56; Hardin=f1.06; Norborne=f1.16; Carrollton=1.31; Brunswick=2.05; Salisbury=2.32; Moberly=3.05/3.20; Centralia=4.01; Mexico=4.31; Martinsburg=f4.50; Wellsville=f4.57; Montgomery=f5.09; New Florence=f5.17; '
                           'High Hill=f5.22; Truesdale-Warrenton=f5.43; Wright City=f5.51; Wentzville=f6.03; O\'Fallon=f6.14; St. Charles=6.32; Robertson=f6.46; Ferguson=f6.52; Delmar Boulevard=7.06; St. Louis=7.30')]
F15 = [('75', 'down', 'Mon,Wed,Fri', 'Moberly', '6.30a f6.55 f7.15 7.45 f8.00 f8.15 8.50 f9.05 f9.25 f9.40 9.56 - f11.06 11.31 f11.46 f12.11 f12.46 f1.01 2.10'),
       ('74', 'up', 'Tue,Thu,Sat', 'North Kansas City', '7.15a f7.42 f7.55 f8.20 f8.40 9.17 f9.29 f9.40 10.05 f11.10 f11.30 f11.40 12.10 f12.35 f12.50 1.12 f1.42 f2.15 3.15')]
S16 = [(0, 'Centralia'), (8.7, 'Hallsville'), (13.9, 'Browns'), (15.4, 'Stephens'), (16.7, 'Switzler'), (21.7, 'Columbia')]
T16 = [(39, 'down', 'daily', '', 'Centralia', '10.50p f11.09 f11.20 f11.24 - 11.40'), (37, 'down', 'daily', '', 'Centralia', '8.00p f8.17 f8.26 - - 8.45'), (35, 'down', 'daily', '', 'Centralia', '6.10p f6.27 f6.36 - - 6.55'), (33, 'down', 'daily', '', 'Centralia', '11.20a 11.37 f11.46 f11.49 f11.52 12.05'),
       (31, 'down', 'daily', '', 'Centralia', '4.10a f4.31 f4.42 f4.46 - 5.10'), (30, 'up', 'daily', '', 'Columbia', '2.45a - - f3.05 f3.17 3.45'), (32, 'up', 'daily', '', 'Columbia', '9.45a f9.55 f9.58 f10.02 f10.13 10.35'), (34, 'up', 'daily', '', 'Columbia', '4.10p - - f4.28 f4.39 5.00'),
       (36, 'up', 'daily', '', 'Columbia', '7.05p - - f7.21 f7.30 7.50'), (38, 'up', 'daily', '', 'Columbia', '9.20p f9.30 f9.34 f9.38 f9.49 10.10')]
# Tables 17 and 18, page 252. No. 11 parts at Moberly (Des Moines 11.20, Omaha 11.15 p.m.) and No. 14's two parts join there: the through train is the one of the larger city, Omaha (Brendan's rule of 7 Dec 2026); the other runs Moberly - Des Moines
S17 = [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in """147.1 Moberly|154.4 Cairo|159.8 Jacksonville|162.9 Excello|170.4 Macon|182.2 Atlanta|190.9 La Plata|205.1 Kirksville|215.7 Green Top|220.0 Queen City|229.0 Glenwood|235.3 Coatesville|243.1 Moulton|251.6 Udell|260.3 Moravia|271.3 Albia|281.7 Lovilia|284.0 Hamilton|
286.6 Bussey|291.9 Tracy|295.5 Harvey|308.4 Cordova|317.6 Percy|324.0 Runnells|339.9 Des Moines""".replace('\n', '').split('|')]
T17 = [(11, 'down', 'daily', '', 'Moberly', '11.20p f11.32 f11.41 f11.48 12.00 f12.17 12.33 1.00 f1.25 1.38 1.50 f2.05 2.20/2.23 f2.34 f2.46 3.10 f3.42 f3.47 f3.52 f4.05 f4.12 f4.38 f4.58 5.12 6.00'),
       (14, 'up', 'daily', '', 'Des Moines', '10.00p f10.28 f10.38 f10.53 f11.10 f11.20 f11.27 - f11.35 12.15 - f12.48 12.59/1.01 f1.14 f1.26 1.38 f1.44 2.05 2.35 f2.48 3.12 f3.25 f3.30 f3.40 4.00')]
S17O = [(243.1, 'Moulton'), (250.3, 'West Grove'), (257.8, 'Bloomfield'), (263.0, 'Belknap'), (278.6, 'Ottumwa')]
F17O = [('71', 'down', 'ex Sun', 'Moulton', '9.15a 9.37 10.05 10.20 11.35'), ('70', 'up', 'ex Sun', 'Ottumwa', '12.45p f1.37 f1.57 f2.30 3.00')]
S18 = [r for r in S15 if r[0] <= 186.1] + [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in """194.1 Triplett|205.5 Sumner|225.0 Chillicothe|233.8 Sampsel|238.1 Lock Springs|250.2 Gallatin|256.9 Jameson|266.4 Pattonsburg|273.5 McFall|282.5 Evona|285.9 Darlington|294.3 Stanberry|302.8 Clyde|304.1 Conception|318.1 Maryville|
331.3 Burlington Junction|337.4 Elmo|344.7 Blanchard|350.1 Coin|362.6 Shenandoah|371.5 Imogene|378.3 Strahan|385.1 Malvern|393.1 Silver City|397.4 Mineola|410.8 Council Bluffs|413.6 Omaha""".replace('\n', '').split('|')]
T18 = [(11, 'down', 'daily', 'St. Louis=7.50p; Delmar Boulevard=8.04; St. Charles=8.33; Montgomery=f9.38; Mexico=10.06; Centralia=10.30; Moberly=11.10/11.15; Brunswick=12.03/12.06; Triplett=f12.19; Sumner=f12.34; Chillicothe=1.09; Sampsel=f1.24; Lock Springs=f1.30; Gallatin=1.50; Jameson=f2.02; '
                             'Pattonsburg=2.23; McFall=f2.35; Evona=f2.50; Darlington=f3.00; Stanberry=3.17/3.26; Clyde=f3.41; Conception=3.53; Maryville=4.21; Burlington Junction=4.46; Elmo=f5.04; Blanchard=f5.19; Coin=5.29; Shenandoah=5.56; Imogene=f6.16; Strahan=f6.30; Malvern=6.44; Silver City=f6.59; '
                             'Mineola=f7.12; Council Bluffs=8.01; Omaha=8.20'),
       (14, 'up', 'daily', 'Omaha=8.20p; Council Bluffs=8.35; Silver City=f9.06; Malvern=9.18; Imogene=f9.40; Shenandoah=10.07; Coin=f10.30; Blanchard=f10.40; Elmo=f10.53; Burlington Junction=11.04; Maryville=11.30; Conception=12.01; Clyde=f12.04; Stanberry=12.21/12.26; Darlington=f12.39; Evona=f12.47; '
                           'McFall=f1.04; Pattonsburg=1.20; Jameson=f1.35; Gallatin=1.50; Lock Springs=f2.12; Sampsel=f2.19; Chillicothe=2.39; Sumner=f3.10; Triplett=f3.27; Brunswick=3.42/3.45; '
                           'Keytesville=f3.57; Salisbury=f4.05; Huntsville=f4.22; Moberly=4.35/4.40; Renick=f4.48; Clark=f4.53; Sturgeon=f4.58; Centralia=5.08; Mexico=5.28; Martinsburg=f5.43; Wellsville=f5.49; Montgomery=f5.57; New Florence=f6.03; High Hill=f6.07; Truesdale-Warrenton=f6.23; Wright City=f6.30; Wentzville=f6.40; O\'Fallon=f6.49; St. Charles=7.03; Robertson=f7.14; Ferguson=f7.18; Delmar Boulevard=7.29; St. Louis=7.55')]
MAJOR |= {'Macon', 'La Plata', 'Kirksville', 'Moulton', 'Albia', 'Des Moines', 'Ottumwa', 'Chillicothe', 'Gallatin', 'Stanberry', 'Maryville', 'Shenandoah', 'Council Bluffs', 'Omaha'}
IA = {n for d, n in S17 if d >= 243} | {n for _, n in S17O} | {n for d, n in S18 if 344 < d < 413}
MIXED = {('t016', n) for n in (39, 31, 30, 34)}
SP = [(146.5, 'Fort Wayne'), (185.8, 'Warsaw'), (210.7, 'Plymouth'), (250.9, 'Valparaiso'), (268.9, 'Gary'), (287.4, 'Englewood (63d Street)'), (294.5, 'Chicago')]
TP = [(63, 'down', 'daily', '', 'Fort Wayne', '3.30a - - - f5.40 f6.05 6.30'), (7, 'down', 'daily', 'The Red Bird', 'Fort Wayne', '6.43p - - - f8.33 f8.55 9.10'), (1, 'down', 'daily', 'The Chicago Arrow', 'Fort Wayne', '10.00a - - - f11.49 f12.10 12.25'),
      (8, 'up', 'daily', 'The Red Bird', 'Chicago', '9.15a 9.30 f9.52 - - - 11.41'), (14, 'up', 'daily', 'The Detroit Arrow', 'Chicago', '4.15p f4.30 f4.52 - - - 6.36'), (200, 'up', 'daily', '', 'Chicago', '11.30p 11.45 f12.07 - - - 1.57')]
MAJOR |= {'Tolono', 'Danville', 'Attica', 'Lafayette', 'Delphi', 'Logansport', 'Peru', 'Wabash', 'Huntington', 'Fort Wayne', 'Montpelier', 'Adrian', 'Milan', 'Detroit', 'Defiance', 'Napoleon', 'Toledo', 'Gary', 'Englewood (63d Street)'}
MAJOR |= {'St. Charles', 'Mexico', 'Centralia', 'Moberly', 'Salisbury', 'Brunswick', 'Carrollton', 'Henrietta', 'Kansas City', 'Columbia'}
MO = {n for _, n in S15 + S16} | {n for d, n in S17 if d < 243} | {n for d, n in S18 if d < 344}; OH = {'Montpelier', 'Kunkle', 'Alvordton', 'Munson'} | {n for _, n in S14[4:]}
_12 = [n for _, n in S12]; IND = set(_12[_12.index('State Line'):_12.index('Montpelier')]) | {'Gar Creek', 'Woodburn'} | {n for _, n in SP[:-2]}; MI = set(_12[_12.index('North Morenci'):])
# Page 253: Table 20 (Decatur - Hannibal; Nos. 3 and 2 are motor trains there, connecting with the Detroit and Chicago trains; Hannibal - Moberly freight only), 21 (Bluffs - Keokuk, freight), 22 (Gary - Montpelier, mixed, September 28, 1947), 23 (Forrest - Streator, freight)
def P(x): return [(float(r.split(' ', 1)[0]), r.split(' ', 1)[1]) for r in x.replace('\n', '').split('|')]
S20 = P("""375.6 Decatur|382.8 Harristown|387.2 Niantic|391.1 Illiopolis|396.8 Lanesville|400.0 Buffalo|402.9 Dawson|414.7 Springfield|423.0 Curran|427.3 Bates|430.6 New Berlin|437.4 Alexander|443.0 Arnold|447.9 Jacksonville|457.9 Chapin|465.4 Bluffs|469.3 Naples|473.8 Valley City|478.7 Griggsville|
482.1 Maysville|484.7 New Salem|488.6 Baylis|496.4 Barry|502.9 Kinderhook|505.7 Hulls|514.1 East Hannibal|515.7 Hannibal""")
T20 = [(3, 'down', 'daily', '', 'Decatur', '5.15a f5.28 f5.35 5.44 f5.54 f6.00 f6.07 6.33 f6.53 f7.01 7.07 7.22 f7.32 7.48 8.09 8.27 f8.34 f8.44 9.10 f9.17 f9.24 9.34 9.48 10.02 10.09 f10.23 10.35'),
       (2, 'up', 'daily', '', 'Hannibal', '3.27p f3.32 3.46 3.52 4.08 4.27 f4.33 f4.38 4.48 f4.57 f5.07 5.16 5.34 5.56 f6.06 6.14 6.25 f6.31 f6.39 7.02 f7.26 f7.32 f7.37 7.47 f7.54 f8.04 8.20')]
F20 = [('73', 'down', 'Mon,Wed,Fri', 'Decatur', '6.30a f6.58 7.08 7.20 f7.35 f7.45 7.55 8.35 8.59 f9.13 9.30 9.56 f10.14 11.05 11.33 12.01'), ('72', 'up', 'Tue,Thu,Sat', 'Bluffs', '6.01a 6.30 6.50 f7.01 7.22 7.55 f8.05 8.15 8.50 9.26 f9.40 f9.50 10.10 10.31 f10.45 11.20'),
       ('71', 'down', 'Tue,Thu,Sat', 'Bluffs', '6.40a f7.03 7.15 7.30 7.40 f7.50 8.15 8.38 9.01 9.18 f9.35 9.45'), ('70', 'up', 'Mon,Wed,Fri', 'Hannibal', '7.11a f7.19 7.37 7.45 8.10 8.26 f8.36 8.45 9.10 9.35 f9.45 9.59')]
S21 = P('0 Bluffs|6.0 Meredosia|13.6 Versailles|20.0 Hersman|22.6 Mount Sterling|28.6 Timewell|33.5 Clayton|40.2 Golden|43.1 Chatton|48.9 Bowen|53.6 Denver|57.5 Bentley|62.6 Carthage|68.0 Elvaston|74.5 Hamilton|75.8 Keokuk')
F21 = [('3', 'down', 'daily', 'Bluffs', '8.15a 8.35 8.59 f9.19 9.47 f10.03 10.19 10.42 f10.51 f11.10 f11.23 f11.33 11.57 12.22 12.32 1.30'), ('12', 'up', 'daily', 'Keokuk', '2.30p 2.40 3.05 3.25 f3.40 3.53 4.06 f4.20 4.29 4.50 f5.03 5.20 f5.29 5.49 6.20 6.50')]
S22 = P("""0 Gary|11.1 Crocker|24.4 Westville|34.2 Kingsbury|48.6 North Liberty|56.7 Lakeville|62.4 Wyatt|70.3 Wakarusa|74.9 Foraker|80.1 New Paris|83.5 Benton|95.5 Topeka|104.8 Wolcottville|109.7 South Milford|115.1 Helmer|120.1 Ashley-Hudson|128.3 Hamilton|136.2 Edon|144.5 Montpelier""")
T22 = [(52, 'down', 'Tue,Thu,Sat', '', 'Gary', '6.00a 6.23 6.54 f7.18 7.50 8.10 8.33 8.51 9.03 9.14 9.26 9.50 10.16 f10.31 10.43 10.56 11.16 12.46 1.45'),
       (51, 'up', 'Mon,Wed,Fri', '', 'Montpelier', '8.00a 8.20 7.35 7.55 8.05 8.16 8.35 9.10 9.59 10.30 10.50 11.09 11.28 11.44 12.13 f12.52 1.15 1.47 2.30')]
S23 = P('0 Forrest|5.6 Fairbury|16.8 Pontiac|26.3 Cornell|36.9 Streator')
F23 = [('72', 'down', 'ex Sun', 'Forrest', '10.30a 10.45 11.20 11.50 12.45'), ('73', 'up', 'ex Sun', 'Streator', '2.45p 3.30 4.05 4.35 5.00')]
MIXED |= {('t022', 51), ('t022', 52)}; MOTOR = {('t020', 2), ('t020', 3)}
MAJOR |= {'Springfield', 'Jacksonville', 'Bluffs', 'Hannibal', 'Mount Sterling', 'Carthage', 'Keokuk', 'Pontiac', 'Streator'}
OH |= {'Edon'}
IN22 = {n for _, n in S22[:-2]}; ONE = {'t020': 'Ill.', 't021': 'Ill.', 't022': 'Ind.', 't023': 'Ill.'}; KEY = ['']                    # names that occur in two states: these tables lie in one, but for their ends
def st(n):
    o = ONE.get(KEY[0])
    if o and n not in ('Hannibal', 'Keokuk', 'Edon', 'Montpelier'): return (o, {'Ill.': 'IL', 'Ind.': 'IN'}[o])
    if n in ('Hannibal', 'Keokuk'): return ('Mo.', 'MO') if n == 'Hannibal' else ('Iowa', 'IA')
    return st0(n)
def st0(n): return ('Mo.', 'MO') if n in MO else ('Ohio', 'OH') if n in OH else ('Ind.', 'IN') if n in IND else ('Mich.', 'MI') if n in MI else ('Iowa', 'IA') if n in IA else ('Neb.', 'NE') if n == 'Omaha' else ('Ill.', 'IL')
zone = lambda n: 'E' if st(n)[1] in ('OH', 'MI') else 'C'
def m(x): k = re.match(r'(\d+)\.(\d\d)([ap]?)$', x); return (int(k[1]) % 12) * 60 + int(k[2]) + (720 if k[3] == 'p' else 0)
def tx(t): t %= 1440; return f"{(t // 60 - 1) % 12 + 1}.{t % 60:02d}{'p' if t >= 720 else 'a'}"
def cells(R, d, first, s):
    R = [n for _, n in R]; R = R if d == 'down' else R[::-1]; out, last = {}, None
    if '=' in s:
        D = dict(x.strip().split('=') for x in s.split(';')); assert not set(D) - set(R), set(D) - set(R); k = [i for i, n in enumerate(R) if n in D]; assert [R[i] for i in k] == list(D), D
        i = k[0]; v = [D.get(n, '-') for n in R[i:k[-1] + 1]]
    else: i = R.index(first); v = s.split(); assert i + len(v) <= len(R), (first, len(v))
    for n, c in zip(R[i:], v):
        if c == '-': out[n] = '-'; continue
        z = 60 if zone(n) == 'E' else 0; q = []                       # run on in Central time
        for x in c.lstrip('f').split('/'):
            t = m(x) - z
            if last is not None:
                while t < last: t += 720
                assert t - last < 480, (first, n, c)
            last = t; q.append(tx(t + z))
        out[n] = (f'ar {q[0]} / lv {q[1]}' if len(q) == 2 else q[0]) + ('[f]' if c[0] == 'f' else '')
    return out, R[i + len(v) - 1]
def write(key, title, R, T, F):
    C = []; KEY[0] = key
    for t in T:
        num, d, days = t[:3]; name, first, s = t[3:] if len(t) == 6 else ('', '', t[3]); o, end = cells(R, d, first, s); C.append((str(num).replace(':', ''), str(num).split(':')[0], d, days, name, 'mixed' if (key, num) in MIXED else 'motor' if (key, num) in MOTOR else 'passenger', o)); print(key, num, next(iter(o)), '-', end)
    for k, (num, d, days, first, s) in enumerate(F): o, end = cells(R, d, first, s); print(key, 'Fht', num, first, '-', end); C += [(f'M{num}_{k}', num, d, days, '', 'mixed', o)] if FREIGHT else []
    L = [f'# Wabash, Official Guide, May 1948, {title}. Written by tools/wab_gen.py (notes and signs there).']
    L += [f'#train col={c} num={n} dir={d} days="{y}" kind={k}' + (f' name="{a}"' if a else '') for c, n, d, y, a, k, _ in C]
    L.append('mile,station,principal,prov,tz,' + ','.join(c[0] for c in C))
    for mi, n in R: L.append(f'{mi:g},"{n}, {st(n)[0]}",{int(n in MAJOR)},{st(n)[1]},{zone(n)},' + ','.join(c[6].get(n, '') for c in C))
    open(os.path.join(H, 'timetables_wab', f'wab_{key}.csv'), 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    write('t011', 'Table 11 (April 25, 1948), page 249', S, T, F); write('t012', 'Table 12 (April 25, 1948), page 250, with Table 11', S12, T12, F12); write('t014', 'Table 14 (September 28, 1947), page 250', S14, T14, F14)
    write('t013prr', 'Table 13 (September 28, 1947), page 250: the Pennsylvania part', SP, TP, [])
    write('t015', 'Table 15 (April 25, 1948), page 251', S15, T15, F15); write('t016', 'Table 16 (April 25, 1948), page 251', S16, T16, [])
    write('t017', 'Table 17 (April 25, 1948), page 252', S17, T17, []); write('t017o', 'Table 17, Moulton - Ottumwa', S17O, [], F17O); write('t018', 'Table 18 (April 25, 1948), page 252, with Table 15', S18, T18, [])
    write('t020', 'Table 20 (April 25, 1948), page 253', S20, T20, F20); write('t021', 'Table 21 (April 25, 1948), page 253', S21, [], F21); write('t022', 'Table 22 (September 28, 1947), page 253', S22, T22, []); write('t023', 'Table 23 (April 25, 1948), page 253', S23, [], F23)
