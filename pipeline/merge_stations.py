"""Joint stations (Brendan, 17 October 2026): stations of two or three railways that were one station in 1948 become one stop on the page
and in the GTFS feed. Applied at assembly, before real_ends. The first id of each group is kept (its position and name)."""
import csv, io
MERGE = [
 # Saskatchewan: agreed shared or union stations
 ['CN_REGINA', 'CP_REGINA'], ['CN_NORTH_BATTLEFORD', 'CP_NORTH_BATTLEFORD'], ['CN_BATTLEFORD', 'CP_BATTLEFORD'], ['CN_HUMBOLDT', 'CP_HUMBOLDT'],
 ['CN_PRINCE_ALBERT', 'CP_PRINCE_ALBERT'], ['CN_MELFORT', 'CP_MELFORT'], ['CN_MEDSTEAD', 'CP_MEDSTEAD'], ['CN_GLENBUSH', 'CP_GLENBUSH'],
 # Alberta: the Drumheller valley, CP over the CN (the CN stations)
 ['CN_DRUMHELLER', 'CP_DRUMHELLER'], ['CN_WILLOW_CREEK', 'CP_WILLOW_CREEK'], ['CN_EAST_COULEE', 'CP_EAST_COULEE'], ['CN_DOROTHY', 'CP_DOROTHY'],
 ['CN_TREFOIL', 'CP_TREFOIL'],
 # Washington: the NP - UP joint line Tacoma - Portland, and the other shared stations
 ['NP_STEILACOOM', 'UP_STEILACOOM'], ['NP_EAST_OLYMPIA', 'UP_EAST_OLYMPIA'], ['NP_TENINO', 'UP_TENINO'], ['NP_BUCODA', 'UP_BUCODA'],
 ['NP_CENTRALIA', 'UP_CENTRALIA'], ['NP_CHEHALIS', 'UP_CHEHALIS', 'MILW_CHEHALIS'], ['NP_NAPAVINE', 'UP_NAPAVINE'], ['NP_WINLOCK', 'UP_WINLOCK'],
 ['NP_VADER', 'UP_VADER'], ['NP_CASTLE_ROCK', 'UP_CASTLE_ROCK'], ['NP_OSTRANDER', 'UP_OSTRANDER'], ['NP_KELSO_LONGVIEW', 'UP_KELSO_LONGVIEW'],
 ['NP_KALAMA', 'UP_KALAMA'], ['NP_WOODLAND', 'UP_WOODLAND'], ['NP_RIDGEFIELD', 'UP_RIDGEFIELD'], ['NP_FELIDA', 'UP_FELIDA'],
 ['UP_KENT', 'MILW_KENT'], ['UP_AUBURN', 'MILW_AUBURN'], ['UP_CHENEY', 'MILW_CHENEY'],   # Auburn (Brendan, 30 Nov 2026); Cheney: the Milwaukee over the UP (V263)
  ['UP_SUMNER', 'MILW_SUMNER'], ['UP_NORTH_PUYALLUP', 'MILW_NORTH_PUYALLUP'],
 ['NP_PASCO', 'SPS_PASCO'], ['NP_KENNEWICK', 'SPS_KENNEWICK'], ['UP_AYER', 'CPRR_AYER'],
 # Manitoba: Winnipeg Union Station (CN, NP, GN), and the Emerson Junction - Morris - Winnipeg line the NP and GN both used (18 October)
 ['CN_WINNIPEG', 'NP_WINNIPEG', 'GN_WINNIPEG'], ['CN_EMERSON_JUNCTION', 'NP_EMERSON_JN', 'GN_EMERSON_JUNCTION'], ['CN_LETELLIER', 'NP_LETELLIER', 'GN_LETELLIER'],
 ['CN_ST_JEAN_BAPTISTE', 'NP_ST_JEAN_BAPTISTE', 'GN_ST_JEAN_BAPTISTE', 'GN_ST_JEAN'], ['CN_MORRIS', 'NP_MORRIS', 'GN_MORRIS'],
 ['CN_STE_AGATHE', 'NP_ST_AGATHE', 'GN_ST_AGATHE'],   # CN, NP and GN one station each (Brendan, 20 October)
 ['CN_PORTAGE_JUNCTION', 'NP_PORTAGE_JUNCTION', 'GN_PORTAGE_JUNCTION'],   # one station (Brendan, 4 November 2026)
 ['CP_GRETNA', 'GN_GRETNA'], ['CP_NOYES', 'GN_NOYES'], ['CN_EMERSON', 'GN_EMERSON'],
]
MERGE += [
 # New England (Brendan, 17 Nov 2026): the CP's Montreal - Boston trains and the Central Vermont's share the B&M stations White River Jct. - Boston
 ['CP_WHITE_RIVER_JUNCTION_VT', 'CN_WHITE_RIVER_JUNCTION_VT'], ['CP_CONCORD_N_H', 'CN_CONCORD_N_H'], ['CP_MANCHESTER_N_H', 'CN_MANCHESTER_N_H'], ['CP_NASHUA_N_H', 'CN_NASHUA_N_H'],
 ['CP_LOWELL_MASS', 'CN_LOWELL_MASS'], ['CP_BOSTON_NORTH', 'CN_BOSTON_NORTH'], ['CP_WOODSVILLE_N_H', 'BC_WOODSVILLE_N_H'], ['CP_STANBRIDGE', 'CN_STANBRIDGE'],   # Stanbridge union station (CP and CV; Brendan, 18 Nov 2026)
 ['CP_WELLS_RIVER_VT', 'BC_WELLS_RIVER_VT'],
 ['BM_NORTH_ADAMS_MA', 'NYC_NORTH_ADAMS_MASS'],   # North Adams Union Station: B&M owns it, the NYC (B&A North Adams branch) a tenant (Brendan, 18 Dec 2026)
 # Brendan, 4 November 2026
 ['CN_MARYFIELD', 'CP_MARYFIELD'],                                    # both railways' trains call at the CN station
 ['CP_ST_PAUL', 'GN_ST_PAUL'],                                        # St. Paul Union Depot: one station for every St. Paul railway unless a table says otherwise
 ['CN_SMOOTH_ROCK', 'ONR_SMOOTH_ROCK'], ['CN_FAUQUIER', 'ONR_FAUQUIER'], ['CN_MOONBEAM', 'ONR_MOONBEAM'], ['CN_KAPUSKASING', 'ONR_KAPUSKASING'],   # ONR trains over the CN: the CN stations
]
 # Brendan, 10 November 2026: the Dominion Atlantic uses the CN stations at Halifax, Bedford, Windsor Junction and Truro, and Middleton
MERGE += [['CN_HALIFAX', 'CP_HALIFAX'], ['CN_WINDSOR_JUNCTION', 'CP_WINDSOR_JUNCTION'], ['CN_TRURO', 'CP_TRURO'], ['CN_MIDDLETON', 'CP_MIDDLETON'],
          ['CP_EVANGELINE_WHARF', 'CN_EVANGELINE_WHARF']]   # Yarmouth, N.S.: Evangeline Wharf, served by both (Brendan, 10 Nov 2026); the CN and DAR stations are apart
# after split_stops (the ids it gives same-named stations far apart): Rosedale, Alta., CN and CP one station (the CP over the CN; Brendan, 4 November 2026)
MERGE += [['TORONTO_UNION', 'CN_TORONTO_UNION', 'CP_TORONTO_UNION']]   # Toronto Union Station: one stop (Brendan, 27 Nov 2026: it showed as three). The CN and CP entries in
# on_lines.SHARED were lost into a comment in V217; this joins them at assembly (restore SHARED when on_build is next re-run)
MERGE += [['NYC_WINTON_PLACE_OHIO', 'PRR_WINTON_PLACE_CINCINNATI_OH']]   # Winton Place, Cincinnati: B. & O., N.Y.C., P.R.R. and N. & W. one station; the B. & O.'s other one is on its Dayton line (Brendan, 28 Dec 2026)
MERGE += [['SOU_JASPER_AL', 'IC_JASPER_AL']]   # Jasper, Ala.: the I.C. ran Haleyville - Jasper on the Southern's track, and stops at its station (Brendan's question, 28 Dec 2026)
MERGE += [['ATSF_ST_JOSEPH_MO', 'UP_ST_JOSEPH_MO']]   # St. Joseph Union Depot: the Union Pacific's trains came over the bridge to it (31 Dec 2026)
MERGE += [['ATSF_EAST_FT_MADISON_IL', 'ATSF_EAST_FORT_MADISON_IL'], ['NF_NIPPER_S_HARBOUR_49_79', 'NF_NIPPER_S_HR_49_79'], ['MILW_MADISON_FRANKLIN_STREET_WI', 'MILW_FRANKLIN_STREET_WI'], ['CP_BROOTEN_MINN', 'CP_BROOTEN']]   # one place under two ids (the consistency check, 31 Dec 2026)
MERGE_AFTER = [['CN_ROSEDALE_CN_168', 'CP_ROSEDALE'], ['CN_BEDFORD', 'CP_BEDFORD_ONCP900']]   # Bedford, N.S.: CN and the DAR one station (Brendan, 10 Nov 2026)
TO = {g: grp[0] for grp in MERGE for g in grp[1:]}

def apply(viz, gt, groups=None):
    TO = {g: grp[0] for grp in (groups if groups is not None else MERGE) for g in grp[1:]}
    seen = set()
    for L in viz.get('lines', []):
        for s in L.get('stations', []):
            if s.get('gid') in TO: s['gid'] = TO[s['gid']]; seen.add(s['gid'])
    def redo(fn, col):
        if fn not in gt: return
        rows = list(csv.reader(io.StringIO(''.join(gt[fn]))))
        h = rows[0]; k = h.index(col); out = [h]; ids = set()
        for r in rows[1:]:
            if not r: continue
            if r[k] in TO: r[k] = TO[r[k]]
            if fn == 'stops.txt':
                if r[k] in ids: continue
                ids.add(r[k])
            out.append(r)
        buf = io.StringIO(); csv.writer(buf, lineterminator='\n').writerows(out); gt[fn] = buf.getvalue().splitlines(keepends=True)
    redo('stops.txt', 'stop_id'); redo('stop_times.txt', 'stop_id')
    return sorted(set(TO.values()) - seen)
