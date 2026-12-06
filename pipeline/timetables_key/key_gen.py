"""Key System transbay timetables, generated (Brendan, 5 Dec 2026). Source: the Key System public timetables effective January 25, 1948 (unchanged to August 1949), for the Bridge Railway lines A, B, C, E and F,
from the archives of the Western Railway Museum (Suisun City, California; scans sent by Cambridge Lutece; kept private, not to be distributed). Times in Pacific
Daylight time as printed (shown an hour earlier, in Pacific standard time, by key_build.py). Weekday, Saturday and Sunday services; holidays ignored.
Transcribed below as printed: the times at each table's timing points, row by row; "/eN" is the table's "every N minutes" between the rows either side of it, with
the running times of the row before; a row of one time has the running times of the row before; a row with fewer times than timing points starts (to San
Francisco) or ends (from San Francisco) at a timing point part way. A time without a.m./p.m. is the first one after the time before it.
ESTIMATED (Claude): the times at the stops between the timing points, from the table's list of average minutes from San Francisco (cells marked ~); the A's
"Melrose" timing point is not in its list of stops (placed at 52 minutes); the stops' positions along the track, by those minutes between fixed points (the
terminal, Yerba Buena, Army Base, 40th & San Pablo, 1st Avenue, the ends of the lines).
Run: python3 timetables_key/key_gen.py (writes timetables_key/key_<route>_<in|out>.csv and key_places.json; the track from key_lines.py)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import ab_lines, key_lines
from shapely.geometry import LineString, Point
PINS = json.load(open(os.path.join(HERE, 'traces', 'key', 'key_brendan_points.json')))['points']   # Brendan's hand-placed stops (5 Dec 2026)
from key_lines import LOOP, TERMINAL
SF, YB, AB, F40 = 'San Francisco (Transbay Terminal)', 'Yerba Buena Island', 'Army Base', '40th & San Pablo'
WK, SAT, SUN = '1111100', '0000010', '0000001'
L1E, L2E = (-122.2877455, 37.8281668), (-122.2865375, 37.8179)
L40, L7E, L9E, L11E = (-122.2795, 37.8299), (-122.2753752, 37.8356492), (-122.2705364, 37.8510521), (-122.2678328, 37.8722111)
COMMON = [(SF, 0, TERMINAL), (YB, 6, tuple(LOOP[17])), (AB, 14, tuple(LOOP[0]))]
# route: (title, far end, stops [(name, minutes from SF)] from SF out, waypoints [(lon, lat)] past Army Base (anchors marked with their stop name),
#         timing points to SF (far end first), timing points from SF, {daytype: (rows to SF, rows from SF)})
def _wiki(name, i):
    for f in key_lines._tr('key_1927_wikipedia.geojson'):
        if f['properties']['name'].startswith(name): return tuple(f['geometry']['coordinates'][i])
CONN = key_lines._tr('key_a_connector_brendan.geojson')[0]['geometry']['coordinates']; CEXT = key_lines._tr('key_c_extension_brendan.geojson')[0]['geometry']['coordinates']
R = {
 'a': ('A', 'Havenscourt',
   [(SF, 0), (YB, 6), (AB, 14), ('32nd St.', 18), ('22nd St.', 19), ('16th St.', 20), ('Poplar St.', 21), ('Adeline St.', 23), ('Market St.', 24), ('Grove St.', 26),
    ('Washington St.', 28, 'out'), ('Broadway', 30, 'in'), ('Harrison St.', 32), ('Oak St.', 34), ('Auditorium', 35), ('1st Ave.', 36, 'in'), ('2nd Ave.', 36.5, 'out'),
    ('5th Ave.', 37), ('12th Ave.', 39), ('19th Ave.', 40), ('23rd Ave.', 42), ('Fruitvale Ave.', 45), ('38th Ave.', 48), ('High St.', 49), ('46th Ave.', 51),
    ('Melrose', 52, 'virtual'), ('Fremont Way', 53), ('Fairfax Ave.', 54), ('55th Ave.', 55), ('Seminary Ave.', 56), ('Havenscourt Blvd.', 58)],
   [L1E, L2E, ('1st Ave.', tuple(CONN[0])), tuple(CONN[-1]), ('Havenscourt Blvd.', _wiki('SP Line 2', -1))],
   ['Havenscourt Blvd.', 'Melrose', 'Fruitvale Ave.', '1st Ave.', 'Broadway', 'Poplar St.', SF],
   [SF, 'Poplar St.', 'Washington St.', '2nd Ave.', 'Fruitvale Ave.', 'Melrose', 'Havenscourt Blvd.'], {
   WK: ('5:00 5:06 5:12 5:20 5:27 5:34 5:55; 5:25 5:31 5:37 5:45 5:52 5:59 6:20; 5:50 5:57 6:03 6:12 6:19 6:27 6:48; 6:15 6:22 6:28 6:37 6:44 6:52 7:13; '
        '6:30 6:37 6:43 6:52 6:59 7:07 7:28; 6:40 6:47 6:53 7:02 7:09 7:17 7:38; 6:50 6:57 7:03 7:12 7:19 7:27 7:48; 7:00 7:07 7:13 7:22 7:29 7:37 7:58; '
        '7:10 7:17 7:23 7:32 7:39 7:47 8:08; 7:25 7:32 7:38 7:47 7:54 8:02 8:23; 7:40 7:47 7:53 8:02 8:09 8:17 8:38; 8:00 8:07 8:13 8:22 8:29 8:37 8:58; /e20; '
        '4:00p 4:07 4:13 4:22 4:29 4:37 4:58; 4:20 4:27 4:33 4:42 4:49 4:57 5:20; 4:35 4:42 4:48 4:57 5:04 5:12 5:33; 4:55 5:02 5:08 5:17 5:24 5:32 5:53; '
        '5:15 5:22 5:28 5:37 5:44 5:52 6:13; 5:35 5:42 5:48 5:57 6:04 6:12 6:33; 6:00 6:06 6:12 6:20 6:27 6:34 6:55; /e30; 1:00a; 2:00; 3:00; 4:00',
        '4:02 4:22 4:28 4:34 4:42 4:48 4:54; 5:00 5:21 5:29 5:37 5:45 5:51 5:57; 6:00 6:21 6:28 6:35 6:43 6:49 6:55; 6:25 6:46 6:54 7:02 7:10 7:16 7:22; '
        '6:53 7:14 7:22 7:30 7:38 7:44 7:50; 7:18 7:39 7:47 7:55 8:03 8:09 8:15; 7:35 7:56 8:04 8:11 8:19 8:25 8:31; 7:55 8:16 8:24 8:31 8:39 8:45 8:51; '
        '8:15 8:36 8:44 8:51 8:59 9:05 9:11; 8:35 8:56 9:04 9:11 9:19 9:25 9:31; 8:50 9:11 9:19 9:26 9:34 9:40 9:46; 9:10 9:31 9:39 9:46 9:54 10:00 10:06; /e20; '
        '2:30p 2:51 2:59 3:06 3:14 3:20 3:26; 2:50 3:11 3:19 3:27 3:35 3:41 3:47; 3:10 3:32 3:41 3:49 3:57 4:04 4:10; 3:30 3:52 4:01 4:09 4:17 4:24 4:30; '
        '3:50 4:12 4:21 4:29 4:37 4:44 4:50; 4:10 4:32 4:41 4:49 4:57 5:04 5:10; 4:30 4:52 5:01 5:09 5:17 5:24 5:30; 4:45 5:07 5:16 5:24 5:32 5:39 5:46; '
        '4:55 5:17 5:26 5:34 5:42 5:49 5:56; 5:05 5:27 5:36 5:44 5:52 5:59 6:06; 5:15 5:37 5:46 5:54 6:02 6:09 6:16; 5:25 5:47 5:56 6:04 6:12 6:19 6:26; '
        '5:40 6:02 6:11 6:19 6:27 6:34 6:40; 6:00 6:21 6:28 6:35 6:43 6:49 6:55; 6:20 6:41 6:48 6:55 7:03 7:09 7:16; 6:40 7:00 7:06 7:13 7:21 7:27 7:34; '
        '7:02 7:22 7:28 7:35 7:43 7:49 7:55; /e30; 2:02a; 3:02'),
   SAT: ('5:00 5:06 5:12 5:20 5:27 5:34 5:55; 5:25 5:31 5:37 5:45 5:52 6:00 6:21; 5:50 5:57 6:03 6:12 6:19 6:27 6:48; 6:15 6:22 6:28 6:37 6:44 6:52 7:13; '
         '6:40 6:47 6:53 7:02 7:09 7:17 7:39; 7:00 7:07 7:13 7:22 7:29 7:37 7:59; 7:20 7:27 7:33 7:42 7:49 7:57 8:19; 7:40 7:47 7:53 8:02 8:09 8:17 8:39; '
         '8:00 8:07 8:13 8:22 8:29 8:37 8:58; /e20; 5:00p 5:07 5:13 5:22 5:29 5:37 5:58; 5:30 5:36 5:42 5:50 5:57 6:04 6:25; 6:00 6:06 6:12 6:20 6:27 6:34 6:55; '
         '/e30; 1:00a; 2:00; 3:00; 4:00',
         '4:02 4:22 4:28 4:34 4:42 4:48 4:54; 5:00 5:21 5:28 5:35 5:43 5:49 5:55; 6:00 6:21 6:28 6:35 6:43 6:49 6:55; 6:30 6:51 6:59 7:06 7:14 7:20 7:26; '
         '7:00 7:21 7:29 7:36 7:44 7:50 7:56; 7:30 7:51 7:59 8:06 8:14 8:20 8:26; 7:50 8:11 8:19 8:26 8:34 8:40 8:46; 8:10 8:31 8:39 8:46 8:54 9:00 9:06; /e20; '
         '5:50p 6:11 6:19 6:26 6:34 6:40 6:46; 6:10 6:31 6:38 6:45 6:53 6:59 7:05; 6:30 6:50 6:56 7:03 7:11 7:17 7:23; 7:02 7:22 7:28 7:35 7:43 7:49 7:55; '
         '/e30; 2:02a; 3:02'),
   SUN: ('5:00 5:06 5:12 5:20 5:27 5:34 5:55; 6:00; 7:00; 8:00; 9:00; 9:30 9:36 9:42 9:51 9:58 10:06 10:27; /e30; 4:00p 4:06 4:12 4:21 4:28 4:36 4:57; '
         '4:30 4:36 4:42 4:51 4:58 5:06 5:27; 5:00 5:06 5:12 5:21 5:28 5:36 5:57; 5:30 5:36 5:42 5:50 5:57 6:04 6:25; 6:00 6:06 6:12 6:20 6:27 6:34 6:55; '
         '/e30; 1:00a; 2:00; 3:00; 4:00',
         '4:02 4:22 4:28 4:34 4:42 4:48 4:54; 5:02 5:22 5:28 5:35 5:43 5:49 5:55; 6:02; 7:02; 8:02; 9:02; 10:02; 10:32 10:52 10:58 11:05 11:13 11:19 11:25; '
         '/e30; 4:02p 4:22 4:28 4:35 4:43 4:49 4:55; 4:32; 5:02; 5:32; /e30; 2:02a; 3:02')}),
 'b': ('B', 'Underhill',
   [(SF, 0), (YB, 6), (AB, 14), ('32nd St.', 20), ('Adeline St.', 22), ('Market St.', 23), ('Grove St.', 24), ('Broadway', 25), ('Harrison Blvd.', 26),
    ('Park View', 27), ('Perkins St.', 28), ('Staten Ave.', 29), ('Euclid Ave.', 30), ('MacArthur Blvd.', 31), ('Rand Ave.', 32), ('Wesley Ave.', 34),
    ('Northvale', 36), ('Sunnyhill', 37), ('Grosvenor Pl.', 38), ('Underhill', 39)],
   [L1E, L2E, ('Underhill', _wiki('Key Line 4', -1))],
   ['Underhill', 'Wesley Ave.', 'Broadway', SF], [SF, 'Broadway', 'Wesley Ave.', 'Underhill'], {
   WK: ('5:10 5:15 5:24 5:48; 6:10 6:15 6:25 6:50; 6:35 6:40 6:50 7:15; 6:55 7:00 7:10 7:35; 7:10 7:15 7:25 7:50; 7:25 7:30 7:40 8:05; 7:40 7:45 7:55 8:20; '
        '8:00 8:05 8:15 8:40; 8:20 8:25 8:35 9:00; 8:40 8:45 8:54 9:19; /e30; 3:10p 3:15 3:24 3:49; 3:30 3:35 3:44 4:09; 3:55 4:00 4:09 4:34; 4:20 4:25 4:34 4:59; '
        '4:45 4:49 5:00 5:25; 5:05 5:09 5:20 5:45; 5:25 5:29 5:40 6:05; 5:45 5:49 6:00 6:25; 6:21 6:25 6:34 7:00; 7:05 7:09 7:18 7:43; /e45; 11:35p; '
        '12:20a 12:24 12:33 12:58',
        '5:53 6:17 6:25 6:29; 6:56 7:21 7:30 7:34; 7:20 7:45 7:53 7:57; 7:40 8:05 8:13 8:17; 8:00 8:25 8:33 8:37; 8:25 8:50 8:59 9:04; /e30; '
        '2:25p 2:50 2:59 3:04; 2:55 3:23 3:35 3:40; 3:25 3:50 4:00 4:05; 3:55 4:20 4:29 4:34; 4:20 4:46 4:57 5:02; 4:40 5:06 5:17 5:22; 4:56 5:23 5:34 5:39; '
        '5:08 5:36 5:49 5:53; 5:20 5:48 6:00 6:04; 5:35 6:03 6:14 6:18; 5:50 6:17 6:27 6:32; 6:15 6:41 6:51 6:56; 6:35 7:00 7:10 7:15; 7:05 7:30 7:39 7:44; '
        '7:50 8:15 8:24 8:29; 8:35; 9:20; 10:05; 10:50; 11:35; 12:20a; 1:10'),
   SAT: ('5:10 5:15 5:24 5:48; 6:10 6:15 6:25 6:50; 6:40 6:45 6:55 7:20; 7:10 7:15 7:25 7:50; 7:40 7:45 7:55 8:20; 8:10 8:15 8:25 8:50; 8:40 8:45 8:54 9:19; '
         '/e30; 5:40p 5:45 5:54 6:19; 6:20 6:24 6:33 6:58; 7:05 7:09 7:18 7:43; /e45; 11:35p; 12:20a 12:24 12:33 12:58',
         '5:53 6:17 6:25 6:29; 6:56 7:21 7:30 7:34; 7:25 7:50 7:59 8:04; 7:55 8:20 8:29 8:34; 8:25 8:50 8:59 9:04; 8:55 9:20 9:29 9:34; /e30; '
         '5:55p 6:20 6:29 6:34; 6:24 6:48 6:57 7:02; 7:05 7:30 7:39 7:44; 7:50 8:15 8:24 8:39; 8:35 9:00 9:09 9:14; 9:20; 10:05; 10:50; 11:35; 12:20a; 1:10'),
   SUN: ('5:50 5:55 6:04 6:29; 6:50; 7:50; 8:35; /e45; 5:35p; 6:20 6:24 6:33 6:58; 7:05 7:09 7:18 7:43; /e45; 11:35p; 12:20a 12:24 12:33 12:58',
         '6:50 7:14 7:22 7:26; 7:50 8:14 8:22 8:26; 8:35 9:00 9:09 9:14; 9:21 9:45 9:54 9:59; 10:05 10:30 10:39 10:44; 10:50; 11:35; 12:21p 12:45 12:54 12:59; '
         '1:05 1:30 1:39 1:44; 1:50; 2:35; 3:21 3:45 3:54 3:59; 4:05 4:30 4:39 4:44; 4:50; 5:35; 6:21 6:45 6:54 6:59; 7:05 7:30 7:39 7:44; 7:50; 8:35; '
         '9:21 9:45 9:54 9:59; 10:05 10:30 10:39 10:44; 10:50; 11:35; 12:20a 12:45 12:54 12:59; 1:10 1:35 1:44 1:49')}),
 'c': ('C', 'Oakland Ave.',
   [(SF, 0), (YB, 6), (AB, 14), ('Hollis St.', 17), (F40, 19), ('Market St.', 20), ('Grove St.', 22), ('Telegraph Ave.', 23), ('Broadway', 25),
    ('41st St. & Piedmont Ave.', 27), ('John St.', 28), ('Pleasant Valley Ave.', 30), ('Arroyo Ave.', 31), ('Holly Pl.', 32), ('Oakland Ave.', 35)],
   [L1E, (F40, L40), ('41st St. & Piedmont Ave.', _wiki('Key Line 6', -1)), ('Oakland Ave.', tuple(CEXT[-1]))],
   ['Oakland Ave.', '41st St. & Piedmont Ave.', F40, SF], [SF, F40, '41st St. & Piedmont Ave.', 'Oakland Ave.'], {
   WK: ('5:16 5:24 5:42; 5:49 5:54 6:02 6:20; 6:22 6:29 6:37 6:55; 6:44 6:52 7:00 7:18; 7:02 7:11 7:19 7:37; 7:22 7:31 7:39 7:57; 7:42 7:51 7:59 8:17; '
        '8:02 8:11 8:19 8:37; 8:24 8:31 8:39 8:57; 9:00 9:07 9:15 9:33; /e40; 4:20p; 5:05 5:11 5:19 5:37; 5:27 5:33 5:41 5:59; 5:55 6:01 6:09 6:27; '
        '6:22 6:29 6:37 6:55; 7:00 7:07 7:15 7:33; /e40; 11:40p; 12:30a 12:37 12:45 1:03',
        '5:45 6:04 6:12 6:17; 6:23 6:42 6:50 6:56; 6:58 7:17 7:25 7:32; 7:21 7:40 7:48 7:54; 7:41 8:00 8:08 8:14; 8:22 8:41 8:49 8:55; 9:02 9:21 9:29 9:35; '
        '9:40 9:59 10:07 10:13; /e40; 3:40p; 4:22 4:41 4:49 4:55; 4:42 5:01 5:10 5:17; 5:03 5:22 5:31 5:38; 5:23 5:42 5:52 5:59; 5:43 6:02 6:11 6:18; '
        '6:03 6:22 6:31 6:38; 6:32 6:51 7:00 7:07; 7:00 7:19 7:27 7:34; /e40; 11:40p; 12:25a 12:44 12:52 12:58; 1:15 1:34 1:42 1:48'),
   SAT: ('5:49 5:54 6:02 6:20; 6:45 6:52 7:00 7:18; 7:04 7:12 7:20 7:38; 7:24 7:32 7:40 7:58; 7:44 7:52 8:00 8:18; 8:04 8:12 8:20 8:38; 8:26 8:33 8:41 8:59; '
         '9:00 9:07 9:15 9:33; /e40; 11:40p; 12:30a 12:37 12:45 1:03',
         '6:29 6:48 6:56 7:02; 7:21 7:40 7:48 7:54; 7:41 8:00 8:08 8:14; 8:22 8:41 8:49 8:55; 9:02 9:21 9:29 9:35; 9:40 9:59 10:07 10:14; 10:20 10:39 10:47 10:54; '
         '/e40; 11:40p; 12:25a 12:44 12:52 12:58; 1:15 1:34 1:42 1:48'),
   SUN: ('6:20 6:27 6:35 6:53; /e40; 11:40p; 12:30a 12:37 12:45 1:03',
         '7:00 7:19 7:26 7:32; 7:40 7:59 8:06 8:12; 8:20 8:39 8:46 8:52; 9:00 9:19 9:27 9:33; 9:40 9:59 10:07 10:14; /e40; 11:40p; 12:25a 12:44 12:52 12:58; '
         '1:15 1:34 1:42 1:48')}),
 'e': ('E', 'Claremont',
   [(SF, 0), (YB, 6), (AB, 14), (F40, 19), ('43rd St.', 19.5), ('46th St.', 20, 'flag'), ('Market St.', 20.5), ('Grove St.', 21), ('Shattuck Ave.', 22),
    ('Telegraph Ave.', 23), ('Hudson St.', 24), ('Chabot Rd.', 26), ('College Ave.', 28), ('Eton Ave.', 29), ('Northgate', 30), ('Webster St.', 31),
    ('Domingo Ave.', 32), ('Claremont', 33)],
   [L1E, (F40, L40), L7E, ('Claremont', _wiki('Key Line 8', -1))],
   ['Claremont', 'College Ave.', F40, SF], [SF, F40, 'College Ave.', 'Claremont'], {
   WK: ('5:45 5:50 6:00 6:18; 6:30 6:36 6:47 7:05; 6:54 7:00 7:11 7:29; 7:12 7:18 7:29 7:47; 7:30 7:36 7:47 8:06; 7:50 7:56 8:07 8:25; 8:10 8:16 8:27 8:45; '
        '8:40 8:45 8:55 9:13; /e40; 4:00p 4:05 4:15 4:33; 4:39 4:44 4:54 5:12; 5:01 5:06 5:16 5:34; 5:21 5:26 5:36 5:54; 6:00 6:05 6:15 6:33; /e40; '
        '12:40a 12:45 12:55 1:13',
        '6:25 6:44 6:52 6:57; 7:10 7:29 7:38 7:43; 7:32 7:51 8:00 8:05; 7:52 8:11 8:20 8:25; 8:40 8:59 9:08 9:13; /e40; 3:20p 3:39 3:48 3:53; '
        '3:58 4:17 4:26 4:31; 4:24 4:43 4:52 4:57; 4:44 5:03 5:12 5:17; 5:01 5:20 5:29 5:34; 5:19 5:38 5:47 5:52; 5:39 5:58 6:07 6:12; 6:04 6:23 6:32 6:37; '
        '6:37 6:56 7:04 7:09; 7:20 7:39 7:48 7:53; /e40; 1:20a 1:39 1:48 1:53'),
   SAT: ('5:45 5:50 6:00 6:18; 6:30 6:36 6:47 7:05; 6:54 7:00 7:11 7:29; 7:12 7:18 7:29 7:47; 7:30 7:36 7:47 8:06; 7:50 7:56 8:07 8:25; 8:10 8:16 8:27 8:45; '
         '8:40 8:45 8:55 9:13; /e40; 4:00p 4:05 4:15 4:33; 4:40 4:45 4:55 5:13; /e40; 12:40a 12:45 12:55 1:13',
         '6:25 6:44 6:53 6:58; 7:10 7:29 7:38 7:43; 7:32 7:51 8:00 8:05; 7:52 8:11 8:20 8:25; 8:40 8:59 9:08 9:13; /e40; 4:00p 4:19 4:28 4:33; '
         '4:40 4:59 5:08 5:13; /e40; 1:20a 1:39 1:48 1:53'),
   SUN: ('6:00 6:05 6:15 6:33; 6:40; 7:20; 8:00; /e40; 4:00p; 4:40; /e40; 12:40a 12:45 12:55 1:13',
         '6:40 6:59 7:08 7:13; 7:20; 8:00; /e40; 4:00p 4:19 4:28 4:33; 4:40 4:59 5:08 5:13; /e40; 1:20a 1:39 1:48 1:53')}),
 'f': ('F', 'Solano & The Alameda',
   [(SF, 0), (YB, 6), (AB, 14), (F40, 18), ('59th St. & Adeline St.', 21), ('Alcatraz Ave. & Adeline St.', 23), ('Ashby Ave. & Adeline St.', 25),
    ('Ward St.', 26), ('Dwight Way', 27), ('Bancroft Way', 29), ('University Ave.', 31), ('Virginia St.', 32), ('Vine St. & Shattuck Ave.', 33),
    ('Berryman St. & Henry St.', 35), ('Hopkins St. & Sutter St.', 37), ('Solano Ave. & The Alameda', 39)],
   [L1E, (F40, L40), L7E, L9E, ('University Ave.', L11E), ('Solano Ave. & The Alameda', _wiki('SP Line 12', -1))],
   ['Solano Ave. & The Alameda', 'University Ave.', 'Alcatraz Ave. & Adeline St.', SF], [SF, 'Alcatraz Ave. & Adeline St.', 'University Ave.', 'Solano Ave. & The Alameda'], {
   WK: ('5:01 5:09 5:17 5:40; 6:01 6:09 6:17 6:40; 6:21 6:29 6:38 7:01; 6:36 6:44 6:53 7:17; 6:51 6:59 7:08 7:32; 7:01 7:09 7:18 7:42; 7:11 7:19 7:28 7:52; '
        '7:21 7:29 7:38 8:02; 7:31 7:39 7:48 8:12; 7:39 7:47 7:56 8:20; 7:51 7:59 8:08 8:32; 8:06 8:14 8:23 8:47; 8:21 8:29 8:38 9:02; /e20; '
        '4:41p 4:49 4:58 5:22; 4:51 4:59 5:08 5:32; 5:01 5:09 5:18 5:42; 5:11 5:19 5:28 5:52; 5:21 5:29 5:38 6:02; 5:41 5:49 5:58 6:22; 6:01 6:09 6:18 6:42; '
        '6:21 6:29 6:38 7:01; /e20; 9:41p 9:49 9:58 10:21; LATE_IN',
        '5:47 6:10 6:18 6:26; 6:47 7:11 7:20 7:28; 7:07 7:31 7:40 7:48; 7:22 7:46 7:55 8:03; 7:37 8:01 8:10 8:18; 7:47 8:11 8:20 8:28; 8:07 8:31 8:40 8:48; '
        '/e20; 4:07p 4:31 4:40 4:48; /e10; 6:07p 6:31 6:40 6:48; 6:27 6:51 7:00 7:08; /e20; 10:07p 10:31 10:40 10:48; LATE_OUT'),
   SAT: ('5:01 5:09 5:17 5:40; 6:01 6:09 6:17 6:40; 6:41 6:49 6:58 7:22; 7:01 7:09 7:18 7:42; 7:21 7:29 7:38 8:02; 7:41 7:49 7:58 8:22; 8:01 8:09 8:18 8:42; '
         '/e20; 6:01p 6:09 6:18 6:42; 6:21 6:29 6:38 7:01; /e20; 9:41p 9:49 9:58 10:21; LATE_IN',
         '5:47 6:10 6:18 6:26; 6:47 7:11 7:20 7:28; 7:27 7:51 8:00 8:08; 7:47 8:11 8:20 8:28; 8:07 8:31 8:40 8:48; /e20; 4:47p 5:11 5:20 5:28; '
         '5:07 5:31 5:40 5:48; 5:27 5:51 6:00 6:08; /e20; 10:07p 10:31 10:40 10:48; LATE_OUT'),
   SUN: ('5:01 5:09 5:17 5:40; 6:01 6:09 6:17 6:40; 6:46 6:54 7:02 7:25; 7:31 7:39 7:47 8:10; 8:16 8:24 8:32 8:56; 9:01 9:09 9:17 9:40; 9:31 9:39 9:47 10:10; '
         '10:01 10:09 10:18 10:41; 10:21 10:29 10:38 11:01; 10:41 10:49 10:58 11:22; /e20; 6:01p 6:09 6:18 6:42; 6:21 6:29 6:38 7:02; /e20; '
         '9:41p 9:49 9:58 10:22; LATE_IN',
         '5:47 6:10 6:18 6:26; 6:47 7:10 7:18 7:26; 7:32 7:55 8:03 8:11; 8:17 8:40 8:48 8:56; 9:03 9:26 9:35 9:43; 9:47 10:11 10:20 10:28; '
         '10:17 10:41 10:50 10:58; 10:47 11:11 11:20 11:28; 11:07 11:31 11:40 11:48; /e20; 4:47p 5:11 5:20 5:28; 5:07 5:31 5:40 5:48; 5:27 5:51 6:00 6:08; '
         '/e20; 10:07p 10:31 10:40 10:48; LATE_OUT')}),
}
LATE = {'LATE_IN': '10:02 10:10 10:18 10:41; 10:22 10:30 10:38 11:01; 10:42 10:50 10:58 11:21; 11:03 11:10 11:18 11:41; 11:43 11:50 11:58 12:21a; '
                   '12:24a 12:31 12:39 1:01; 1:11 1:18 1:26 1:49',
        'LATE_OUT': '10:27 10:51 10:59 11:07; 10:47 11:11 11:19 11:27; 11:07 11:31 11:39 11:47; 11:27 11:51 11:59 12:07a; 11:47 12:11a 12:19 12:27; '
                    '12:27a 12:50 12:58 1:05; 1:07 1:30 1:38 1:45; 2:07 2:30 2:38 2:45'}

def tm(tok, ref):
    """minutes after the service day's midnight: the first time at or after ref (a/p given: that half of the day)"""
    s = tok[-1] if tok[-1] in 'ap' else ''; h, m = map(int, (tok[:-1] if s else tok).split(':')); v = (h % 12) * 60 + m
    if s: v += 720 if s == 'p' else 0; step = 1440
    else: step = 720
    while v < ref: v += step
    return v
def parse(text, n, tail):
    """-> trips: [[minutes or None for each timing point]]; tail: short rows are missing their first timing points (to SF) or last (from SF)"""
    for k, v in LATE.items(): text = text.replace(k, v)
    out, prev, every = [], None, None
    for row in [r.strip() for r in text.split(';')]:
        if row.startswith('/e'): every = int(row[2:]); continue
        toks = row.split(); ref = prev[0] if prev else 180
        if len(toks) == 1:
            st = tm(toks[0], ref); offs = [None if x is None else x - prev[0] for x in prev[1]]
            times = [None if o is None else st + o for o in offs]
        else:
            vals = []
            for t in toks: vals.append(tm(t, vals[-1] if vals else ref))
            times = ([None] * (n - len(vals)) + vals) if tail else (vals + [None] * (n - len(vals)))
            st = vals[0]
        if every:
            p0 = prev[0]; offs = [None if x is None else x - p0 for x in prev[1]]; c = p0 + every
            while c < st - 2: out.append([None if o is None else c + o for o in offs]); c += every
            every = None
        out.append(times); prev = (st, times)
    return out

def build_route(r):
    title, end, stops, wps, tp_in, tp_out, days = R[r]
    places, outp = {}, {}
    for way in ('in', 'out'):
        gk = 'sk:key_' + way
        pts = [(n, ll) for n, _, ll in COMMON] + [w if isinstance(w[0], str) else (None, w) for w in wps]
        pts = [(n, tuple(PINS[key_lines.gid(r, n)]) if n and n != SF and key_lines.gid(r, n) in PINS and n == pts[-1][0] else ll) for n, ll in pts]   # a moved terminus ends the route
        nodes = []
        for n, ll in pts:
            nd, off = ab_lines.snap(gk, ab_lines._xy([ll])[0], 400)
            assert nd, (r, way, n, ll, off)
            nodes.append((n, nd))
        line, anc = [nodes[0][1]], {SF: 0}
        for (n0, a), (n1, b) in zip(nodes, nodes[1:]):
            p = ab_lines.path(gk, a, b, 1e6); assert p, (r, way, n0, n1)
            line += p[1:]
            if n1: anc[n1] = len(line) - 1
        cum = [0.0]
        for u, v in zip(line, line[1:]): cum.append(cum[-1] + math.dist(u, v))
        mins = {s[0]: s[1] for s in stops}
        # fixed points: the terminal, the far end, and every stop Brendan placed by hand (projected onto the route); the rest spaced by minutes between them
        LS = LineString(line); fixed = {SF: 0.0, stops[-1][0]: cum[-1]}
        for st in stops:
            g = key_lines.gid(r, st[0])
            if g in PINS and st[0] != SF: fixed[st[0]] = LS.project(Point(ab_lines._xy([PINS[g]])[0]))
        A = sorted(((mins[n], d) for n, d in fixed.items()), key=lambda x: x[0])
        for (m0, d0), (m1, d1) in zip(A, A[1:]):
            if d1 < d0: print('  !! order', r, way, m0, m1, round(d0), round(d1))
        if os.environ.get('KEY_ANC') == r + way: print(sorted(fixed.items(), key=lambda x: x[1]))
        def dist_at(m):
            for (m0, d0), (m1, d1) in zip(A, A[1:]):
                if m0 <= m <= m1: return d0 + (d1 - d0) * (m - m0) / (m1 - m0) if m1 > m0 else d0
            raise ValueError(m)
        def xy_at(d):
            for i in range(1, len(cum)):
                if cum[i] >= d:
                    f = (d - cum[i - 1]) / (cum[i] - cum[i - 1]) if cum[i] > cum[i - 1] else 0; u, v = line[i - 1], line[i]
                    return (u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f)
            return line[-1]
        mine = [s for s in stops if len(s) < 3 or s[2] in (way, 'flag')]
        info = []
        for s in mine:
            d = dist_at(s[1]); g = key_lines.gid(r, s[0])
            lon, lat = PINS[g] if g in PINS else ab_lines.inv(*xy_at(d))
            info.append((s[0], s[1], d, len(s) > 2 and s[2] == 'flag'))
            places.setdefault(s[0], [round(lon, 6), round(lat, 6)])
        outp[way] = info
        tps = tp_in if way == 'in' else tp_out
        tpm = [mins[n] for n in tps]
        cols = {}
        for mask, (rin, rout) in days.items():
            for trip in parse(rin if way == 'in' else rout, len(tps), way == 'in'):
                known = [(m, t) for m, t in zip(tpm, trip) if t is not None]
                lo, hi = min(m for m, _ in known), max(m for m, _ in known)
                row = []
                for name, m, d, flag in info:
                    if not lo <= m <= hi: row.append(None); continue
                    ex = [t for (mm, t), nn in zip(zip(tpm, trip), tps) if nn == name and t is not None]
                    if ex: row.append((ex[0], False)); continue
                    ks = sorted(known)
                    for (m0, t0), (m1, t1) in zip(ks, ks[1:]):
                        if m0 <= m <= m1: row.append((round(t0 + (t1 - t0) * (m - m0) / (m1 - m0)), True)); break
                if way == 'in': row = row[::-1]
                fst = next(x[0] for x in row if x); d0 = fst // 1440
                key = tuple((x[0] - 1440 * d0, x[1]) if x else None for x in row)
                mk = mask[-d0:] + mask[:-d0] if d0 else mask
                cols[key] = ''.join('1' if a == '1' or b == '1' else '0' for a, b in zip(cols.get(key, '0000000'), mk))
        order = info[::-1] if way == 'in' else info
        tot = order[-1][2] if way == 'out' else order[0][2]
        write(r, way, title, end, order, cols, tot)
    return places

def clock(m):
    m %= 1440; h, mm = divmod(m, 60); s = 'a' if h < 12 else 'p'; return f'{h % 12 or 12}.{mm:02d}{s}'
DN = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
def days(mask): return 'daily' if mask == '1111111' else ','.join(d for d, b in zip(DN, mask) if b == '1')
def write(r, way, title, end, order, cols, tot):
    ks = sorted(cols, key=lambda k: next(x[0] for x in k if x) + (1440 if next(x[0] for x in k if x) < 180 else 0))
    frm, to = (end, 'San Francisco') if way == 'in' else ('San Francisco', end)
    fn = os.path.join(HERE, 'timetables_key', f'key_{r}_{way}.csv')
    with open(fn, 'w') as fh:
        fh.write(f'# Key System {title} line, {"to" if way == "in" else "from"} San Francisco: GENERATED by key_gen.py from the 1948 public timetable (Western Railway Museum archives); see key_gen.py.\n')
        for j, k in enumerate(ks):
            idx = [i for i, x in enumerate(k) if x]
            note = (f'Key System {title} train, {order[idx[0]][0]} to {order[idx[-1]][0]}: timetable from the Western Railway Museum archives (Suisun City, California). '
                    'Times at the timing points as printed; at the stops between, estimated from the timetable\'s average minutes; stop positions approximate')
            fh.write(f'#train col=T{j} num="" dir=down days="{days(cols[k])}" kind=passenger from="{order[idx[0]][0]}" to="{order[idx[-1]][0]}" note="{note}"\n')
        fh.write('mile,station,principal,' + ','.join(f'T{j}' for j in range(len(ks))) + '\n')
        for i, (name, m, d, flag) in enumerate(order):
            row = []
            for k in ks:
                x = k[i]; idx = [q for q, y in enumerate(k) if y]
                if not x: row.append(''); continue
                pre = 'lv ' if i == idx[0] else 'ar ' if i == idx[-1] else ''
                row.append(pre + ('~' if x[1] else '') + ('f' if flag else '') + clock(x[0]))
            mi = abs(d - (order[0][2])) / 1609.34
            fh.write(f'{mi:.2f},{name},{1 if name in (SF, end) or i in (0, len(order) - 1) else 0},' + ','.join(row) + '\n')
    print(r, way, f'{tot / 1609.34:.1f} mi', len(ks), 'columns')

if __name__ == '__main__':
    P = {}
    for r in R: P[r] = build_route(r)
    json.dump(P, open(os.path.join(HERE, 'timetables_key', 'key_places.json'), 'w'), indent=1)
