# The Digital Model Railway — changelog and archive

The history of the project, moved out of STATE.md on 16 November 2026 (Version 176) so that STATE.md stays short. Nothing here needs reading to start work:
search it (`grep -n "Version 168" CHANGELOG.md`) when you need the detail of a past version, an old plan or a superseded list.
Order: the old fix list, plans and to-do lists as they stood in STATE.md (many superseded: TODO.md is the live list), with the version sections in
between as they were written; then Versions 167 on. **New version sections are added at the end.**

## Bundle (retired 22 October 2026)

`tools/bundle.py` made the zips chats used to pass the project along (`bcer_project.zip`, `bcer_inputs.zip`). Replaced by the two repositories.

## Fix list

### Done in Version 40 (8 October 2026, the scheduled update)
- 2 N.A.R. 5 and 6 passenger trains. 3 Selected train's route lit (`selRoute`, `drawSelRoute` in the page: one piece per run between stops, so a
  boat or train that doubles back is right; covered part at 28 % opacity, the rest 80 %, stops ringed). 5 Credits in the panel footer (links to
  the two Wikipedia articles and kettlevalleyrailway.ca). 6 Whitecourt trains by the main line to the St. Albert crossing (`via` points).
  8 Station panel is a departure board: Departures then Arrivals, "to"/"from" the real ends; list rows no longer say Eastbound/Westbound
  (`dirLabels` no longer read by the page). 9 and 17 Brendan's 31 Alberta traces in the graphs (`BITS` in `ab_lines.py`, by order in the file);
  every dashed stretch is gone (`dashed_estimates.kml` is empty); the CP Red Deer bypass (post-1948) is left out of both graphs (`LATER`), the
  CN reaches its downtown Red Deer station over CP track (`CN_OVER_CP` box, trace 2) and that stretch is drawn in CP colours (edge `own`,
  `BIT_OWNER`; 9.9 mi by the wye against 8.4 printed, accepted with `force`); Jaydot at 8.3 mi past Cressday along his trace; N.A.R. Waterways
  line on his Carbondale–Egremont trace (the old `via` points dropped). 10 "Hide boxes" toggle (controls bar; tap the small clock card or the
  panel heading to open again; starts minimised on a narrow screen; `S.min`, `setMin`, `insets()`; the phone panel sits above the control
  bar by its measured height, `--ctl`). 11 Rogers Pass by the Connaught Tunnel (`CONNAUGHT_PATH` in `nrwn_build.py`; route 519.1 mi against
  519.4 printed; Mount Macdonald and Shaughnessy tunnels 0 % used). 12 A mixed train's own first and last stops are drawn normally (not where
  it only enters or leaves the map: trips with a real end beyond). 13 Slider 3 a.m. to 3 a.m. 14 Chelohsin: the week without the fortnightly
  calls, turning at Sullivan Bay (~6.30 p.m. Wed); the southbound sailing starts there and calls at Simoom Sound 9.00 p.m.; `tools/check_vessels.py`
  (0 overlaps, 23 named vessels). 15 CN 195/196 from Jasper over the main line's track (`cn_north_build` now needs `mainline_build`); Table 166
  of the 1948 Guide: No. 195 leaves Jasper (Pacific time) 4.00 p.m. on its own, connecting with Nos. 1 and 3 from Edmonton, so no through
  running; the first rows agree with the 1949 table, except the 1948 table has no Yellowhead row. 16 CP Table 136 over the CN Kneehill–
  Drumheller–Rosedale (`CP_OVER_CN` box) and the joint line to Trefoil (trace 23). 18 Ships named (`SHIP` in `boats_build.py`; notes say the
  Joan/Elizabeth and Kathleen/Charlotte pairs could be the other way round). 19 Real ends (`real_ends.py`, applied in `build.py` finish).
  CP 3/4/7/8/13/14 ending at Medicine Hat is right: Table 6 times them nowhere east of it. 20 Cy Peck (`bfp`, livery `gif`). 21 Squamish
  (Government Dock) moved and renamed (one stop for PGE and boats, gid kept). 22 North Vancouver ferry (`bnv`, 152 sailings, livery `nvf`).

- Version 41 (8 Oct): Stettler has two stations (Brendan): CN on the north-south line at his point (`places` in `cn_209`), CP on the east-west
  line by its mileage (`noplace` in `cp_139`); before, both took the names file's point on the CN line and the CP route ran down to it, so
  2 km of CP line was drawn as CN. Today's track there is all Alberta Prairie Railway, in both graphs.

- Version 42 (8 Oct): **Strathmore.** The cp main line now runs Shepard–Strathmore–Gleichen on Brendan's trace (`ab_cp_t143s.csv`: Nos. 1–4's
  calls from Table 143, miles from Calgary; the east part in `mainline_build.py` is two legs, that file then Table 6). Nos. 7 and 8 (by
  Carseland, with stops) are on a line of their own, `cpc` (GTFS route CPCA): the main line's track (drawn by cp, segments 'none') except
  Shepard–Gleichen by Carseland, with the same station gids, so the boards still list them. On the cp line, Table 6's miles east of Gleichen
  are 4.5 less (counted by Strathmore); on cpc they are as printed. Nos. 13 and 14 (no calls between Calgary and Medicine Hat) are put on
  the Strathmore line: not confirmed. The page is about 0.35 MB bigger for cpc's copy of the route. `tools/ab.py` now names the trains moved.

### Waiting (Version 40)
- **Chelohsin fortnightly calls:** Phillips Arm, Fraser Bay and Allison Harbour are all left out of the week shown; whether Phillips Arm and
  Fraser Bay fall in the same week as Allison Harbour needs the guide's Route 5 page (not in the scans here).
- **CN M311/312 (Biggar):** Table 230 (Bodo) is not on the map, so there is nothing to give the real end to.
- **North Vancouver ferry peak windows** (7–9 a.m., 4–6 p.m.) are his default, unconfirmed. Liveries for the two ferries are Claude's picks.
- **Item 11, other crossings:** only Rogers Pass was checked (the route has no doubled-back edges, Spirals and Connaught covered 100 %).
- Credits are in the footer, which phones hide (as the sources were before).

### For the next update
23. (8 Oct, Brendan) **Rename the North Vancouver ferry landings**: "Foot of Lonsdale" becomes **North Vancouver**, "Foot of Columbia" becomes
   **Vancouver (NV Ferries)** (`P`, `PLACED`, `BY_HAND`, the `bnv` service's seq and name, and `_nvf()` labels in `boats_build.py`; gids follow
   the names). Sailing headings drop the bracket, so they read "North Vancouver to Vancouver".
24. (8 Oct, Brendan's guess) **The Mountaineer (Nos. 13 and 14) by Carseland**, not Strathmore: move them to the `cpc` line with Nos. 7 and 8
   in `mainline_build.py` (the `num not in ('7', '8')` tests, the `carse` rows, `LL = cpc if num in ('7', '8')`, and the route long name). They
   have no calls between Calgary and Medicine Hat; say in their note it is his best guess.

### Earlier items (kept for the record)

Brendan's list of 2–3 October (standard time; CP pier separate from the station; two-line ship names; "Steamer" badge; Cowans Point; steamer
names; Westview; the two Victoria terminals; mixed-only stations minor; the Chelohsin landings) was all done in Version 32. Nothing is waiting.
New items go here as he dictates them; do them only when he says to (he may expect them in the next rebuild — ask if it is not clear).
1. (3 Oct, "don't fix it yet, but consider") The S.I. terminal in Spokane was the Oregon Railroad & Navigation Co. (Union Pacific) station,
   Union Station on Trent Avenue, reached over UP track that is not in the S.I. trace. The trace ends 1.9 mi short by the timetable, and Union
   Station (about 47.6607, -117.4185) is 1.8 mi west of the trace's end, so the two agree. Options: a straight estimated run along Trent Avenue
   into the station, or a UP trace from Brendan.
2. (4 Oct, "for the next update") Northern Alberta Nos. 5 and 6 (McLennan–Hines Creek) are coaches and sleepers in the Guide, not a mixed
   train: in `ab_nar_t179a.csv` change `kind=mixed` to `kind=passenger` on both `#train` lines (they then show as No. 5 and No. 6, not M5
   and M6) and re-run `ab_nar_build`.
3. (4 Oct, held until he says) Light up a selected train's route, as TRAVIC does: when a train or boat is selected, draw its line between
   its first and last stop on top of the map in its colour, **dimmer for the part already covered and brighter for the part to come**, with
   its stops picked out. Page only (`page_template.html`): each trip's stops carry the distance along the line and each line's points carry
   the same distance, so cut the track between them; build the path when the selection changes, not every frame.
4. (4 Oct) Brendan is looking for more branch-line shapefiles or traces to replace the dashed estimates (listed in the Alberta section).
   A trace goes in `traces/` and into the graph in `ab_lines.graph` (see how `nar_barrhead_branch.tsv` is added).
5. (4 Oct, with the next update) Add a credits line to the page from the Credits section above.
6. (4 Oct, found with Brendan; change when he says) **St. Albert line out of Edmonton.** As drawn, CN Table 210 (Whitecourt) leaves the
   Edmonton station over the Canadian Northern set's direct line: 9.7 mi to St. Albert against 11.4 printed. If instead it follows the main
   line towards B.C. to where the two cross (53.5801, -113.5931; 6.6 mi) and turns north there, it is 11.2 mi. The historical file
   (`traces/hr_rails`) has no direct line and starts the St. Albert line at that point, so the direct line was gone by 1948. To change: in
   `ab_cn_build.py` give `cn_210` two `via` points on the main line (one about half way, one at the crossing) with `places` for them, and
   drop its `force`. The Athabasca line (Table 218) is drawn over the Northern Alberta to Morinville (25.9 mi against 26.0 printed), which
   fits: the file gives Morinville–St. Albert as abandoned in 1948, the 1946 Guide has a St. Albert stop and 24.7 mi, the 1948 Guide neither.
7. (4 Oct) Brendan: the straight dashed lines look fine; the historical file is for build and abandonment dates (routing decisions), not for
   bending the estimates.
8. (4 Oct, for the next rebuild; Brendan chose it) **Station panels become a departure board.** The "Eastbound / Westbound" headings with
   each line's fixed list of places are wrong off the original lines (at Calgary every CP arrival reads "Eastbound", to Kamloops, Revelstoke,
   Banff and Medicine Hat). Replace the direction groups with one list in time order, each row: time, train (number, name), and where it is
   going from here (its last stop; "from X" for a train that ends here). No compass words. Works the same for steamers and B.C. Electric
   cars. Settled with him: two lists one after the other, **Departures** (every train leaving: time it leaves, train, "to" its last stop) then
   **Arrivals** (every train arriving, through trains included: time it arrives, train, "from" its first stop). A through train is on both, so
   a station where the table prints an arrival and a departure shows each in its own list. A train that starts here is on Departures only,
   one that ends here on Arrivals only. The line's
   `dirLabels` are then no longer needed by the station panel (check where else the page uses them before removing).
9. (4 Oct, trace to come from Brendan) **Red Deer, CN terminal.** The CN trains of Table 204 reached their Red Deer terminal over CP track,
   swinging south of downtown; as drawn they follow the Canadian Northern set's spur, 5.6 mi from Red Deer Junction against 8.4 printed
   (accepted with `force` in `cn_204`). He will send a crude trace: add it to the graph in `ab_lines.graph` (the CN graph leaves CP track
   out, so the trace must cover the CP part), give Red Deer (CN) a `places` point at the terminal, and drop the `force`.
10. (5 Oct, for the next version) **Phones.** Brendan: the artifact is basically unusable on mobile. Add a way to minimise the info boxes:
   the title and legend card collapses to the clock and day (tap to open), the right-hand panel becomes a sheet that slides down to its
   heading, the control bar stays. One version for phone and desktop (the same toggle everywhere); on a narrow screen start collapsed. Page only: CSS, a toggle, and `insets()` must give the freed space
   back to the map so the views fit it. Check with `tools/shots.py` at a phone size (390 x 844) and `tools/perf.py`.
11. (5 Oct, for the next update) **Rogers Pass.** Brendan: coming from the west the CP route goes into the Mount Macdonald Tunnel (opened
   1988, so not there in 1948) and then jumps from inside it to the Connaught Tunnel as the shorter track. Likely cause: the two tunnels cross
   in plan and the route graph joins track that shares a point (or lies within 4 m), so it treats the crossing as a junction. In 1948 the line
   was the 1916 one: up the Beaver valley on the upper (Stoney Creek) line, through the Connaught Tunnel, Glacier station at its west portal,
   down the Illecillewaet. The 1988 line (the lower Beaver valley grade, the Mount Shaughnessy and Mount Macdonald tunnels) must be kept out.
   The CP route is `R['CP']` in `nrwn_routes.pkl` (made by `nrwn_build.py`): re-route that stretch with points forced onto the Connaught line
   (or leave the 1988 track out of the graph), check Glacier and the stations either side against the printed miles, and look for the same
   fault wherever a newer line crosses an older one (the Spiral Tunnels are 1909 and fine).
12. (5 Oct, for the next update) **Mixed-only stations.** The rule that a station only mixed trains call at is drawn minor gets an exception:
   a station where a mixed train starts or ends is drawn normally (as its `principal` flag in the data says). In `page_template.html`, where
   `only` is worked out, leave out each mixed trip's first and last stop. Default for trains cut at the Saskatchewan boundary (their first
   or last stop on the map is not where the train really starts or ends, e.g. Compeer, Hayter, Jaydot): that end does NOT count; the Alberta
   tables carry `from=` / `to=` for these, so `ab_lines.py` can mark the trip (the page already has a `beyond` field on trips). Brendan to confirm.
13. (5 Oct, for the next update) **A 24-hour time slider.** It runs 5 a.m. to 3 a.m. (`min="18000" max="97200"`, `TMIN`/`TMAX` 5 h and 27 h), so
   3 to 5 a.m. is never shown, and with Alberta the main lines are busy then (about 54 trips on the move at any moment between 2 and 4 a.m.,
   all services counted; fewest trips START in the hours 2, 3 and 4). **Settled: 3 a.m. to 3 a.m.** (the slider already ends there and the
   station boards already use a 3 a.m. window). Change the slider's min, `TMIN`, the
   tick labels, and the carry-over test `t.end <= k * 86400 + 5 * 3600`; check trains running through the boundary on each day.
14. (5 Oct, for the next update; looked into the same day) **Chelohsin in two places at once.** Union Route 5 is entered as two trips whose
   estimated times overlap on Wednesday evening: northbound `BU5N-N` runs Monday 5.00 p.m. to Wednesday 10.00 p.m. (ending at Allison
   Harbour), while southbound `BU5S-S` leaves Simoom Sound at 8.00 p.m. the same Wednesday. So from 8 to 10 p.m. there are two ships, one
   still northbound and one already southbound from a port the first has not come back to. The fault came in with the Version 32 landings
   (Allison Harbour added at the north end without moving the southbound start). Only the Vancouver hours are printed; the rest are
   estimates in `boats_build.py`. Fix: make the southbound trip start where and when the northbound ends (or join them as one voyage), in the
   guide's order of calls, and add a check to `tools/` that no vessel has overlapping trips. The Friday Alert Bay trip does not overlap.
   The root of it: the guide has Sullivan Bay and (fortnightly) Allison Harbour on Wednesday p.m. northbound AND the southbound leaving
   Simoom Sound on Wednesday p.m.; Allison Harbour is some three hours beyond Sullivan Bay each way, so a week that includes it cannot also
   leave Simoom Sound that evening. **Brendan's decision (5 Oct): show one week's version of the schedule, not every fortnightly call.** So
   pick one of the two weeks and enter only its calls (the fortnightly ones are Phillips Arm, Fraser Bay and Allison Harbour; Bones Bay is
   by arrangement). Read the guide's Route 5 page to see which fortnightly calls fall in the same week; unless it says otherwise use the week
   WITHOUT Allison Harbour, turning at Sullivan Bay, so the Wednesday evening departure from Simoom Sound works. Say in the trip note which
   week is shown and which calls the other week adds. The same rule for any other boat with alternate-week calls.
15. (6 Oct, for the update) **CN Nos. 195 and 196 end at Yellowhead: an artifact.** The table (`cn_1949_tables225_226.csv`) has No. 195
   leaving Jasper 4.00 p.m. and No. 196 reaching Jasper 6.00 a.m., with the rows Jasper to Yellowhead already in it; `cn_north_build.py`
   was written when the map stopped at the B.C. boundary and starts the cnn line at Yellowhead (`ANCH`, `BORDER`). Carry the line and both
   trains on to Jasper over the main line's track (drawn by the cn line: `owner 'none'`, as Yellowhead–Red Pass Jct is now), using the cn
   line's Jasper station (`CN_JASPER`); fix the notes and the GTFS route text ("Shown from the B.C. border"). While there, read the 1948
   Guide's Table 166 (Edmonton–Jasper–Prince Rupert, in `scans/og1948_cn/`) to see whether these trains or their cars ran through from
   Edmonton, and whether its times agree with the 1949 tables (the check promised when standardising on the May 1948 Guide).
16. (7 Oct, for the update; history from Brendan) **Drumheller valley: CP ran over the CN.** In 1927 the CPR got running rights over CN track
   from Kneehill to Eladesor Junction (Rosedale), and from there the line south-east toward Trefoil was built as JOINT track, used by both
   (sources he gave: zelmeroz.com/album_rail/ab/kozma/cnl_0002-Drumheller.pdf and the Atlas of Alberta Railways, chapter 15). So for CP
   Table 136 (`cp_136`, Bassano–Rosemary–Trefoil–East Coulee–Rosedale–Drumheller–Kneehill): Kneehill–Drumheller–Rosedale is CN track, which
   the network still has, so run it over the CN line instead of the dashed straight (the CP graph in `ab_lines.py` leaves CN track out: give a
   line a way to use the CN graph between two named stations); Rosedale–Trefoil is one track shared with CN Table 193 (`cn_193`), which the
   map already draws once (still a straight estimate until there is a trace). Say "over the Canadian National" / "joint line" in the station
   notes and the trip notes. Check the CP line from Calgary (`cp_143`), which ends at Kneehill, meets the CN there.
17. (7 Oct, for the update) **Brendan's Alberta traces: `traces/alberta_railway_bits.kml`** ("this should be everything"): 31 Google Earth
   lines, about 1,700 miles, one folder. They cover EVERY dashed stretch on the map (checked: all but a handful of the 213 stations on dashed
   stretches lie within 1 km of a trace), and more: `CP Via Strathmore` (Shepard–Gleichen, 44.9 mi, for CP Nos. 1 to 4 and their stops in the
   comments of `ab_cp_t143a.csv`), `CP Edmonton High Bridge`, `Red Deer Bypass (est)` with `CN Downtown Red Deer Post 1941 Access Via CP` and
   `CN to Red Deer Wye` (item 9), `Carbondale - Egremont`, `Hines Creek`, `Waterways`, `Luscar`, `Mountain Park`, `CP Rocky Mountain House`,
   `High River-Fort Mcleod` (stops about 4 km short of Macleod: join it to the cr line), `Glenwood-Raymond`, `Turin`, `Jaydot-Foremost` (runs
   on past Jaydot: place Jaydot at its printed mileage along it and drop the `HAND` estimate), `Langdon-Wimborne`, `Mossleigh` (Mossleigh–
   Suffield, the whole Lomond line), `Rimbey`, `Warden Jct`, `Empress` (Empress–Irricana), `aw` (Rosemary–Rosedale: the CP and joint line of
   item 16), `Cosway Wye`, `Cosway Kneehill`, and eight `Untitled Path`s, by their ends: Suffield wye; Warden–Hanna; Scapa-side to beyond
   New Brigden (the Hemaruka line); Botha–Compeer; Star–Lloydminster; Willingdon–Vegreville; St. Paul–Heinsburg; Abilene–Beaver River.
   To use: add them to the graphs in `ab_lines.graph` (CP ones to the CP graph, CN and N.A.R. ones to the CN graph; the Drumheller valley
   line to both), re-run, and the straight estimates should vanish; his traces are drawn SOLID (his rule). Then check each line's traced
   miles against the printed, and regenerate `dashed_estimates.kml` (it should come out nearly empty).
18. (8 Oct, for the update; Brendan's reading of CP Table 169) **Name the Nanaimo and night boats** (`bvn`, `bvv` in `boats_build.py`).
   Summer slots as entered fit three ships exactly:
   - Princess Elaine: Vancouver 10.00 a.m. to Nanaimo, back 1.45 p.m. (Vancouver 4.15); Vancouver 5.15 p.m., night at Nanaimo, back 6.30 a.m.
     (Vancouver 9.00). (Brendan: from the schedule to June 3.)
   - Princess Victoria: Vancouver 7.15 a.m., back 10.45 a.m. (Vancouver 1.15 p.m.); Vancouver 2.15 p.m., back 6.00 p.m. (Vancouver 8.30).
     (Brendan: from the June 4–24 and after-Sept. 7 table.)
   - Left over: Vancouver 8.15 a.m., back 11.45 a.m. (Vancouver 2.30 p.m.) daily, plus Sundays Vancouver 2.00 p.m., back 5.30 p.m.
     (Vancouver 8.15). Brendan: Joan and Elizabeth (also in Table 168) take the extra summer slots, he is not sure which. Claude's deduction:
     it is the night boat that came in from Victoria at 6.00 a.m., which does the Nanaimo trip and goes back to Victoria on the 11.00 p.m.
     night boat; so Joan and Elizabeth alternate day by day, and the two night boats get the same names (ship on the Victoria night boat
     on day d = the Nanaimo extra on day d = the Vancouver night boat of day d-1). A week has seven days, so the alternation breaks once a
     week. Split those daily trips into one per weekday (CP_MON1 … CP_SUN1 exist) to carry the names.
     **Brendan's decision (8 Oct): pick one week and name the ships on that assumption** (e.g. Joan on the Nanaimo extra on Monday,
     Elizabeth on Tuesday, and so on through Sunday), and say in each trip's note that in the alternate week it would be the other ship.
     **Better fit found the same evening (Claude, put to Brendan):** with Table 168's summer day boats included, two ships cover every
     Victoria and extra Nanaimo sailing in fixed DAILY rounds, no alternation and no weekly break:
       ship X: night boat Victoria 11.00 p.m. to Vancouver 6.00 a.m.; Nanaimo 8.15 a.m., back 11.45 a.m. (Vancouver 2.30 p.m.); afternoon
               boat Vancouver 3.15 p.m. to Victoria 8.30 p.m.; night boat again at 11.00 p.m.
       ship Y: night boat Vancouver 11.00 p.m. to Victoria 6.00 a.m.; morning boat Victoria 10.30 a.m. to Vancouver 3.45 p.m. (Sundays 8.00
               a.m. to 1.15 p.m., then the Sunday Nanaimo trip 2.00 p.m., back 5.30 p.m., Vancouver 8.15 p.m.); night boat again.
     X and Y are Joan and Elizabeth; which is which the times cannot tell. The Triangle Route works the same way with the other two
     (Kathleen and Charlotte): one ship Vancouver 10.30 a.m. – Victoria – Seattle 9.30 p.m., then Seattle 11.00 p.m. direct to Vancouver
     8.00 a.m.; the other the reverse (Seattle 9.00 a.m. – Victoria – Vancouver 6.00 p.m., then Vancouver 10.45 p.m. direct to Seattle
     7.30 a.m.). Again which is which is not in the times. **Brendan agreed (8 Oct): use these daily rounds, NOT the alternating week
     above.** Pick the names (say Joan = X, Elizabeth = Y; Kathleen = Vancouver-first Triangle, Charlotte = Seattle-first) and say in each
     note that the pairing could be the other way round. Elaine and Victoria as listed first.

19. (8 Oct, for the update) **Real origin and destination for trains that run off the map.** Shown when a train is clicked ("Vancouver to
   Montreal", then a quieter "on this map: Vancouver – Wainwright") and as the GTFS trip_headsign; stop times unchanged, nothing added to
   the timetable. Brendan supplies the real ends (list sent to him 8 Oct: CN 1–6, 9–12, 159/160, 267/268, 311/312; CP 1–4, 7/8, 13/14,
   51/52, 63/64, M419/420, M480/481, M611/612, M617/618, M643/644, 543/544, M809/810); take his answers as given, no lookups.
   **Brendan's answers (8 Oct, from more pages of the timetable):** CN 1/2 Montreal; CN 3/4 Toronto, and they are also named "Continental
   Limited" (add the name); CN 5/6, 9/10, 11/12 Winnipeg; CN 159/160 end where shown (Bonnyville–Fort Kent–Beaver River); CN M267/268
   Loverna; CN M311/312 Biggar. CP 1/2 Montreal; CP 3/4 Toronto (The Dominion); CP 7/8 Montreal (The Dominion); CP 13/14 Chicago; CP 51/52
   Winnipeg; CP M419/420 Wilkie; CP M480/481 Macklin; CP M617/618 Kerrobert; CP M643/644 Shaunavon. No change (real end is on the map):
   CP 63/64 Lloydminster, CP M611/612 (go with the table), CP 543/544 Coutts, CP M809/810 Huntingdon.
   Also check: CP 3/4, 7/8, 13/14 end at Medicine Hat on the map while No. 1/2 run on to Walsh (fine for 13/14 if they go by Moose Jaw;
   look at why 3/4 and 7/8 stop there).

20. (8 Oct, for the update) **Gulf Islands Ferry Co., MV Cy Peck, Fulford Harbour–Swartz Bay.** Source: Brendan's 1941 summer schedule
   (first a 1940 advertisement with only the 8.15/4.00 and 9.30/5.00 sailings). He knows the Cy Peck stayed on the route to at least 1951
   (with the company until it sold to BC Ferries, 1961), schedule broadly the same through the 1940s; the map's summer week fits a summer table.
   Daily except Wednesday: lv Fulford Harbour 8.15 a.m., 10.15 a.m., 4.00 p.m., 6.45 p.m.; lv Swartz Bay 9.30 a.m., 11.15 a.m., 5.00 p.m.,
   7.45 p.m. Wednesday only: lv Fulford Harbour 8.15 a.m.; lv Swartz Bay 7.00 p.m. (between them she makes irregular Gulf Islands excursions, per Brendan: no route to draw, so she is shown at Swartz Bay
   and the Wednesday note says "Irregular Gulf Islands excursions between these sailings").
   One ship alternates: F 8.15 → S, 9.30 → F, 10.15 → S, 11.15 → F; F 4.00 → S, 5.00 → F, 6.45 → S, 7.45 → F (nights at Fulford).
   Departures only are printed: crossing time an estimate, 40 min (S 9.30 back for F 10.15 caps it at 45 min; ~6 nautical miles);
   say so in the note unless Brendan gives one. Positions from the B.C. names file: Fulford Harbour community (48.7667, -123.4500, ferry
   at the head of the harbour), Swartz Bay landing (48.6833, -123.4167); sea lane down Fulford Harbour, round Isabella Point and across
   Satellite Channel/Colburne Passage (check the water outline, `sea.py`). Note on the trips: "Gulf Islands Ferry Co. Schedule from the
   1941 summer timetable; the Cy Peck was on the route through the 1940s." Add to credits (Brendan's 1941 schedule).

21. (8 Oct, for the update) **Squamish dock position and name** (Brendan): the dock is at 49.694717, -123.155131 and should be called
   "Squamish (Government Dock)". Now one stop PGE_SQUAMISH_DOCK "Squamish Dock (PGE)" at 49.696972, -123.153830 (~270 m north-east, on the
   PGE waterfront spur; `island_pge_geometry.py` SQUAMISH_DOCK, `boats_build.py` 'Squamish Dock' -> PGE stop) serves both the Union boats
   (Routes 8, 8A) and the PGE trains. **Brendan (8 Oct): his original pin for the PGE station was too far north; move the one shared stop
   to his new point and rename it "Squamish (Government Dock)"** (stop name, PRINCIPAL set, PGE notes, route long name "Squamish (Government
   Dock) – Lillooet – Quesnel", boats' 'Squamish Dock' key). Extend the PGE line from the old SQUAMISH_DOCK down the waterfront to the new
   point (~270 m; along any track in the traces, else a short straight piece drawn solid as his position) and keep the timetable miles.

22. (8 Oct, for the update; Brendan: "yes") **North Vancouver ferry**, Foot of Lonsdale (49.30991769874169, -123.08072971160446) – Foot of
   Columbia (49.28595029820523, -123.1017947490752), worked out with him in a separate chat on 5 October ("North Vancouver Ferry schedule"):
   no printed table, a reconstruction from the described service. 6 a.m. to midnight. Base: Ferry No. 4 alone, Lonsdale :00 and :30,
   Columbia :15 and :45 (2-minute turn). Weekday peaks about 7–9 a.m. and 4–6 p.m. (windows his default, not confirmed): Nos. 4 and 5,
   departures from both piers at :00, :20 and :40 (7-minute dwell, 40-minute round). Weekends base only. Crossing about 15 min (sailing
   13 min animated), straight line between the piers. An intended exception to the no-road-ferries rule (it worked as an interurban link).
   West Vancouver ferries out (ended February 1947). Note: "Times reconstructed from the described frequency, not a printed timetable."

### Ideas for a later update (not tomorrow's)
- (7 Oct) **Set the map in one real week**, e.g. Monday 5 July to Sunday 11 July 1948 (5 July 1948 was a Monday; the summer sailings and
  The Mountaineer both run then). The day selector reads dates, the title names the week, the map still loops it. It lets in services that
  run less than weekly, by their real dates: Princess Maquinna, West Coast of Vancouver Island (from Victoria every 8 days: July 5, 13, 21,
  29); Princess Louise and Princess Norah, Vancouver–Skagway; the Canadian Australasian Line (it leaves the map within a day or so: decide
  where its lane ends); others. Needs: their tables, B.C. port positions (the names file on hand is Alberta only), and the page's
  carry-over of a trip past its start raised from 3 days to the longest voyage. Brendan is saving this for a future update.
  (12 Oct) Week choice discussed: Brendan notes the Alaska Steamship and CP Alaska services hardly run in August, so a July week:
  5-11 July 1948 (second Friday 9 July: Table 130 monthly trains; Maquinna sails 5 July; but US July 4 holiday observed Mon 5 July) or
  12-18 July (no holiday; Maquinna 13 July; no second-Friday trains). Alaska Steamship dates known only to the 26 June sailing: July
  sailings extrapolated (Saturdays, Aleutian/Baranof alternating) unless a later list turns up.
  DECIDED (Brendan, 13 Oct 09:56): the map is set in the week Monday 5 - Sunday 11 July 1948. The Alaska Steamship pattern is assumed to
  continue for the Aleutian, Baranof AND Denali. Worked out from the printed dates (check at build time):
  - Aleutian: sailed Sat 26 June -> Ketchikan Mon 28, Juneau Tue 29, Seward Thu 1 July (9.00 p.m.), Valdez and Cordova Fri 2, Juneau Sun 4,
    Ketchikan Mon 5, Seattle Thu 8 a.m.; sails again Sat 10 July 9.00 a.m. (Ketchikan Mon 12).
  - Baranof: sails Sat 3 July -> Ketchikan Mon 5, Juneau Tue 6, Cordova and Valdez Thu 8, Seward Fri 9 (boat train Fri, not Thu: the
    Alaska Railroad boat special moves to Friday), Juneau Sun 11, Ketchikan Mon 12, Seattle Thu 15.
  - Denali (Kodiak route, every 21 days: 6 May, 27 May, 17 June -> 8 July): the 17 June trip ends Seattle 3 July; the 8 July sailing
    follows the 27 May pattern (it alternates): Ketchikan Sat 10, then outports, Kodiak about 15 July. Needs port points: Yakutat,
    Seldovia, Kodiak, the "outports" (unnamed: route by Kodiak only), and the Kodiak water (simp_north_coast.gpkg reaches -153.8 W).
  Other consequences: Table 130 second-Friday trains run (Fri 9 July; M464 not Fri; M463/M466 Sat 10); Princess Maquinna sails Victoria
  Mon 5 July; the Mountaineer runs; CP summer boats run; Monday 5 July is the US Independence Day holiday (Black Ball 'Sundays and
  holidays' sailings on Monday). Page work: day selector reads dates, title names the week, trips may run past the week's end and come
  back round (voyages up to about 15 days: raise the carry-over limit). Alaska Railroad boat special follows the Baranof (Fri 9 July).
  REVISED (Brendan, 13 Oct 10:01):
  - Monday 5 July is treated as an ordinary Monday (no US holiday sailings).
  - NO real-date rebuild: the page keeps its Monday-Sunday week and simply says it is approximately the week of 5 July 1948.
  - Page title: "The Digital Model Railway" (replaces "Railways of British Columbia"). Explanation line: "Mainline, interurban and
    steamship lines in the summer of 1948."
  - B.C. Electric trains carry a note that their timetables come from several years (1942-1949).
  - Steamships that sail less than weekly carry a note with the date of the sailing shown and how often they really run (e.g. Maquinna
    every 8 days; Denali every 3 weeks; Aleutian/Baranof each fortnightly, alternating weekly; Chelohsin fortnightly calls).
  - Any steamship routing that runs beyond the week is drawn in full, lane and ports of call, even where the ship does not get there within
    the week shown (e.g. the Denali's Kodiak route, the Alaska boats' ports).
  Ports (Brendan, 13 Oct 10:20): Yakutat 59.548500, -139.733907; Seldovia 59.440491, -151.720376; Kodiak 57.787078, -152.402206 (off
  the edge of the water layer: the ship simply disappears where the water ends).
  CP Table 172, Vancouver - Skagway (all year): cp_t172_skagway_1948.csv (Princess Louise and Princess Norah, sailings 23 and 26 June, 3 and
  7 July; ports Vancouver, Alert Bay, Prince Rupert, Ketchikan, Wrangell, Juneau, Skagway; only Vancouver timed). Connects at Skagway with
  the White Pass (Louise ar Wed 7 a.m., lv Thu 8 p.m.).
  CP Table 173, Princess Maquinna (west coast of Vancouver Island): cp_t173_maquinna_1948.csv (30 ports Victoria - Chamiss Bay; 5 July
  sailing). Ports to place from the B.C. names file; list unplaced ones for Brendan.
  Points (Brendan, 13 Oct 10:42) in cp_t172_173_ports.csv: Wrangell, Herbert Arm (est), Carmanah (est), Franklin River (est), Muchalat,
  Sydney Inlet; Markale (est, at Markale Point) and Bedwell River from the names file. Every other Maquinna port is in the names file
  (Port Renfrew, Clo-oose, Bamfield, Sarita, Ecoole, Kildonan, Green Cove, Ucluelet, Port Albion, Tofino, Clayoquot, Kakawis, Ahousat,
  Refuge Cove, Hesquiat, Nootka (Landing) for Nootka Cannery, Tahsis, Ceepeecee, Hecate (abandoned locality), Zeballos, Chamiss Bay).
- BRENDAN'S TO-DO (13 Oct): find out more about the White Pass & Yukon's connecting steamers mentioned in its table: S.S. Tutshi from
  Carcross to West Taku Arm (Tagish Lake), in connection with the CP steamships at Skagway; and the "modern sternwheel steamers" from
  Whitehorse to Dawson City twice a week. Need sailing days/times, ports and (for the lanes) the Yukon lake and river water.
  (13 Oct 11:10) Brendan's ESTIMATED British Yukon Navigation week: byn_1948_estimated.txt (Ship A Whitehorse Mon 20:00 - Dawson Wed
  04:00 - up Thu 06:00 - Stewart Landing Fri 15:00 - Whitehorse Sun 18:00; Ship B upstream from near Fort Selkirk Mon - Carmacks Tue
  22:00 - Whitehorse Thu 19:00; S.S. Keno Mayo Wed 08:00 - Stewart Landing Fri 11:00). Points raised with him: only one downstream
  sailing a week (the table says twice); the week does not loop cleanly for Ship B (mid-river Monday, idle in Whitehorse Sunday) or for
  the Keno (no return to Mayo). Needs: Yukon River / Lake Laberge / Stewart River water (or a river trace for the lanes); points for
  Whitehorse landing, Lake Laberge, Carmacks, Five Finger Rapids, Fort Selkirk, Stewart Landing, Dawson City, Mayo (no Yukon names file).
  AGREED (11:12): Claude's version (end of byn_1948_estimated.txt): Ship B adds a Friday 20:00 sailing from Whitehorse (Dawson Sun,
  back Thu), so twice a week; the Keno returns Fri 14:00 - Mayo Mon. A = Klondike, B = Casca (hypothetical; say so in the notes). Points
  received (11:25, in byn_1948_estimated.txt; downriver calls Carmacks and Fort Selkirk only, upriver every point). Still needed before
  building: Yukon River, Lake Laberge and Stewart River water, or a river trace for the lanes.
  Water received (13 Oct 11:32): traces/yukon/yukon_water.gpkg (StatCan hydro, EPSG:3347, one multipolygon, -141.0 to -123.8 W, 60.0 to
  69.2 N). Checked: the Yukon River from Whitehorse through Lake Laberge to Dawson and the Stewart River to Mayo are one connected water
  body (joining pieces within 30 m); all ten points lie on it or within 70 m. Add it to water_extra.py (page) and water_extra.pkl (lanes).
  The Yukon boats are ready to build.
- CN Steamships T.S.S. Prince George, Alaska cruises (Brendan, 13 Oct 11:57): cn_t315_prince_george_1948.csv (Table 315; 10-day cruises,
  Vancouver - Ocean Falls - Prince Rupert - Ketchikan - Taku Glacier - Juneau - Haines - Skagway and back by Wrangell and Gardiner Canal /
  Douglas Channel). Week shown: the 30 June cruise southbound (Skagway Mon 5 7.00 p.m. -> Vancouver Sat 10 9.30 a.m.) and the 10 July cruise
  leaving Sat 10 9.00 p.m. (to Ocean Falls Sun 11; drawn in full beyond the week). One ship: the week does not loop for her (a 10-day
  cycle), so show the two trips as dated and exempt her from the 'one ship in two places' wrap check if it complains. Alaska ports run on
  Alaska time (one hour behind Pacific north of Ketchikan): times shown in Pacific. Haines and Taku Glacier points received (12 Oct 12:02,
  in cp_t172_173_ports.csv). Still from the names file:
  Gardiner Canal / Douglas Channel (cruising point; names file); Ocean Falls from the map or names file.
- S.S. Tutshi (Brendan, 13 Oct 12:04): tutshi_1948_estimated.txt (model schedule: Mon/Thu/Sat Carcross - Taku Landing, Wed/Fri/Sun
  Carcross - Ben-My-Chree, overnight, Tue none; 2.00 p.m. out, 11.00 a.m. back; meets WP&Y Nos. 5, 3, 2). Taku Tram gone by 1936
  (Brendan): DECIDED Ben-My-Chree only, Wed and Sun, after excursion train No. 3 (end of the file). Ben-My-Chree point and
  northern B.C. water received (12:14; traces/yukon/bc_north_water.gpkg; needs a 678 m join at the Carcross narrows). WAS NEEDED: points for Carcross dock
  (or the WP&Y station), Golden Gate, Taku Landing, Ben-My-Chree; WATER for Bennett Lake, Nares Lake, Tagish Lake and Taku Arm: the Yukon
  file stops at 60 N and the B.C. water layer stops at 58.5 N, so the B.C. part (Taku Arm, West Taku Arm, Ben-My-Chree, Taku Landing,
  Atlin Lake) has no water yet.

## Washington State (planned; Brendan 9 October 2026, "await further instructions")

Files: see Credits (Mississippi Rails KMLs by Tony Howe and David Price; Washington State place names). The main KMZ is 364 lines only (no
station or milepost points), each named by its ends ("Kalama WA to Vancouver WA") with a description giving its length and its build,
transfer and abandonment dates ("Built by Northern Pacific RR 1880-81 ... to Burlington Northern RR 3-2-1970"): use the dates to keep
post-1948 track out and pre-1948 abandonments out, as with the Alberta historical file.
Brendan's rules so far:
- Seattle–Portland trains were pooled by UP, NP and GN: enter each pool train once (no duplicates across the three railways' tables).
- Seattle: UP and the Milwaukee used Union Station; GN and NP used King Street Station, next door. Two stations.
- UP reached Seattle past Tacoma by a different line from GN and NP (to be confirmed).
- The pool trains probably went by Point Defiance (not certain).
- Place stations by MILEPOSTS (printed mileage along the traced line, anchored at known stations) rather than by the place-names file,
  which is for anchors and checks.
- Include the extensions into Portland. Before launch Brendan will add UP track on the south bank (Oregon side) of the Columbia, connecting
  to Spokane.

Progress (9 Oct): one transcription worker (about 0.28 million tokens) wrote 40 files `wa_*.csv` from the scans in `scans/wa1948/` (its
notes: `scans/wa1948/PROGRESS.md`; instructions `scans/TRANSCRIBE_WA.md`). Brendan's UP south-bank traces:
`traces/washington/Oregon-Washington_RR_Navigation_Co.kmz` (110 lines, OR and WA). Puget Sound Navigation boats are in, treated like the
Black Ball. Idaho: trains end at their last timed Washington station; only trains that enter Washington are on the map (Oregon parts of their
runs included). SP&S served both NP and GN (Brendan). Duplicates to drop at build: GN Table 6 (= SP&S Table 1), the via-S.P.&S. blocks of
NP Table 3 and GN Table 5, UP Table 62 (= Camas Prairie Table 49), UP Table 66 (= 67/68 of Table 57), UP Table 74 (= NP 422/423), UP Table 75
and the pool trains of GN Table 46 and UP Table 5 (= NP Table 4); GN 355–360 Seattle–Vancouver already on the map. The worker filled some
Chicago / St. Paul far ends "from the usual routes", not the scans: to be confirmed by Brendan.

Brendan's decisions (9 Oct): (1) Oregon trains whose timetable and track we have and that share track with trains running through Washington
are in (UP 17/18 Portland Rose, 11/12 Idahoan, 105 City of Portland, Portland–The Dalles–Pendleton); they leave the map where the data ends.
(2) WI&M kept for now. (3) Far ends: confirmation list sent to him. (4) Pool trains routed as the timetable says (UP and GN: via
Steilacoom / Point Defiance; NP 422/423 by Lakeview and Fort Lewis). He is checking the ambiguous signs (list sent) and the odd figures.

Built (Version 43, 9 Oct): step `wa_build` (27 lines: np_*, gn_main/043/045, sps_main/004, up_*, cprr, milw_*), machinery `wa_lines.py`
(graphs per set of railways 'wa:np+up' over `wa_tracks.py`'s 1948 lines; loose trace ends tied within 150 m; stations: only principal
stations and table ends placed, from hand points, trace ends named after places, or the names file (nearest to track; `COUNTY` picks among
same-named places), the rest by printed mileage). `ab_lines.py` now has a `RAILS` registry, `EXT_GRAPH` / `EXT_PLACE` / `EXT_GID` hooks,
`make_graph(feed, tie_end, tie_loose)`, and spec options `graph`, `shift` (0 for Pacific-time tables), `ends`. Page: kinds o NP, d SP&S,
u UP (and Camas Prairie), m Milwaukee; colours --np --sps --up --milw (Claude's picks); views puget, inland, columbia; `fit()` no longer
spreads all points into Math.min (stack overflow with the bigger data).
Still open: straight estimates NP Eureka–Walla Walla (21 mi, no NP trace there), UP Dayton–Turner (8 mi), Milwaukee's last 0.7 mi into
Seattle; Wilma placed at the end of the Camas Prairie trace (approximate); Seattle Union Station, and the Spokane and Tacoma stations of each
railway, are approximate (city points or trace ends): list to Brendan. Far ends (confirmation list sent) not yet applied. PSN Bremerton,
Edmonds–Port Ludlow and San Juan inter-island sailings not yet built (no printed times: patterns to settle with Brendan); the Chinook's
Port Angeles–Victoria and the Anacortes–Sidney sailings were already on the map.

Brendan's far ends (9 Oct, to apply in `real_ends.py`; the WA trip ids are NP-1 etc.): NP 1/2 Chicago; NP 3/4 Chicago (not St. Paul); GN 1/2
and 3/4 Chicago; GN 27/28 St. Paul; MILW 15/16 and 17/18 Chicago; UP 17/18, 105/106 and 11/12 Chicago; NP 311–314 Lewiston; UP 67/68
Wallace; Camas Prairie 73/74 Lewiston; WI&M 1–4 Potlatch and Bovill (as the table: 1 and 4 Potlatch, 2 and 3 Bovill).
SP&S Portland sections (Brendan): in general the NP and GN Portland sections are destined for Chicago, and are the same train as the Seattle
sections unless the table says otherwise east of the junction points (Spokane / Pasco). Over the SP&S, draw those sections in their GN or NP
colours (the GN Empire Builder and Oriental Limited Portland sections, SP&S 1–4, in GN colours; the North Coast Limited's Pasco connection in
NP colours), unless they are SP&S trains in their own right (the locals 5/6 stay SP&S). Brendan: "await further input" before building.

Brendan's sign keys (9 Oct): UP Table 5: * daily, f flag; b, n and the other conditional stops are not modelled. UP Table 56: * daily,
dagger ex Sunday, double dagger ex Saturday, section Sunday only, f flag, k Saturday only, italic z Monday and Friday, sharp Tue/Thu/Sat,
solid circle mixed, solid square (ride in the caboose) mixed, solid triangle mixed. Milwaukee main line: * daily, dagger ex Sunday, section
Sunday only, f flag, k Saturday only, sharp = flag stop; other conditional stops not modelled. Milwaukee Table 76: paragraph ex Monday,
section Sunday only, a Tue/Thu/Sat, c Mon/Wed/Fri, d Tue/Sat, f flag, k Saturday only, solid triangle motor, square mixed, sharp Friday
only. GN Table 5: * daily, dagger ex Sunday, f and mu flag stops. GN Table 46: * daily, dagger ex Sunday, section Sunday only, # via
Greyhound (not modelled). SP&S: double dagger ex Saturday, k Saturday only. Camas Prairie (in the NP pages): * daily, dagger ex Sunday,
section Sunday only, i Mon and Fri, # ex Sunday via connecting train, solid circle motor.
Checked against the transcriptions: they agree (Warden–Marcellus Fridays only; Goldendale ex Saturday; Camas Prairie 73/74 daily). Asked
Brendan: Camas Prairie 73/74 are entered as mixed (the "M" over Table 49 and UP's mixed signs); his NP-page key makes a solid circle a motor.

Version 44 (9 Oct, from Brendan's 11:49–11:59 notes): city stations by railway (wa_lines BY_RAIL / CITY_GID: Seattle King St. and Union,
Spokane GN / Union / NP, Tacoma Union and Milwaukee, Portland Union, one Vancouver station at the wye); joins at Dayton and Seattle Union
Station; Milwaukee into Seattle over the UP; PSN Bremerton, Edmonds–Port Ludlow and San Juan boats; UP Table 5 Oregon (wa_up_t005or.csv);
Camas Prairie as passenger trains; NP/GN/SP&S into Portland over the SP&S side; GN Portland sections as sps_gn in GN colours; far ends.
Version 45 (9 Oct, Brendan's 12:07 and 14:23–14:32 notes):
- Page: a stretch of track between two route points takes the owner at its middle (a long straight stretch, Auburn–Stuck Jct, was undrawn).
- SP&S Spokane–Pasco on its own line (by Lamont and Washtucna, pinned from the names file; Washtucna moved 760 m onto the line); join of
  660 m east of Pasco between the SP&S line and its piece over the NP's Snake River bridge.
- UP Table 53 on UP track only (graph 'up'): join of 776 m at Wallula; Attalia and Kennewick by mileage.
- Milwaukee Table 84 on Milwaukee track only (it had been routed over the NP west of Chehalis).
- NP Table 60 (422/423) by the Prairie Line: Lakeview from the names file (Pierce County), the 'Lakewood WA old alignment' kept (KEEP_OLD:
  the only track joining the Prairie Line pieces). Brendan: Lakeview and Fort Lewis are off the main line; trains to and from north of Tacoma
  back out of Tacoma Union Station. 422/423 removed from np_pool (Table 60 is their route). Pool trains pinned to Steilacoom.
- UP pool trains 457/458 as their own line up_pool (rail up): Seattle Union Station by the UP line through Kent, Auburn, Sumner, North
  Puyallup (the UP/Milwaukee stations), then NP and SP&S to Portland.
- Names: NP 1/2 The North Coast Limited, NP 3/4 The Alaskan (real_ends.NAMES).
- Spokane International into Spokane Union Station over UP track from the end of Brendan's trace (1.89 mi; printed miles now fit to the end).
  Stop gid WA_SPOKANE_UNION_STATION. si_build now reads the Washington KMZs (steps.json inputs).
- CP main line: Redcliff by mileage (noplace). Table 6 gives it a plain main-line row (mile 2070.2, Nos. 1 and 2 only); the town point was
  700 m off the line and the route went down a spur and back.
- tools/spurs.py lists stations a line reaches by going out and back (Version 45 list sent to Brendan to check: Grand Forks City, Colvalli,
  Nicola, Tofield, Red Deer, Rosedale (CN, CP), Luscar, Wetaskiwin, Stirling (2), Milk River, Winagami, Cheney (NP, UP), Kennewick (SP&S),
  Umatilla, Colfax, Tiflis; Sunnyside/Midvale are the table's own spur).
Version 46 (9 Oct, Brendan 14:46–14:53): Milwaukee Table 84 starts at Chehalis (no train Maytown–Chehalis). By the 1935 joint trackage
agreement its trains ran over the NP Chehalis Junction – Dryad (16.83 mi; traced 16.9) and on Milwaukee rails Dryad – Raymond; the
Milwaukee's own Chehalis – Dryad line was sold to loggers. wa_lines.TRIM cuts the traces 'Raymond WA to Ruth WA' at Dryad (keeps the
Raymond part) and 'Ruth WA to Maytown WA' at Chehalis (keeps Chehalis – Maytown). Dryad pinned from the names file.
Next update (Brendan, 9 Oct 15:09–15:12; do not build ahead of him): one joint UP/Milwaukee Marengo station at 47.025833, -118.188611
(47°01'33"N 118°11'19"W; where the UP's Spokane line, used by the Milwaukee by trackage rights, met the Milwaukee's freight main line):
shared gid for up_main, up_pen and milw_main (now UP by mileage 3.5 km off, MILW at the trace end). Also offered: one UP/Milwaukee Cheney
station (UP now on the NP's point, MILW 160 m off by mileage) - not yet confirmed.
Decided (Brendan, 9 Oct 15:37): keep SP&S Table 1 as printed - the GN Portland sections 1/2 and 3/4 are trains of their own (sps_gn, GN
colours); the NP's Portland service is connections at Pasco (columns 1-3, 5-5, 6-4, 4-2), not separate trains. No change needed.
Waiting: Alaska Steamship Company (Brendan: departures every 7 days on the Alaskan Route) is not in the build; needs its schedule.

## Alaska (packaged 9 October 2026, not built; Brendan's shape file to come; do not build ahead of him)
Files: ak_ass_1948.csv (Alaska Steamship, Southeastern and Southwestern Alaska Route, 9 sailings 1 May - 26 June, dates per port),
ak_ass_denali_1948.csv (Kodiak route, three-weekly: record only, below the weekly rule), ak_arr_seward.csv (Seward - Anchorage, Thu/Fri/Sat
north, Wed/Thu/Fri south), ak_arr_whittier.csv (Whittier - Portage - Anchorage, daily ex Sunday; Whittier has no mile printed: nan),
ak_arr_fairbanks.csv (Anchorage - Fairbanks, Mon/Wed/Fri north, Tue/Thu/Sat south), ak_arr_sutton.csv (Sutton branch, Dec 1947, daily ex
Sunday). Scans in scans/ak1948/. Railroad times are 150th meridian time (two hours earlier than Pacific).
Alaska Steamship: weekly from Seattle every Saturday 9.00 a.m.; Aleutian and Baranof alternate, each on a 14-day cycle (12-day round trip).
Ketchikan Monday, Juneau Tuesday north; Juneau Sunday, Ketchikan Monday south; Seattle back Thursday a.m. BUT Seward differs by ship:
Aleutian arrives and leaves (9.00 p.m.) Thursday and calls Valdez and Cordova southbound Friday; Baranof calls Cordova and Valdez northbound
Thursday and is at Seward Friday. Only Seattle (9.00 a.m. / a.m.) and Seward (a.m. / 9.00 p.m.) have times.
Alaska Railroad specials (printed rule): Seward - Anchorage leaves 1 h 30 min after a ship arrives, not before 9.00 a.m. (next day 9.00 a.m.
if the ship arrives after 4.00 p.m.); Anchorage - Seward special for sailings, time announced.
Decided (Brendan, 9 Oct 22:12): one week only, the Aleutian week (Brendan 22:18: Seattle Sat 9.00 a.m., Ketchikan Mon, Juneau Tue, Seward Thu a.m. - 9.00 p.m., Valdez and Cordova Fri, Juneau Sun, Ketchikan Mon, Seattle Thu a.m.; boat special Seward Thu 9.00 a.m. AK = 11.00 a.m. Pacific); times at
ports with dates only to be estimated; Seward arrival taken as before 7.30 a.m., so the boat special leaves Seward 9.00 a.m.; the regular
Anchorage 2.30 p.m. (Wed/Thu/Fri) stands for the southbound special; all times shown in Pacific time (railroad +2 h).
Track (Brendan, 9 Oct 22:16): traces/alaska/ntad_alaska.geojson (NTAD North American Rail Network, Alaska: SUBDIV Seward 111.2 mi
[printed 114.3], Anchorage 356.7 mi [printed 356.0], Whittier 12.5 mi, Palmer Branch 7.5 mi [printed Matanuska - Palmer 6.5]; yard names
give Seward, Portage, Whittier, Anchorage, Healy, Nenana, Fairbanks) and traces/alaska/sutton_branch.geojson (his Palmer - Sutton piece,
13.2 mi [printed 12.4], joins the Palmer Branch end within 98 m). Other stations by printed mileage.
Water (Brendan, 9 Oct 22:29): traces/alaska/simp_north_coast.gpkg (EPSG:3347, Statistics Canada hydro; 5 polygons, one of 13,474
points): the Gulf of Alaska, Prince William Sound and Cook Inlet, -153.8 to -133.6 W, 56.6 to 61.5 N (Juneau north to Seward, Valdez,
Cordova, Anchorage). The existing water layer already reaches Ketchikan, Wrangell and Juneau (to 58.5 N). To merge like water_alberta.json.
Projection (Brendan, 9 Oct 22:33, for the next update): replace the page's flat projection (P() in page_template.html: plain lon/lat
scaled at 49.12 N, 35-55% too wide at 60-65 N) with Lambert conformal conic, standard parallels 49 and 61 N, central meridian 128 W
(StatCan Lambert EPSG:3347 rejected: its central meridian 91.87 W tilts north 28-50 degrees here). Only P() changes; chains are in metres.
Check after: page speed (tools/perf.py), the view presets, tools/shots.py.
Washington water (Brendan, 10 Oct 07:57, for the next update): places/wa/wawater_simplified.geojson (EPSG:2927 Washington State Plane
South, US feet; one multipolygon of 229 parts, 29,688 points; -124.71 to -116.19 W, 45.44 to 49.0 N): Puget Sound, Grays Harbor, Willapa
Bay, the Columbia (Portland - The Dalles - Wallula - Pasco), the Snake, Lake Roosevelt, Lake Chelan, Lake Pend Oreille (Idaho). Puget Sound
is already in water_embedded.json: Brendan (10 Oct 07:58): the Washington Puget Sound is less crude, so it REPLACES the Canadian data's
Puget Sound (cut the existing sea south of the boundary where the Washington layer covers it; check the join in the Strait of Juan de Fuca,
Haro Strait and Boundary Bay for slivers or gaps).
Open (asked Brendan 9 Oct): how to show the two-ship alternation in one week; times at ports with dates only; the Seward arrival hour (sets
the special); the southbound special's time; Pacific-time shift of +2 h for the railroad; the Jonesville - Eska branch is freight only (Brendan, 9 Oct): out.

## Harbour Navigation Co., Indian Arm (packaged 10 October 2026, not built)
harbour_nav_1948.csv: Vancouver (Gore Ave. Dock) - Belcarra Park - Deep Cove - Woodlands - Sunshine - Brighton Beach - Thwaytes Landing -
Lake Buntzen - YMCA Camp Howdy / Camp Jubilee - Weldwood - Wigwam Inn (Brendan's order, "zig-zag"). End times his; landing times estimated
(see the file). Mon-Sat four trips, one boat, the M.V. Scenic; Sunday four direct trips, two boats (second unnamed). Places from the B.C. names file: Belcarra (Village),
Deep Cove (Cove), Woodlands (Community), Sunshine, Brighton Beach, Thwaytes, Lake Buntzen, Wigwam Inn (Landings). Placed by Brendan
(10 Oct): Gore Ave. Dock, Belcarra Park, Camp Jubilee, Weldwood (a guess). Note: Camp Jubilee lies just north of Brighton Beach and south
of Thwaytes, but comes after Lake Buntzen in his order (a 1.5 km double-back); the names-file landings are only to the nearest minute.

## Version 47 (10 October 2026)
- Lambert conformal conic projection in page_template.html (P = LCC: parallels 49 and 61 N, central meridian 128 W, origin Vancouver).
- Water: water_extra.py (by hand) -> water_bc_cut.json (B.C. water less Puget Sound south of a line down the Quimper Peninsula, across
  Admiralty Inlet and Deception Pass), water_wa.json, water_ak.json, water_extra.pkl (for sea.py). make_page.py merges them. sea.py: Deception
  Pass closed to the lanes (SHOALS); SEA_VERSION v5. Lanes past Port Townsend pinned near their earlier course (VIA for Vancouver - Seattle
  and Seattle - Port Angeles, Brendan: the earlier routing was more correct); they still differ by up to 2 km off Point Wilson.
- Anacortes moved to the Black Ball dock (Brendan): 48.521834, -122.614545.
- Harbour Navigation Co. (bia, livery hnc): harbour_nav_1948.csv; M.V. Scenic.
- North Vancouver ferry landings renamed North Vancouver and Vancouver (NV Ferries) (item 23 done).
- The Mountaineer (13/14) on the cpc line by Carseland (item 24 done; Brendan's best guess, in the note).
- Joint UP/Milwaukee Marengo (WA_MARENGO, Brendan's point); UP Cheney by mileage on the UP (noplace), not the NP's point.
- Alaska Railroad (ak_build step, kind k, colour --arr, Claude's pick): arr_sew (with the Thursday boat special, estimated), arr_whi,
  arr_fai, arr_sut; times +2 h to Pacific (spec tznote in ab_lines). Portage at the Whittier branch junction (the yard is a spur).
  Views 'alaska' and 'gulf'. Fairbanks and Anchorage stations are at the NTAD yards (modern yards; check).
- Alaska Steamship NOT built yet: needs points for Seattle (Pier 42), Juneau, Valdez, Cordova and the Seward dock (asked Brendan). Plan
  (the week of 1 May): Aleutian northbound Sat - Fri (Seward Thu, Valdez and Cordova Fri, the trip ending at Cordova in the week shown) and
  Baranof southbound from Seward Fri 9.00 p.m. AK (the week before) to Seattle Thu; day-only calls timed by distance inside their day.

- NEXT RELEASE (Brendan, 10 Oct 10:45): a false straight-edged "peninsula" across the mouth of Admiralty Inlet, from Point Wilson NE towards
  Whidbey Island (Fort Ebey / Fort Casey): a strip neither water layer covers, between the Canadian data's crude straight shore and the
  northern edge of the Washington Puget Sound. Fill it (water polygon over the inlet mouth, or move the cut line so the two layers overlap
  there), then redraw the lanes (bump SEA_VERSION) and recheck the Port Townsend routes against his Google Maps screenshot (ferry tracks
  run mid-channel between Point Wilson and Admiralty Head).

- NEXT UPDATE (Brendan, 10 Oct 11:58): Harbour Navigation landings, new points and two new calls (Cosy Cove, Granite Falls), in this order:
  Vancouver (Gore Ave. Dock) 49.286388, -123.098232; Belcarra Park 49.313079, -122.928610; Deep Cove 49.326839, -122.946972;
  Cosy Cove 49.327492, -122.919253 (new); Woodlands 49.341831, -122.920781; Sunshine 49.345002, -122.914303;
  Brighton Beach 49.359206, -122.898353; Thwaytes 49.376517, -122.889626; Lake Buntzen 49.375285, -122.869705;
  Camp Jubilee 49.371407, -122.889325; Granite Falls 49.451241, -122.862392 (new); Weldwood 49.463031, -122.877844;
  Wigwam Inn 49.461915, -122.885979. Re-estimate the landing times in harbour_nav_1948.csv (two more calls in the same 2 hours) and
  update the ports in boats_build.py (P, PLACED).
  ORDER (Brendan 11:59: his list was not from a timetable; use a logical order): up the arm, Vancouver - Belcarra Park - Deep Cove -
  Cosy Cove - Woodlands - Sunshine - Brighton Beach - Camp Jubilee - Thwaytes - Lake Buntzen - Granite Falls - Weldwood - Wigwam Inn
  (west shore up to Thwaytes, one crossing to Buntzen and the east shore, the head last); down the arm the reverse.

- NEXT UPDATE (Brendan, 10 Oct 16:01; all estimates): Alaska Steamship ports: Seattle (Pier 42) 47.593257, -122.338091; Juneau
  58.297738, -134.405623; Valdez 61.124347, -146.361554; Cordova 60.548018, -145.768406; Seward (steamer dock) 60.115842, -149.434532.
  With these the Alaska Steamship sailings can be built (the plan is under Version 47 above).

- SASKATCHEWAN (Brendan, 10 Oct 18:25): 19 CP timetable scans filed in scans/cp1948_sk/ (README lists them: Table 5 main line to Broadview,
  Tables 98, 103-123, 125-131, 133-137). Not transcribed; scope of a Saskatchewan expansion not yet decided (track: the 2015 NRWN Saskatchewan
  file from the other chat; no Saskatchewan names file yet). Do not start without Brendan.
  Decided (Brendan, 10 Oct 18:29): scope Saskatchewan only (Manitoba is too big); trains running through into Manitoba are included, shown
  in Saskatchewan and ending at their last timed Saskatchewan station with their real far ends (as Alberta at the boundary). CN pages are
  coming. Track: NRWN Saskatchewan as the base, backfilled with 1948 lines from traces where it lacks them (as before). Brendan will add a
  Saskatchewan names file. Still waiting for: the CN pages, the names file, the NRWN Saskatchewan file in this workspace (prepared in the
  other chat: sk_tracks_slim.geojson, sk_stations.geojson, or the original nrwn_rfn_sk_kml_en_1.kmz).
  Received (10 Oct): places/cgn_sk/cgn_sk_csv_eng.csv (Saskatchewan names file); nrwn/nrwn_rfn_sk_kml_en_1.kmz (NRWN Saskatchewan).
  Transcribed (10 Oct, one worker, about 0.33M tokens; guide scans/TRANSCRIBE_SK.md): 51 files sk_cp_t*.csv with prov (SK/MB/AB) and tz (C/M)
  columns (ab_table.py now accepts them). A train printed in two tables is entered only in its own table. Doubts for Brendan: unexplained
  signs (Table 5 z, n, nn; 92 c; 130 dot and triangle; the key for 129-137 cut off); 130 M466 days not printed (Fri guessed); 116f Debden and
  Tobey miles not printed (58.0, 60.0 estimated); Table 6 '58 346' column read as 346; provinces unprinted (Lloydminster SK?; Table 128 Epping
  SK?, Rivercourse, McLaughlin, Paradise Valley AB?); 108 No. 315 Yellow Grass - Ibsen 5 mi in 4 min (misprint?); Table 116 vs 92 differ at
  Colonsay (301 1.50p vs 51 1.35p) and Table 117 vs 92 at Macklin (M481/M480). Not built: waiting for the CN pages.
  Brendan (10 Oct 20:03): Table 5 signs not modelled (plain times); Table 92 c = stops on signal (applied); Table 130 black dot = operates the
  second Friday of each month (shown as operating), black triangle = operates the Saturday following (M463, M466 set to Sat; M464 Mon,Wed);
  Table 6 "58 346" = two motor trains 58 and 346 (58 set to motor). Lloydminster sits on the boundary (a bi-provincial town): CHECK where the
  CN Lloydminster station was placed in the earlier Alberta build. Macklin agrees once read together: M481 ar 12.05 (117) / lv 12.30 (92);
  M480 ar 2.00 (92) / lv 2.50 (117). Colonsay: 51 and 301 are different trains, 15 minutes apart. Debden/Tobey estimates and No. 315's
  Yellow Grass - Ibsen time stay as they are.
  MANITOBA (Brendan): build the trains we have schedules and track for at least as far as Winnipeg. Table 5 extended Winnipeg - Brandon -
  Broadview (1, 3, 7, 53 / 2, 4, 8, 54). Tables 5 and 92 differ at Portage la Prairie by 5-10 min for 51/52/105/106 (kept in 92 only).
  Needed: Manitoba track (NRWN Manitoba) and a Manitoba names file. Tables 104 and 105 (all Manitoba) not transcribed.
  Received (10 Oct 20:15): nrwn/nrwn_rfn_mb_kml_en_1.kmz (NRWN Manitoba). Backfill for lines gone since 1948 (Brendan): the Canadian Northern
  and Grand Trunk Pacific sets (traces/cnor_all.geojson, traces/gtp_all.geojson, via backup_track.py) and traces/hr_rails (crude). The CP
  lines abandoned since 1948 have no backup set: list them for Brendan when the routing shows gaps. Still to come: Manitoba names file, CN pages.
  Brendan (10 Oct 20:19): Manitoba stations by printed mileage for now (no names file). Winnipeg Union Station (CN, GN, NP) 49.889092,
  -97.133408; Winnipeg CP station 49.904986, -97.131634.
  CN Saskatchewan pages (Brendan, 10 Oct 20:28): 17 scans in scans/cn1948_sk/ (Official Guide, April 25, 1948). Transcribed by one worker
  (guide scans/TRANSCRIBE_SK_CN.md; it hit the session limit at the very end, but every table was written): 39 files sk_cn_t*.csv, all
  passing ab_table.py (170's flag at Reserve is the M.T./C.T. change). Skipped: 161, 163, 183, 184, 189, 195 (Manitoba/Ontario/Minnesota
  only), 193, 216 (Alberta, done). Doubts (worker's PROGRESS.md, scratchpad/skcn): unexplained day signs g (173 M305, 175/176 M316),
  v (160 M295/M296, 165 M262: placeholder Wed), psi (176 Gravelbourg), dot (212 M380, 214 M336: placeholders); conflicting signs (174 e,
  201 h/k, 207 M259, 214 M275 y, 229 M332 k/h, M331 n/#, 232 M271 y, M272 k/h, 226 M287 y). Table 225 split in four sections (26 legs).
  Alberta check (Brendan 20:30): trains in the Saskatchewan tables that reach Alberta and are NOT on the map: CP Table 128 Lloydminster -
  Paradise Valley (M447/M448: Rivercourse, McLaughlin, Paradise Valley are in Alberta) and CP Table 133 Fox Valley - Schuler - Empress
  (M671/M672: left out earlier because it crosses the boundary four times). Both to be built with Saskatchewan.
  ALSO MISSING (Saskatchewan parts of CN tables already scanned in scans/og1948_cn, transcribed only for Alberta): Table 75 (Winnipeg -
  Saskatoon - Artland), 168 (Winnipeg - Kamsack - Saskatoon - Kindersley - Alsask), 171 (Winnipeg - Regina - Saskatoon - North Battleford -
  Marshall), 211 (Biggar - Loverna), 230 (Biggar - Unity - Cosine). Transcribe these before the build (same guide).
  Key for CN Tables 171-179C (Brendan, 12 Oct): * daily; dagger ex Sun; double dagger ex Sat; paragraph ex Mon; section Sun only;
  a MWF; b TuThSa; e Fri only; f flag; g Tue only; k Sat only; n Mon only; o Thu only; p Wed and Fri; t ex Tue; x Thu and Sat; y ex Wed;
  z Wed only (Brendan: the second "x" was z). Applied to 173b (M305 Tue, M306 Mon), 174 (M303, M389 Fri),
  175 (M316 Tue, M329 Wed,Fri, M315 Mon, M330 x -> Thu,Sat), 176 (M316 Tue, M315 Mon). The 193-201 and 180-184 keys differ from it.
  More keys (Brendan, 12 Oct 21:31): Tables 152-165 v = Tue only; Tables 203-215 black dot = Wed only; Table 176 psi = arrives 6.00 p.m.
  (Gravelbourg); Tables 192-201 h = Thu only, k = Sat only; Tables 203-216 and 224-233 y = Tue and Thu; Table 229 M331 n = Tue and Fri;
  Table 207 M259 sharp = Thu and Sat (Table 190's e the same). Applied to 160, 165 M262, 176, 201, 207, 212, 214, 226, 229a, 232.
  Then (21:35): 152-165 x = Mon only (165 M261 Mon); 224-233 h = Wed and Sat (229 M332, 232 M272 are h: Wed,Sat); 190 d = Tue only.
  All CN day signs settled.
  CN 75, 168, 171, 211, 230 Saskatchewan/Manitoba parts transcribed (12 Oct, one worker, about 0.24M tokens): sk_cn_t075 (Winnipeg -
  Chauvin; 1-4 left to sk_cn_t166, their intermediate times in comments; 11 and 12 split at Saskatoon by day signs), sk_cn_t168 (63, M251,
  9, 10, 64, M252; 15/16 left to 180), sk_cn_t171 (5 and 6 in full; 7/8 left to 172), sk_cn_t211 (M257 Mon Wed Thu Fri?, M258, M267, M268),
  sk_cn_t230 (M311 Fri, M312 Sat). Each ends at the first Alberta station, overlapping the ab_ files by one. BUILD NOTE: Nos. 5/6 Regina -
  Saskatoon are in both sk_cn_t171 and sk_cn_t172 (columns 5-59 / 60-6): build 5/6 from 171 and only 59/60 (Saskatoon - Prince Albert) from
  172. Doubts: 168 Runnymede mile 205.2 or 265.2 (265.2 entered), No. 64 McCreary 9.26 smudged, No. 63 Dauphin sign, Dana 451.1;
  171 Brada small square (No. 6); 211 M257 days (":" sign) against M258 Tue Thu Sat; u read as Fri (211, 230); 230 Unity 57.9 vs 56.9.
- NEXT UPDATE (Brendan, 12 Oct 21:46): Titlow is missing from the pool trains. NP Table 4 (the source of np_pool) does not print it; GN
  Table 46 and UP Table 5 give No. 401 a flag stop at Titlow 4.38 a.m. (GN mile 137, UP 135.0; between Steilacoom and Tacoma on the Point
  Defiance line). Add Titlow to wa_np_t004.csv (mile about 50 from Seattle by NP's count; check) with No. 401 f4.38a, and any other pool
  train GN 46 / UP 5 show stopping there; place it from the Washington names file.
- (Brendan, 12 Oct 23:01-23:08) CP No. 2's Calgary layover (in 12.35 p.m., out 7.00 next morning) is real: the timetable prints it in two
  places. Keep the split ('2E'). Its note already says it lies over at Calgary.

- Barkley Sound Transportation Co. (Brendan, 13 Oct 19:57): barkley_sound_1948_estimated.txt (Uchuck I Mon/Wed/Fri Port Alberni - Bamfield
  calls; Uchuck II Tue/Thu/Sat Port Alberni - Sechart - Broken Group - Ucluelet; 8.00 a.m. day round trips; estimated). Needs Sechart and a
  Broken Group point (both now received, 20:15; loop route agreed, see the file). Uchuck II confirmed for the 1948 season (Brendan). Mail boats; Sunday excursion 10.00 a.m. to Bamfield (Uchuck I,
  direct, back about 6.30 p.m.; model).

## Known gaps and open questions

- **Northern Alberta Railways**: Edmonton–Dawson Creek, Nos. 1 and 2, all on real track now (Brendan's traces for Watino and for the Alberta
  boundary to the Dawson Creek yard; traced Rycroft–Dawson Creek 138.8 mi against 138.2 printed). The Barrhead branch trains in the same table
  are not entered. NAR colour (dark blue) is Claude's pick. The old main line east of Rycroft and the Spirit River spur survive in the Alberta
  file as 'Spur' track, which is why the extract keeps spurs north of Edmonton. NAR and CN share the CN station (gid `CN_EDMONTON`) and the
  first 5 miles of track, drawn by the cn line.
- **CN to Edmonton**: Nos. 1 to 4 and the local trains 189 and 190, from the Guide's condensed table (only the stations it prints, east of
  Jasper). 189 runs Sun., Tue., Thu. and 190 Mon., Wed., Fri., by the Guide's own key to its signs (written out in `cn_1948_alberta.csv`),
  which also confirms the days of every CN mixed train on the main line.
- Alberta: see the Alberta section above for what is estimated, left out or waiting on Brendan.
- Lethbridge station sits where the present main line passes the old station site (about 400 m off).

- No water or coastline is drawn in Alaska, the Yukon, Idaho or eastern Washington (the water layer is B.C., Puget Sound and Alberta), so the
  White Pass line and the S.I. south of the border sit on plain paper.
- WP&Y in Alaska uses the coarse old NTAD shape: traced 18.8 mi against 20.4 printed, so the curves above Skagway are cut short.
- S.I. trace ends 1.9 miles short of the printed mileage at Spokane (east of the downtown station). Elsewhere traced and printed miles agree
  to within half a mile; stations are fixed at the border and at Corbin and Coeur d'Alene Junctions (where Brendan's branch traces leave).
- Chelohsin (Union Route 5): Phillips Arm, Fraser Bay and Allison Harbour are fortnightly calls and Bones Bay is by arrangement, but all are
  shown every week (to change: see the fix list, one week's version only). The guide lists Kingcome Inlet "via Simoom Sound", which may mean a connection rather than a call; it is drawn as a call
  at Brendan's coordinates. Southbound she is due at Vancouver Thursday p.m. (an earlier build had Friday a.m., a misreading).
- CP coast steamers that the tables do not name per sailing (Triangle Route, night boats, Nanaimo) still read "Steamer".
- GN south of Bellingham: printed whole miles, scaled to King Street Station. The Oriental Limited (Everett–Seattle only in Table 90) is not shown.
- Union Steamships: Thursday Rivers Inlet and Saturday Alaska sailings need their route pages; North Shore ferries are for the future.
- Possible future: BCER streetcars (zoom-dependent, headway-based); terrain hillshade.
- Brendan plans to share the map on Bluesky and host it on GitHub Pages (`site/index.html` is the same page).
- NEXT UPDATE (Brendan, 13 Oct 21:01): the North Vancouver ferry's straight line looks wrong; give it a modest curve. It is in BY_HAND
  (boats_build.py, straight across). Replace the straight lane with a gentle arc, either through a VIA waypoint a little off the
  midpoint or by a bowed curve, drawn the same way in both directions. Shape (Brendan, 21:04): leaving Vancouver (foot of Columbia)
  the boat heads due north a short distance, then bows round towards Lonsdale; the reverse trip follows the same path.
- NEW STEAMER (Brendan, 14 Oct 10:13; not built): SS Alaska (subsidiary of the Alaska Steamship Co.), Official Guide. Leaves Seattle
  Thursdays 1 and 15 July (every second Thursday) 9.00 a.m. (est); calls Ketchikan, Wrangell, Petersburg, Juneau, Haines, Skagway, Sitka.
  In the 5-11 July week it is the 1 July sailing, mid-voyage. Have points: Seattle Pier 42, Ketchikan, Wrangell, Juneau, Haines, Skagway.
  Need: Petersburg, Sitka points; the return route (Sitka direct to Seattle?); port times (estimate from Aleutian pace if none printed).
  (Brendan, 10:15) Other sources: the round trip is symmetrical for stops. Proposed estimate: Skagway the turning point; south via Haines,
  Juneau, Sitka (once, the Peril Strait side trip), Petersburg, Wrangell, Ketchikan, Seattle. Dates: Ketchikan Sat 3, Wrangell/Petersburg
  Sun 4, Juneau Mon 5, Haines/Skagway Tue 6, Haines/Juneau Wed 7, Sitka Thu 8, Petersburg/Wrangell Fri 9, Ketchikan Sat 10, Seattle arr Mon 12.
  (Brendan, 10:17) Points: Petersburg 56.812853,-132.964131; Sitka 57.051239,-135.344842 (added to cp_t172_173_ports.csv). All points in hand.
- UNION STEAMSHIPS, more of Sailing Guide No. 138 (Brendan, 14 Oct 16:12; scans/union1948/: northern_cruises.png, route4_header.png,
  route4_table.png; from ferriesbc.proboards.com). Not built.
  * Route 4, Queen Charlotte Islands Route, S.S. Coquitlam, every ten days (Thursdays or Mondays alternately), DST. Vancouver (Union Pier or
    Pier H) 9.00 p.m. June 3, 14, 24; July 5, 15, 26; Aug 5, 16, 26. IN THE WEEK: the Mon 5 July sailing: Alert Bay Tue 6, Pacofi and
    Cumshewa Inlet Camps Wed 7, Sandspit / Skidegate / Queen Charlotte City Thu 8, Masset Fri 9, Prince Rupert arr Fri 9; leaves Prince Rupert
    Sat 10 July 11.00 p.m.: Masset / Queen Charlotte City / Skidegate / Sandspit Sun 11, Cumshewa Mon 12, Alert Bay Tue 13, Vancouver Wed 14.
    Port Clements: alternate sailings only; the 5 July northbound and 10 July southbound only connect via Skidegate (no call that week).
    Pacofi southbound by arrangement only. Only Vancouver 9.00 p.m. and Prince Rupert 11.00 p.m. are printed; other hours estimated.
    Points: names file has Sandspit, Skidegate, Queen Charlotte (P.O.), Masset, Port Clements; Pacofi only as Pacofi Bay and Cumshewa only
    as the inlet (Brendan may give better points).
  * Northern Cruises page: Cruise 1 = Route 4; Cruise 2 Prince Rupert/Stewart Fri 9 p.m. = Route 1 (built); Cruise 3 Prince Rupert/Skeena
    Tue 9 p.m. = Route 2 (built); Cruise 4 Rivers Inlet / Bella Coola Thu 6.00 p.m. DST from 24 June, back the following Tue p.m. (5 days):
    weekly, NOT BUILT, needs its route page; S.S. Chilcotin Special DeLuxe Cruise to Alaska and the Gardner Canal, six days, Sat 9.00 p.m.
    PST from 12 June: weekly, NOT BUILT, needs its ports.
    (14 Oct 16:33) Cruise 4 is not the Catala: the same guide (No. 138) has her on Route 2, Tuesdays 9 p.m. to the following Monday, with
    no change noted from 24 June; a Thursday 6 p.m. sailing would find her up north. So a second boat; its route page would name it.
- NEXT UPDATE / FIX (Brendan, 14 Oct 17:44): NP main line east of Seattle (Stampede Pass line, Green River) follows a ~13 mi diversion
  around Howard A. Hanson Reservoir, built after 1948 (the dam came later). The 1948 line ran up the Green River valley floor, now under
  the reservoir. Needs the old alignment (Brendan's trace if he has one, else an estimate along the valley); the diversion also makes
  traced miles longer than printed there.
  (17:45-17:46) Correction (Brendan): the replaced stretch, near Eagle Gorge, is ~13 mi long in total; it is not 13 mi of extra track.
  The 1948 line is in the Mississippi Rails KMZ: placemark "old alignment" (12.4 mi, -121.9236,47.3241 to -121.7226,47.2399; Eagle Gorge
  ~-121.751,47.258), plus two short "old alignment" pieces nearby (1.1 and 0.3 mi near -121.90,47.31-47.33). wa_tracks.in_1948 drops every
  line named "old"; wa_lines KEEP_OLD already lets the Lakewood one back in. FIX: add the Eagle Gorge old alignment to KEEP_OLD (and check
  the two short pieces) and TRIM the relocated line between its ends (Veazey-Eagle Gorge and the west end of Eagle Gorge-Stampede Pass).
  Same rule may hide two other 1948 lines (to put to Brendan): "old alignment" in the St Paul Minneapolis & Manitoba folder, 16.4 mi,
  -120.61,47.58 to -120.74,47.73 (GN Wenatchee-Entiat, which wa_gn_t045 uses: likely the Rocky Reach Dam relocation); "Riaria old
  alignment", Camas Prairie, 3.4 mi near Riparia (wa_cprr_t049 uses Riparia: likely a Snake River dam relocation). The Washington-folder
  pieces near Kettle Falls (9.8 and 6.0 mi) are probably the Grand Coulee relocation, done before 1948, so they stay out.
- OSM SASKATCHEWAN (Brendan, 14 Oct 21:46): traces/osm/osm_sk_abandoned_export.geojson, OpenStreetMap export of railways tagged
  abandoned / disused / razed. 1,828 lines, ~5,980 km (abandoned 5,111, disused 764, razed 105). Box -110.68..-100.68, 48.96..53.88:
  Saskatchewan only (no Manitoba, nothing north of ~53.9). 241 pieces are sidings/spurs/yards (service tag): drop those. Few names
  (~160 named). Use: a third backfill source under NRWN, with the CNoR/GTP traces, for the lines lifted since 1948. OSM data (c)
  OpenStreetMap contributors, ODbL: credit it on the page.
- NEXT UPDATE FIX (Brendan, 14 Oct 22:37): Alaska Railroad trains missing from the "On the line" panel. Cause: renderList's kind loop
  (page_template.html ~line 810) lists 'c b l n g q p i r y a o d u m v' but not 'k'; add 'k' to the loop, to the 'yaodum' no-heading
  test and to the train unit list (KIND_LABEL needs k: 'Alaska Railroad' if absent).
  (Brendan, 15 Oct 08:34) Pacofi 52.831131,-131.881414, by Pacofi Creek: mark "est" (added to cp_t172_173_ports.csv). Cumshewa Inlet
  Camps still the names-file inlet point unless he sends one.
  (Brendan, 08:36) "Cumshewa Inlet Camps" (plural) = two calls: Aero (Aero Steamer Landing, north side of Gillatt Arm) 53.050833,-131.961389
  and Moresby Camp (head of Gillatt Arm) 53.049444,-132.035. Order: Pacofi, Aero, Moresby Camp, then Sandspit (reverse southbound); both
  on the guide's Cumshewa date, labelled as the Cumshewa Inlet Camps in the notes.
  (Brendan, 15 Oct 08:55) Chilcotin Alaska cruise: too speculative to estimate; left out until his archival work turns up the route.
  (Claude's reckoning, for reference only: six days with the Gardner Canal side trip reaches about Ketchikan, Wrangell at most.)
- CN READING DOUBTS SETTLED (Brendan, 15 Oct 09:06): 168 Runnymede 265.2, McCreary No. 64 9.26 a.m., Dauphin No. 63 sign is a smudge, Dana
  451.1 (all as entered); 171 Brada No. 6 = stops on signal Sun, Mon, Fri, Sat only (now f8.58a, days in the note); 211 M257 Mon Wed Thu
  Fri, u = Friday only (as entered); 230 Unity 57.9 on that page, u = Friday only (as entered).
- RULE (Brendan, 15 Oct 10:26): flag stops made only on certain days are shown as ordinary flag stops every day; the days go in the train's
  note. Fine by him.
- NEXT UPDATE (Brendan, 15 Oct 14:17): Seattle area ownership. Tacoma Milwaukee station - Black River Junction (approx 47.476302,
  -122.251934): continuous track, owned by the Milwaukee (drawn as MILW though UP trains use it). North of Black River Jct into Seattle
  Union Station: owned by UP. Check the line is unbroken between Tacoma MILW station and Black River, and that the owner switch falls at
  the junction (TRACK runs take the owner from each stretch's midpoint: may need splitting the stretch at the junction).
- (Brendan, 15 Oct 14:18) "a spot south of Seattle routes everything over NP; there should be parallel UP and NP tracks". Checked the V47
  shapes: trains already follow their own lines (UP pool and MILW on the UP/MILW Tacoma-Renton-Seattle line, NP/GN pool on NP via Stuck
  Jct and Black River; distance 0.0 km to own line in both stretches). Between Black River and Seattle the two lines are only ~50 m apart,
  so the likely fault is the drawn track (one line drawn, one owner colour) rather than routing. Asked Brendan to point at the spot.
- NEXT UPDATE (Brendan, 15 Oct 15:52): Walla Walla stations. traces/washington/walla_walla_stations.geojson. NP station at the end of the
  NP spur (end point -118.344050, 46.072774; spur from the NP KMZ, leaves at -118.342223, 46.070794). UP station at the end of Brendan's wye
  track (-118.356601,46.062310 ... -118.353720,46.061069): the station is the end away from the UP line; check which end joins it at build.
  Two stations (NP and UP), like Seattle and Spokane: add to wa_lines BY_RAIL/CITY_GID; add the wye to the UP track.
- NEXT UPDATE FIX (Brendan, 15 Oct 15:56): Turner. UP Table 60 prints Turner (mile 50) with no times: the trains end at Dayton. The build
  still forces the line on to Turner (wa_build up_060 force=[('Dayton','Turner')], a straight 8-mi estimate) and draws Turner as a principal
  station. Fix: drop the Dayton-Turner leg, the Turner station and "– Turner" from the route name.
- (Brendan, 15 Oct 16:01) Riparia: the re-routes near Riparia come from a dam built in 1961, so the 1948 line is the KMZ's "Riaria old
  alignment" (Camas Prairie, 3.4 mi): ADD to KEEP_OLD and trim the newer line between its ends (next update). Entiat: keep in the notes
  only; Brendan has nothing on it yet, so no change (GN Wenatchee-Entiat stays on the present alignment for now).
- NEXT UPDATE FIX (Brendan, 15 Oct 16:42): GN Portland sections (wa_build sps_gn, rail 'gnw', SP&S Table 1) do not show in the SP&S
  station boxes between Vancouver WA and Pasco. Cause: gid_for() takes the stop id from the spec's rail, so these trains got their own
  GN_* stops (GN_CAMAS, GN_STEVENSON, GN_LYLE, GN_WISHRAM, GN_PASCO, GN_KENNEWICK ...) sitting on the SPS_* ones. Fix: give sps_gn the
  SP&S stop ids (EXT_GID[('gnw', name)] = SPS_* for every Table 1 station, or a spec option stops='sps'); check no GN_* stops remain on
  the SP&S and that Spokane/Portland still resolve to the city stations.
- NEXT UPDATE (Brendan, 15 Oct 16:48): Portland approach. From 1946 the UP Portland-Seattle pool trains (up_pool, Nos. 457/458) ran over the
  SP&S/NP north-side route into Portland Union Station, not UP's own access; other UP trains (e.g. from the east, Table 5b) keep UP's route.
  V47 check: UP_POOL runs over UP's line via the North Portland point and east (lon to -122.668); NP_POOL goes the north-side way (west to
  -122.752) but passes 0.8 km from Brendan's North Portland point. North Portland station, one for all roads: 45.606192, -122.711997
  (printed in wa_np_t004, wa_gn_t046, wa_sps_t001, wa_up_t005b). Fix: route up_pool like np_pool south of Vancouver WA; one shared North
  Portland stop gid at that point; make sure the north-side route actually passes it (else check which track the NP pool takes there).
  (16:50) Brendan: the North Portland point is approximate: do NOT move tracks; snap the station to the north-side route nearest that point.
- NEXT UPDATE FIX (Brendan, 15 Oct 17:15): Attalia / Villard (Willard) Junction tangle. McNary Dam (Lake Wallula) relocations were finished
  about 1954, so 1948 = the original lines. The KMZ has old and new both passing the date filter (undated pieces pass): NP "Attalia original
  route" (8.6 mi, undated, KEEP) vs NP "Pasco to Zanger Jct WA" (18.2 mi, undated: probably includes the relocated stretch past Attalia:
  trim it where the original route replaces it); UP "Attalia WA to Villard Jct original route" (7.2 mi, 1905, KEEP) vs UP "Villard Jct
  new" (0.8 mi, undated: DROP). SP&S pieces built 1954/1957 are already out; those abandoned 1954/1958 are already in. Check the routed
  trains (NP Pasco-Wallula-Walla Walla, UP Wallula-Pasco-Spokane, SP&S near Pasco) use the original lines afterwards.
  (Brendan, 15 Oct 20:13) The parallel-track spot is from just south of Black River Junction to Seattle Union Station: draw the NP and the
  UP/MILW lines side by side there (they are ~50 m apart and currently draw as one). Combine with the MILW/UP ownership split at Black River.
- BUILD PLAN (Brendan, 20:13): two passes, each checked and published: (1) Washington fixes, new steamers, page fixes; (2) Saskatchewan and
  Manitoba. Back up Version 47 first; re-upload STATE.md to the project at the end.

## Version 48 (15 October 2026, pass 1 of the big update; published)
- Backup of Version 47: /home/claude/bcer_v47_backup_20261016_0412.tar.gz (whole bcer folder).
- Washington: Eagle Gorge (Hanson Dam), Riparia (1961 dam) and Attalia/Villard (McNary) put back on the 1948 lines (wa_lines KEEP_OLD,
  KEEP_OLD_AT, DROP, CUTS; cut pieces renamed '... [cut]'). Turner gone (up_060 ends at Dayton). Titlow f4.38a for No. 401 (wa_np_t004, mile
  49.9). GN Portland sections use the SP&S stop ids (EXT_GID). UP pool trains into Portland by the north side (graph 'upn+np+sps': UP track
  north of 46.5 N only). North Portland one station WA_NORTH_PORTLAND (HAND, on the SP&S track nearest Brendan's point). Walla Walla: NP
  station at the end of its spur, UP at the end of Brendan's wye (traces/washington/walla_walla_stations.geojson, BY_RAIL WW_NP/WW_UP).
  UP/MILW joint line owners: MILW Tacoma - Black River, UP Black River - Seattle Union (wa_lines _owner, feature 'own'). Parallel lines of
  different Washington railways are no longer merged when within 20 m (ab_lines OWN_APART; drawn track remembers its owner).
- Steamers (boats_build.py, block "the summer-1948 week additions"): Alaska Steamship (bas: Aleutian, Baranof; bad: Denali; bsa: S.S. Alaska),
  CP 172 (bca: Princess Louise/Norah), CP 173 (bcw: Princess Maquinna), CN 315 (bcg: Prince George), Union Route 4 (bu4: Coquitlam), BYN
  (byk: Klondike/Casca; bym: Keno; byt: Tutshi), Barkley Sound (bsb loop: Uchuck I/II; bse: Sunday excursion). Dated sailings carry 'd0'
  (day from Mon 5 July; page shows only their days in the week, no wrap; check_vessels handles them). Liveries byn, bst (Claude's picks).
  Masset lane routed round Rose Spit (VIA). Indian Arm landings revised (harbour_nav_1948.csv; all landing times estimated). North Vancouver
  ferry bowed (quadratic curve, VIA). ARR boat special moved to Friday (the Baranof).
- Water: water_extra.py adds water_north.json (Yukon + northern B.C., Carcross narrows join) and water_fill.json (Admiralty Inlet strip
  along the cut line); both in water_extra.pkl for the lanes. Kodiak stays off the water (lane crosses land there).
- Page: title "The Digital Model Railway"; sub line with "approximately the week of 5 July 1948"; BCER multi-year note; ARR in On the line
  and its source line; carry-over up to 6 days (8 for dated); new sources and credits in the footer. steps.json: wpy_build before boats_build.
- Checks: check_gtfs 0 problems; check_vessels 0 overlaps; ab.py vs V47: only the intended lines moved; tools/.baseline_viz.json = V48.

## Version 49 (15-16 October 2026, pass 2: Saskatchewan and Manitoba; published)
- New step sk_build (sk_build.py, helper sk_lines.py), after ak_build: one line per sk_c[np]_t*.csv file (84 lines), rails 'skcn'/'skcp'
  (kind q/p, owner cn/cp, prefix CN/CP), graphs 'sk:cn'/'sk:cp': NRWN Saskatchewan + Manitoba (nrwn/sk_all.json, mb_all.json from
  nrwn/extract_prov.py) + the Alberta file near the boundary; the other big railway's track left out, short lines open to both; backups CNoR
  and GTP (CN only) and the OSM abandoned/disused/razed set (both; sidings, spurs and yards dropped).
- Places: Winnipeg hand points (CN Union Station, CP station); stations already on the map at the Alberta boundary (their gids, so lines
  join); NRWN station names; the Saskatchewan names file (nearest the track; aliases Tichfield Junction, White Bear, Val Marie); the Alberta
  names file for the first Alberta station (and Acadia Valley). Manitoba: NRWN stations for principal stations only, the rest by mileage.
- Times: per-row zones (ab_lines spec 'tzrows'; TZ_SHIFT C -2 h, M -1 h; a 'C/M' row takes the zone of the station the train comes from for
  its arrival and of the next station for its departure). Checked: CN 5/6 at Lloydminster, CN 1 at Wainwright, CP 1 at Walsh meet the
  Alberta trips to the minute.
- Derived file sk_cn_t166w.csv: CN Nos. 1-4 Winnipeg - Saskatoon - Wainwright (Wainwright times from the CN main line trips), in place of
  Table 166's Winnipeg - Saskatoon - Edmonton. sk_cn_t172: Nos. 7/8 whole; 5-59 and 60-6 only Saskatoon - Prince Albert (skcn172s).
- PENDING (sk_build PENDING; need end points from Brendan): CN 165 and 174 (North Regina), 182a (Swan River), 190 (Neepawa), 192b (Flin Flon),
  192c (Cranberry Portage, Sherridon); CP 92b (Binscarth, Russell), 98b (Elm Creek, Gretna), 103 (Reston), 106c (Lauder, Deloraine),
  106d (Deloraine, Lyleton), 106e (Lauder).
- Straight-line estimates: 58 stretches, about 1,300 printed miles; the longest: CN Saskatoon - Melfort 118 (Table 170), Reserve - Crooked River
  60, Saskatoon - Laird 50 (Table 160), CP Welwyn - Stockholm 49 (107), CN Medstead - Turtleford 47, CP Chitek - Meadow Lake 44, Rosemound -
  North Battleford 43 (130), Gunnworth - Kyle 39, Medstead - Panton 37, Glenbush - Prinham 32, and CN Davin - Regina 23 (the Regina point).
  Saskatoon: the network station and the names file's point do not fit the 1948 track (the CN line through the city was moved): wants hand
  points for the CN and CP Saskatoon stations, and Regina Union Station.
- Speed warnings: CP 340 Pasqua - Belle Plaine 11.7 mi in 10 min (Table 6; check the reading); CP 315 Yellow Grass - Ibsen (as printed).
- Page: views Saskatchewan, Regina/Moose Jaw/Saskatoon, Winnipeg to Saskatchewan; SK/MB sources and the OSM credit in the footer.
- Checks: check_gtfs 0 problems; ab.py vs V48: nothing moved, only the new lines. tools/.baseline_viz.json = V49.

## Version 50 (15 October 2026, Brendan's 22:30 list; published)
- ROOT CAUSE of stray colours (UP bits on the NP, GN bits on the SP&S): make_graph dropped the 'own' of an edge when it split it to tie a
  loose point, so those pieces fell back to the line's own colour. Fixed (own kept). Also ab_lines fills gaps under 1.5 km between stretches of
  other track on Washington lines.
- Washington graphs: 'gn@spk' / 'up@spk' (that railway's track only inside Spokane, SPK_BOX): sps_main and sps_gn 'sps+np+gn@spk',
  milw_main 'milw+up@spk', milw_tac 'milw' (into the Milwaukee station by its own line and bridge, Tacoma - Morton). 'up~' = UP track at a
  higher cost: np_058 'np+up~' (NP Pasco - Ainsworth - Attalia on its own original line; UP only Attalia - Eureka, where the NP set has none).
  Features named '... rts on Northern Pacific' are drawn as NP track (Pasco - Ainsworth Jct).
- Ketchikan: lanes north by Tongass Narrows (VIA _KTN for Wrangell, Juneau, Taku Glacier, Kodiak; a water strip TONGASS in water_fill).
- Saskatchewan: CP Tables 5 and 6 one line (skcp005, Winnipeg - Walsh; Broadview zone C/M where they join); Table 108 Soo-Dominion 13/14
  dropped (until June 29), the Mountaineer kept; Table 122 Friday only (after May 15); Table 133 one line Fox Valley - Pivot - Schuler - Pivot -
  Hilda - Empress (with the Schuler - Hilda leg of ab_cp_t133.csv). Through trains: real_ends gives an SK piece that runs on into (or from)
  a train already on the map at the boundary the real ends of the whole run (CP 1 Montreal - Vancouver, CN 5 Winnipeg - Edmonton), and its
  name; ab_lines passes the #train from/to through (spec 'realends').
- Open with Brendan: the CN Lloydminster station (now -110.0335, 53.2811, 2 km west of the town; looks wrong to him); the projection's
  central meridian (proposal below).

## Version 51 (15 October 2026, 23:05; published)
- Through trains as one train: real_ends links an SK/MB piece and the train it meets at the Alberta boundary ('next' / 'prev' trip ids). The
  page shows the pieces in one timetable (the other pieces' calls greyed or plain, no miles), "On this map" from the first piece's origin to
  the last piece's end (CP No. 1: Winnipeg - Vancouver), and the selection (and Follow) moves on to the next piece when one arrives.
- CP Nos. 3 and 4 now reach Medicine Hat from Saskatchewan (derived file skx_cp_t006_medhat.csv: Walsh - Medicine Hat, times of the main-line
  trips there; Table 6 gives them no time at Walsh), so they meet the main-line trips. CN No. 4 (and 1-3) were already linked at Wainwright.

- (15 Oct 23:35, not yet built) Regina Union Station point from Brendan (50.452737, -104.608727) in sk_lines HAND for CN and CP. Davin - Regina straight:
  the 1948 CN approach from the east into the city was lifted in the Regina relocation (after 1948, Brendan); not in NRWN, not in the CNoR backup
  file (only the QLL&S line there), OSM only fragments. Wants a trace (or route to the end of today's track + short straight).

- (16 Oct 08:40, not yet built) Saskatoon hand points in sk_lines HAND: CN station 52.127597, -106.666647; CP station 52.132486, -106.671011. Brendan: CN
  main-line trains (the Continental) looped through the CN station on the old tracks through the middle of town and out by the CN tracks west of
  downtown back to the main line. The CNoR backup file has track within 70 m of the CN station (QLL&S) and 0.5 km (CNoR); check the loop at build.

- (16 Oct 08:49, not yet built) North Regina (old station, approx.) 50.469514, -104.655567 in HAND; CN 165 and 174 out of PENDING. Table 174 split: skcn174
  North Regina - Riverhurst (M303/M304; dry trace all on track, 118.4 mi vs 112.9 printed) and skcn174d Central Butte - Dunblane (derived
  skx_cn_t174_dunblane.csv, M389/M390; no track in any source: 33 mi straight). skcn165: Mawer - Main Centre 46 mi straight (no track; the
  line was run by the Construction Department in 1948).

- (16 Oct 12:47, not yet built) Brendan's Regina SE link trace: traces/saskatchewan/regina_se_link.geojson (all traces in that folder feed both SK graphs at
  cost 1.0; trace ends joined to the railway's Main within 1.5 km). CN may use CP track in the REGINA box (Union Station). Davin - Regina now on
  track. Hand points: North Battleford (shared, both railways) 52.7716, -108.2985; Lloydminster CN 53.284654, -110.005968 and CP 53.285637,
  -110.003357 (in sk_lines HAND and ab_lines HAND). Dry trace: 53 straight stretches, about 1,070 mi (was 58, about 1,300). Remaining are lifted
  branches; CP into North Battleford (130a, 130b, 131) has no CP track within 37 km; Battleford - North Battleford printed 13.9 mi for 2 mi apart.

- (16 Oct 14:04) Dalmeny - Laird: the CNoR Carlton Branch was in the backups but tied only to the OSM piece lying on it, never to the network.
  make_graph(tie_each=True) for the SK graphs: a backup point ties to the nearest edge of every other line within reach. Dalmeny - Laird and
  Oban - Cando now on track; dry trace 51 straight stretches, about 1,024 mi. Not yet built.

- (16 Oct 14:41) Joint CN/CP Rosemound - Battleford - North Battleford - Medstead (Brendan): sk_lines JOINT, CP may use CN track in the
  BATTLEFORDS box (-108.95..-108.0, 52.65..53.35) as CN in REGINA. Now on track: CP 130b North Battleford - Scentgrass, CP 131 North
  Battleford - Scentgrass. Still straight: Rosemound - Battleford ~27 mi (no track west of the end of track), Battleford - North Battleford
  (printed 13.9 mi, 2.5 mi apart: route unknown). Not yet built.

- (16 Oct 14:47) Battlefords (Brendan): CP uses the CN (CNoR backup) track Rosemound - Battleford; North Battleford trains reverse out of
  Battleford, go north over the bridge to the junction on the main line west of North Battleford (HAND battleford junction -108.3652, 52.8320)
  and come back east: via (Battleford, Battleford Junction, 7.9) on sk_cp_t130a and sk_cn_t212 (sk_build passes via). CP graph takes the CNoR/GTP
  backup pieces inside its JOINT boxes. Both now all on track; dry trace 47 straight, about 968 mi. Not yet built.

- (16 Oct 15:06) CP Table 132 Saskatchewan part was never entered (the Alberta files left 65/66 and M673/M674 to Saskatchewan): transcribed
  sk_cp_t132.csv (Nos. 65/66 Swift Current - Empress ex Sun; M673/M674 Swift Current - Pennant Tue) from the scan; dry trace all on track. Not built.

- (16 Oct 15:08) Boundary check: every Alberta table that prints Saskatchewan stations has its Saskatchewan file (132 was the only gap). Notes
  checked for trains NOT entered: all covered elsewhere, except CP Dominion 5/6 (Table 5 note: leave the main line at Portage for Table 92, but
  sk_cp_t092a has no 5/6; Table 94 not transcribed) - asked Brendan. CP Tables 94 and 99 (Manitoba) referenced, not transcribed.

- (16 Oct 21:17) Humboldt (Brendan): CP had trackage rights over the CN line through town and used the CN station. HUMBOLDT box in sk_lines JOINT
  for CP; HAND humboldt (both) 52.1975487, -105.1251600. CP 116b Bay Trail - Humboldt now on track (Fulda - Pilger 5.4 mi still straight). Not built.

- (16 Oct 22:51) Brendan's Sask_Parts.gpkg -> traces/saskatchewan/sask_parts_brendan.geojson (34 OSM disused/abandoned pieces, all in -108.45..-107.73,
  53.75..54.15: the Meadow Lake area). Traces now fed as loose (src b, cost 1.0). Fir Mountain (cp) 49.385992, -106.553414. Kelvington (cn) on the CNoR
  line -103.50627, 52.15953 (CN and CP side by side through town). Now on track: Chitek - Meadow Lake (116f, 131), Wood Mountain - Glentworth (125b),
  Lintlaw - Kelvington (182). Dry trace 42 straight, about 848 mi. Not built.

## Version 54 (16 Oct 2026, 23:xx)
- Sask_Parts_2.gpkg -> traces/saskatchewan/sask_parts_brendan_2.geojson (75 pieces, whole lines and connectors). All of 16 Oct's Saskatchewan work built:
  Regina (Union Station, SE link, CN over CP tracks), North Regina lines 165/174/174d, Saskatoon CN/CP, Battlefords joint + reversal, Humboldt joint,
  Lloydminster CN/CP (also Alberta), North Battleford, Kelvington, Fir Mountain, Dalmeny - Laird (tie_each), Table 132 Swift Current - Empress.
  Straight estimates left: 17, about 285 mi (Welwyn - Stockholm 49, Weyburn - Radville 25, Lloydminster - Hillmond 25, Birch Lake - Panton 24,
  Hardy - Bengough 21, Griffin - Weyburn 19, Fortune - Anglia 16, Glen Payne 15, Baird - Leinan 12, Dysart - Cupar 8, and short ones).

## Version 55 (16 Oct 2026, ~23:45)
- Regina: CP-operated track in the REGINA joint box carries own=cp in the CN graph, so the CP main through the city draws as CP (CN lines on it
  show CP colour). Battlefords/Humboldt CN track in the CP graph carries own=cn.
- Routing fallbacks (Brendan: find how his pieces link): the other railway's NRWN track outside joint boxes at cost x2.5 (no owner: lines changed
  hands since 1948), OSM service-tagged pieces at 1.6. Weyburn - Radville CP-labelled track counts as CN (CN_AS_OWN box; Brendan: mislabelled/sold).
- Saskatoon loop (Brendan's map): via (Saskatoon, Saskatoon loop, 3.0) on sk_cn_t075 and sk_cn_t166w; HAND saskatoon loop -106.672, 52.155:
  north from the station and round the west of the city to the yards.
- Straight left: 7 (Dysart - Cupar 7.7, Southall - Oungre 5.4, into Glen Payne 13.3, Rosetown - Anglia 7.8, three end-of-track bits under 1.1).

- (17 Oct 08:44, not built) CP Brandon station (Brendan) 49.849933, -99.951447 in HAND. CN Brandon: CNoR station on a lost downtown spur at the Prince Edward Hotel; trace coming from Brendan.

- (17 Oct 09:18, not built) CN Melville (Brendan) 50.926003, -102.807478. Melfort: Brendan pasted the Melville figures for it; asked again. Melfort has close
  parallel CN and CP alignments through the town centre; CP station at the same spot on its own line.

## Version 56 (17 Oct 2026, ~09:50)
- CN Brandon on Brendan's downtown spur trace (traces/saskatchewan/brandon_cn_spur.geojson; station at the Prince Edward Hotel, -99.950383, 49.846275).
  CP Brandon 49.849933, -99.951447; CN Melville 50.926003, -102.807478; Melfort CN and CP 52.859442, -104.611536.
- ab_lines fit(): for sk: graphs, when the cheapest route does not fit the printed miles, the shortest-by-distance route is tried. CN 171 Winnipeg -
  Brandon now fits (was 150 vs 135); CN 170 Saskatoon - Melfort 118.4 vs 118.3 printed.
- CP Rosetown by mileage on 117a and 113 (noplace; the point is the CN townsite station). Brendan double-checking. 117a all on track.
- Straight left: 6 (Dysart - Cupar, Southall - Oungre, Glen Payne, three end-of-track bits).

## Version 57 (17 Oct 2026)
- Brandon spur looked wrong: the trace-end joiner (_near_main, up to 1.5 km to the railway's main) drew a fake diagonal from the station end of the spur
  to the CN main. The joiner now runs only for traces flagged join_ends (the Regina SE link). Traces otherwise join only by the 60 m loose ties.

## TO DO: joint-station review (Brendan, 17 Oct 2026 12:43; review of 11:08, nothing changed yet)
Stations of different railways within 250 m (70 pairs; script: same check over viz_data.json stations by gid). Proposed:
1. Agreed shared, still two stops (merge to one gid): Regina (Union Station), North Battleford, Battleford, Humboldt (CN station, CP used it).
2. CN and CP on the same point because both took the names-file / network point (Brendan to say joint or separate, with points for separate ones):
   SK Prince Albert, Tisdale, Melfort (his point, 16 m), Medstead, Glenbush, Oban, Watson, Biggar, Dodsland, Young, Conquest, Nokomis, Yorkton,
   Wartime, Balcarres, Moose Jaw, Griffin, Weyburn, Carlyle, Estevan; MB Gladstone, Portage la Prairie; AB Drumheller (35 m), Willow Creek, East Coulee,
   Dorothy, Trefoil. (Medstead/Glenbush in the Battleford joint corridor and the Drumheller valley joint line may really be shared.)
3. Washington, NP-UP joint line Tacoma - Portland (merge): Steilacoom, East Olympia (53 m), Tenino, Bucoda, Centralia, Chehalis (+ Milwaukee: 3-way),
   Napavine, Winlock, Vader, Castle Rock, Ostrander, Kelso-Longview, Kalama, Woodland, Ridgefield, Felida. Likely shared too: Kent, Sumner,
   North Puyallup (41 m) (UP/MILW); Pasco, Kennewick (NP/SP&S); Ayer (UP/CPRR). Probably separate: Auburn (129 m), Easton (131 m), Cheney (162 m).
4. Leave as two: Seattle King Street / Union Station (52 m), New Westminster BCER / CP (67 m), the Vancouver and Victoria docks, Marpole - New Westminster stops.
5. Mistakes: Union Mill and Lacey (NP) on the same point; Mount Robson / Emperor 215 m apart (check).
- NEXT UPDATE (Brendan, 17 Oct 14:39): Portage la Prairie separate stations, now in sk_lines HAND (not built): CN 49.977393, -98.288247;
  CP 49.978187, -98.285903. CP on its own corridor through town: dry trace CP 5 / 92 Winnipeg - Portage - Brandon all on CP track; CP 92
  Portage - Gladstone still 0.3 mi on CN-labelled track (check at build). Takes Portage out of the joint-station review (group 2).
- NEXT UPDATE: joint-station review answers (Brendan, 17 Oct 20:18). Do groups 1 (merge Regina, North Battleford, Battleford, Humboldt),
  3 (merge the Washington NP-UP joint-line stations + Kent, Sumner, North Puyallup, Pasco, Kennewick, Ayer) and 4 (leave: Seattle, New Westminster,
  docks, all BCER stops are right). Union Mill is WEST of Lacey (fix the NP point). Emperor / Mount Robson are on different tracks: leave.
  Points already staged in sk_lines HAND (not built): Battleford (CN; both) 52.735633, -108.315475; Prince Albert union station (CN and CP: MERGE)
  53.198852, -105.752418; Biggar CN 52.0533, -107.9869; Yorkton CN 51.212301, -102.467137 / CP 51.209872, -102.463366 (approx.); Moose Jaw CN
  50.3944, -105.5262 / CP 50.3889, -105.5349; Estevan CP 49.1424, -102.9932, CN at the west end of traces/saskatchewan/estevan_cn.geojson
  (approx.; may extend further into town); Portage (above).
  Merge as one station: Melfort (adjacent, treat as one), Medstead, Glenbush; Alberta Drumheller valley (shared corridor, the CN station):
  Drumheller, Willow Creek, East Coulee, Dorothy, Trefoil.
  Check by printed mileposts (place each railway's station by its mileage, see whether they fall together): Tisdale (CP said to be west of the
  commercial centre), Oban (likely separate), Watson (separate), Dodsland, Young (separate), Conquest, Nokomis, Balcarres, Griffin (possibly
  shared), Weyburn (unlikely shared), Carlyle, Gladstone (possibly shared). Biggar CP: separate from the CN point. Wartime: CN station near the
  stop; the CP station probably out of town.
  Weyburn: the CN line diverting into the CP station is likely wrong (from earlier unclear instructions): check the Weyburn - Radville
  CN_AS_OWN box and the CN Weyburn routing.
- NEXT UPDATE (Brendan, 17 Oct 20:22): projection central meridian 128 W -> 122.5 W (page_template.html, Lambert conformal conic; keep standard
  parallels 49 and 61 N). Balances the lean at Fairbanks and Winnipeg (~20 deg each); Lower Mainland and Puget Sound upright. Check the views (fit
  boxes) and any hard-coded screen offsets after the change.
- Prairie water (17 Oct): Brendan's saskman_water.gpkg deleted at his request (mostly potholes). Wanted later, from a new source: only the North and
  South Saskatchewan rivers (and the main stem), Lake Winnipeg and Lake Manitoba.
- OPEN QUESTION to Brendan (17 Oct 20:39): restructure for a Canada-wide map (page + per-region data files loaded on demand, compact encoding,
  tiled basemap): as the next big item, or after the smaller fixes are published.
- (17 Oct 21:15) CN Nos. 1-4 rebuilt with Table 75 calls (sk_cn_t166w.csv; Brendan: they had lost their intermediate stops). Signs: e (Lazare) stops
  for revenue passengers to/from Winnipeg and beyond; z (Nokomis) stops on signal (entered f). Not built: Brendan will send more before the launch.
- NEXT UPDATE (Brendan, 17 Oct 21:24): prairie water, simplified: places/sk_water/saskman3.gpkg (layer saskman2__simplified, 1,006 polygons, ~47k
  points, EPSG:3347). Replaces the deleted file. Add via water_extra.py as water_sk.json (like water_north.json) and load in make_page.py.
- (17 Oct 21:35, not built) Southall - Oungre (CP 110b): 1.6 km gap between the end of the OSM old line (49.1884, -103.7312) and the CP main at
  Southall: replaced the fudge with Brendan's NRWN Bromhead subdivision YARD segments (traces/saskatchewan/southall_bromhead_yard.geojson;
  nrwn extract leaves out yard track, which is why it was missing). Table 110b all on track.
- (17 Oct 22:00, not built; Brendan) Traces: dysart_cupar_link.geojson (Dysart - Cupar now on track), glen_payne.geojson (two pieces, Malmgren -
  Rosetown - Glen Payne side). Yard track: nrwn/extract_prov.py <kml> <prov> yards -> nrwn/sk_yards.json, mb_yards.json, fed at cost 1.6 as
  last-resort connectors: the Table 120 stub gone. Still straight: Glen Payne - Stockdill - Gunnworth 13.3 mi (no track; Stockdill unplaced),
  Baljennie 0.7 mi (112), one 1.1 mi stub on 133a.
  CP Table 139 Saskatchewan stations added to skx_cp_t139_kerrobert.csv (Onward 8.6, Superb 15.1, Major 22.6, Fusilier 30.5; Brendan's reading).
  CP No. 340 Pasqua lv 6.40 - Belle Plaine ar 6.50, miles 1799.6 - 1789.4 (10.2 mi in 10 min): confirmed as printed (the 11.7 was the traced length).
  Rosetown CP: some sources put the station at the north end of town by the CP through tracks; kept by mileage for now.
  Wartime: CN by mileage = the hamlet point (40 m); CP by mileage 2.2 km NE (out of town, as Brendan expected): sk_cp_t117c noplace Wartime.
  Union Mill: Table 60 prints Union Mill then Lacey, both mile 68, going away from Tacoma: Union Mill is EAST of Lacey. Move it ~1 km east
  along the NP (wa_lines; next update). Estevan CN: leave as is.
  ORDER (Brendan): smaller fixes first, the restructure after.
- (17 Oct 23:00, not built; Brendan) Manitoba end points in sk_lines HAND; PENDING emptied. Dry traces: CN 182a Swan River, 190 Neepawa, 192b Flin
  Flon, 192c Cranberry Portage - Sherridon all on track. CP Manitoba branches straight (no CP abandoned-track source for Manitoba; the OSM export
  is Saskatchewan only): 92b Binscarth - Russell 11 mi; 98b Elm Creek - Gretna (printed 63.1); 103 Reston - Maryfield, Bender - Neelby, Peebles -
  Wolseley; 106c Lauder - Deloraine (printed 57, by Boissevain); 106d Deloraine - Lyleton; 106e Lauder - Fertile. Wants a Manitoba OSM export.
  Baljennie and Schuler at the ends of track (mileage agrees: Sonningdale - end 15.12 by track vs 15.1 printed; Pivot - end 6.22 vs 6.0):
  sk_lines HAND, and ab_lines HAND for Schuler (the Alberta line too). Union Mill -122.775020, 47.032424 and Lacey -122.810213, 47.036738 in wa_lines HAND.
  Glen Payne - Gunnworth: OSM has it (13.6 mi by track vs 13.1 printed); the straight is on the Malmgren side: track from Malmgren ends at
  51.6486 N, 107.9146 W, 4.2 km short of the north end of Brendan's Glen Payne trace (51.6180 N, 107.9493 W). Asked Brendan.
  CN Nos. 1-4: Table 75 notes A-D not needed (Brendan).
- (17 Oct 23:18, not built) Malmgren trace added to glen_payne.geojson (+ the Rosetown connector): CP 113 Perdue - Gunnworth all on track (63.8 vs 62.9).
  Manitoba OSM abandoned export -> traces/osm/osm_mb_abandoned_export.geojson (1,193 ways; sk_lines._osm reads both; service='no' counts as plain).
  Now on track: CP 92b Binscarth - Russell, 106e Lauder - Alida. Still straight: 98b Elm Creek - Gretna (shortest track 105 mi vs 63 printed: a gap
  on the direct line), 103 Reston - Maryfield / Bender - Neelby / Peebles - Wolseley, 106c Lauder - Deloraine (printed 57 by Boissevain; shortest
  28.5: needs the intermediate stations placed), 106d Deloraine - Lyleton. Root issue: Manitoba intermediate stations are unplaced (no names
  file; only principal NRWN stations), so routes can't be steered. Asked Brendan for the federal names file for Manitoba (as cgn_sk).
- (17 Oct 23:32) Squamish Dock station (Brendan): 49.684525, -123.164319. It is 1.3 km SW of the present dock station (the start of the PGE trace,
  49.694717, -123.155131) and about 1 km off the drawn track; 3.8 km from the Squamish station anchor, against 1.0 mi printed Dock - Squamish.
  Needs a trace from the end of the track to the dock (or a check of the Squamish anchor). Boats (bu8, bu8a) use the same dock point.

## Version 58 (17 Oct 2026, ~23:55; published)
- merge_stations.py (applied at assembly before real_ends): joint stations as one stop (gid) on the page and in GTFS: Regina, North Battleford,
  Battleford, Humboldt, Prince Albert, Melfort, Medstead, Glenbush; Drumheller valley (Drumheller, Willow Creek, East Coulee, Dorothy, Trefoil);
  Washington NP-UP joint line Steilacoom - Felida (Chehalis 3-way with MILW), Kent, Sumner, North Puyallup, Pasco, Kennewick, Ayer.
- Separate stations at their by-mileage positions (sk_lines HAND): CP Tisdale, Oban, Watson, Dodsland, Young, Conquest, Balcarres, Carlyle,
  Weyburn, Biggar (3 km NW of the CN); CN Nokomis; both Griffin and Gladstone. Brendan's points: Yorkton, Moose Jaw, Estevan, Biggar CN, Portage,
  Prince Albert, Battleford, Union Mill, Lacey, Manitoba end stations, Baljennie, Schuler (AB too). CP Wartime by mileage.
- CN_AS_OWN box east edge -103.88 (CN kept out of the Weyburn CP station).
- Projection central meridian 122.5 W. Prairie water (water_sk.json from saskman3.gpkg, 943 polygons, 0.42 MB).
- CN Nos. 1-4 with Table 75 stops; Table 139 stations; Southall yard, Glen Payne + Malmgren traces, Dysart - Cupar link; NRWN yard track and the
  Manitoba OSM export as connectors. Manitoba CN lines in; CP 92b, 106e in.
- Left: CP Manitoba 98b Elm Creek - Gretna, 103 (three gaps), 106c Lauder - Deloraine, 106d Deloraine - Lyleton (want the Manitoba names file);
  Squamish dock point (off the trace). Page 11.97 MB.
- NEXT UPDATE (Brendan, 17 Oct 23:43): PGE Squamish dock line, traces/pge_squamish_dock.geojson (dock station at its SW end, 49.683984, -123.164636).
  Put the PGE dock station there and start the PGE route on this trace (island_pge_build.py; ANCHORS/route); move the Union Steamships dock
  port (bu8, bu8a) to match; check Dock - Squamish against the printed 1.0 mi.
- NEXT UPDATE (Brendan, 18 Oct 10:10): CP Gretna branch trace, traces/saskatchewan/gretna_branch.geojson (cost 1.15 so the network track wins
  where both; trace features may now carry a 'cost'). Dry trace CP 98b Elm Creek - Gretna all on track, 61.5 vs 63.1 printed.
- NEXT UPDATE (Brendan, 18 Oct 10:18): CP Bender - Wolseley trace, traces/saskatchewan/bender_wolseley.geojson. Dry trace CP 103: Maryfield - Wolseley
  all on old-line/trace track (0.2 mi of CN-labelled track at Peebles); Fairlight by mileage. Still straight: Reston - Maryfield 28.5 mi.
- NEXT UPDATE (Brendan, 18 Oct 10:22): CP Maryfield - Reston trace (traces/saskatchewan/maryfield_reston.geojson): CP 103 Reston - Wolseley all on track.
- (18 Oct 10:23) CP 106d Deloraine - Lyleton: track was there; Lyleton point was 1 km off the end of the track (beyond the 600 m snap); moved onto it:
  all on track 36.7 vs 37.2. CP 106c Lauder - Deloraine: track exists by Boissevain (Lauder - Boissevain 38.1 by track vs 36.9 printed, Boissevain -
  Deloraine 20.8 vs 20.1) but Boissevain is unplaced, so the router takes the short way (28.5 vs 57). Needs a Boissevain point (asked Brendan).
- Lyleton (Brendan, 18 Oct 10:31): the OSM export stops at the wye outside town; the line ran on straight to 49.058625, -101.182417 (end of line):
  traces/saskatchewan/lyleton_end.geojson, Lyleton HAND there.
- Boissevain (Brendan, 18 Oct 10:35) 49.231058, -100.054508; trains back in and out from the west. CP 106c Lauder - Deloraine all on track 59.1 vs 57.0.
  All Saskatchewan/Manitoba straight estimates now cleared in the dry traces (next update).
- (18 Oct 18:05) Manitoba names file places/cgn_mb/cgn_mb_csv_eng.csv (Brendan); sk_lines _cgn reads it and Manitoba stations are now placed like
  Saskatchewan ones (no longer mileage-only). Dry traces: CN 190 only Rossburn Jct by mileage (was 14), CP 98a only Banting, CN 171 five.
  Next: complete Manitoba. CP Table 5 Fort William - Winnipeg not entered (scans have the whole table); Manitoba part Winnipeg - Ontario boundary.

## 19 Oct 2026: Manitoba CP tables
- sk_cp_t104 (Brandon - Lenore, M217/218 Tue/Fri) and sk_cp_t105 (Brandon - Miniota, M215/216 Tue/Fri, in and out of Rapid City from Gautier; Rapid City mile 35.3 is an estimate) entered; both dry-trace on track. Saved for the next build.
- sk_cp_t005e (Fort William - Winnipeg) entered, held in PENDING: needs Ontario track and names.
- Table 91 (Emerson - Winnipeg, Nos. 109/110) readings in hand, not yet entered.
- CREDIT for the next update: Paul Delamere, the Canadian Electric Railway Mapping Project and the Ontario Railway Map Collection (Brendan will use this work going forward). Add to the page credits.
- 18 Oct (later): Brendan's clearer scans saved in scans/cp1948_mb/. Entered: sk_cp_t096 (Winnipeg Beach - Gimli - Riverton, summer week), t097 (Winnipeg - East Selkirk - Molson - Great Falls),
  t099a (Winnipeg - Morris - La Riviere - Deloraine - Napinka, 121-124), t099c (Rosenfeld - Gretna M235/236), t099d (La Riviere - Windygates M249/250), t100 (Winnipeg - Arborg),
  t101 (Brandon - MacGregor - Portage via Varcoe), t102 (Brandon - Rapid City - Minnedosa). Table 92 MB rows replaced with all stations from Tables 93/94; 092b extended Binscarth - Russell - Inglis.
  t105 Rapid City now 35.8 (Table 102). sk_lines.canon folds accents (La Rivière). Table 93 adds nothing else (main line already in sk_cp_t005).
- Straight stretches for Brendan to trace: Russell - Inglis; Wood Bay - Purves and Snowflake - Mowbray (Windygates); Winnipeg - Birds Hill - Gonor, East Selkirk - Garson,
  St. Ouens - Molson - Lac du Bonnet - Great Falls (Table 97).
- Still to enter: Table 91 (Emerson - Winnipeg, 109/110), readings in hand.
- 18 Oct (evening): traces saved: russell_inglis, windygates_est (Brendan: speculative, hard to find), birdshill_beausejour. sk_cp_t097 noplace East Selkirk, Garson (names 1.6 km off trace).
  092b and 099d now all on track. Still straight: St. Ouens - Molson - Lac du Bonnet - Great Falls (Table 97).
- 18 Oct: molson_great_falls trace saved; sk_cp_t097 now all on track (84.6 mi drawn vs 80.3 printed). No straight stretches left in the new Manitoba CP tables.
- 18 Oct (late): NORTHERN PACIFIC added as a third prairie railway ('sknp', graph 'sk:np', pfx NP, colour as wa NP): sk_np_t014.csv (Table 14, May 18, 1947),
  Nos. 13/14 Manitoba Junction - Winnipeg, connections (No. 7/8 St. Paul, Duluth, Fargo) in notes. Track: traces/np/np_winnipeg.geojson (from Brendan's
  NP_Winnipeg.gpkg) + MB network track (0.55 km border connector at Emerson). NP_PROV keeps US names apart (Davidson MN). Dry trace all on track,
  267.6 mi drawn vs 256 printed (Manitoba Jct - Fertile 47.2 vs 44). Hand points: Manitoba Jct, Fertile, Crookston, Carthage Jct, Grand Forks (trace ends).
- GN Table 7 (Feb 8, 1948) scan saved scans/gn1948/gn_t007.png: Nos. 7/8 Winnipeg Limited St. Paul - Crookston - Noyes - Emerson - Winnipeg; 29/30 and
  131/132 US only. Asked Brendan where to start it. Emerson Jct - Winnipeg is the same (Midland Ry) line as NP: joint stations to merge.
- 18 Oct (later): GREAT NORTHERN added ('skgn', graph 'sk:gn', pfx GN, colour as wa GN). Track: traces/gn/gn_mn_nd.geojson cut from Brendan's
  Great_Northern.kmz (MN/ND, building outlines dropped; Elk River line cost 1.5 so Table 7 runs by Monticello). sk_gn_t007.csv (Feb 8, 1948: Nos. 7/8
  Winnipeg Limited, ST. PAUL - Winnipeg, Brendan: from St. Paul where it originates): all on track, 480.4 vs 457 printed. sk_gn_t009a.csv (307/308 Grand Forks -
  Gretna, No. 9/10 St. Paul in notes): on track to the border, last 0.5 mi into Gretna straight. GN Grand Forks point approximate (downtown) - ask.
  Hand points from named KMZ piece ends (St. Paul, Minneapolis, Alexandria, Fergus Falls, Barnesville, Warren). merge_stations: Winnipeg CN/NP/GN and
  NP/GN Emerson Jct - Morris - Portage Jct stations. Table 99 header confirmed (M235 Tue/Fri): GN 9a says the CP Gretna connection runs Mon/Thu - noted.
- 18 Oct: GN 7/8 rerouted Minneapolis - Elk River - St. Cloud (Brendan: crack trains ran by Elk River); Monticello line cost 1.5; Albertville/Monticello/Clearwater rows dropped. 483.2 mi drawn vs 457.
- 18 Oct: Grand Forks points from Brendan: NP 47.927156, -97.033178; GN 47.922247, -97.033647 (his '4 d 55' read as 47). Traces unchanged.
- 18 Oct (night): CN Manitoba tables from Brendan's Official Guide scans (scans/cn1948_mb/): entered t157 (Steep Rock spur in/out), t158, t159 (68/56/55; 32/31
  Saskatoon - Melfort stops added to t170), t161, t161a, t163, t167, t169, t183 (Hudson Bay Ry; M4 split at Wabowden, Mon-Wed layover), t184 (Somerset) +
  t184s (Sprague), t194, t195 (M229/230 only), t155w (M201/202 Winnipeg - Sprague). t155 (Port Arthur - Winnipeg, 33/34, M203-206) held in PENDING (Ontario +
  Minnesota CN line). Not entered: 156 (Ontario), 189 (Winnipeg - Fort Frances - Duluth, US), 162 (no times). Straight: Belleview - Virden (167),
  Ochre River - Rorketon (169). Doubts: M192 day sign (#, Mon/Thu), Cardinal mile 78.9 (15 min from Notre Dame de Lourdes 78.5).
- GWWD Railway added ('skww', own gwwd, colour #7a6a4f Claude's pick): sk_ww_t001 St. Boniface - Waugh, WINTER service entered (April), summer in notes. On track.
- Midland Railway of Manitoba: NP/GN track in MIDLAND box (border - Portage Jct, provisional) drawn as GN track (Brendan changed his mind: GN, not SP&S colour).
- 18 Oct (late night): GWWD switched to SUMMER (model week July 5: Brendan): down Tue/Thu/Sat 1.00p - 5.20p, up Mon/Wed/Fri 7.30a - 11.30a. Traces saved:
  ochre_river_rorketon (169 now on track), belleview_virden (+0.26 km join at Virden; 167 on track). MIDLAND (GN-drawn) box ends at Portage Junction 49.853;
  CN track into Union Station beyond. sk_cn_t189 (Fort Frances - Duluth, Nos. 20/19) transcribed, PENDING (Ontario/Minnesota track). Duluth in scope.
- 18 Oct (late night): SOO LINE: traces/soo/soo.kmz (Brendan) -> soo_mn_nd.geojson (Minneapolis - Glenwood - Ottertail - MP205 - Noyes; Minneapolis - Hankinson - Portal
  for the Mountaineer; Brendan's Soo Connector to the Milwaukee Road station) fed into the CP graph (drawn as CP). sk_cp_t091.csv (The Winnipeger 109/110,
  St. Paul - Winnipeg, scan cp1948_mb/t091.png): on track except St. Paul - Minneapolis (Milwaukee Road track: no trace yet, straight). 486.9 vs 464 printed.
  CP hand points: Minneapolis Milwaukee Road station (Brendan), St. Paul Union Station PROVISIONAL (= GN St Paul piece end), Glenwood, Thief River Falls, Noyes.
  Mountaineer US part: needs Soo timetable (St. Paul - Portal) - asked. Chicago (C&NW) extent - asked.
- 18 Oct (23:15): scans soo1947/soo_t002 (Table 2, Sept 7 1947), soo_t003 (Table 3, July 1947), cnw1948/t017*. sk_cp_t091 US stops now all from Soo Table 3.
  sk_cp_t108s.csv: the Mountaineer's Soo leg Minneapolis - Portal, times of Soo No. 3/4 (Sept table: summer Mountaineer times NOT in hand - eastbound doesn't
  connect: C&NW 404 lv Minneapolis 6.25a vs No. 4 ar 6.30a; North Portal 50 min off). On track 575 vs 551. sk_cnw_t017.csv (C&NW 403/404 Chicago - Minneapolis,
  Adams cut-off) PENDING: C&NW track + railway. place_for: US stations never match the map/names (Buffalo MN had matched Buffalo AB). Portal hand point (Soo piece end).
- 19 Oct: traces/milw/mpls_stpaul.geojson (Brendan): Milwaukee Road Minneapolis - St. Paul Union Station, drawn as owner milw (CP graph). St. Paul Union Station point = its end (cp and gn). 091 all on track 489.4. C&NW St. Paul - Chicago track still needed.
- 19 Oct: sk_cn_t200a via ('Regina','Regina Talmage wye',2.4): CN Talmage-line trains go north from Union Station round the wye west of North Regina (hand point -104.6435,50.4676, old GTP) and south across the CP main (no SE connector at the diamond: Brendan). Regina - Estlin now 19.2 drawn vs 18.8 printed (was 16.9).
- 19 Oct: kelowna_branch.kml Kelowna end replaced with Brendan's Kelowna Terminal Trace (station extant, 49.894133,-119.492851; trains enter from the east). Lumby Jct - Kelowna now 31.35 mi vs 31.3 printed (was 31.66). Old file kelowna_branch_v1.kml. Takes effect at next full build (nrwn_build -> mainline -> cps).
- 19 Oct: CN Table 172 columns 5-59 / 60-6: entered as Nos. 59 / 60 (Saskatoon - Prince Albert); 5 / 6 are Table 171 connections (Brendan).
- 19 Oct: SPLIT THROUGH TRAINS JOINED: sk_join.py (CHAINS: 29 joined trains, writes skj_<name>.csv, drops the columns from the section lines; sk_build
  SPECS = base + joined). Replaces the hand-made skx_cn_t192_65 (deleted). Left out: GN/CP 7-8 at Winnipeg, Mountaineer 13/14 at Moose Jaw (do with Soo leg),
  No. 61 Regina - Melville section (61/62 joined Winnipeg - Flin Flon). All joined trains on track.
- sk_lines: names-file matches now restricted to the station's province (Assiniboia SK had matched Assiniboia MB: Table 125 was 366 mi straight);
  ALIAS hudson bay jn -> hudson bay. Full dry run 137 lines: only straight left = skcp107b Kirkella - Welwyn 23.1 mi (pre-existing; the Tue/Sat 159/160
  by Kirkella - McAuley; McAuley unplaced: miles 83.6 entered vs 87.2 by Kirkella) and GN Gretna 0.5 mi.
- 19 Oct: traces/cnmn/cn_minnesota.geojson (Brendan): CN (DW&P) Duluth - Virginia - Cook - Ranier, Duluth terminal, Baudette - border (towards Middlebro). For sk_cn_t155 / t189 (still PENDING: Ontario track/names - Port Arthur - Rainy River, Fort Frances, and the two river crossings). Not yet fed to the CN graph.
- 19 Oct: sk_cn_t192d skipped: 61/62 Winnipeg section = through cars on CN No. 3 / No. 2 (Table 166, identical times; Brendan). skj_cn61 now Regina - Flin Flon (on track 439 vs 426).
- 19 Oct: C&NW RAILWAY ADDED ('skcnw', own cnw, pfx CNW, colour #5c6e1a olive, Claude's pick; graph sk:cnw = traces/cnw/cnw_mountaineer.geojson cut from
  Brendan's Chicago__Northwestern.kmz (Chicago - Kenosha - Racine - Milwaukee - Lake Shore Jct - Lindwerm - Adams cut-off - Necedah - Wyeville - Eau Claire -
  Hudson - Stillwater Jct - St. Paul; 3 short joins) + traces/milw). sk_cnw_t017 (403/404) out of PENDING; miles beyond Wyeville +12.5 (Table 17 prints
  Madison-route miles there); force St. Paul - Minneapolis (Milwaukee Road 12.3 vs 10.6). On track, 455.8 vs 419.2 (KMZ Chicago - Milwaukee 93 vs 85,
  Milwaukee - Wyeville 161 vs 154). Mountaineer still three lines (C&NW 403/404, Soo 108s, CP 108 + main line): through-join across railways not done.
- 19 Oct: C&NW points from Brendan: North Western Station Chicago 41.88269,-87.64029; Lake Front Depot Milwaukee 43.038944,-87.899722.
- 19 Oct: THE MOUNTAINEER ONE CP TRAIN (Brendan): sk_join chain cp13 (C&NW 403/404 + Soo 108s + CP 108 13M/14M + CP 005 legs 13/14), OPTS: drawn as CP
  (rail skcp108), notes give C&NW/Soo numbers. sk_join now handles multi-file lines (_pieces) and carries miles across files of one line. CP graph now
  includes traces/cnw (own cnw) and cp hand points Chicago/Milwaukee. skjcp13 Chicago - Medicine Hat on track, 1464 vs 1396. skcnw017 / skcp108s lines
  now empty (all their trains in the through train). KML of the C&NW routing sent: traces/cnw/mountaineer_cnw_routing.kml.
- 19 Oct: full local build OK (not published): 296 lines, page 12.9 MB. Mountaineer CP-13-SKJCP13 Chicago - Medicine Hat links next -> cpc CP-13 Medicine Hat - Vancouver (from Chicago, to Vancouver); 14 likewise. Removed NP/GN Cartier merge (GN 7/8 don't stop there).
- 19 Oct: ONTARIO (Paul Delamere's Ontario Railway Map Collection, Brendan's Lakehead_Routes.kmz, "first rank"): traces/ontario/lakehead_all.json (parsed);
  sk_lines: ontario() in ONT_BOX, owners by folder (ONT_OWN: Superior District / Kaministiquia / Keewatin = CP; O&RR, GTP, CGR, PAD&W = CN); fed to CN and CP
  graphs (main 1.0, sidings 1.6, other railway x2.5); ont_stations() for prov ON (first rank; ONT_ALIAS: CN Port Arthur = Prince Arthurs Landing, CP Port
  Arthur = Thunder Bay North - PROVISIONAL, asked). CN Minnesota traces in CN graph + Rainy River joins (Rainy River - Baudette; Duluth Jct - Ranier).
  PENDING emptied: sk_cp_t005e, sk_cn_t155, sk_cn_t189 now built; sk_cn_t156 (new, Port Arthur - Sioux Lookout). All on track.
- 19 Oct: lakehead_all.json re-parsed WITH descriptions; Ontario lines whose notes say abandoned before 1948 are skipped (found: GTP main line Westfort -
  Conmee, "abandoned after CN rationalization in 1924"; O&RR m7.5-10.9 removed 2000 = kept). Routes of 155/156 unchanged (did not use it).
  Local build: 300 lines, page 13.19 MB. TODO: no water for Lake Superior / Lake of the Woods / Rainy Lake / Lake Michigan (ask Brendan for a water file).
- 19 Oct: VERSION 59 PUBLISHED (300 lines, 13.19 MB). Brendan's Lakehead points: CN Port Arthur = Prince Arthur's Landing; CP Port Arthur 48.434547,-89.217683;
  CP Fort William = collection "Thunder Bay station" (timetable name kept); Dryden = collection point (HAND). CN Fort William = "Vickers Street branch line
  station": NOT in the collection - still the PAD&W "Fort William station" point (ask for coordinates). Page: Paul Delamere credited (CERMP + Ontario Railway
  Map Collection); sources sentence extended; new kinds x (C&NW) / j (GWWD) with legend/badges; views lakehead / midwest / chicago; fit() uses 4 corners.
  STILL TODO: water for Lake Superior / Lake of the Woods / Rainy Lake / Lake Michigan; attribution for the GN / Soo / C&NW / NP Midwest KMZs (ask).
- 19 Oct (after v59), FOR THE NEXT BUILD: CN Fort William point confirmed (Brendan). US track (GN/Soo/C&NW/NP KMZs) = Mississippi Rails (credit to add).
  Westside (CN 157/158) now HAND on the old St. James Street line (CNoR set; approximate, Portage Ave crossing): Grosse Isle trains leave Union Station south,
  west, then north up St. James St. (Brendan); 7.6 vs 6.9. GWWD St. Boniface terminal HAND (-97.0999, 49.8932). Missing (ask for scans): CN transcontinental
  Winnipeg - Sioux Lookout (Nos. 1-4 east of Winnipeg), CN Winnipeg - Beaconia - Pine Falls / Victoria Beach.
- 19 Oct: sk_ww_t001 now with the 16 intermediate stations of the GWWD 1974 timetable (scan cn1948_mb/gwwd_1974.jpg; Trans. Can. Hwy. omitted), times stretched evenly to the 1948 ends (down x1.33, up x1.23), miles scaled to 97.2. On track; Bruce and Sadlow by mileage (a Bruce elsewhere matched; Sadlow not in the names file).
- 20 Oct: CN Table 224 entered: sk_cn_t224 (Winnipeg - Beaconia - Grand Beach - Hillside Beach - Victoria Beach, 16 trains, days = those in the model week Mon July 5 - Sun July 11 1948; 67's natural sign read as Monday only - DOUBT) and sk_cn_t224p (M222/M221 Winnipeg - Pine Falls, ex Sun). ALIAS pine falls -> Powerview-Pine Falls. Both on track.

## 20 Oct 2026: CN Table 75 east of Winnipeg (not published)
- sk_cn_t075e.csv: Armstrong - Sioux Lookout - Redditt - Winnipeg, 16 trains (Nos. 1-4, M211-M216, 37/38, 551-554), days for July 5-11. Scans cn1948_mb/t075a.png, t075b.png.
- Dry trace on track, 412.5 traced vs 390.9 printed: a uniform ~5.5% excess, the UTM 10 scale error this far east (CP 005e shows the same). Ena by mileage.
- Nos. 1-4 link through Winnipeg to the 166W trips and on west (checked in a full build; page 13.30 MB).
- Not entered: Spl. Winnipeg-Redditt (Fridays in May/June/Sept only). Capreol-Armstrong: no track. Doubt: 552 sign read as z (Fri).

- Published as v60, 20 Oct 2026 ("Beaches, GWWD, Winnipeg-Armstrong").

## 20 Oct 2026: fixes (built, not published)
- CN Victoria Beach/Pine Falls: Pine Falls sub (Central Manitoba Rly in NRWN) treated as CN; birdshill_beausejour trace own=cp (x2.5 for CN). CN now leaves the main at -97.0647, 49.893 and crosses the CP Birds Hill line at the diamond; follows the modern dog-leg via -96.99 (Brendan to confirm).
- Names: CN 1-4 The Continental Limited (1/2 Montreal section, 3/4 Toronto section); CN 7/8 The Owl; CP 109/110 The Winnipeger; GN 1/2 Empire Builder, 3/4 Oriental Limited, 5/6 Cascadian, 7/8 Winnipeg Limited, 27/28 Fast Mail (St. Paul - Seattle).
- Published as v61, 20 Oct 2026 ("Train names, Victoria Beach routing").
- Next build: CN Holmfield - Deloraine trace (traces/saskatchewan/holmfield_deloraine.geojson, own cn; Brendan 20 Oct). skcn161a 95.3 traced / 95.9 printed.
- Next build: GN "St. Jean" entered as St. Jean Baptiste; CN/NP/GN St. Jean Baptiste and Ste. Agathe merged (merge_stations); CP Morris by mileage (on its own main line).
- Also merged CN with NP/GN at Morris, Letellier, Emerson Junction (Brendan, 20 Oct).
- Next build: Hudson Bay Jn. hand point by the wye (-102.39063, 52.86309; Brendan 20 Oct). Full dry trace: 141 on track, only the two known exceptions.
- Next build: CP Kirkella - McAuley trace (traces/saskatchewan/kirkella_mcauley.geojson, own cp). Still straight Manson - Welwyn 15.1 mi: McAuley point rejected (9.0 mi from Manson vs 5.1 printed); no track McAuley - Welwyn. Asked Brendan.
- Next build: GN Neche - Gretna over CP track (traces/gn/gn_neche_gretna.geojson own cp, extended straight 0.75 km north from the border to the CP station point; _us_graph honours own; GRETNA box draws CP); GN Gretna = CP station hand point; CP_GRETNA/GN_GRETNA merged. skgn009a 85.6/83.0 all on track.
- Next build: Noyes joint Soo/GN depot (-97.202881, 48.999178), CP_NOYES+GN_NOYES merged; CP Emerson depot hand point (-97.203364, 49.004692), separate; CN_EMERSON+GN_EMERSON merged (CN/GN station).
- Next build (20 Oct evening): CP Holmfield and CP Virden hand points; CN Holmfield, Hartney (t161a/t167) and CP Bienfait (t106b) by mileage; CN Virden hand point at the end of Brendan trace (approx.), the 0.26 km join to CP removed from belleview_virden. CP Carberry point withdrawn: 49 5 56 N lies ~85 km south of Carberry (broke skcp005); asked Brendan to re-check. Full dry: 140 on track + known 2.
- CP Carberry hand point corrected (-99.358826, 49.865718); skcp005 all on track. CN Virden stays at the trace end (Brendan OK). West Fort William stays two stations.
- S.S. Nenana (ARR river boat, Nenana - Marshall) estimated: nenana_1948_estimated.txt. Waiting for river course; question to Brendan on speeds and which week.
- Nenana: model week = sailing week, lv Nenana Tue 6 July (Brendan).
- S.S. Agulleit (NC Co., Marshall - St. Michael) estimate added to nenana_1948_estimated.txt; questions to Brendan on call order and distances.
- Tutshi: Brendan adds Tagish, Graham Inlet, Taku Landing (see tutshi_1948_estimated.txt); points / route questions to him.
- Tutshi milk run built into boats_build.py (next build): byt out Wed/Sun Carcross 12.30p - Tagish 2.15p - Rupert 7.20p - Taku Landing 8.45p - Ben-My-Chree 11.40p (125.8 mi lane); byr back Mon/Thu Ben-My-Chree 2.10a - Taku Landing 4.50a - Rupert 6.15a - Carcross 10.30a (105.1 mi, no Tagish). Estimated times.
- BRENDAN'S TO-DO (20 Oct): S.S. Keenora and M.S. Chicama II (Lake Winnipeg steamers) - schedules, ports, water.
- Keenora ad filed: keenora_1948_notes.txt (Mon noon Redwood Dock - Warrens Landing, 6-day cruise; Sunday Lockport excursions).
- Next build (21 Oct): CP Table 140 (sk_cp_t140.csv, M673/M674 Swift Current - Pennant - Wickett - Verlo, Tue; dropped from t132); Wickett - Fosterton 6.4 mi straight (no track; trace asked). CP Peebles hand point (-102.945918, 50.160378). CP 146-148 = NAR reprint; other gaps are unused numbers (Brendan). CN 162 Peebles - Handsworth: proposal sent.
- CN 162 entered (sk_cn_t162.csv), Tuesday freight with coach, GUESSED times (Brendan OK, noted in the train notes). No track: 21.8 mi straight; trace asked.
- Traces (21 Oct): traces/saskatchewan/verlo_gap.geojson (CP, from verlo_gap.gpkg) and peebles_handsworth.geojson (CN). skcp140 55.7/54.9 and skcn162 23.0/22.3, all on track.
- traffic_density.py -> traffic_density.gpkg (layer sections): trains/week per track section, per operator + track owner; rail only, trips wholly in the US left out. Built from the 22 Oct unpublished build. BCER Central Park / Burnaby Lake (pattern services) not counted.
- Published as v62, 23 Oct 2026 ("Manitoba stations, Peebles, Verlo, Tutshi").
- (23 Oct 2026) EASTERN WATER for the Ontario expansion (Brendan): places/east_water/eastern_lakes_and_ocean.gpkg (his simplified StatCan
  selection, EPSG:3347: Great Lakes, Lake of the Woods, Rainy Lake, larger Ontario lakes, the Atlantic side). water_east.py -> water_east.json
  (simplify 100 m), in make_page.py, make_site.py and basemap/build_tiles.py (WATER_FILES). Drawn only: not in water_extra.pkl, so no steamer
  lanes on it yet. Basemap border extent widened to 50 W, 38 N (Natural Earth cut copies regenerated). STATE.md stays public (Brendan).
- NEXT BASEMAP REBUILD (Brendan, 23 Oct 2026; do it the next time the water or projection changes, not before): speed up
  basemap/build_tiles.py. With the Atlantic in, the build takes about 25 min, nearly all spent carving open-ocean tiles out of the one huge
  Atlantic polygon (about 4,600 of 7,807 tiles lie east of 80 W, nearly all plain squares). In the tile loop, before intersecting, test
  whether a water part contains the tile box (shapely.prepare the parts once per level; parts[i].contains(bx)) and if so write the box as
  the tile's water. Expected build 5-10 min; output should match (compare tile counts and bytes). The Atlantic stays: Brendan expects to
  reach Newfoundland.
- ONTARIO AND QUEBEC SOURCES (Brendan, 23 Oct 2026): Paul Delamere's Ontario and Quebec collections are to be the track AND station source;
  apart from the timetables, no other sources (no NRWN Ontario/Quebec extract, no CGN names files) are planned. Only the Lakehead Routes KMZ is
  on hand so far (traces/ontario/lakehead_all.json; CP Superior District stops near Schreiber, about 87.3 W). The raw KMZs go to the private
  repo; the parsed pieces actually used go public (as with the Lakehead). Stations: use the collections' station points (the "Architecture"
  folders, as ont_stations() does at the Lakehead), with mileage placement where a station has no point.
- (23 Oct 2026) DELAMERE ONTARIO RAILWAY MAP COLLECTION received (private: traces/ontario/kmz_orm/Ontario_Railway_Map_Collection.kmz; parsed
  with tools/parse_kmz.py to traces/ontario/ontario_all.json, same format as lakehead_all.json, descriptions kept). 19,843 pieces: 13,204
  lines (about 30,000 km; CN 15,900 incl. GTR 10,100 and CNoR 4,700; CP 8,550; independents 3,600 incl. Algoma Central 1,580 and ONR
  1,290; American roads 2,080), 5,716 points of which 2,407 are stations (CN 1,265, CP 731). Extent 95.2 to 74.4 W, 42.0 to 51.3 N.
  Station notes often give the subdivision milepost ("Mile 146.2 of the Ignace subdivision"), station number and telegraph code: use
  the milepost for placement. Several towns have 1st/2nd/3rd stations: pick the one standing in 1948. Not found as station points:
  Toronto Union Station, Capreol, Port Arthur (Lakehead file has it), Winnipeg (out of area).
  Coverage check (main track, sidings left out, ends joined within 60 m), by railway: CP Fort William - Schreiber - White River - Chapleau
  - Sudbury - North Bay - Ottawa, Sudbury - Parry Sound - Toronto, Toronto - London - Windsor, Toronto - Owen Sound, Sudbury - Sault
  Ste. Marie, Kenora - Fort William all continuous; CP Toronto - Peterborough - Smiths Falls continuous with joins under 400 m. CN Lakehead
  - Nipigon - Longlac - Hornepayne - Foleyet, Armstrong - Nakina - Cochrane, Sioux Lookout - Armstrong, Capreol - Parry Sound - Toronto,
  North Bay - Huntsville - Toronto, Toronto - Kingston, Toronto - London - Sarnia, Hamilton - Niagara Falls continuous; ONR North Bay -
  Cochrane continuous. Breaks: CN at Capreol (338 m, 46.7104 -80.9253 / 46.7075 -80.9237) and at Brockville (56 m). 1948 ALIGNMENT:
  between Cardinal and Cornwall the file has both the pre-Seaway GTR main ("Former westbound main from Cornwall to Cardinal",
  "abandonment due to flooding by the St. Lawrence seaway opening in 1958") and today's line: route over the former, drop the latter
  (as KEEP_OLD / TRIM in wa_lines). 443 lines carry abandonment notes and 665 a year: filter post-1948 builds and pre-1948 abandonments
  by note, as with the Mississippi Rails KMZs. Quebec collection still to come. Coverage map: not kept (scratch).
- LATER (Brendan, 23 Oct 2026): Ontario interurbans still running in 1948, from Delamere's Canadian Electric Railway Mapping Project (the
  same collection the B.C. Electric KML came from). Not now; he will get to them.
- (23 Oct 2026) DELAMERE QUEBEC COLLECTION received (private: traces/quebec/kmz/Quebec.kmz; parsed to traces/quebec/quebec_all.json).
  The file calls itself "Quebec1.kmz" and is INCOMPLETE: 5,445 placemarks, 60 empty folders, among them CN Roberval subdivision main line,
  Matapedia and Gulf Railway main lines, Rouyn subdivision, Montreal Tunnel line, CP St. Maurice Valley and Drummondville subdivision main
  lines, St. Francis and Megantic main line (asked Brendan for a fuller save or a Quebec2). About 11,000 km of main track as received.
  STATIONS: the name is often in the DESCRIPTION, with a blank placemark name ("Gare Mont-Joli station"): read the label as name, else
  the first line of desc. About 1,030 station points (CN 601, CP 393); found for nearly every town (Levis, Riviere-du-Loup, Mont-Joli,
  Matapedia, Gaspe, Rimouski, Matane, Hull West, Lachute, Farnham, Lac-Megantic, Grand-Mere, St-Jerome); missing Roberval, Val-d'Or,
  Jonquiere (the empty folders). Only 7 give a milepost: intermediate stations by printed mileage. Track: Riviere-du-Loup - Mont-Joli - Matapedia - Gaspe
  continuous on CN (an earlier note that track stopped short of Matapedia was a wrong test position); CN Hervey - Chicoutimi about 68 km missing; several CP gaps around Montreal (Farnham, Joliette,
  St-Jerome) close only through other railways' pieces: recheck when the fuller file arrives.
- (23 Oct 2026) CHECK LATER (Brendan): CN Table 75 Valleyfield sections (on_cn_t075v.csv) are an interpretation (cars split/joined at Coteau,
  short Coteau - Valleyfield runs). Brendan agrees it makes sense; recheck against the Valleyfield timetables when he supplies them.

## Version 63 (23 October 2026): Ontario and Quebec, first pass (published to GitHub Pages)
- Timetables (Brendan's scans, private repo scans/on1948/01-19.png), transcribed by hand one table at a time: on_cp_t004 (Montreal - Fort William),
  on_cp_t058 / t058b / t058p (Toronto - Sudbury, Camp Borden, Port McNicoll boat trains), on_cp_t070 / t070b (Sudbury - Sault, Little Current mixed),
  on_cp_t075 (Creighton), on_cp_t707 (Toronto - Owen Sound boat trains, miles ESTIMATED 121), on_cn_t075a/v/b/t (Montreal - Ottawa, Valleyfield
  sections, Ottawa - North Bay - Capreol - Armstrong, Toronto - Capreol), on_cn_t038q/m/h/n/t (Quebec/Montreal - Hervey - Senneterre - Cochrane,
  Noranda), on_onr_t001 / t001c / t018m / t018s (ONR main line, Cochrane sections, Moosonee, Swastika - Noranda), on_acr_t001 / t001m (Algoma Central).
  Transcribed, NOT BUILT: on_soo_t070 / t070b (Soo Line, U.S.), on_dssa_t074 / t074c (DSS&A, U.S.), marine/ (Pointe au Baril, Muskoka Lakes, CP
  Keewatin / Assiniboia, S.S. Manitoba: waiting for port positions, marine/PORTS_NEEDED.md; Muskoka lakes water missing).
- Step on_build (on_build.py, helper on_lines.py): Delamere's collections are the track and the stations. on_lines switches ab_lines to a Lambert
  conic centred on Ontario for this step (UTM 10 overstates 8-18 % there); graphs per railway ('sk:oncp', 'sk:oncn', 'sk:onr', 'sk:acr'; own track
  1.0, sidings 1.6, other railways 2.5 drawn in their colour; other railways' sidings left out to keep the graphs small). Eastern time = -3 h (TZ 'E').
  New kinds h (Ontario Northland) and z (Algoma Central), colours Claude's picks; views nont, ontario, quebec. GTFS agencies ONR, ACR (and GWWD,
  missing since 18 Oct).
- Traced vs printed: CP 4 989.8 / 989.4; CN 75 east 858.4 / 852.7; ONR 476.9 / 486.8; ACR 294.4 / 296.0; all on track except straight estimates:
  CP Tottenham - Midhurst 30.5 mi (the CP line by Beeton not found as CP track), Ypres - Camp Borden 3.2, Worthington - Turbine 3.0; CN Hervey -
  Gouin 10.7, Quebec - Neuville 18.6 (CN Palais approach); ONR Larder Lake - Cheminis 8.7. Checks: ab.py vs V62 nothing moved; GTFS 1 problem (old).
- HAND POINTS BY CLAUDE (approximate, to confirm with Brendan): Toronto Union, Montreal Windsor and Central, Capreol, Timmins, Taschereau, Ypres,
  Camp Borden, CN Noranda-Rouyn (nearest CN line to the ONR station). Collection names aliased: Hervey -> Hervey Junction, Coteau -> Coteau Junction,
  Porquis -> Porquis Junction, Quebec -> Palais, Ottawa -> Ottawa Union, Port McNicoll -> Port McNicoll main.
- NOT YET: through running at the Lakehead (CP 1/2/3/4/7/8 and CN 1-4 end at Fort William / Armstrong here and start again on the Manitoba lines:
  link them in real_ends like the Saskatchewan pieces); the ACR days (printed Mon/Wed/Fri south of Hawk Jct but daily ex Sun north of it: asked).
- DONE in Version 64 (below). (Brendan, 23 Oct 2026 19:52): ONR track needs its own distinct colour. The ONR owns its track north of North Bay; south of North Bay
  its trains run over the CN (already drawn in CN colours, on_lines 'onr' graph CN at 1.2). The current --onr #1f5c3a is almost the same green as
  --cn #2f6b44, so ONR track reads as CN. Change --onr (light and dark) in page_template.html and the 'onr' colour in on_lines.RAILS; check the
  North Bay - Cochrane / Timmins / Moosonee / Swastika - Noranda track all draws in it and Toronto - North Bay stays CN. Colour: to pick with Brendan.

## Version 64 (23 October 2026, evening; published)
- ONR colour #febc11 (today's ONR yellow; Brendan), light and dark; ONR badge text dark. ONR own track North Bay - Cochrane / Timmins / Moosonee /
  Noranda draws yellow; Toronto - North Bay stays CN.
- traces/ontario/brendan/ontario_quebec_links.geojson (public; fed to the Ontario/Quebec graphs as own track of 'own', other railways at 2.5):
  Brendan's Hervey Junction gap, Camp Borden upper-station spur, Montreal Central Station wye (transcontinentals reach Central Station from the West
  Island, not the Mount Royal tunnel); straight connectors from the end of track to Gare Windsor (CP) and Gare Palais (CN); a 40 m CN tie at the
  Quebec junction (-71.2317, 46.8359) where two lines meet mid-piece.
- on_lines.despike(): drops single stray vertices (49 pieces; the ONR Noranda branch near Bear Lake jumped 2 mi north and back: 4.4 mi of false track,
  which made Larder Lake - Cheminis fail).
- Hand points (Brendan): Toronto = collection "2nd Toronto Union station"; Montreal CP = "Gare Windsor station", CN = "Gare Centrale station"; Quebec CN =
  "Gare Palais station"; Capreol 46.710925 -80.928981; Taschereau 48.662350 -78.680875 (he is not sure); Ypres 44.261342 -79.843000; Camp Borden lower
  44.269889 -79.891308, upper 44.286324 -79.886619 (on_build OVER places); CN Noranda 48.246808 -79.026961 (est). Aliases: Timmins = "Timmons station",
  Beaver Lake = "Bear Lake" (Brendan: probably the same; Beaver Lake ends up placed by mileage). Worthington and Turbine (CP 70, 70b) pinned to the Soo
  branch: the collection's points snap to the parallel Algoma Eastern line.
- No straight estimates left in Ontario/Quebec. Checks: check_gtfs 1 problem (old: CP-14-SKJCP13 at Minneapolis).
- TO DO (Brendan, 23 Oct 2026 21:08, small corrections for later; do not build ahead of him):
  * CN trains that do not call at Pembroke (Nos. 1 / 2) should run straight through on the through tracks at Pembroke Junction (on_cn_t075b).
  * Ottawa is one Union Station (one stop: done 24 Oct). CN trains back out of it; CP trains CAN run through but do not have to (Brendan, 24 Oct):
    route each by its table, a CP train backing out where its route comes and goes on the same side. Check the CN routes in and out.
  * Some "janky" uses of junctions in the Ontario/Quebec routings (Brendan has more; not now, keep on the list).
  * Table 116 (Longlac - Fort William, Nos. 79 / 80): the Toronto section may be a connection with Nos. 3 / 4 at Longlac rather than through cars
    (Brendan, not certain). Entered with from/to Toronto and the doubt in the notes; real_ends does not link them yet.
- (23 Oct 2026) CN Table 108 (Cochrane - Kapuskasing - Hearst - Nakina: Nos. 11 / 12, mixed M421 / M422) and Table 116 (Longlac - Port Arthur - Fort William:
  Nos. 79 / 80) transcribed (on_cn_t108, on_cn_t116); The Northland's Kapuskasing section Nos. 149 / 150 as ONR over the CN (on_onr_t108; ONR graph box
  widened west to 82.6 W). Port Arthur placed by mileage (the CN Port Arthur point does not fit the printed miles), sharing the CN_PORT_ARTHUR stop.
- (23 Oct 2026 21:46) FIXED: CN Nos. 1 / 2 (Montreal transcontinentals) ran North Bay - Capreol over the CP (Field had no point of its own; the cheapest
  route went by Sudbury). Field pinned on the CN line (Brendan: about -80.0243, 46.5235; on_lines HAND). Now North Bay - Capreol 83.7 mi traced
  (printed 83.4), all CN track.
- TO DO WHEN THE NEXT INTERURBAN IS ADDED (Brendan, 23 Oct 2026 21:57; REMIND HIM when he brings a new interurban, e.g. the Ontario lines from
  Delamere's electric railway file):
  * The B.C. Electric's line-by-line track colours (Central Park, Burnaby Lake, Lulu Island, Marpole - New Westminster: LINE_COLOR / station rings in
    page_template.html) are dated: all BCER track one colour.
  * All interurban track (every company) drawn in the same style as the Chilliwack line; lines and companies told apart by the CAR colour, not the track.
  * He is not satisfied with the interurban train icon: revisit later (not part of the above).
- (24 Oct 2026) Ottawa: one Union Station for CP and CN (Brendan: every train to Ottawa uses Union Station unless the table says otherwise). CP Table 4's
  "Ottawa" now shares stop OTTAWA_UNION (on_lines SHARED); Ottawa (Bank Street) stays separate (CN mixed M205 / M206). The routing part (CN backing out;
  CP may run through or back out) is still on the to-do list.
- (24 Oct 2026) FIXED: CN Table 161a Holmfield - Deloraine on Brendan's trace (it had run by Killarney). Two causes: (1) build.py did not count files a
  script finds by a pattern (glob of traces/<folder>/*.geojson) as inputs, so new traces never made sk_build (or on_build) stale; build.py now adds them
  (literal os.path.join(HERE, ..., '*...') and glob.glob('...*') patterns found in the scripts, plus steps.json "input_globs" for patterns built from
  variables: sk_build traces/np, traces/gn). (2) The trace's west end stopped 0.6 km short of the track through Deloraine and tied to nothing: a link
  north added in the same file, and the trace costs 0.7 so it beats the Killarney line. 99.6 mi traced, 95.9 printed. Only skcn161a moved (the CP lines
  through Deloraine shift by about 7 m where the link meets their track).

## Version 65 (24 October 2026): CP Tables 18, 19, 19A, 22 (Montreal - New York; Eastern Townships)
- Scans (private repo scans/cp1948_qc/): t018, t019, t019a, t020_022. Brendan asked for Tables 16-22 "all the same page". Tables 16, 16A and 17 are for a
  future Atlantic Canada build; Table 21 is a gap in the numbering (Brendan, 24 Oct 2026). Table 20 (Eastray - Kingsbury) is freight only. Transcribed by Claude.
- Table 18 (Montreal - New York). New railways in on_lines.RAILS: 'onnyc' (kind t, New York Central, own 'nyc', dark grey #3d3d3d / dark theme
  #a8a8a8, Brendan) and 'ondh' (kind f, Delaware & Hudson, own 'dh', #0f6fa8 / #6fb3e0, Claude's pick). GTFS agencies NYC and DH.
  * on_nyc_t018.csv: Windsor Station - Westmount - Montreal West over the CP, then at Adirondack Junction onto the St. Lawrence & Adirondack (owner()
    gives 'nyc' for the Quebec collection's American Railroads / New York Central folders; drawn dark grey) to the end of its trace at the border
    (-74.2423085, 44.9921679). 55.1 mi traced. No train numbers printed (trip ids NYC-ONNYC018-NYCn). UTICA LEFT OUT (Brendan, 24 Oct 2026).
  * on_dh_t018.csv: the same CP start, then the CP by Adirondack Junction and Delson to the end of CP track at (-73.3727996, 45.0103103) (Brendan).
    41.8 mi traced; all CP track (drawn CP).
  * Border times are NOT printed: estimated by mileage between Montreal West and Troy / Albany, marked '~' in the CSV (new: ab_lines reads '~' as an
    estimated time, timepoint 0, shown "est." on the page for kinds t and f too).
  * Full runs kept, not built: on_nycfull_t018.csv, on_dhfull_t018.csv (Troy, Albany, New York). "We will extend the Montreal - New York trains over the
    border at a future date" (Brendan).
  * Rutland trains (Montreal CENTRAL Station - New York, 387 mi, 2 each way, no numbers or intermediate times): on_rut_t018.csv, NOT BUILT. Asked
    Brendan: the Rutland ran over the CN from Central Station (to Rouses Point); leave it until the CN timetables, which detail it (24 Oct 2026).
  * D&H No. 37 entered with its times effective June 6 (until June 5: New York 9.00 a.m., Montreal 7.10 p.m.; in the note).
  * Montreal stops shared with the CP (SHARED: CP_MONTREAL_WINDSOR, CP_WESTMOUNT, CP_MONTREAL_WEST). Montreal West is placed by mileage, as in CP Table 4:
    the collection's "Montreal Ouest" point snaps to a dead-end siding and made Table 4 run out and back.
  * The 'nyc' and 'dh' graphs are boxed to the Montreal - border area and take CP sidings (the CP yard track at Montreal West is what joins the main
    line to the Adirondack line in the collection).
- Eastern Townships (CP): on_cp_t019m (Montreal - Farnham - Foster: Tables 19/19A print Montreal and Foster only, Farnham times from Table 22; No. 40
  runs daily except Saturday: Table 19 says ex Sat & Sun, 19A adds Sunday), on_cp_t019 (Foster - Waterloo - Drummondville; M253 Wickham 7.18 -
  Tourvilles f7.22 as printed, probably a misprint), on_cp_t019a (Foster - Knowlton - Sutton), on_cp_t022 (Farnham - St. Hyacinthe - St. Guillaume),
  on_cp_t022s (Farnham - Bedford - Stanbridge; the northbound mixed trains take an hour Stanbridge - Bedford, as printed).
  Aliases: Clearys -> Cleary, Tourvilles -> Tourville, Sutton -> "Sutton Flats", St. Guillaume -> St. Guillaume Junction, Stanbridge -> "Stanbridge
  Union" was wrong (a Central Vermont station): Stanbridge is the end of the 2.78 mi "Lake Champlain and St. Lawrence Junction Railway" Stanbridge
  junction segment (Brendan, 24 Oct 2026; on_build OVER places). Claude's straight tie removed. 13.8 mi traced, 13.8 printed.
- Checks: all new lines on track; no existing line moved (viz_data compared); check_gtfs 1 problem (old).
- TO DO (Brendan, 23 Oct): recheck the Valleyfield sections (CN Table 75, on_cn_t075v) when he supplies the Valleyfield timetables.

## Version 66 (24 October 2026): CP Tables 23, 24, 26 (Montreal - Sherbrooke, Montreal - Boston)
- Scans (private repo scans/cp1948_qc/): t023, t024 (printed sideways), t026_signs (Table 26 and the page's signs).
- on_cp_t023 (Table 23: Montreal - Farnham - Foster - Magog - Sherbrooke; Nos. 42, 40, 204, 202 / 41, 39, 215, 203, 205). REPLACES on_cp_t019m (deleted):
  Table 23 prints these trains in full. Its days differ from Table 19's: Nos. 42, 202, 39 daily here (Table 19 gives them only on the days they connect for
  Drummondville). No. 41's column sits half a row low on the curved page; read against No. 213's rows. Sherbrooke - Megantic is Table 10 (not in hand).
- on_cp_t024 (Table 24 Montreal - Boston, map part): Nos. 210 / 209 The Red Wing, 212 / 211 The Alouette, 214 / 213 Montreal - Newport, Vt., over the
  Table 23 stations to Farnham, then Brookport - Brigham - Cowansville - West Brome - Enlaugra - Sutton - Abercorn to the end of CP track at the border
  (-72.6637808, 45.0152297; Richford, Vt. next). Border times estimated by mileage ('~'). 209 Sutton 5.33 - West Brome 5.40 (7.7 mi in 7 min) as printed.
  NOT ON THE MAP: Glenton and Highwater, Que. (the CP dips through Richford, Vt. and back into Quebec before North Troy); join them when the U.S. track comes.
  Full run with the Boston & Maine connections: on_cpfull_t024.csv; mixed M770 / M769 Newport - Woodsville: on_cpfull_t024m.csv (not built).
- Table 26 Barre and Chelsea R.R. (Woodsville - Wells River - Montpelier): on_bch_t026.csv, not built (U.S.). Tables 16, 16A, 17: Atlantic build; 21: a gap.
- Aliases: South Stukely -> "Stukely South", St. Johns -> "St Jean sur Richelieu", Iberville -> "Iberville Junction". Eastray, Mount Orford, Petit lac
  Magog, Sweetsburg and the stations Montreal West - Ste. Brigide other than Delson, St. Johns, Iberville, Versailles are placed by mileage.
- Page fix: a main-line train's panel showed mile 0 at a shared station whose own mile is 0 on another line (Farnham on Table 22); the origin override is
  now for local lines only.
- Checks: no existing line moved (bar the deleted oncp019m); check_gtfs 1 problem (old).

## Version 67 (24 October 2026): CP page 13 (Tables 33, 35-39); train names
- Scans (private repo scans/cp1948_qc/): t033 (Montreal - Trois Rivieres - Quebec), t035_039.
- TRAIN NAMES (Brendan: "make sure to capture train names"): on_build now passes `name=` from the CSV #train lines to the trips (the CN and ONR CSVs
  already had them but on_build dropped them). Added: The Dominion (CP 4, 58), The Red Wing / The Alouette (CP 24), Frontenac (Pool 354 / 353) and
  Viger (Pool 356 / 355) (CP 33, printed down the columns); The Continental Limited and The Northland now show too.
- on_cp_t033 (Windsor Station trains: Pool 358, 356 Viger, 362, 354 Frontenac, CP 350 / Pool 353 Frontenac, CP 351, Pool 355 Viger, Pool 357) and
  on_cp_t033v (Place Viger trains: 352 / 349 Quebec; Sunday 378 / 375 to and from Lanoraie for St. Gabriel). Route Windsor - Montreal West - Park Avenue
  - Bordeaux - St. Martin Jct. - Terrebonne - Lanoraie - Berthier - Trois Rivieres - Quebec (Palais), shared stop CN_QUEBEC_PALAIS. Place Viger has no
  printed mileage: set to the traced distance (Park Avenue 6.2 mi). Pool trains noted "Pool train (CP - CN joint service)"; sleepers and the Montreal -
  Edmundston through car (Pool 356 - CN 68 / CN 67 - Pool 357) in the notes.
- NOT BUILT (Brendan, 24 Oct 2026): the CN trains of Table 33 (60, 4, 2 / 3, 59, 1: Central Station - Charny - Levis, ferry to Quebec), with the CN
  timetables: on_cnpool_t033.csv. Ferry Levis Station - Quebec wharf 46.81183142623051, -71.20161491263052 (marine/PORTS_NEEDED.md). Tables 38 (Quebec
  - Murray Bay - La Malbaie) and 39 (Quebec - Lac Edouard - Chicoutimi), "via Can. Nat. Rys.": on_cnvia_t038.csv, on_cnvia_t039.csv, with the CN tables.
- on_cp_t035 (Lanoraie - Joliette - St. Gabriel), on_cp_t036 (Trois Rivieres - Shawinigan Falls - Grand'Mere; No. 380 Trois Rivieres printed 7.30,
  before Les Forges 7.32: entered 7.50), on_cp_t037 (Trois Rivieres - Grandes Piles mixed; Garneau = the collection's CN "Garneau Junction" point).
- Hand points (Claude, to confirm): Montreal Park Avenue (-73.6240, 45.5307), approximate (no collection point; by mileage the two Montreal lines put it
  in two places); Lanoraie on the main line (-73.315943, 45.992274) beside the collection's station (its other "Lanoraie" is the old village end of the
  abandoned branch). CLAUDE'S TIE (to confirm): the Joliette branch ("Current") ends 480 m north of the main line at Lanoraie and joins it only by the
  abandoned line; a straight tie added to ontario_quebec_links.geojson. Aliases: Place Viger, De Sales -> St. Francois de Sales, Berthier ->
  Berthierville (the table brackets Berthier 62.5 / Berthierville 64.6 with a bus), Quebec -> Palais, Grand'Mere, Grandes Piles, Les Gres, La Gabelle.
  Trois Rivieres is placed by mileage on the Montreal - Quebec lines (its point snaps to a stub; Tables 36 / 37 start at the point).
- Garneau: CN Table 38's "Garneau" (oncn038q, -72.3848, 46.6715) and the collection's CN "Garneau Junction" (-72.6463, 46.6362, used for CP Table
  37) need not be the same place (Brendan, 24 Oct 2026; he has not checked the map). Left as is.
- DONE in Version 68 (Brendan, 24 Oct 2026): the Windsor Station - Quebec trains take the other side of the wye near Park Avenue (see below).
- Checks: only trip names changed on existing lines; check_gtfs 1 problem (old).

## Version 68 (24 October 2026): CP Table 42 (the Laurentians: St. Jerome - Ste. Agathe - Labelle - Mont-Laurier; St. Lin)
- Scans (private repo scans/cp1948_qc/): t042 (page 14, outbound), t042_up (page 15, inbound).
- on_cp_t042 (Place Viger trains, miles as printed from Place Viger: 439, 441 (from Park Avenue), 445, 457, 465, 463 / 464, 466, 452, 456),
  on_cp_t042w (Windsor Station trains: 453, 447, 451, 449, 455 / 448, 454, the Sunday "SPL." from Mont Rolland, 462, 458, 460; Table 42 prints no
  Windsor - Park Avenue miles: Table 33's 11.8, Place Viger miles + 5.7 beyond), on_cp_t042s (Place Viger - Ste. Therese - St. Lin: 471, 473, 469 /
  470, 472). Seasonal trains on their July days (441 Sat + Sun; 453 daily June 27 - Aug 29; 451, 449, 448, SPL, 458 in season), the printed dates and
  the parlour cars (453 to Labelle, 449 to Mont Laurier, 454 / 458 from Labelle, 460 from Mont Laurier) in the notes.
- NOT BUILT: the Montreal - Ste. Therese part of Table 44 trains (421, 427, 423 / 422, 428, 424): on_cpx_t042.csv, to join to Table 44.
- Table 42 gives Place Viger - Park Avenue as 6.1 mi: on_cp_t033v's Place Viger now at Park Avenue less 6.1 (was the traced 5.6).
- PARK AVENUE WYE (Brendan): ontario_quebec_links.geojson "Park Avenue wye, west leg" (the collection's "Outremont yard" piece from the Montreal West
  line round to the Park Avenue line), marked "replaces": on_lines._graph leaves out collection pieces with the same ends as a link that replaces them
  (two coincident yard pieces had kept the leg tied only to the yard, so the routes had gone to Mile End and reversed). Windsor Station trains (Tables 33,
  42) now run Montreal West - wye - Park Avenue - Bordeaux; on_cp_t033 1.7 km shorter. Links may also carry "cost" (a factor for their own railway).
- STILL JANKY (for Brendan's junction list): at Montreal West the Windsor trains for Park Avenue run a few hundred metres south onto the Adirondack line
  and back north (the collection has no north-facing curve there).
- Checks: only oncp033 / oncp033v moved; check_gtfs 1 problem (old).

## Version 69 (25 October 2026): CP Tables 43, 44, 44A, 45, 45A, 46, 47, 48 (Montreal - Ottawa and the Ottawa district)
- Scans (private repo scans/cp1948_qc/): t043_down, t043_up, t043_signs, t044, t044a, t045_046, t047, t048. "Wd. Stn." = Windsor Station (Brendan).
- MONTREAL WEST WYE, EAST LEG (Brendan, 24 Oct 2026): the curve by which trains between Windsor Station and Park Avenue leave the main line east of
  Montreal West (the collection has it only inside a long "Current" siding piece): ontario_quebec_links.geojson "Montreal West wye, east leg" (cost
  1.5 so the Adirondack / Delson trains keep the main line through Montreal West). Windsor - Park Avenue trains (33, 42w, 44w) no longer run out and
  back on the Adirondack line. Tables 23, 24 and 4 moved slightly (they had used the yard track; now the main line).
- on_cp_t043 (Short Line, Montreal - Vaudreuil - Rigaud - Vankleek Hill - Ottawa: through 503 / 502, 505 / 504, 507 / 506 and the Montreal suburban trains
  to Vaudreuil / Rigaud, up miles printed from Ottawa). Seasonal A / B marks are about Monday May 24 only (ignored for July).
- on_cp_t004 (transcontinentals 1, 7, 9 / 2, 8, 10): Table 43 and Table 48 intermediate stops added (Pointe Claire, St. Annes, Vaudreuil, Rigaud,
  St. Eugene, Vankleek Hill, Ottawa West, Westboro, Almonte, Arnprior, Cobden; Carleton Place and Pembroke Ar / Lv). The Ottawa - Chalk River locals
  (551, 557, 555 / 556, 558, 550) MOVED to on_cp_t048 with all their stops.
- on_cp_t044 (Place Viger trains 423 / 422) and on_cp_t044w (Windsor Station trains 421, 427 / 428, 424): Montreal - Park Avenue - Ste. Therese -
  Lachute - Montebello - Hull - Ottawa, with their Table 42 stops; on_cpx_t042.csv deleted (now built).
- on_cp_t044a (No. 29 / 30 Ottawa - Bedell - Prescott, the Ogdensburg ferry not built), on_cp_t044p (pool trains 23, 33 / 34, 24 Ottawa - Kemptville -
  Smiths Falls for Toronto, and the Bedell - Smiths Falls connection), on_cp_t045 (Ottawa - Hull - Shawville - Waltham), on_cp_t045a (Renfrew -
  Eganville mixed), on_cp_t046 (Ottawa - Wakefield - Maniwaki), on_cp_t047 (Ottawa - Carleton Place - Smiths Falls - Brockville: pool 559 / 560, 563 /
  562, mixed M561 / M564), on_cp_t048 (the Chalk River locals).
- Hand point (Claude, to confirm): CP Brockville at the end of the Brockville and Ottawa main line (-75.6904, 44.5934); the collection has no CP
  Brockville station (it had placed it at the CN station, leaving a 5.4 mi straight line).
- Checks: all on track; check_gtfs 1 problem (old).
- FOR THE NEXT UPDATE (Brendan, 25 Oct 2026; DONE in Version 73 for Brockville):
  * Brockville: CP trains of this era ran on from the end of the CP line down the CN track to Brockville Union Station (CN and CP), 44°35'31.98"N
    75°41'34.23"W = (-75.692842, 44.591217). Replace Claude's hand point (cp, brockville) with this, let the CP graph use the CN track there (as
    CP), and share one stop with CN Brockville (on_lines SHARED).
  * TO DO: the Prescott - Ogdensburg ferry (connection for Table 44A No. 29 / 30 at Prescott; also noted in marine/PORTS_NEEDED.md).

## Version 70 (25 October 2026): CP Tables 8 (Quebec Central) and 10 (the Quebec part of Montreal - Saint John); Dorion
- Scans (private repo scans/cp1948_qc/): t008, t008_signs, t010, t010_signs (both printed sideways).
- QUEBEC CENTRAL (Brendan, 25 Oct 2026): a CP property, drawn and run as CP (it is the collection's "Tring subdivisin", already owner cp). Trains use CP
  track where there is any and the CN where they must (Quebec - Scotts Jct. runs CN across the Quebec Bridge by Charny; Levis' first 4 mi CN).
  on_cp_t008 (Nos. 6 / 1: Quebec Palais - Scotts Jct. - Vallee Jct. - Tring Jct. - Thetford Mines - East Angus - Sherbrooke - North Hatley - Beebe Jct. -
  border, for Newport, Vt. and the Red Wing to Boston; border at the end of the Massawippi Valley line, times '~' by mileage to Newport);
  on_cp_t008l (Nos. 2 / 5 Levis - Sherbrooke); on_cp_t008f (Vallee Jct. - St. Georges - Lac Frontiere, unnumbered mixed); on_cp_t008m (Tring Jct. -
  Megantic, unnumbered mixed). Buses (Beebe Jct. - Rock Island shuttle, Sherbrooke - Newport buses) not entered. Ste. Marie by mileage (no CP point).
- on_cp_t010 (Table 10 west of the border: Sherbrooke - Cookshire - Scotstown - Megantic - Boundary, Que.): 40, 204, 42, M256 / 39, 41, M257 (the mixed
  trains lay over at Megantic: separate runs each side). Times west of Vanceboro taken as Eastern (the A.T. dittos are a misprint there; Table 8 prints
  "Megantic E.T."). Border-side times for 39, 41, 40, 42 estimated Holeb - Megantic. on_cp_t010 builds after Table 23 so Table 23's 39 - 42 keep their
  trip ids (on_build LATE).
- Hand point (Claude, to confirm): Boundary, Que. at the middle of the collection's "Boundry siding" (-70.7015, 45.5446).
- TO DO LATER (Brendan: ignore the routing outside Quebec for now): Table 10 east of Boundary (Maine: Jackman, Greenville, Brownville Jct., Vanceboro;
  New Brunswick: McAdam, Fredericton, Saint John, St. Andrews, St. Stephen, Woodstock; the CN Halifax - Truro - Moncton - Saint John trains and the
  P.E.I. ferry), the Bangor & Aroostook connection, Table 8 south of the border (Newport - Wells River - Boston / New York over the B&M and the New
  Haven), the Quebec - Levis ferry (QC Nos. 2 / 5), the Beebe Jct. - Rock Island bus.
- DORION (Brendan, 25 Oct 2026): CP "Vaudreuil (Dorion)" of 1948 is the collection's "Dorion" station (-74.0084965, 45.3865095); the collection's
  "Vaudreuil" is the modern commuter station. Hand point added; Table 43's mileage placed it within 100 m of that point (23.7 mi checks); Table 4 had
  used the modern station (Westmount - Vaudreuil traced 24.0 vs printed 21.7): now fixed.
- Checks: check_gtfs 1 problem (old); only oncp004 / oncp043 (Dorion) moved, and segment colouring on oncp033 / ondh018.
- TO DO (Brendan, 25 Oct 2026, reminder): fix the trains that stop at "expansion joints": trains pausing mid-run where nothing is printed, at joins
  between track pieces. Find where (likely the joins / ties between collection pieces or links, or a route point that doubles back) and make them run through.
- TO DO WHEN THE CN LEVIS TRAINS ARE BUILT (Brendan, 25 Oct 2026): one Levis station for CN and CP, and it is the CN station (the collection's CN
  "Levis", -71.18712, 46.81032; the Quebec Central Nos. 2 / 5 already start there). Share the stop: on_lines SHARED ('oncp', 'levis') and ('oncn', 'levis')
  -> the CN Levis gid.

## Version 71 (25 October 2026): Quebec's independent railways (Official Guide, 1948)
- Scans (private repo scans/og1948_qc/): canada_gulf_terminal, temiscouata, roberval_saguenay (the railway name is cut off in the scan: "Roberval and
  Saguenay Railway", Brendan), alma_jonquiere. Source: Official Guide of the Railways (Timetable World).
- Four new railways, each its own kind, colour (Claude's picks) and GTFS agency: Temiscouata (T, ontem, #9c2f6b), Canada & Gulf Terminal (G, oncgt,
  #5a5ea8), Roberval & Saguenay (R, onrs, #1b7f5c), Alma & Jonquiere (J, onaj, #4a6d8c). Upper-case kind letters (the lower-case ones are used up).
  on_lines.owner(): Temiscouata Railway (filed under CN in the collection; independent until 1949) -> 'tem'; Matapedia and Gulf (the C&GT) -> 'cgt';
  Roberval and Saguenay -> 'rs', its Alma and Jonquiere folder -> 'aj'.
- on_tem_t001: Riviere du Loup - Cabano - Notre Dame du Lac - Ste. Rose (Degelis) - New Brunswick line, Nos. 1 / 2 (mixed), ATLANTIC time (new TZ 'A',
  four hours ahead of Pacific; on_build OVER shift). Border times (~) by mileage Ste. Rose - St. Jacques. NOT BUILT (New Brunswick): St. Jacques,
  Edmundston (CP connection), the mixed 3 / 4 Edmundston - Connors. Riviere du Loup shares the CN stop id (CN_RIVIERE_DU_LOUP).
- on_cgt_t001: Mont Joli - Metis Beach - Matane, two each way ex Sun (unnumbered). Mont Joli shares CN_MONT_JOLI. CLAUDE'S TIE: a 25 m link where the C&GT
  meets the CN main east of Mont Joli (mid-piece, so the collection did not join them).
- on_rs_t001: No. 2 mixed Arvida - Bagotville only (one train, read up). CLAUDE'S TIE at the Port Alfred yard - main line meeting (mid-piece). Port Alfred -
  Ruisseau Rouge forced: the collection's line climbs by a hairpin, 7.7 mi of track for 6.0 printed. Hand point (Claude, approximate): Arvida by the R&S
  roundhouse (-71.1656, 48.4259); no station point.
- on_aj_t001: Isle Maligne - St. Joseph d'Alma - St. Bruno - Saguenay Power, M1 / M2 ex Sun. Hand point (Claude, approximate): Saguenay Power at the south
  end of the A&J main line by the CN (Hebertville Jct., -71.6365, 48.4483).
- Checks: all on track; nothing else moved; check_gtfs 1 problem (old).

## Version 72 (25 October 2026): CP Tables 49, 50 (Montreal / Ottawa - Toronto, Toronto - Windsor)
- Scans (private repo scans/cp1948_qc/): t049a, t049b, t049_signs, t050a, t050b.
- Brendan (25 Oct 2026): the pool trains at CN stations (Note A: 5, 17, 9, 109 / 16, 14, 10, from Central Station) wait for the CN tables
  (on_cnpool_t049.csv); build Pool 15 / 6 now; build west of Toronto to Windsor, Ont. (Detroit and the NYC to Chicago kept in notes).
- on_cpcn_t049: Pool 15 (The Canadian) / 6 (Royal York), Windsor Station - Westmount - Montreal West - CP to Dorval - CN main - Toronto. New rail
  'oncpcn' (kind p, drawn CP / CN by the track; own graph 'cpcn': CP and CN at 1.0, the Quebec "Mainline and sidings" folder counted as main line;
  CN stop ids). No miles printed: CN main-line miles measured along the collection (Windsor Station - Toronto 333.2). Claude's ties: Dorval CP - CN
  connection (11 m), Coteau main-line tie (the Quebec and Ontario collections' CN main line pieces end 5 m apart, unjoined: the CN Montreal - Cornwall
  route had gone by Ottawa). Hand point CN Cornwall on the main line.
- on_cp_t050 (Lake Ontario Shore Line, printed miles): Pool 21 Chicago Express / 22 The Overseas (Note A: CP stations; they run Smiths Falls - Tichborne -
  Belleville - Agincourt - Leaside, not the CN), 29 / 30 and 35 / 36 (Montreal - Glen Tay / Perth part; Table 51 beyond not in hand), 597 / 598 (Sun,
  Montreal - Smiths Falls), M85 / M86 (Smiths Falls - Tichborne - Trenton mixed; Kingston connections not entered). on_cp_t050o: Pool 23 / 24 Ottawa -
  Bedell - Smiths Falls - Tichborne - Toronto (daily except Saturday). Rosedale and Don placed by mileage (the collection's points are Toronto's).
- on_cp_t044p: the "Bedell - Smiths Falls connection" columns removed: they were the Montreal trains 29 / 30 of Table 50.
- on_cp_t049w: Toronto - Parkdale - West Toronto - Guelph Jct. - Galt - Woodstock - London - Chatham - Windsor (no miles printed: measured along the CP
  track, 227.9): 19 The Canadian, 37 Royal York, 21 Chicago Express, 635 The Michigan (daily ex Sat), 629, 631 / 20, 38, 22, 634, 630, 632. Detroit and
  the NYC connections (Chicago, Central time) in the notes; from / to Montreal and Chicago set.
- NOT BUILT: on_cnpool_t049.csv (CN-station pool trains), on_cpx_t050.csv (Pool 33 / 34 via Peterboro; 35 / 36 Table 51 parts). TO DO: Table 51 (Glen
  Tay - Havelock - Peterboro - Toronto), Table 55 (Kingston - Tichborne), Table 56 (Toronto - Hamilton), Detroit - Chicago (U.S.).
- Checks: all on track; only oncp044p moved (the removed columns); check_gtfs 1 problem (old). P15 Belleville - Port Hope 49 mi in 43 min (as printed).

## Version 73 (25 October 2026): Brockville Union Station, CP approach to Toronto Union from the east, CP Leaside
- Brockville Union Station (CN and CP; Brendan): hand points (cp / cn, brockville) at (-75.692842, 44.591217); shared stop BROCKVILLE_UNION for CP Table 47,
  Pool 15 / 6 and (later) the CN. CP trains run on from the end of the CP line down the CN track (drawn CN). Claude's earlier CP Brockville point removed.
- Toronto Union from the east (Brendan): CP trains take the CP connector east of the station (the collection's "Leaside to Union" line, Campbellford Lake
  Ontario and Western, which stops 200 m short of the station point): link "Toronto Union Station, CP approach from the east". Before, the Shore Line trains
  ran Leaside - North Toronto - West Toronto and into Union from the west (Leaside had been placed by mileage on that line). Hand points CP Leaside and CP Don
  (the collection's points). Tables 50 (both) 3.7 km shorter. Every line ending at Union moved by ~50 m (the station end now snaps to the link), and the ONR
  and CN Toronto - North Bay / Capreol lines now leave Union by the same CN track (ONR's had used a different CN line for 24 km).

## Version 74 (25 October 2026): CP Toronto - Windsor (full), Tables 51, 52, 53, 55
- Scans (private repo scans/cp1948_qc/): tw050a, tw050b (Toronto - London - Windsor - Detroit - Chicago, printed as a second "Table 50"), t051_055 (sideways), signs.
- on_cp_t049w REWRITTEN from the full table with printed miles and every stop: 635 The Michigan, 19 The Canadian, 707 (/ 709) and 705 Toronto - Streetsville,
  37 Royal York, 629, 631, 21 Chicago Express / 20, 630, 706, 38, 708 (/ 710), 632, 22 The Overseas, 634. Not entered: Guelph - Goderich (Table 68), St. Thomas
  (69), St. Marys (69A) connections, and the LONDON & PORT STANLEY RY. connections (electric: London - St. Thomas - Port Stanley; times printed for 635, 37,
  629, 631, 21 / 20, 630, 38, 632, 22) -> REMIND BRENDAN: an interurban (his interurban to-do applies). London (Quebec St.) by mileage. Built after the
  boat trains (on_build LATE) so the Owen Sound boat trains keep CP-707 / CP-708.
- on_cp_t051 (Table 51 via Peterboro, Montreal - Smiths Falls - Perth - Sharbot Lake - Havelock - Peterboro - Toronto): 35 / 36 in full (Montreal - Smiths Falls
  stops from Table 50; MOVED out of on_cp_t050), 601, 619 / 620, 604, 602 (Peterboro / Havelock - Toronto locals). on_cp_t051o: Pool 33 / 34 Ottawa - Bedell -
  Smiths Falls - Sharbot Lake - Peterboro - Toronto (on_cpx_t050.csv deleted).
- on_cp_t052 (De Beaujeu - Cornwall mixed M593 / M592, connecting with 35 / 30). on_cp_t053 (M605 / M606 Havelock - Peterboro - Dranoel - Lindsay - Bobcaygeon).
  on_cp_t055 (Kingston - Tichborne - Sharbot Lake - Renfrew mixed M617, M613 / M618, M612).
- DUPLICATES REMOVED: Table 43's 29, 35, 597 / 30, 36, 598 (Montreal - Vaudreuil) are the Table 50 / 51 trains: dropped from on_cp_t043; their Montreal West -
  St. Annes suburban stops (Grovehill ... Baie d'Urfe) added to on_cp_t050 (hand-merged after t049.py: rerunning t049.py loses them).
- Checks: all on track; check_gtfs 1 problem (old).
- (25 Oct 2026, Brendan) Zoomed-out views: below FAR_K = 0.0009 px/m (the Saskatchewan, Manitoba, Lakehead, Northern Ontario, Ontario and Quebec views;
  Regina 0.0012 and closer unchanged) only junctions and terminals are drawn (station hub: one neighbour or three or more in the network of all lines' consecutive stops; overlapping lines count once) and train-number labels are left off (a selected train keeps its number, a selected
  station is still drawn). page_template.html: FAR_K, the station loop in drawBase, the three number-label blocks.
- (25 Oct 2026) QUEBEC CENTRAL from the Official Guide (April 25, 1948; scan og1948_qc/quebec_central, signs; Brendan: the CP table is condensed): intermediate
  stations added to on_cp_t008 / t008l / t008f / t008m with the Guide's times and whole miles: Charny (CN; Nos. 6 / 1), East Broughton, Black Lake, Disraeli,
  Garthby, Weedon, Bishopton, Ayers Cliff (main line); St. Camille (Lac Frontiere branch); St. Victor, St. Evariste, Courcelles (Megantic branch, which had only
  its ends). CP times kept where both print one (Thetford Mines CP 6.13 / 9.52, Guide 6.18 / 10.00). Lac Frontiere up mixed: St. Georges 2.45 (Guide; my
  CP reading had 2.15). Guide signs: large dot = connecting train (the B&M south of Newport). NOT ADDED (ask Brendan): the Guide's Sherbrooke - Rock Island -
  Newport trains "34" / "35" (Sherbrooke 1.00 p.m. / Newport 11.25 a.m.), the Beebe Jct. - Rock Island - Stanstead shuttle with Nos. 6 / 1, and a Vallee Jct. -
  St. Georges run in the No. 6 column (6.20 - 7.20 p.m.): the July CP table showed buses or nothing there.
  RESOLVED by the Guide's signs (scan quebec_central_signs2): a = daily except Sunday, BUS (Sherbrooke - Newport 34 / 35); v = daily, connection via BUS (Beebe - Stanstead):
  both stay out. The Vallee Jct. - St. Georges 6.20 p.m. run in the No. 6 column (no sign): ADDED as a train, VF3 in on_cp_t008f (Brendan, 25 Oct 2026).
- (25 Oct 2026, Brendan) Station panel: the Departures / Arrivals headings are now a table row carrying the day's count (all calls of the open day, 3 a.m. to 3 a.m.,
  including local cars not listed) right-aligned in the time column (renderStation, CSS .tt tr.tt-head).
- FOR TABLE 56 (Toronto - Hamilton, not in hand yet; Brendan, 25 Oct 2026): CP / TH&B trains ran over the CN Lake Shore line between Toronto and the junction
  just before Hamilton (trackage rights), then TH&B to Hamilton (Hunter St.). Route them on the CN Lake Shore, drawn CN, not over a CP line.
- (25 Oct 2026) Brendan's trace "Ottawa east gap (CN Montreal - Ottawa)" (-75.596, 45.392 to -75.592, 45.390) in ontario_quebec_links.geojson: the CN Montreal -
  Ottawa trains (on_cn_t075a) had detoured north round the gap into Union Station; now direct, 0.6 mi shorter. oncp004 changed only in segment colouring.
- (25 Oct 2026) NYC Ottawa line: on_nyco_t073.csv (NYC Table 73, Official Guide April 25, 1948; TRANSCRIBED BY BRENDAN): Nos. 61 / 62 ex Sun, Helena, N.Y. -
  Rooseveltown - Uscan - Cornwall - Finch - Embrun - Russell - Ottawa (N.Y.C. Station = the collection's "Ottawa Mann Avenue"; not Union Station by 1948).
  New rail 'onnyco' (kind t, NYC grey) with its own graph 'nyco': the Ontario collection's NYC main line only (CN / CP track and NYC sidings caught the
  Cornwall stations) plus Brendan's trace over the border to Helena (links file). Finch shares stop CP_FINCH with CP Table 50 (Brendan: one station at the
  crossing). Hand points: Helena (trace end), Rooseveltown (on the trace, approximate), NYC Cornwall / Cornwall Jct. / Uscan moved onto the main line.
  Helena - Rooseveltown printed 13 mi, the trace ~4.5 (forced): 62.8 mi traced vs 72 printed. NYC place_for now uses its own stations, CP only for Montreal.
- (26 Oct 2026) Brendan's trace "Richford, Vt. (CP, Newport and Richford Ry.)" (links file): the CP line from the border south of Abercorn through Richford, Vt.
  to the border before Glenton, Que., missing from the collections. Table 24 (on_cp_t024) now runs on to Richford, Stevens Mills, Missisquoi (Vt.), Glenton and
  Highwater (Que.) and the end of CP track at the border before North Troy, Vt. (-72.4122, 45.0072; mile 92.7, times by mileage). The old border point south of
  Abercorn is gone.

## Version 78 (26 October 2026): CN Tables 122 and 126 (Toronto - Parry Sound - Capreol, Toronto - Orillia - North Bay)
- Scans (private repo scans/og1948_on/): cn122a, cn122b, cn122_signs, cn126a-c. Script: scratchpad on/t122.py (writes every file below, and rewrites on_onr_t001).
- Two Toronto - Washago routes: by Beaverton (Table 122 miles, Washago 88.9) and by Allandale / Barrie / Orillia (Table 126 miles, Washago 98.8). One file per
  route: on_cn_t122 (Beaverton - Parry Sound - Capreol: 37, 633, M215, 631 / 4, 634, M216, 632), on_cn_t122a (Allandale - Parry Sound - Capreol: 3 / 38; Table 122
  miles + 9.9 north of Washago), on_cn_t126 (Allandale - North Bay: 41, 43 / 44, 54, 56), on_cn_t126b (Beaverton - North Bay: 55, 53 / 156; Table 126 miles - 9.9).
  Branch sections: on_cn_t126m (Toronto - Allandale - Collingwood - Meaford: 45 / 42 in full; 41, 44, 38 sections), on_cn_t126d (Allandale - Orillia - Midland),
  on_cn_t126p (Penetang), on_cn_t126c (Camp Borden; mile 78.0 estimated), on_cn_t126g (Scotia - Joe Lake - Algonquin Park). Junction times of sections are
  not printed: estimated (~).
- DUPLICATES: on_cn_t075t (3 / 4, ends only) DELETED: No. 3 now in full in on_cn_t122a, No. 4 in on_cn_t122. ONR 47 / 46 (on_onr_t001) gained their Table 126
  stops by Allandale; ONR 49 / 50, The Northland, MOVED to on_onr_t001n (by Beaverton; ONR miles - 9.9); 49 now daily except Saturday (Table 126 sign). The
  633 / 634 Hamilton sections (Allandale - Washago) are the same times as 41 / 44: not entered again (notes). 37's and 55's Allandale-block times are 43's.
- ONR trains on the CN share the CN stop ids (on_lines ONR_ON_CN, post-pass in register; their places from the CN). Aliases: Severn = severn bridge,
  Muskoka Wharf = gravenhurst wharf, Scotia = scotia junction, Penetang = penetanguishene. HAND (APPROXIMATE, Claude): CN Allandale (on the main line by the
  Collingwood line junction), CN Camp Borden (end of the Grand Trunk spur from Angus) -> ask Brendan to confirm both.
- Don (Queen St. East): CN stop shares CP_DON (one station). Not entered: Buffalo / Niagara Falls rows (connections; Brendan), Sudbury Jct. - Sudbury and Winnipeg rows (connections), No. 148 (will not run June 27 -
  Sept. 5), Muskoka Wharf calls of No. 41 (June 14 - 24 only), Muskoka Lakes steamers (Muskoka Wharf - Beaumaris - Port Carling - Wigwassan - Royal Muskoka)
  and Huntsville Dock - Britannia - Bigwin Inn - Dorset steamers -> marine to-do. 42 (p: ex Sun and Mon, also Mon June 28 - Sept. 6) entered ex Sun.
- Readings to check: 43 Trout Creek printed 5.39, read 5.59?; untimed flag stops of 633 / 634 (Port Bolster ... Moorelands, Hydro Glen) and Orillia Institute
  estimated by miles.

## TO DO, Thursday evening 29 Oct 2026 (Brendan, 26 Oct 2026, 23:01)
- TO CHECK (Brendan, list added 29 Oct 2026): points and readings Claude placed or guessed in Versions 78 - 84:
  - CN 122 / 126: hand points CN Allandale and CN Camp Borden (Camp Borden mile 78.0 estimated); No. 43 Trout Creek printed 5.39, read 5.59; No. 42 (p: ex Sun
    and Mon, also Mon June 28 - Sept 6) entered ex Sun; estimated junction times of the branch sections and untimed flag stops.
  - Table 56 / TH&B: International Railway Bridge border point (mid-river); TH&B - Michigan Central tie at Welland; Welland station point.
  - L&PS: Colborne St., Philip St., Elm St. placed by estimated mileage; Stop 7 printed mile 9.0, read 7.8; No. 37 St. Thomas time smudged, read 1.46.
  - Table 50 (on_cp_t049w): No. 20 The Canadian probably read one row off (Komoka 5.20 / 5.35 and Puslinch 7.19 should be London 5.35 and Guelph Jct. 7.19,
    per Table 68): recheck against the scan.
  - Table 73: No. 50 Elma printed 8.09 (impossible), estimated 8.26; Crest by mileage (collection point ~2 mi short).
  - Table 69: Ostrander, Kinglake, Embro, Bennington, McConkey, Lind by mileage.
  - Table 65: hand points CP Wingham (branch end), Wingham Jct. (by Glenannan); the Wingham in-and-out reading of the miles. Table 63: Fergus - Elora 65 / 50
    min as printed. Cataract hand point (shared by Tables 62 and 63).
- RUN-THROUGH CANDIDATES added since 26 Oct: CP / TH&B Toronto - Buffalo trains (CP 721 = TH&B 372, 741 / 374, 801 / 380, 821 / 382; 712 / 371, 732 / 73, 752 / 375,
  792 / 379, 832 / 383) at Hamilton; M747 / M748 Orangeville - Cataract (Table 62) - Elora (Table 63) at Cataract.
- RUN-THROUGH TRAINS: re-configure trains split across files to run through as one trip, e.g. CN 3 / 4 Toronto - Capreol (on_cn_t122a / t122) - Armstrong -
  Winnipeg - Vancouver (on_cn_t075b, Manitoba / west files). Same for the other trains split by table (ONR 47 / 46 and 49 / 50 at North Bay, 54 -> 56 and
  55 -> 53 at Scotia, CP pool trains, etc.). Needs a join step in the build (trips with the same railway and number meeting at a shared stop).
- UNNUMBERED CONNECTING TRAINS: branch sections and connections printed in a parent train's column currently get the parent's number by default
  (e.g. on_cn_t126m / d / p / c / g: No. 41, 44, 38 ... sections). Brendan is uncertain of this practice. Review: through-car sections vs separate connecting
  trains; consider no number (or "connection to No. 41") where the table prints none.
- (Brendan, 23:03) Much may settle itself as the branch tables come in: their own numbers will replace the main-table sections (then delete the section
  files, e.g. on_cn_t126m / d / p / c / g, as duplicates). Wait for the branch tables before renumbering by hand.

## FOR THE NEXT BIG UPLOAD: how trains are drawn (Brendan, 27 Oct 2026)
- (Brendan, 28 Oct 2026, 09:28) INTERURBAN TRACK AND STATIONS: every interurban line drawn as a SOLID line with CIRCLE stations, as the Chilliwack line
  is now (not the railway double-dash track and square stations). Collapse all the B.C. Electric lines (Chilliwack, Central Park, Burnaby Lake, Lulu
  Island, Marpole - New Westminster) into ONE style, red (one legend entry instead of the five circles). The L&PS (kind 'P', its own dark blue / gold)
  in the same format: solid line, circle stations.
- INTERURBAN (B.C. Electric Chilliwack trains, now two coupled cars): draw like the mainline consists (drawConsist: laid along the track, true-ish length
  zoomed in) but FOUR capsules, all in the interurban red (no black locomotive: self-propelled cars), direction nose on the leading car. The local
  lines (Central Park, Burnaby Lake, Lulu Island) drawn THE SAME WAY (Brendan, 10:16: no need to tell them apart by drawing; the Chilliwack trains
  already carry train numbers).
- MOTOR TRAINS: DONE in Version 136 (6 Nov 2026), see that section. Earlier note: ON HOLD (Brendan, 27 Oct 2026, 10:16: hold off for now). Notes kept for later. (Asked whether plausible: yes): kind=motor is already in the CSVs (41 trains in 15 files: CN 633 / 634, Saskatchewan and Alberta
  CN / CP branch motor trains). Carry a motor flag into viz_data (ab_lines sets the name 'Motor train' only when the train has no name; use the kind,
  not the label) and draw a short consist: a power car in the railway colour with a nose, plus one trailer (2 capsules). Check the other files that print
  motor-train signs but are not tagged (e.g. Alberta CN 168 / 171 / 203, CP 6 / 138, Saskatchewan CN 199 / 211 / 212 / 214 ...; many mentions are motor
  BUSES, left out) and tag the real motor trains.
- page_template.html: drawConsist (n = 7 cars, 4 for local / mixed), the twin-car branch of the car drawing for the interurban.

## Version 79 (27 October 2026): Table 56 Toronto - Hamilton - Buffalo; the TH&B as its own railway
- Sources: CP timetable 1948 Table 56 (Brendan's image) and the Official Guide, April 25, 1948 TH&B table (Hamilton - Welland - Fort Erie with every station;
  Waterford - Brantford - Hamilton Nos. 144 / 145; Dunnville bus). Script: scratchpad on/t056.py (helpers on/t122lib.py).
- TH&B OWN COLOUR (Brendan, 27 Oct 2026: CP-filed but NYC majority-owned; between CP and NYC): new rail 'onthb', kind 'B', colour 6A4048 (dark mode c99aa3),
  Claude's pick; page_template wired (css vars, badge, legend, KIND_*, colours, kinds list). owner(): the collection's TH&B folder (under CP) -> 'thb';
  'American railroads / Canada Southern' -> 'nyc' (Michigan Central; was None).
- on_cpthb_t056 (rail 'oncpthb', CP colour, graph 'cpthb'): CP 731, 721, 741, 761, 801, 821, 763 / 712, 732, 752, 722, 792, 832, 762 Toronto - Sunnyside -
  Hamilton over the CN Lake Shore (trackage rights), then TH&B to Hunter Street. on_thb_t056: TH&B 372, 374, 76, 380, 382 / 371, 73, 375, 379, 383 Hamilton -
  Smithville - Welland, NYC Welland - Fort Erie (= Bridgeburg station point; Brendan: watch for NYC Bridgeburg) - International Boundary on the bridge (border
  times by mileage; Black Rock / Buffalo in notes). The through trains change numbers at Hamilton (CP 721 = TH&B 372 ...): RUN-THROUGH JOIN candidates.
  on_thb_t056w: TH&B 144 / 145 Waterford - Brantford - Hamilton: CONNECTIONS with the NYC at Waterford, not through service (Brendan doubts a through train).
- Gas-electric cars (Guide notes; Brendan): TH&B 73, 76, 144, 145 tagged kind=motor (motor drawing itself on hold).
- Michigan Central / Canada Southern = straight NYC (Brendan): owner 'nyc', drawn NYC grey.
- Agency THB added (on_build agencies list).
- Not entered: Welland - Niagara Falls rows (bus connections, the bus sign in the Guide), Dunnville / St. Anns buses.
- Links (APPROXIMATE, Claude): International Railway Bridge, Fort Erie - mid-river border; TH&B - Canada Southern eastbound main tie at Welland.
  Hand: TH&B Waterford = the NYC Waterford station (Brendan, 29 Oct 2026; through the BW&LE wye; stop NYC_WATERFORD); TH&B Hamilton = Hunter Street = the collection's "2nd West Hamilton station" (Brendan, 27 Oct 2026), Welland (NYC station point), Waterford (BW&LE station building), Fort Erie = Bridgeburg.

## Version 80 (27 October 2026): CP Table 62 Toronto - Orangeville - Owen Sound; CP Ontario paused for the week
- on_cp_t062 (CP timetable 1948, Brendan's image; scan cp1948_on/t062.png): 705, 707 (ex Sun), 709 (Sun) / 706, 708 (ex Sun), 710 (Sun) Toronto - Streetsville -
  Orangeville - Owen Sound, printed miles; M748 / M747 Cataract - Orangeville mixed (Elora line, Table 63, not in hand). Cataract, Melville, Fraxa by mileage.
- DUPLICATES REMOVED: on_cp_t707.csv (S.S. Manitoba boat trains 707 Thu / 708 Tue, ends only) DELETED: the regular 707 / 708 with the same times (notes
  carry the boat-train days). The Toronto - Streetsville columns 705, 707 (/ 709), 706, 708 (/ 710) dropped from on_cp_t049w.
- Brendan (27 Oct 2026): STOP CP ONTARIO HERE FOR THIS WEEK. Still to come: Tables 63 (Elora), 65 (Orangeville - Walkerton / Teeswater ...), others.
- (27 Oct 2026, Brendan) "On the line" panel: Next departures (and the next Central Park cars line) now at the TOP of the list (renderList in
  page_template). TH&B ('B') added to the few-trains kinds (no heading when none running). Page-only changes: `python3 build.py --assemble` (7 s), not a build.

## Version 81 (28 October 2026): London & Port Stanley Railway (the first interurban outside B.C.)
- Sources (private scans/lps/): Time Table No. 76, May 21, 1947 (USED, Brendan's choice: the 1947 summer as printed stands in for summer 1948); Time Table
  No. 80, June 8, 1949; Official Guide March 1948 (winter, 13 / 14 trains). Track and stops: the Canadian Electric Railway Mapping project KMZ (Brendan, same
  source as the BCER) -> traces/ontario/brendan/london_port_stanley.geojson (main line London - Beach, London station leads, St. Thomas track 81 to the
  N.Y.C. Depot; own 'lps'). The Ontario collection had only London - St. Thomas (owner now 'lps').
- on_lps_t001: 20 southbound / 20 northbound, L&PS numbers (Locals and Limiteds; 202 / 2 / 204 / 203 / 3 / 205 ex Sun; 36 / 37 night cars to / from the N.Y.C.
  Depot). EASTERN STANDARD TIME as printed. Stops: the timetable's ten; the all-train stops of the timetable note (Colborne St., Philip St., Stop 1, C.N.R. -
  Wabash Depot, Palm St., Elm St., Stop 23; times ~); the KMZ's numbered stops as flag stops of the locals (Brendan; ~f). Colborne, Philip, Elm by mileage
  (Claude). Stop 7 printed mile 9.0, read 7.8. Trains via the N.Y.C. Depot (8, 9) back out of the spur to Talbot Street (Brendan): Talbot St. row twice.
- Shared stops: L&PS London = CN_LONDON (same complex as the CN station; Brendan); C.N.R. - Wabash Depot = CN_ST_THOMAS.
- Drawing: new kind 'P', rail 'onlps', colour dark blue 1C2F5E with gold d4a62a (Brendan: L&PS livery dark blue and gold); drawConsist draws kind P as
  an interurban: four cars, no locomotive, gold band, nose on the leading car (the first use of the planned four-capsule interurban style).
- ab_table warns: estimated flag stops at the same minute as a timed neighbour (Crafts - Stop 19 - Whites, 2 min printed): cosmetic.

## Version 82 (28 October 2026): CP Table 68 Hamilton - Guelph Jct. - Guelph - Goderich
- on_cp_t068 (CP timetable 1948, Brendan's image; scan cp1948_on/t068.png): all MOTOR trains (sign: large dot; tagged kind=motor). 637 / 640 Hamilton (Hunter
  Street, THB_HAMILTON) - Waterdown - Guelph Jct. - Guelph - Elmira - Milverton - Goderich (ex Sun); Guelph Jct. - Guelph shuttles 643, 645, 647, 649 (ex Sat & Sun),
  651, 653 / 642, 644, 646 (Sat), 648, 650 (ex Sat & Sun), 652, 654. Miles: Hamilton branch as printed; Guelph Jct. - Goderich printed from Toronto, minus 19.9.
  Linwood by mileage.
- Connections NOT entered (Brendan, 28 Oct 2026: the Detroit / London - Guelph Jct. connecting trains wait for their own input if not already in): they ARE
  already in on_cp_t049w (Table 50): 21, 631, 629, 37 / 20, 630, 38, 22 at Guelph Jct.
- TO CHECK (on_cp_t049w, Table 50): No. 20 The Canadian. Table 68 prints it Detroit 2.55, LONDON 5.35, GUELPH JCT. 7.19, Toronto 8.30 a.m.; on_cp_t049w has
  Komoka 5.20 / 5.35 and Puslinch 7.19 with no London or Guelph Jct. call: probably a row slip in the Table 50 reading (London -> Komoka, Guelph Jct. ->
  Puslinch). Recheck against the Table 50 scan (cp1948 tw050a / tw050b).

## Version 83 (28 October 2026): CP Table 73 Mattawa - Timiskaming - Angliers
- on_cp_t073 (CP timetable 1948, Brendan's image; scans cp1948_on/t073.png, signs page27_signs.png): 49 / 50 ex Sun, Mattawa (CP Table 4 station) - Town Hall, Ont. -
  Timiskaming - Gendreau - Kipawa (spur: in and out) - Gendreau - Laniel - Fabre - Gaboury - Ville Marie (branch: in and out) - Gaboury - Lorrainville - Angliers.
  Gendreau and Gaboury printed twice (rows twice, like Pembroke Junction). Miles as printed.
- 50: Elma printed f8.09, impossible (Crest 8.04, 9.6 mi): estimated ~f8.26 (ask Brendan if his copy reads otherwise).
- Alias Timiskaming = the collection's 'Temiscaming'; Crest by mileage (the collection's point ~2 mi short). Mattawa - Timiskaming traced 42.5 mi, printed 37.9.
- Not entered: Chenier Bus Lines connections (Ville Marie - Belleterre, Rouyn, Noranda, New Liskeard).

## Version 84 (29 October 2026): CP Tables 63, 64, 65 (mixed branches off the Owen Sound line)
- Scan cp1948_on/t063_065.png. All mixed, daily except Sunday; the Toronto rows are the Table 62 connections (705 / 708), not entered.
- on_cp_t063: M747 / M748 Cataract - Erin - Fergus - Elora (continue to / from Orangeville in Table 62: run-through candidates). Fergus - Elora 2.4 mi in 65 / 50 min as printed.
- on_cp_t064: M715 / M716 Saugeen - Durham - Hanover - Walkerton.
- on_cp_t065: M753 / M756 Orangeville - Arthur - Mount Forest - Harriston - Wingham Jct. - Wingham - Glenannan - Teeswater. Wingham is a 4.5 mi branch: the
  trains run in and back out (the printed miles count both ways); Wingham Jct. row twice (the return call estimated ~). Hand points (Claude): CP Wingham (branch
  end), Wingham Jct. (branch junction by Glenannan), Cataract (where Table 62 had placed it by mileage).

## Version 85 (29 October 2026): CP Tables 69 and 69A (mixed)
- Scan cp1948_on/t069.png. All mixed, daily except Sunday; Toronto rows (Table 50 connections) not entered.
- on_cp_t069: M660 / M656 Woodstock - Ingersoll - Belmont - St. Thomas (M660 printed in the column headed "M660 / M655": its Woodstock - St. Thomas
  times). CP St. Thomas = the NYC (Michigan Central) station (Brendan, 29 Oct 2026): stop NYC_ST_THOMAS, shared with the L&PS N.Y.C. Depot; the CP trains run straight from the end of the CP line onto the NYC track to the station (link 'CP - NYC connection, St. Thomas': the NYC siding the CP line joins; drawn NYC). The first build had routed them through the yards and over CN and L&PS track (Brendan caught it).
- on_cp_t069b: M655 / M659 Woodstock - Ingersoll - Tillsonburg - Port Burwell (M655 Woodstock 10.00 from the first column, Ingersoll - Port Burwell from the second).
- on_cp_t069a: M681 / M682 Woodstock - Zorra - Embro - St. Marys (Woodstock - Zorra over the main line, 7.1 mi from Table 50; branch miles printed from Zorra).

## Version 89 (29 October 2026): CP electric lines, Grand River Railway and Lake Erie & Northern
- Sources: CP timetable 1948 Tables 66 / 67 (scan cp1948_on/t066_067.png), Official Guide 1948 GRR / L&N page and map (og1948_on/grr_len.png, grr_len_map.png);
  Canadian Electric Railway Mapping project KMZs (scans/cerm/) -> traces/ontario/brendan/grand_river.geojson (own 'grr': main lines, Kitchener Jct. wye and the
  left-fork private right of way to Queen Street, CPR Galt interchange; the Berlin & Bridgeport and Berlin & Waterloo street railways left out) and
  lake_erie_northern.geojson (own 'len', main line).
- Brendan (29 Oct 2026): CP properties, CP colours, drawn as interurbans (new kind 'E': four cars, no locomotive, CP colour, no band; rails 'ongrr' / 'onlen').
- GRR: on_grr_t066k / t066h: the Table 66 trains connecting with the CP at Galt, from / to the CP Galt station (stop CP_GALT, by the interchange wyes); each column
  is two trains, Galt - Preston - Kitchener (Queen Street; left fork at Kitchener Junction) and Galt - Preston - Hespeler (Brendan). Numbers = the CP trains they
  connect with, as headed. Up 631 = 38 and up 635 = 19 (same times): one train each. Hespeler trains' "Preston" entered at Joseph Street (the Hespeler line leaves
  before Preston station). on_grr_t000k / t000h: the Guide's hourly service RECONSTRUCTED (Galt :55 / Kitchener :10, Galt :25 / Hespeler :55, first / last cars
  as printed; running times estimated: Galt - Preston 10, Preston - Kitchener 25, Preston - Hespeler 12 min). Galt Main Street (GALT_MAIN_STREET) shared with the L&N.
  Miles: by distance between station points, scaled to the Guide / KMZ. Intermediate KMZ stations as flag stops (~f).
- L&N: on_len_t067: Table 67, 9 trains each way, unnumbered. All KMZ stops as flag stops (Brendan). Port Dover = the second station (1947 - 55, mile 50.3);
  Brantford Union station (L&N); L&N Waterford station (KMZ); Wilsonville printed mile 23.10, read 32.1 by position. Guide differences noted in the file.
- TO CHECK: the reconstructed hourly GRR pattern and running times; Joseph Street as the Hespeler trains' Preston stop.
- (29 Oct 2026, Brendan: "these tracks be styled as interurbans") page_template: track of owners lps / grr / len drawn as a SOLID line (no white dash),
  stations used only by interurban lines (kinds P, E) drawn as CIRCLES in the line colour; stations shared with a steam railway stay squares (Galt C.P.R.,
  N.Y.C. Depot St. Thomas). 

## Version 90 (29 October 2026): B.C. Electric in the uniform interurban style
- SAVED FIRST for a future "BCER system simulator" (Brendan): pipeline/archive/bcer_simulator/page_template_cd8a1b3.html + README (git tag bcer-simulator-base):
  the old BCER drawing (two-car Chilliwack trains, single local cars, double-track sides, passing-siding meeting halo), ink track, line-coloured station rings,
  five-ring legend, per-line "On the line" headings.
- Now (page_template): BCER track solid BCER red (Chilliwack and local lines alike); BCER stations red circles (no line colours); BCER cars drawn by drawConsist as
  the four-car interurban (inter = kinds P, E or any non-mainline train); legend: one "B.C. Electric" entry and one "Interurban station" ring; "On the line":
  one "B.C. Electric · N cars" heading (Chilliwack trains first, then the local cars). The planned four-capsule interurban cars are thereby done for all
  interurbans. Not carried over: the BCER double-track offset and the meeting halo (in the archive).

## Version 91 (29-30 October 2026): CN Quebec parts of the Maritime tables (Official Guide, April 25, 1948)
- Brendan: CP east of New Brunswick is done; start CN Maritime service, building only the Quebec parts. Scans (private og1948_cnq/): Table 1 (two pages), 1a, 23, 50,
  53, 54, signs. Script: scratchpad on/cn001.py.
- Brendan's answers (29 Oct): build the Quebec - Levis ferry now; start the Quebec lines at the N.B. boundary; build the branch trains over the parts shown;
  delete the CP-table holding files (on_cnpool_t033 = CN 1 - 4, 59, 60; on_cnvia_t038 / t039 = CN Tables 53 / 50): DELETED.
- on_cn_t001: N.B. boundary at the Restigouche (Matapedia) - Mont Joli - Riviere du Loup - Levis - Charny - Drummondville - St. Hyacinthe - Montreal (Central
  Station), Table 1 miles: 1 / 2 Maritime Express, 59 / 60 Scotian, 3 / 4 Ocean Limited, 31 / 32 Campbellton locals, 135 (RdL - Charny), 136 (Charny - RdL), 143,
  11, 23 / 16, 38. on_cn_t001q: 43 / 44 Quebec (Palais) - Charny - Chaudiere. on_cn_t001n: 241 (Sat), 141 / 142 Nicolet - St. Leonard - St. Hyacinthe (- Montreal).
  on_cn_t001a: 36 / 35 Matapedia - New Carlisle - Perce - Gaspe. on_cn_t023: 28-51, 67 / 27-52, 68 N.B. boundary - Monk - Charny - Quebec (ATLANTIC time to Monk,
  rows tz A). on_cn_t054: M255 / M256 Levis - Villeroy - Fortierville. on_cn_t050: Quebec - St. Raymond - Riviere a Pierre - Chambord - Chicoutimi (163, 211, 171,
  169, 161, 177 / 172, 162, 170, 164, 212); on_cn_t050m: 211 / 212 Montreal - Riviere a Pierre (no stations printed); on_cn_t050d: Chambord - Dolbeau sections
  (unnumbered, junction times estimated; D2 Dolbeau 11.55 p.m. reading UNCERTAIN). on_cn_t053: 176 / 175 (Tue - Sat), 173 (Sun) Quebec - Ste. Anne de Beaupre -
  Baie St. Paul - Murray Bay - La Malbaie (Ste. Anne mile 21.0 estimated; Pool 353 / 354 / 357 connections not entered).
- on_cnfy_t001 (rail 'oncnfy', kind v, drawn as a boat, GTFS route type 4; post-processed in on_build after build): Quebec - Levis ferry, one crossing per
  "Quebec (Via Ferry)" time printed in Table 1 (22 crossings, 10 - 12 min, estimated). Quebec wharf: Brendan's point; Levis: shared LEVIS stop.
- The new CN files are in on_build LATE, so the older trips keep their ids (CN 1 - 4 Continental, 11 / 12, 38 ...).
- Track: NTR Pelletier - St. Andre piece excluded (built after 1948; Brendan); links: NTR gap west of St. Isidore, Nicolet branch (collection piece dropped by the
  abandonment filter: Nicolet - wharf abandoned 1926, the rest 1955) and its tie at St. Leonard, ferry crossing. Hand points (APPROXIMATE, Claude): CN St. Hyacinthe
  (on the main line), Ste. Rosalie Junction, Ste. Rosalie, Bridge Street (Montreal), Nicolet, St. Charles (Bellechasse), Chambord (junction). Boundary points:
  Restigouche crossing (-66.93886, 47.97488), N.B. boundary on the NTR (-68.7317, 47.372). A&J Saguenay Power = CN Saguenay Power (shared).
- Doubts: 32 Luceville 3.20 - Mont Joli 3.25 (8.2 mi in 5 min, as read); 170 Valcartier 2.48 - Loretteville 2.55 (as read); R&S Arvida not shared with CN Arvida (ask).
- Not built: the N.B. parts of Tables 1, 1a, 23 (Maritime build); the CN pool trains Montreal - Quebec (Table 1 refers to another table, not in hand); the Sherbrooke
  and Nicolet line tables for 11 / 16 / 23 / 43 / 44.

## Version 92 (30 October 2026): CN Tables 51, 52, 55 (the last page of the CN Quebec tables)
- on_cn_t051: Rutland trains 52 / 51 The Mount Royal, 64 / 65 The Green Mountain Flyer, Montreal (Central) - St. Johns - Cantic - international boundary (to Rouses
  Point, N.Y.). on_cn_t051v: Central Vermont trains 20 The Washingtonian / 21 The Montrealer, 332 / 307 The Ambassador, Montreal - St. Johns - Cantic - boundary
  (to East Alburgh, Vt.). on_cn_t051i: 606, 608 / 605, 607 Montreal - St. Johns - Iberville (for Waterloo; that table not in hand). on_rut_t018.csv (CP Table 18
  Rutland ends-only) DELETED: the same trains. Hand: St. Johns, Cantic (= the collection's Lacolle Junction). Boundary points: ends of the collection's Rouses
  Point subdivision and Coteau & Province Line track. St. Johns - Iberville: a short straight (no bridge track in the collection).
- on_cn_t052: Richmond - Victoriaville - Lyster - Charny - Quebec: 42, 44, 46, 48 (Sun) / 41, 43, 45, 47 (Sun). Montreal times (connecting trains on the Montreal -
  Richmond line, = Table 1's 16 / 11 / 23 numbers on the Sherbrooke line) in the notes. on_cn_t001q (43 / 44 partial) DELETED. Richmond: Richmond, Que. (places).
- on_cn_t055: 193, 195 / 194, 196 Chambord - Roberval - St. Felicien - Dolbeau (confirms the 11.55 p.m. Dolbeau arrival = No. 195, from Chambord 9.50 p.m.).
  on_cn_t050d (estimated Dolbeau sections) DELETED.

## WAITING: Quebec Railway, Light & Power (Brendan, 30 Oct 2026)
- In 1948 the CN Murray Bay trains (Table 53: 176 / 175, 173) ran over the Quebec Railway, Light & Power Co. (Quebec - Ste. Anne de Beaupre - Murray Bay) by running
  rights; the collection shows it as CN because CN bought it in 1951. Brendan will upload the QRL&P's own information. When it goes in: the QRL&P track drawn as
  an interurban (its own railway, solid track, circle stations where it alone calls), the CN trains over it still drawn as ordinary CN trains.

## Version 93 (30 October 2026): CN Tables 59 (Quebec part), 59a, 60, 60a
- Scans (Brendan, 30 Oct; Timetable World screenshots of the Official Guide, May 1948 issue, tables dated April 25, 1948): Table 59 (three views), 59a, 60 / 60a,
  signs. Script: scratchpad on/t059.py.
- on_cn_t059: Montreal (Central) - St. Hyacinthe - Richmond - Sherbrooke - Coaticook - international boundary (129.4, the end of the collection's St. Lawrence &
  Atlantic track just short of Norton, Vt., 129.5; boundary times estimated). 25 trips. Down: 30 (Mon - Fri, Montreal - Ste. Rosalie) / 230 (Sat night, on to
  Richmond), 112 (Sun) and 12 (to Island Pond), 24 (to Sherbrooke), 124 (Sat, to St. Hyacinthe), 22 (Sun, to Actonvale), 218 (Sun, to Coaticook), 16 (Mon - Fri)
  / 126 (Sat, express beyond Richmond), 10 (Mon - Fri, to Richmond) / 210 (Sat, on to Island Pond), 602 (Richmond - Sherbrooke). Up: 17, 27 and 37 (from Ste.
  Rosalie), 601 (Sherbrooke - Richmond), 29 (Sun, from Richmond), 11, 111 (Sun), 9 (Mon - Fri, from Richmond) / 209 (Sat, from Island Pond), 39 (Sun, from
  Actonvale), 117 (Sun, from Coaticook), 23 (from Sherbrooke).
  - Model week: e and h as in summer (July 3 - Sept 4): No. 16 beyond Richmond Mon - Fri, 126 and 209 Saturdays. c, n, x, y conditional stops entered as flag stops.
  - ASSUMED: No. 17 daily except Sunday (the Portland end of its column, where the sign is, is not in the scans; its Quebec connection is ex Sun and No. 117 runs
    Sundays). 12: dagger (daily except Sunday), confirmed by Brendan.
  - The Quebec rows (Sherbrooke - Quebec passengers by the Table 52 trains at Richmond) are in the notes. U.S. part (Grand Trunk, Island Pond - Portland) not built.
- on_cn_t001: Nos. 11, 16, 23 removed (now whole in t059); St. Hubert - St. Hilaire rows added for No. 38 (Table 59 times). on_cn_t001n: the same rows; 241 Beloeil
  3.34 p.m. 241 is in Table 59 too: kept in t001n only.
- on_cn_t060a: Coteau - Soulanges - Valleyfield motor trains, 620 - 640 / 619 - 639 (crescent-sign trains 633 - 635, 634 - 638: Sunday trains that run on Mondays May 24 and Sept. 7 instead of Sundays May 23 and Sept. 6; Sundays in the model week, Brendan confirmed). on_cn_t075v (Valleyfield sections read from
  Table 75) DELETED: the same service.
- Table 59a (pool trains Montreal - Quebec): all duplicates, NOT entered: the pool trains 349 - 362 are built from CP Table 33; the CN columns are CN 1 - 4, 59, 60
  (Table 1) with the Levis ferry. Its ferry times differ from Table 1's by up to 10 min in places (e.g. No. 4: Quebec 11.50 p.m. vs 11.55); left as built.
- Table 60 (Danville Jct. - Lewiston, Maine): wholly U.S., not entered.
- Track: the collection's St. Lawrence & Atlantic main line Richmond - border doubles back for about 1.4 km south of Compton (trace 1.9 mi too long): replaced by a
  link without the doubled stretch. Ste. Rosalie: the St. L. & A. and the Drummondville line run 24 m apart from the junction past the station; a short link ties
  them at the station (one Ste. Rosalie stop for both lines; CP Table 22's Ste. Rosalie is the CP station, separate). Hand: CN Sherbrooke = the Grand Trunk station
  on rue du Depot (Brendan's point, 45.40055, -71.88820; the CP station is separate, about 850 m away, heritageguide.ca).
- Side effect: CP Table 8 at Lennoxville (where the CP crosses the St. L. & A.) no longer runs out and back north of the station: 0.8 mi shorter. Check on the map.

## Version 94 (30 October 2026): CN Tables 61 (Montreal suburban, Lakeshore) and 63 (Montreal - L'Epiphanie - Rawdon); page 1120
- Scans (Brendan, 30 Oct): Official Guide page 1120 (Tables 61, 63, signs). Script: scratchpad on/t061.py.
- on_cn_t061: suburban trains, Montreal (Bonaventure Station) - St. Henri - Lachine - Ste. Anne de Bellevue - Vaudreuil (and 25, 255, 261 / 26, 270 to and from
  Coteau). 32 trips: down 225, 227, 235, 237 (Sun), 249, 251, 255 (Sat), 253 (Sun), 259, 261 (Mon - Fri), 25, 263, 265, 271, 279, and the two "additional local
  trains" (Sat, Bonaventure 11.15 a.m. and 1.30 p.m. to Vaudreuil, ends only printed; unnumbered); up 226, 236, 238, 242, 244, 26, 252 (Sun), 254, 256, 262 (Sat),
  272, 274, 270 (Mon - Sat from Coteau) / 280 (Sun from Vaudreuil), 284. Bonaventure Station: the collection's point (Grand Trunk). Miles as printed (from Central
  Station; St. Henri 1.5 from Bonaventure), so Bonaventure - Lachine is shorter than the miles say.
  - No. 26: its dagger is printed at the Valleyfield (motor train) time: taken as daily except Sunday.
- on_cn_t061c: the Central Station trains of Table 61 that are not in Table 75, Montreal - Coteau only: 5 The La Salle (pool), 19 / 18, 14 The International
  Limited (pool), 78 (May 30 - Sept. 19; from beyond Coteau, origin not in the table). TO REPLACE with the CN Montreal - Toronto table (cf. on_cnpool_t049, held).
- on_cn_t075a: rows Pointe Claire, St. Dominique, Wilsonvale added from Table 61 (47, 48, 51, 152, 153); "Cedar-Cedres" corrected to Cedars-Cedres.
- on_cn_t063: Montreal (Central) - Mount Royal - Pointe aux Trembles - L'Epiphanie - Rawdon: 206 (Sun), 210 (Sat), M202 (mixed, Mon - Thu), 208 (Fri), M201 (mixed),
  205 (Sun); and the parts shown of the Joliette-line trains 110, 114, 216, 116 / 115, 215, 113, 109, 209 (to / from L'Epiphanie or Pointe aux Trembles; the rest
  not in hand). St. Alexis and Hamilton entered as "St. Alexis de Montcalm" and "Hamilton, Que." (stop ids apart from CN St. Alexis, Matapedia, and Hamilton, Ont.).
  CN L'Epiphanie kept separate from CP L'Epiphanie (ask Brendan if they shared a station).
- Track and places (corrected same day, Brendan): until 1961 the CN main line ran from Turcot West through Lachine station on the old Lachine line to Dorval;
  the Turcot West - Dorval line in the collection is the 1961 bypass. The two collection main-line pieces are replaced by copies that follow the old line between
  those junctions (links 'Grand Trunk main line in 1948'); the collection's Lachine station stands (no hand point). St. Dominique by its mileage (its point snaps to the other track of the double main line, which
  broke the Coteau fit). Many Lakeshore stations have no CN point in the collection (or only the CP's): placed by mileage.

## Version 96 (30 October 2026): CN Tables 64, 65, 66, 68, 70, 72 (Official Guide page 1121)
- Scans (Brendan, 30 Oct): page 1121 (Tables 64, 65, 66, 68, 70, 72; signs with Table 65). Script: scratchpad on/t064.py (t061.py must NOT be rerun as is: on_cn_t063.csv
  was edited after it, see below).
- on_cn_t064: Montreal - L'Epiphanie (Table 63 stops) - Joliette - Shawinigan Falls - Garneau - Hervey - Riviere a Pierre: 116 (Mon - Sat) / 216 (Sun) to Riviere a Pierre
  (the Montreal sections of 11 and 211), 114 to Hervey, 110 to Garneau, 698 Garneau - Hervey (Mon Wed Thu Fri, as Table 38); 115 (Mon - Sat) / 215 (Sun, all stations)
  from Riviere a Pierre, 113, 109, 209 (Sun) from Garneau, 697 Hervey - Garneau. on_cn_t064q: Garneau - St. Stanislas - St. Prosper - Portneuf - Quebec: 108 (Tue Thu Sat,
  sign b; Table 38 had it daily except Sunday), 107 (Mon Wed Fri).
  DELETED: on_cn_t038m, on_cn_t050m (Montreal - Hervey / Riviere a Pierre with no stations). on_cn_t038q: 107, 108, 697G, 698G and its Garneau row removed (Table 38 had
  put Garneau on the St. Prosper - Hervey line; it is on the Shawinigan line), Ecureuils and Portneuf rows added for 11 / 12. on_cn_t063: the Joliette-line columns
  (110, 114, 116, 216 / 109, 113, 115, 215, 209) removed (now whole in t064).
- on_cn_t065: Montreal - Longueuil - Sorel - Pierreville - Nicolet - Des Ormeaux - Trois Rivieres (Ferry): 138 / 137, motor trains 646 / 645 (Montreal - Nicolet). The
  "Trois Rivieres (Ferry)" end is the south-shore landing (end of the collection's track opposite Three Rivers); the printed times there seem to include the river
  crossing (Des Ormeaux - landing 1.8 mi in 25 / 45 min). The ferry itself is NOT built (ask Brendan).
- on_cn_t066: Sorel - Bellevue Jct. - St. Hyacinthe, mixed M268 (Tue Thu Sat) / M267 (Mon Wed Fri). St. Hyacinthe for these trains: the United Counties line's nearest
  point (1.7 km from the CN main-line station; the collection has no tie between them). ASK Brendan where they stopped.
- on_cn_t068: Montreal - Laprairie - St. Isidore Jn. - Ste. Martine - Howick - Huntingdon - boundary (to Fort Covington, N.Y.): 80 / 79 (ex Sun). on_cn_t068h: St. Isidore
  Jn. - St. Remi - Hemmingford mixed M200 (Tue Thu Sat) / M197 (Mon Wed Fri), and M198 / M199 St. Isidore Jn. - St. Remi. Beauharnois (passengers on freight) and
  Fort Covington - Massena (freight) not entered.
- on_cn_t070: Montreal - Fresniere - St. Jerome - Montfort - Huberdeau - Lac Remi; seasonal days read for the model week: 99 Sat + Sun, 97 / 95 Sat, 91 Mon - Fri, 93 Fri,
  90 Mon, 92 Tue - Sat, 94 Sat + Sun, 98 Sun, 100 Tue - Sun.
- on_cn_t072: Montreal - St. Johns - Iberville - (CP) Farnham - Granby - Waterloo: 606, 608 / 605, 607. Iberville: arrives at the C.V. station, leaves from Iberville
  (C.P.R.) = CP_IBERVILLE; Farnham Union Station = CP_FARNHAM (SHARED). on_cn_t051i DELETED (same trains to Iberville only).
- (Version 100, Brendan) Table 72 trains rerouted Iberville - Farnham over the CN (the collection's Stanstead, Shefford & Chambly main line St. Jean - Farnham, which
  also gives St. Johns - Iberville track: no more straight estimate). The two printed Iberville rows (arr. C.V. station 23.9, lve. Iberville 25.3 with "C.P.Ry.")
  are one stop with arr / lv times; the CP_IBERVILLE sharing and place were removed. Farnham (Union Station) still CP_FARNHAM.
- Renamed for unique stop ids (the id drops ", Que." and brackets only for matching): St. Boniface (Shawinigan), St. Louis (Richelieu), St. Isidore (Laprairie),
  Hamilton (Montcalm) (Table 63's, was "Hamilton, Que.").
- Track: links for the old CN main line through Mirabel (Deux Montagnes tie, St. Jerome tie, straight 1.3 km APPROXIMATE) and the Lake St. Louis & Province line
  St. Isidore Jn. - Hemmingford (the collection piece was dropped by the abandonment filter). Hand points (APPROXIMATE): CN Sorel (end of the Montreal - Sorel main),
  St. Isidore Junction, Lac Remi. Aliases: CN Shawinigan Falls = the collection's Shawinigan; Garneau = Garneau Junction.
- Open: CN and CP stations at Joliette, Shawinigan Falls, Garneau, St. Jerome, Waterloo, Granby kept separate (ask if any were shared).

## Version 97 (30 October 2026): Napierville Junction Railway (D&H)
- Brendan: the collection's CP Lacolle subdivision (Delson - Lacolle - Rouses Point) was in 1948 the Napierville Junction Railway, a Delaware & Hudson subsidiary.
  Link 'Napierville Junction Railway, Delson - Rouses Point (boundary)' (own dh, replaces the collection piece): drawn in D&H colour.
- NJR table (Official Guide, April 25, 1948; scan p1121_njr.png): on_dh_t018 now has St. Mathieu, St. Edouard, Napierville, Lacolle and CP Delson (shared CP_DELSON)
  with the NJR times; boundary times from the Rouses Point times (No. 34's had been estimated too late). No. 37 renamed No. 35: the NJR table shows No. 35 from
  June 6 with the times in the file (No. 37 last ran June 5). Miles Delson - boundary measured along the collection track. on_dhfull_t018 (held, not built)
  still says No. 37.

## Version 98 (30 October 2026): Brendan's answers on page 1121
- L'Epiphanie: CN and CP are different stations (as built). Stations printed separately for CN and CP stay two stations (Brendan's presumption).
- Sorel - St. Hyacinthe trains run to the main CN station: the United Counties line joins the main line west of St. Hyacinthe without a tie in the collection;
  link 'St. Hyacinthe: United Counties line to the main line' (162 m) added, the t066 place override removed (traced 37.0 mi, printed 36.8).
- CN Sorel station: Brendan's point (46.038944, -73.113775).
- Trois Rivieres ferry BUILT: on_cnfy_t065 (rail oncnfy, drawn as a boat like Quebec - Levis): two crossings, Three Rivers 4.30 p.m. (for No. 137) and to Three
  Rivers 11.45 a.m. (from No. 138), as printed; the landing times and the Three Rivers wharf point (-72.5385, 46.3425) are estimates. Table 65's "Trois Rivieres
  (Ferry)" rows now carry estimated landing times (138 ~ar 11.25 a.m., 137 ~lv 5.05 p.m.). BOXES['cnfy'] widened to take in Three Rivers.
- (later, Brendan) Three Rivers terminal at his point (46.340631, -72.538617); the ferry is the Compagnie de la Traverse du Saint-Laurent Ltee and is now SIMULATED as
  continuous summer service: two boats (Cite des Trois-Rivieres, 1930 - 1949, and Laviolette, per Brendan's source; the Laviolette's 1948 date not checked), a departure
  from each side every 30 min, 6.00 a.m. - 11.30 p.m. daily, 15-minute crossing (72 crossings; vessel names from the trip notes, shown on the page). Meets 138 (11.30
  boat) and 137 (Three Rivers 4.30 p.m.). Sources: troisrivieresnumerique.ca (Traversier Cite des Trois-Rivieres), patrimoinebecancour.com (La Grand Riviere).

## Version 101 (30 October 2026): the two ferries as their own companies
- Brendan: neither ferry is a CN service. Quebec - Levis: Quebec & Levis Ferry Co. (rail 'onqlf', agency QLF, file on_qlf_t001.csv); Three Rivers: Compagnie de la
  Traverse du Saint-Laurent Ltee (rail 'ontsl', agency TSL, file on_tsl_t065.csv). Rail 'oncnfy' and the on_cnfy_* files are gone (both new rails share the 'cnfy'
  graph). Page: liveries qlf (#34506b, funnel red) and tsl (#5a4a7a, funnel gold), Claude's picks; GTFS route type 4.
- Quebec - Levis rebuilt from Brendan's company pamphlet (summer): every 20 min 5 a.m. - midnight, every 30 min midnight - 1 a.m., hourly 1 - 5 a.m. Departures from
  Quebec at :00 / :20 / :40, from Levis at :10 / :30 / :50 (the pattern of every CN-printed ferry time). The CN times 4.20 a.m. (Quebec) and 4.30 a.m. (Levis) put the
  start of the 20-minute service at about 4.20. Night: Quebec 12.30, 1.00, 2.00, 3.00, 4.00; Levis 12.10, 12.40, 1.40, 2.40, 3.40 (3.40 CN-printed). Crossing 12 min
  (estimate). 129 crossings a day. Boats: three in the 20-minute service (Quebec :00 -> Levis :12, out of Levis :30 -> Quebec :42, out again at :00: an hour round
  for each boat), two in the half-hourly hour, one at night. Vessel names not known (not shown).

## Version 102 (30 October 2026): CN page 1124 - Tables 76, 77, 77a, 78, 78a
- Scans (Brendan, 30 Oct): page 1124 (p1124_*.png). Script: scratchpad on/t076.py.
- on_cn_t076: Ottawa (Union) - Arnprior - Renfrew - Golden Lake - Barrys Bay - Madawaska - Whitney: 89 (Mon - Sat) / 90 (Mon - Sat, on to Montreal as No. 50), 389 (Sat) / 390
  (Sun), mixed M219 / M220 (Fri) and M221 / M222 (Tue) Barrys Bay - Whitney. on_cn_t076p: Golden Lake - Pembroke connections printed in the 89 / 90 columns (numbered
  89 / 90: see the to-do on connecting-train numbers). Rock Lake and Two Rivers printed with no trains.
- on_cn_t078: Algonquin Park - Scotia - Parry Sound: 139 (MWF, June 28 - Sept. 6) / 140 (TThS, June 26 - Sept. 4) Algonquin Park - Scotia; 264 (MWF, June 28 - Sept. 3)
  Parry Sound - Scotia; mixed M263 (Sat) Algonquin Park - Scotia - Parry Sound. M264 (Mon, Fri) "will not run June 28 to Sept. 3": not entered. DOUBT: M263 has no such
  mark and is entered. on_cn_t126g (Algonquin Park sections read from Table 126) DELETED. Link: OA&PS main line without a stray vertex near Edgington (12 km spike).
  OA&PS Parry Sound / South Parry = the CN stations of Table 122 (same points in the collection).
- on_cn_t078a: Glen Robertson - Vankleek Hill - Hawkesbury, mixed M217 / M216 (Mon - Sat). Link: Vankleek line tied to the main line at Glen Robertson (273 m).
- on_cn_t077a: Montreal - Val Royal - St. Eustache-sur-le-Lac - Fresniere - St. Benoit - Grenville - Hawkesbury: 81 (Mon - Fri), 85 (Sat), 83 (Sun) / 82 (Mon - Sat),
  84 (Sun), with Table 77's suburban stops. Link: Hawkesbury station piece tied to the L'Orignal subdivision (about 380 m). Hawkesbury is one CN station for 77a and 78a.
- on_cn_t077: Montreal - Mount Royal - Val Royal - St. Eustache-sur-le-Lac - Pine Beach - Roger Beach - St. Joseph du Lac - Calumet Beach: 49 trips, nearly all motor
  trains; Calumet Beach service June 20 - Sept. 4. Trains whose Calumet part runs on fewer days are entered twice (S = the other days, to St. Eustache only: 359, 361,
  358, 360, 368). Unnumbered: the "additional trains" (Montreal 5.00 p.m. ex Sun, 8.15 p.m. Sun; St. Eustache 9.20 p.m. Sun) and the Saturday St. Eustache 2.00 p.m.
  - Calumet Beach run printed in No. 85's column. St. Eustache-sur-le-Lac = the collection's "St. Eustache (Junction)" station (Deux-Montagnes); Calumet Beach placed
  at Pointe-Calumet on the collection's "Pointe Calumet gravel pits spur" (APPROXIMATE, by the printed 5.6 mi).
- on_cn_t070: Mount Royal, Val Royal, Bigras Island, Laval sur le Lac, St. Eustache-sur-le-Lac rows added from Table 77 for 91, 92, 100.
- (Version 103, Brendan) Track gap on the tunnel line between Monklands and the Vertu wye: a long straight route stretch straddling the start of a line's own
  (not-shared) segment took the 'none' owner of its midpoint and went undrawn. page_template.html now cuts each route stretch at segment boundaries before
  splitting the track into owner runs (page only; ab_lines' own 'drawn' bookkeeping for later lines still works point by point: to fix if it bites).

## Version 104 (30 October 2026): CN page 1125 - Tables 79, 79a, 80, 81a, 81b, 81f
- Scans (Brendan, 30 Oct): page 1125 (p1125_*.png). Script: scratchpad on/t079.py.
- on_cn_t079: Toronto (Union) - Sunnyside - Oakville - Burlington - Hamilton (James St.): down 77, 101, 17 The Inter-City Limited, 73 (Sat), 85 (Sat), 83, 183 (Sun),
  79, 81 (Mon - Fri), 5, 89 The Maple Leaf, 15 The International Limited, 187 (Sat night), 9; up 74, 76, 94 The Maple Leaf, 14 The International Limited, 80,
  6 The Inter-City Limited, 92, 18, 108, 16. Montreal times (the CN Montreal - Toronto table, not in hand; 15, 187, 9 from Windsor Station) in the notes.
- on_cn_t079n: Hamilton (James St.) - Grimsby - St. Catharines - Merritton - Niagara Falls, Ont. - boundary on the bridge to Suspension Bridge, N.Y. (the end of the
  collection's Great Western main line): 102, 86, 186 (Sun), 90 The Maple Leaf, 184 (Sun, from 187), 84 (to Niagara Falls) / 93 The Maple Leaf, 95, 91, 107. The number
  changes at Hamilton (101/102, 83/86, 183/186, 89/90, 187/184; 93/94, 95/6, 91/92, 107/108): separate trips until the run-through join. U.S. connections in the notes.
- on_cn_t079a: Victoriaville - Aston Jct. - St. Gregoire - Des Ormeaux - Ferry Wharf (= the Trois Rivieres (Ferry) stop of Table 65): 137 / 138. They are the same
  numbers as Table 65's Montreal - wharf trains: 138 Montreal -> wharf -> Victoriaville, 137 Victoriaville -> wharf -> Montreal, reversing at the wharf (join later).
  on_cn_t065: the wharf row moved to 91.7 mi (Table 79a: 0.4 mi past Des Ormeaux); 137's wharf departure ~5.10 p.m.
- on_cn_t080: Brockville (Union) - Athens - Forfar - Westport mixed M335 (Tue Thu Fri), M339 (Wed Sat, Forfar - Westport) / M336 (Tue Fri, Westport - Forfar), M340 (Sun Tue Thu).
- on_cn_t081b: Forfar - Sydenham - Yarker - Napanee mixed M445 / M446 (Mon - Sat), M337 (Tue Fri) / M338 (Wed Sat).
- on_cn_t081f: Picton - Trenton - Trenton Jn. - Belleville mixed M353 / M351 (MWF; printed 353-354, 351-352). Trenton Jn. miles not printed (32.0 estimated).
- on_cn_t081a: Madoc - Madoc Jct. - Belleville mixed M364 / M365 (TThS).
- Track: links for the Great Western main line Hamilton - Niagara Falls and the Madoc subdivision Madoc Jct. - Madoc (both dropped by the abandonment filter because
  their notes mention later abandonments). Places: Hamilton (James St.) = the collection's '2nd Hamilton station' (-79.86457, 43.26584; Brendan); boundary at the end of the GW main line at the Niagara River bridge (-79.05833, 43.10923); CN Burlington on the main
  line at the junction (Freeman), by the printed miles (the collection's Burlington is on the old branch to the lake), APPROXIMATE. Sunnyside: one station with the CP
  trains (CP_SUNNYSIDE, SHARED). St. Catharines and Niagara Falls, Ont. by their mileage (their points did not fit the track).
- (Versions 105 - 106, 31 Oct, Brendan) Trenton station is off the main line; the main-line trains called at Trenton Junction. Brendan's point (44.09969, -77.57823,
  on the collection track where the Trenton subdivision, Central Ontario and Rideau subdivision lines meet) is TRENTON station (CN hand point); Trenton Junction is
  the collection's point on the main line. (Version 105 had them the wrong way round.)

## Version 107 (31 October 2026): CN Table 82 Montreal - Toronto (pool trains) and the Thousand Islands Railway
- Scans (Brendan, 31 Oct): Table 82 (two halves) and the pool-train signs. Script: scratchpad on/t082.py.
- on_cn_t082 (Montreal Central - Toronto Union): down 77 (Sun Tue Thu, May 30 - Sept. 19, Montreal - Prescott wharfs), 17 The Inter-City Limited, 19, 5 The La Salle,
  9 (Mon - Fri, Belleville - Toronto), 109 (Sun, Belleville - Toronto), M445 (Napanee - Belleville, from Forfar); up 14 The International Limited, 10 (Mon - Sat,
  Toronto - Belleville), 18 (Mon - Sat) and 118 (Sun, on as 18 from Brockville), 16 The Maple Leaf, 78 (Sun Tue Thu), M446 (Belleville - Napanee).
  on_cn_t082b: 25 / 26 Montreal (Bonaventure) - Coteau - Cornwall - Brockville (all stations). NOT ENTERED: pool 15 / 6 (Windsor Station, on_cpcn_t049) and 21 / 22
  (via CP lines, on_cp_t050). Ottawa connections (by Coteau, Table 75; Ottawa - Brockville), Valleyfield, Prescott - Ogdensburg ferry: in the notes.
  DELETED: on_cn_t061c (5, 14, 18, 19, 78 Montreal - Coteau) and on_cnpool_t049 (held pool trains). Conditional stops as flag stops.
- Thousand Islands Railway (rail 'ontir', kind K, agency TIR, colour #7a5a2e Claude's pick; on_tir_t082.csv): Gananoque - Gananoque Junction over its own line to
  Thousand Islands Jct. and the CN from there; Gananoque Junction = the CN station (shared stop). 8 unnumbered daily trips named "Susan Push", at the Gananoque times
  printed in Table 82 (Via T.I.Ry.) with junction times estimated (~15 min): 12.20 / 1.10 p.m. (No. 5), 1.20 / 2.15 p.m. (No. 14), 12.30 / 1.15 a.m. (No. 19; DOUBT: 1.15
  arrival only 7 min after the train's 1.08), 1.40 / 2.40 a.m. (Nos. 18 / 118). One engine covers all eight.
- Track: Cornwall - Cardinal is the pre-Seaway line (flooded 1958); the collection's pieces for it are crude (vertices up to 12 km apart), so Cornwall - Wales and
  Aultsville - Morrisburg are drawn as straight estimates. Mille Roches, Moulinette, Cardinal have no points (by mileage). Port Hope - Newcastle traces 17.6 mi for 15.6
  printed: CHECK the route there.
- Kingston (Brendan): the 1948 station is at 44.25389, -76.48477 (the collection's point, CN_KINGSTON, used by the pool and CN trains); the later VIA station further west did not exist.
- (Version 108, Brendan) Pre-Seaway main line: CN Cornwall = the collection's '1st Cornwall station', Morrisburg = '1st Morrisburg station', Cardinal = Cardinal/Edwardsburg
  (hand points; Iroquois by mileage, its point is the relocated town's). CN Tables 82 / 82b and the CP pool trains 15 / 6 (on_cpcn_t049) now run on the old line
  Cornwall - Cardinal. Aultsville - Morrisburg stays a straight estimate (the collection's old-line trace is very coarse there). St. Catharines (Great Western
  station; the other point was the Welland Railway's) and Niagara Falls, Ont. (GW station) now hand points; Niagara Falls - boundary 0.2 mi straight (the GW
  main line ends at the station).

## Version 109 (31 October 2026): CN Tables 90 (Toronto - London - Windsor / Sarnia) and 91 (Trenton - Maynooth); page 1127
- Scans (Brendan, 31 Oct): page 1127 (Tables 90, 91, 92 header; signs). Script: scratchpad on/t090.py (reads the Table 79 cells; on_cn_t079.csv was trimmed by it: do not rerun).
- on_cn_t090: Toronto - Hamilton (James St.) - (back out by Bayview Jct.) - Dundas - Brantford - Paris - Woodstock - London, whole trips with Table 79's Toronto - Hamilton
  stops: down 15 The International Limited, 5 The La Salle, 83 (ex Sun), 183 (Sun), 73 (Sat), 77 (ex Sun), 17 The Inter-City Limited, 9; up 14, 80, 6, 18 (ex Sun), 118 (Sun),
  16 The Maple Leaf. Their Table 79 columns REMOVED from on_cn_t079 (left there: 101, 85, 79, 81, 89, 187 / 74, 76, 94, 92, 108).
  on_cn_t090b: 75 (printed 75-83), 82, 20 The Ontario Limited: Toronto - Bayview - Dundas - London, not calling at Hamilton.
- on_cn_t090w: London - Glencoe - Chatham - Walkerville - Windsor: 105 La Salle, 83, 183, 117 Inter-City, 9 / 10 International, 12 Inter-City, 18, 118, 16 Maple Leaf.
  Windsor - Detroit (1.6 mi in about 45 min: across the river) NOT built, Detroit times in the notes: ASK Brendan (car ferry or tunnel).
- on_cn_t090s: London - Strathroy - Wyoming - Sarnia - boundary in the St. Clair Tunnel: 15, 5, 17, motor 605, 621 / 14, 6, 20, motor 606, 620. Petrolia: bus connections
  (not built); Table 92 (Wyoming - Petrolia) body not in the scans.
- Trains that split or change number at London (5 / 105, 17 / 117, 75 / 83, 12 / 6, 10 -> via Stratford) are separate trips per section (run-through join to-do).
- on_cn_t091: Trenton - Trenton Jn. - Marmora - Bannockburn - Ormsby Jn. - Coe Hill - Bancroft - Maynooth mixed: M313 (MWF, Trenton - Bancroft), M315 (Fri), M321 (Wed)
  Bancroft - Maynooth / M314 (TThS, Bancroft by Coe Hill to Trenton; Coe Hill arrival estimated), M316 (Sat), M320 (Wed). Miles run through the Coe Hill branch and back.
- Track: the Great Western main line London - Windsor (8 collection pieces) re-added as links (dropped by the abandonment filter; piece 23 London - Chatham is very coarse,
  trusted); pre-Seaway line Cornwall - Cardinal: the collection's eastbound and westbound pieces replaced by one line (they never met, so Aultsville - Morrisburg was a
  straight; Brendan: trust the file, it was very straight). Places: Windsor = the GW station at the river; Sarnia station; boundary at the end of the Sarnia branch
  (APPROXIMATE, 0.3 mi from Sarnia for 1.5 printed); Chatham, Brantford, Marmora by mileage.

## Version 110 (31 October 2026): CN Tables 98, 99, 100, 103 (the page after 1127)
- Scans (Brendan, 31 Oct): Tables 95 (Port Huron - Chicago: US only, not built), 98, 99, 100, 103 and the signs. Script: scratchpad on/t098.py.
- on_cn_t098: Beeton - Alliston - Creemore - Collingwood mixed M391 / M394 (ex Sun).
- on_cn_t099: Palmerston - Listowel - Wingham (CN, not the CP station) - Lucknow - Kincardine: 177, M331 / 176, M332 (ex Sun). Kincardine placed at the end
  of the collection's branch (no station point there; APPROXIMATE).
- on_cn_t100: Lindsay - Fenelon Falls - Kinmount - Howland - Gelert - Haliburton: 393 (Sat, summer), 89 The Highlander (Sat), M395 (Tue Thu), M389 (MWF; Lindsay - Watsons
  times not printed, taken from 391 as estimates) / M388 (printed a = MWF; ASK), M392 (Sat), 87 The Highlander (Sun).
  on_cn_t100b: Lindsay - Howland - York River - Bancroft (the old IB&O, joining the Central Ontario line at York River): M391 (Tue Thu; Sat leaves Howland 3.40), M323 (TThS).
  The branch miles are printed FROM HOWLAND (York River 50.9, Bancroft 53.7); entered from Lindsay. Howland - York River takes about 4 1/2 hours each way as printed.
  Names: Kinmount (Victoria) = CN_KINMOUNT_ONT (CN_KINMOUNT is the Minnesota one); Richmond (Carleton) = CN_RICHMOND_ONT (not Richmond, Que.); Lindsay at the CN (Victoria Railway) station, not CP_LINDSAY; Howland = Howland Junction station.
- on_cn_t103: Ottawa (Bank Street) - Richmond - Smiths Falls (C.N. Station) - Portland - Forfar mixed M445 / M446 (ex Sun; on to / from Napanee in on_cn_t081b). The Table 103
  pool trains are already in the CP files.
- To come from Brendan: the Windsor - Detroit CN car ferry details (Brendan: it is a CN ferry in this era); points for Chatham, Brantford, Marmora, Bronte, the Sarnia tunnel border.
- FOUND (31 Oct): stop ids shared by two far-apart stations of the same name (the feed sends trips to the wrong place): CN_ROSEDALE, CN_ARMSTRONG, CP_HAMMOND,
  CP_STRATHMORE, CP_BROOKS, CP_ERSKINE, CP_BUFFALO, CP_ROSEDALE, CP_GLENWOOD, CN_STE_ANNE, CN_CARDINAL, CN_ELGIN, CN_LAURIER, CP_DOUGLAS, CP_OGEMA, CP_GLADSTONE,
  CP_DRAKE, CP_ROCKHAVEN, CP_EAU_CLAIRE, CP_LAKESIDE (and near-twins CP_MCAULEY, CP_ROSETOWN_JCT). Kinmount and Richmond fixed in Version 110; the rest: offered to
  Brendan as one general fix (a distinct id when the same name is more than about 5 km away).
- Version 111 (31 Oct): split_stops.py (run at assembly after merge_stations): a stop id used by places more than 5 km apart gets one id per place (old id + line key,
  e.g. CN_CARDINAL_ONCN082); names on the page unchanged (Brendan: unique ids, not visible). 21 split; the B.C. place keeps the old id. 5522 stops.
- Windsor - Detroit (Brendan, 31 Oct): a CN TRAIN FERRY, coaches roll on and off to CN's Detroit terminal (Brush Street). Model: the Table 90 Windsor trains carry on over
  the river on a water crossing line (no boat, no track drawn), with holds for loading / unloading, to the border. CN had no tunnel access; buses only from 1955.
  BUILT in Version 112 (below).

## Version 112 (31 October 2026): Windsor - Detroit CN train ferry
- Brendan's KMZ (USGS quad 1947): Windsor ferry track (lead off the GW main to the slip), Windsor wharf (-83.03400, 42.32190), Detroit wharf (-83.03763, 42.32825),
  Detroit Brush Street station (-83.03976, 42.32851). Links added: 'CN Windsor ferry track' (own cn) and the crossing (own 'water': Windsor slip to mid-river, a smooth
  quadratic curve bowed about 150 m downstream / west; border at mid-course (-83.0374941, 42.3245451), APPROXIMATE).
- Page: a track run whose owner is 'water' is drawn as a dotted water line (like steamer lanes), no track; the train itself crosses (no boat).
- on_cn_t090w: rows Windsor Ferry Slip (110.4) and International Boundary (Detroit River, to Detroit, Mich.) (110.7) added (scratchpad patch; t090.py is NOT rerun).
  Times from the printed Windsor - Detroit interval I (40 - 65 min): to Detroit: Windsor ar T, lv T+0.11I, slip ar T+0.22I, lv T+0.55I, border T+0.67I; from
  Detroit mirrored (Windsor lv as printed). Windsor departure / arrival and the slip and border times estimated.
- The route reverses at Windsor station and runs back about 0.4 km along the main line to the slip (the path-finder ties the slip end to the main line, so it does not
  use the full length of the ferry lead). Detroit end (slip, Brush Street) in the notes only.

## Version 113 (31 October 2026): the Windsor - Detroit ferry finished (Brendan: fix the jump, include the Detroit side)
- on_cn_t090w now runs to Detroit (Brush Street) (Brendan's point -83.03976, 42.32851), by Windsor Ferry Slip (110.5) and Detroit Ferry Slip (111.0); the border stop is
  gone (the trains cross it). Rows made by scratchpad on/t090w_ferry.py from the Version 111 file (copy kept: scratchpad on_cn_t090w_v111.csv). Times: Windsor ar T,
  lv T+0.11I, Windsor slip T+0.22I - T+0.5I, Detroit slip T+0.75I - T+0.89I, Brush Street T+I as printed (mirrored from Detroit); I = printed Windsor - Detroit.
- Links (property net: true): Windsor ferry track, the crossing (own water, the whole course, bowed about 150 m downstream), the Detroit slip lead (east along the river)
  and the Brush Street station track (trains reverse at the lead's end). Trains reverse at Windsor station, run back to the ferry track junction and down the lead.
- on_lines: net links go into the graph as kind 'x' (a copy of ab_lines.make_graph, _make_graph): tied only at their loose ends, and traces are not tied onto them
  (the Great Western main line link tied itself to the Windsor slip end, 36 m away). ab_lines.py itself unchanged.
- Careful: the Quebec - Levis and Trois Rivieres ferry crossings are links named '... ferry crossing (Claude)': do not filter links by the word ferry.

## Version 114 (31 October 2026): page 1129, CN Tables 113, 113a, 114, 115, 119, 120, 121
- Script: scratchpad on/t113.py (also rewrites on_cn_t126d.csv; the old copy: scratchpad on_cn_t126d_v113.csv).
- on_cn_t113: Toronto - Stouffville - Uxbridge - Blackwater - Manilla - Lindsay - Peterboro - Millbrook - Port Hope: 92 / 95 (ex Sun), 88 The Highlander (Sat, Toronto - Lindsay; on as 89).
  on_cn_t113b: Toronto - Lindsay - Peterboro - Campbellford - Madoc Jct. - Belleville: 94 / 93 (ex Sun). Madoc Jct. - Madoc 364 / 365 = on_cn_t081a (same times).
  on_cn_t113h: The Highlander Sundays (87 from Haliburton, then 85): Lindsay - Lorneville - Blackwater - Toronto (Tables 115, 113a, 113 joined).
  Not entered: 84 and the first 85 - 87 (cancelled June 27 - Sept 5); 148 (113a, same). Table 119 = 10 / 92 / 95 / 5 (nothing new).
- on_cn_t113a: Blackwater - Lorneville - Beaverton East - Orillia - Coldwater - Midland: motor 603, 605 / 602, 604 (ex Sun), 107 / 106 (Sundays, summer). Midland Dock (603 in
  summer, no time) not entered (no point for it). on_cn_t126d now only 45D and 42D with the Orillia - Midland stations; 41D, 44D, 38D were 603, 604 and 106.
- on_cn_t114 Peterboro - Lakefield M373 / M372; on_cn_t115 Lindsay - Lorneville - Coboconk M387 / M386 (MWF), motor 601 / 606 (ex Sun).
- on_cn_t120 Brantford - Norwich Jct. - Norwich - Otterville - Norwich Jct. - Tillsonburg - Tillsonburg Jct.: M329 (with 331, 330, 333 round the loop) / M328 (ex Sun).
  READING: 328 leaves Norwich Jct. 5.15 and is at Norwich 5.25, printed in the Otterville sections with no Otterville time: entered as going round by Otterville
  without stopping (ASK Brendan; else Norwich Jct. - Norwich direct).
- on_cn_t121 Hamilton (James St.) - Caledonia - Jarvis - Simcoe (North / South) - Port Rowan 233 / 238; on_cn_t121d Simcoe (South) - Port Dover 236 / 235;
  on_cn_t121t Jarvis - Simcoe (North) - Delhi - Tillsonburg - Aylmer - St. Thomas M355 / M356 (ex Sun).
- Track: links re-added (dropped by the abandonment filter for notes about other sections): Toronto & Ottawa Ry. Blackwater - Manilla Jct. and Omemee - Peterboro;
  Hamilton & Lake Erie Hamilton - Caledonia - Jarvis (5 pieces; Jarvis - Port Dover, abandoned 1935, left out). Places: Blackwater = Blackwater Junction station,
  Manilla = Manilla Junction station, Brechin = the Midland Ry. point; Schepeler by mileage (the collection's line there is a 9.6 km straight).
- To check with Brendan: which Peterboro point is the 1948 CN station (by mileage now); No. 95 Campbellcroft 4.27 - Carmel f4.32 (5.2 mi in 5 min, as printed).
- TO CHECK (Brendan, 31 Oct 2026, 23:20): the CN Port Dover routing (on_cn_t121d Simcoe (South) - Port Dover, 236 / 235: traced 8.1 mi for 7.5 printed; Simcoe (South) by mileage).

## Version 115 (1 November 2026): Brendan's answers to the to-do list
- Hand points (on_lines HAND, all CN files): Chatham (the GW station; force Northwood - Chatham, the collection's line there is coarse and long), Brantford
  (Brendan's point, not in the collection), Marmora (the Central Ontario station), Kincardine (the collection's "Kinkardine" point), Peterboro (the Midland Ry.
  point, the primary station in 1948), Port Hope (the GT main-line station; Port Hope (Main St.) on Table 113 = the Midland Ry. station). Brantford (Colborne St.)
  on Table 120 at Brendan's point. CP Table 69: Embro, McConkey at their points (force: the printed miles disagree with the line); Ostrander = the CP Springford
  point, Kinglake = Kingslake.
- Track: the GT main-line old alignments by Port Hope ('Re-alignment.') and Bowmanville ('Abandoned mainline.') dropped (realigned 1900 - 1911); the
  Peterborough & Chemong dropped (Lakefield trains take the Millbrook - Lakefield branch); a Port Hope crossover between the collection's two main-line tracks
  (they meet only at their far ends); St. Clair Tunnel trace (Brendan) to the border mid-river, Sarnia = the CN Sarnia Tunnel station (was the Pere Marquette
  point); Table 56 border at the end of the International Railway Bridge track (Brendan's point); Midland Dock 0.2 mi along the Canada Steamship Lines siding.
- Timetables: M389 Lindsay - Watsons times (Brendan's reading); CP No. 20 (on_cp_t049w) re-entered from Brendan's scan (was one row off); Midland Dock call of 603.
- Brendan confirmed: M388 is a; 328 by Otterville (table heading "via Norwich and Otterville"); No. 95 as printed; M263 stays; TIR No. 19 as printed; Laviolette
  in 1948; Table 65 OK; Sorel trains at the main St. Hyacinthe station (already so).
- Manson - McAuley trace (Brendan, 1 Nov): the same line as traces/saskatchewan/kirkella_mcauley.geojson (not added twice). skcp107b still straight Manson -
  Welwyn: McAuley (trace end) is 9.0 mi from Manson for 5.1 printed, and there is no track McAuley - Welwyn.

## TO DO (1 November 2026, replaces the lists above) - SUPERSEDED 9 Nov 2026: the open items are in TODO.md (merged with OPEN_QUESTIONS.md)
- TO CHECK (Brendan): CN 122 / 126 Camp Borden (Brendan to trace); L&PS Colborne St., Philip St., Elm St., Stop 7, No. 37 St. Thomas; CP Table 73 No. 50 Elma
  (8.09 printed) and Crest; CP Table 69 Bennington, Lind (by mileage); CP Table 107 McAuley - Welwyn; CN Port Dover routing (Simcoe South - Port Dover).
- TO CHECK (Brendan, 2 Nov 2026): Iberville, CN Table 72: keep "lve. Iberville (C.P.Ry.) 25.3" only as the timing point after the reversal at the junction, or drop the row
  (Brendan doubts the trains ran into the CP station; trace of the short CN link up to the CP); NYC Tables 6 / 11 readings: 364 St. Thomas 11.28 - Aylmer p11.33
  (10.7 mi in 5 min), 366 Lythmore f4.23 - Cayuga 4.25, M362 Charing Cross 6.58 - Fargo 7.25; the Detroit River Tunnel portal and border point (APPROXIMATE, Brendan
  to trace); the Table 44 Petrolia / Oil Springs branch miles (estimated); Otterville.
- TO DO (Brendan, 3 Nov 2026): Canadian Pacific Car & Passenger Transfer Co. (the Prescott - Ogdensburg car ferry across the St. Lawrence).
- TO DO (Brendan, 4 Nov 2026): CN Peebles - Handsworth (sk_cn_t162; Saskatchewan): the intermediate stops (the table prints only Peebles and Handsworth).
- DONE (Version 135): the Cobourg - Genesee (Rochester) car ferry across Lake Ontario.
- BUILT in Version 140 (staged 4 Nov 2026): CN Table 124 Ridgeway at Brendan's point (-79.051745, 42.882312) (it had been placed by mileage on the line further
  north, so the trains ran the wrong way to Port Colborne); a short link across the gap by Fort Erie Junction station (Brendan: the Dunnville division
  yard track to the GTR 1873 connector), so the trains take the Buffalo & Lake Huron. Dry run: 116.2 / 114.9 mi, all on track (Fort Erie - Ridgeway 9.5 / 8.9).
- BUILT in Version 140 (staged 5 Nov 2026): H&LB landings not listed in the Official Guide shown as minor (lob_build MAJOR: Huntsville, Dorset, and the
  two Portages as the Flyer's ends; Brendan to say if the Portages should be minor too).
- TO DO (Brendan, 7 Nov 2026): check the Montreal suburban trains against the CN Montreal employee timetable of June 20, 1948:
  https://www.traingeek.ca/files/19480620-ett-montreal-16.pdf
- DONE (7 Nov 2026): the CN special train for westbound C.S.L. passengers is CN Table 82 No. 77 (Sun, Tue, Thu, Montreal 8.50 a.m. - Prescott 11.40).
  Brendan (CN employee timetable, June 20, 1948): 77 leaves the CN main line at Prescott Junction for the CP line into Prescott, by the wharf. Moved to its own
  file on_cn_t082d.csv (out of on_cn_t082.csv), ending at Prescott (C.P.R. Station) = CP_PRESCOTT (shared stop, SHARED ('oncn', 'prescott c p r')); connector
  "Prescott Junction" (estimated curve, south-east quadrant, CN NE leg to CP south leg) in ontario_quebec_links.geojson. Dry run 114.9 traced / 115.1 (est.), on track, ends on CP.
- WAITING ON BRENDAN: Quebec Railway, Light & Power; the Stratford table (No. 10); the Camp Borden trace; the remaining steamship points and waterways; the rest
  of the Official Guide pages.
- BUILD: run-through joins (London, Hamilton, North Bay, CN 3 / 4, CP / TH&B at Hamilton, Cataract); numbering of connecting sections (wait for the branch tables);
  Trois Rivieres south-shore landing times vs the ferry.
- IDEAS (considering only): streetcar texture; North Yonge interurban.
- FOUND (1 Nov, after Version 115): stations a little off the track get an in-and-out stub on the route (the train runs to the point and back): about 150
  cases in Ontario and Quebec, mostly 30 - 150 m, a few large (CP Kipawa 603 m, Ville Marie 739 m, Foster 461 m, St. Basile 438 m, Leaside 328 m; CN Windsor
  264 m is the ferry reversal, intended). Offered to Brendan as one general fix (stop on the track beside the point instead of running out to it).

## Version 116 (1 November 2026)
- Chatham: the collection's Great Western pieces through Chatham never reached the station (trains ran 2 km past and back: the 2.9 mi extra Brendan saw);
  the two duplicate 2-point links replaced by one net link through the station (end of the coarse London - Chatham piece, the station, the start of the
  Chatham - Windsor piece). Force removed. oncn090w 111.8 traced / 111.5 printed.
- CP 159 / 160 (skcp107b): McAuley - Welwyn IS in the NRWN (CP Rocanville subdivision, mb_all.json; it passes 44 m from the end of Brendan's Kirkella -
  McAuley trace). The straight came from the printed miles: Manson - McAuley 5.1 printed, 8.9 on the track. Hand points (sk_lines HAND) Kirkella, Manson (CGN,
  on the trace), McAuley (trace end); force Kirkella - Manson - McAuley - Welwyn. All on track (315.7 traced / 303.9 printed).
- STUBS (Brendan: fix, prairies too): stubs.py at assembly (after split_stops): where the route runs out to a station point and straight back (up to 800 m),
  the stub is cut, the station stops on the track where the stub left it, and the chains close up (viz route, stations, segments; GTFS shapes, stop_times
  shape_dist, stops.txt position). Kept: real reversals (the train leaves the way it came, heading turned more than about 100 degrees) and KEEP (Windsor ferry).
  Only lines whose GTFS route id is their key (all Ontario, Quebec, prairie, Alberta, Washington steps). About 267 cut; the largest: St. Gregoire 776 m, Fassett
  594 m, Peterboro 456 m, N.Y.C. Depot (St. Thomas) 442 m, Winagami 404 m, Hammond 371 m, Roblindale 336 m, Oriole 332 m, Maple Creek 311 m, Oak Lake 272 m.
- LEFT (about 90 stations): out-and-back stubs where the route turns back the way it came, kept as possible real reversals: e.g. Coe Hill (real),
  Trenton Junction, Bridge Street (Montreal, 232 m), Leaside 328 m, St. Basile 438 m, Foster 461 m, Kipawa 603 m, Ville Marie 739 m, Bulyea 459 m, Brandon
  387 m, Battleford 320 m, Avonlea 735 m; over 800 m not touched (Prinham 2.7 km, Schuler 1.3 km, Virden (107a) 1.0 km, Kennewick 1.0 km). To review with Brendan.
- Brendan (1 Nov): CN Brandon and Battleford reversals are real (added to stubs.KEEP; they were already kept). The rest of the list still to review.
- Version 117 (1 Nov): Bridge Street (Montreal) hand point moved onto the line the trains run (-73.551793, 45.485113): the old point sent every train from
  Central Station past it toward the Victoria Bridge and back (Montreal - St. Lambert 1.1 mi shorter now). Brendan: Bridge Street was an error he meant to fix;
  the exact 1948 station position still to confirm.
- stubs.py: a station whose stop id is shared with another railway is never moved (the cut had pulled the L&PS N.Y.C. Depot at St. Thomas off the NYC depot,
  Brendan); KEEP adds ('onlps001', 'N.Y.C. Depot'). 266 cut.

## Version 118 (1 November 2026): page 1130 (Tables 123, 124, 125; Table 122 already in)
- Script: scratchpad on/t123.py. on_cn_t123 Hamilton (James St.) - Burlington - Milton - Georgetown - Beeton - Allandale - Barrie, motor 660 (- 661) / 662 (- 663),
  ex Sun; Toronto - Georgetown connections in the notes; Allandale 11.00 - Barrie 11.38 as printed. Burlington by the collection (Aldershot - Burlington 3.7 mi
  traced for 2.9; which Burlington station the H&NW trains used: to check).
- on_cn_t124 (table number cut off in the scan; between 123 and 125): Fort Erie - Port Colborne - Dunnville - Caledonia - Brantford - Paris - Tavistock - Stratford,
  mixed M219 / M218 ex Sun. Black Rock: freight only (not entered). Fort Erie - Port Colborne traces 21.1 for 19.0.
- on_cn_t125 London - Exeter - Clinton Jn. - Clinton - Goderich, motor 603 / 604 ex Sun (same numbers as the Table 113a motor trains, other line).
  London, Huron & Bruce London - Clinton re-added as links (dropped by the abandonment filter for Clinton - Wingham Jct., 1941).
- Version 119 (1 Nov): Table 123 Burlington = the Table 90 station at the junction (-79.815227, 43.338803); the trains had run 1.8 km out to another
  Burlington point and back (Brendan's screenshot). 93.4 traced / 92.6. Table 124 Fort Erie: on the Canada Air Line beside the CN station (a vertex added by
  a net link); it had snapped to the Canada Southern main 14 m away and run to the bridge and back (Brendan). Fort Erie - Port Colborne 20.3 / 19.0.

## Version 120 (1 November 2026): page 1132 (Tables 127, 128, 136, 137, 138, 140)
- Script: scratchpad on/t127.py (also cuts on_cn_t126m to Toronto - Allandale); t123.py rerun for Table 125.
- on_cn_t127 Toronto - Brampton - Georgetown - Guelph - Kitchener - Stratford - St. Marys - London: down 39 (ex Sun), 139 (Sun), 37 (to Stratford), 175 and 27 (to
  Guelph), 11 (Mon - Fri), 111 (Sat), 29, 137 (Sun, to Stratford); up 10 (from London; the International Limited section - the "Stratford table" Brendan was to send),
  28, 34, 138 (Sun) from Stratford, 172, 36, 142 (summer Sun) from Guelph, 40 (daily, from London).
- on_cn_t127g Stratford - Mitchell - Seaforth - Clinton - Goderich: 37, 35 / 28, 34. Table 125 motor trains 603 / 604 now London - Clinton only: their printed
  Clinton - Goderich times are Nos. 35 / 34.
- on_cn_t127s Stratford - St. Marys Jct. - Lucan - Forest - Sarnia (CN Sarnia Tunnel station): motor 601 / 600.
- on_cn_t140 London - St. Marys - Stratford - Listowel - Palmerston: 170, 168 / 171 (Palmerston - London), 169 (Palmerston - Stratford; London by No. 29). Owen Sound
  (Palmerston - Owen Sound) in the notes.
- on_cn_t128 Palmerston - Mount Forest - Durham M333 / M334; on_cn_t136 Allandale - Elmvale - Penetang M397 / M398 (replaces on_cn_t126p, DELETED);
  on_cn_t137 Allandale - Collingwood - Meaford 63, 61 / 60 (e: Tue - Sat), 62, 160 (summer Sun); on_cn_t137c Allandale - Angus - Camp Borden 61 section / M396
  (replaces on_cn_t126c, DELETED; Camp Borden mile still estimated, Brendan to trace); on_cn_t126m cut to Toronto - Allandale (45 / 42; 41M, 44M, 38M removed).
  on_cn_t138 Parkhead - Wiarton M341, M337 / M336, M338 (Parkhead at the junction, APPROXIMATE).

## Version 121 (1 November 2026): pages 1133 - 1134 (CN Tables 143, 145; GTW Tables 146 - 154)
- Scans saved to dmr-sources (og1948_cnq/p1128_* to p1133_*, cp_t050_no20). Script: scratchpad on/t143.py.
- on_cn_t143 Hamilton (James St.) - Dundas - Lynden - Harrisburg - (St. George and back) - Galt - Preston - Hespeler - Guelph - Elora - Fergus - Palmerston - Harriston -
  Hanover - Chesley - Parkhead - Owen Sound: 173, 175 (from Guelph; Toronto - Guelph in on_cn_t127), M339 (Parkhead - Owen Sound) / 172 (to Guelph; on to Toronto in
  t127), 174 (to Hamilton), M340 (Owen Sound - Parkhead), 142 (summer Sun, Palmerston - Guelph). Link: GW original main Lynden - Harrisburg - St. George (part of
  collection piece 6028, dropped by the abandonment filter for Harrisburg - Alford, 1923). Brantford - St. George bus not entered.
- on_cn_t145 Palmerston - Harriston - Walkerton - Paisley - Port Elgin - Southampton: 179, M329 / 178, M330, 142 (summer Sun).
- GRAND TRUNK WESTERN (Michigan): TRANSCRIBED, NOT BUILT (United States): on_gtwfull_t146 (Durand - Bay City), t148 (Detroit - Port Huron), t149 (Jackson - Pontiac -
  Richmond), t150 (Detroit - Durand - Grand Rapids - Muskegon; Grand Haven mixed and the Muskegon - Milwaukee car ferry in its notes), t152 (Durand - Greenville),
  t153 (Pontiac - Caseville). Tables 151 (St. Thomas - Glencoe - Alvinston, Ontario) and 154: freight only.
- TO CHECK (Brendan): Parkhead station point (now at the junction of the Wiarton line, APPROXIMATE; used by Tables 138 and 143); St. George end of the stub.

## Version 122 (1 November 2026): Table 72 Iberville - Farnham by the CP (Brendan)
- Brendan: the direct CN (Stanstead, Shefford & Chambly) line Iberville - Farnham was abandoned in 1935; the trains run in to the CN Iberville station, north to
  the CP, reverse onto it and run over the CP to Farnham (CP station), then the CN again. Undoes Version 100's routing.
- on_cn_t072: Iberville split again: Iberville (CN station, 23.9; arrival down / departure up) and Iberville (C.P.) (25.3, = CP_IBERVILLE; departure down / arrival up)
  as printed. Collection piece 572 (desc "Main line from Saint-Jean to Farnham.") dropped; its St. Johns - Iberville part re-added as a link ending at the CN
  station; north from the CN station by the collection's East Richelieu Valley piece to the CP Adirondack line.
- The St. Johns - Iberville link now starts at the St. Johns station point (net link): the trains had run west to a wye and back first.

## Version 123 (1 November 2026): New York Central (Michigan Central) in Ontario; CP Windsor
- New railway key 'onmc' (label New York Central (Michigan Central), own nyc, agency NYC, pfx NYC; graph 'mc': NYC track only, box SW Ontario). Files on_mc_t*.csv.
  Script: scratchpad on/mc006.py. Scans: dmr-sources og1948_cnq/nyc_t006_t011_t044_*.
- on_mc_t006 (NYC Tables 6 / 11, the Canada Southern line, border to border): Detroit River Tunnel border (APPROXIMATE, straight link from the end of the Canada
  Southern main by the Windsor station; no trace) - Windsor (the '2nd Windsor station') - Essex - Ridgetown - St. Thomas - Tillsonburg - Waterford - Welland - Fort
  Erie - International Railway Bridge border (Brendan's point). East: 366 (motor, Windsor - St. Thomas a.m.), 366 (St. Thomas - Fort Erie p.m.), M362, 44, 8 The
  Wolverine, 364, 50 Empire State Express, 40 North Shore Limited (no Ontario stops printed: border times and St. Thomas estimated). West: 17 The Wolverine,
  33 New England Wolverine, M361, 365 (Fort Erie - St. Thomas a.m.), 365 (St. Thomas - Windsor p.m.), 35, 51 Empire State Express, 39 North Shore Limited.
  on_mc_t006n: 358 The Canadian - The Niagara (Windsor - Welland - Niagara Falls, Ont. - border at the bridge to Suspension Bridge).
  Not entered: the TH&B trains printed in these tables (in on_thb_t056), the Welland - Niagara Falls motor buses, The Detroiter 48 / 47 (no Ontario times), the
  Michigan-only trains. Several station points by mileage (Ruscomb, Comber, Fargo, Mull, Charing Cross, Ridgetown, West Lorne, Dutton, Cayuga, Edward: the
  collection points did not fit the line).
  DOUBTS: 364 St. Thomas 11.28 - Aylmer p11.33 (10.7 mi in 5 min) and 366 Lythmore f4.23 - Cayuga 4.25 as read; M362 Charing Cross 6.58 - Fargo 7.25.
- on_mc_t044 (NYC Table 44) St. Thomas - Alvinston - Oil City - Brigden - Courtright mixed M101 (MWF) / M102 (TThS), each split at the branch trips;
  on_mc_t044b Eddys - Oil Springs - Oil City - Petrolia Jct. - Petrolia: M105, M107, M103 / M104, M106, M108 (branch miles estimated).
- CP (on_cp_t049w): Windsor = the NYC Windsor station (Brendan: by 1948 CP trains used it; the old CP station was demolished in the 1930s); stop id NYC_WINDSOR
  (SHARED ('oncp', 'windsor')); force Walkerville Junction - Windsor (over the CP yard to the Michigan Central).
- Brendan doubts the Table 72 reversal into the CP Iberville station (asked how he reads it).

## Version 124 (2 November 2026): CP into Windsor over the Michigan Central connection
- Brendan: the Version 123 CP routing at Windsor was odd (up the CP yard toward the old ferry dock and back down the MC, then back to the station).
  New link (own cp, cost 0.8) "CP Windsor: connection from the CP main line to the Michigan Central, through the NYC Windsor station to the tunnel": the
  collection's CP Windsor siding that curves from the CP main line west of Walkerville onto the Canada Southern by the station, then the MC main through the
  station to the start of the tunnel link (ready for the trains to run on to Detroit). The force (Walkerville Junction - Windsor) removed.
  Dry run: 227.4 / 226.1 mi; Elmstead - Windsor now matches the printed 10.5; Walkerville Junction on its point.

## Version 125 (2 November 2026): scheduled speed beside Follow
- Page: the train panel's head shows "x m.p.h." right of the train number, beside Follow (Brendan, 2 Nov 2026: no explanation; period style "m.p.h.").
  segSpeed(): printed miles (station miles on the route; traced chainage if none) between the timed stops either side of the train (estimated / untimed
  stops skipped), from the departure time to the arrival time, rounded. Moving: the stretch it is on; standing at a station: the stretch ahead. Not shown
  for boats or at the terminus (B.C. Electric added the same day, by the traced track). Also a free data check (e.g. No. 364 St. Thomas - Aylmer).
- Ideas discussed, not built: through trains as linked trips (highlight end to end, one timetable with the hand-off row); multi-coloured pooled consists
  (CN / CP pool trains) and through cars from the Guide's equipment notes; a time-zone drop-down (Alaska - Newfoundland, plus "Local, as printed").

## Version 126 (2 November 2026): Selkirk Navigation Co., Lake Winnipeg (S.S. Keenora, M.S. Chicama II)
- boats_build.py, operator Selkirk Navigation Co. (livery 'snc', agency SNC, America/Winnipeg; colour Claude's pick #8A3B2B). A MODEL week (Brendan):
  from the advertisements only the Monday noon sailing from Redwood Dock and the Sunday Lockport cruise (2 - 8 p.m., 1937 ad); the rest estimated
  (about 9 mph, time at the calls for freight and flag stops, running through the nights). keenora_1948_notes.txt.
  snk: Keenora north Mon 12.00 Redwood Dock - Selkirk Wharf 3.00 / 4.30p - Gimli 9.00 / 10.00p - Hecla Island Tue 2.30 / 3.30a - Berens River 2.00 / 4.00p
  - Warren's Landing Wed 3.30a; south Thu 6.00a Warren's Landing - Grand Rapids 2.00 / 4.00p (a call, Brendan; no overnight) - Berens River Fri 4.30 /
  6.00a - Hecla 4.30 / 5.30p - Gimli 10.00 / 11.00p - Selkirk Sat 3.30 / 4.30a - Redwood Dock 8.00a. snl: Sunday cruise Redwood Dock 2.00p - Lockport
  4.00 / 5.30p - Redwood Dock 8.00p (Lockport by the St. Andrews Lock, APPROXIMATE). snc: Chicama II Wed Warren's Landing 7.00a - Norway House (HBC
  warehouse) 9.30 / 10.00a - Rossville 10.30a; back 3.00p - Norway House 3.30 / 4.00p - Warren's Landing 6.30p, over Brendan's trace
  (traces/manitoba/warrens_landing_norway_house.kml; the drawn water does not have this channel). Points: traces/manitoba/selkirk_navigation_points.kmz.
- Lanes: water_extra.py now adds the Manitoba part of saskman3 (Lake Winnipeg, the Red River) to water_extra.pkl (cached lanes unchanged).
- FIX: on_build.py rewrote gtfs/routes.txt with '\n' line endings (the csv files use '\r\n'): build.py then saw every row as changed, and rows that
  earlier steps added since on_build last ran landed above the header. Now kept with their endings.

## Version 127 (3 November 2026): Northern Navigation Co., the S.S. Noronic (Great Lakes)
- New step `nn_build.py` (needs on_build), line `nn`, GTFS route NN, agency NNC: one round trip a week, westbound from Windsor Fridays (NN-W, W_0000100), eastbound from Duluth
  Tuesdays (NN-E, W_0100000). Windsor (Government Dock) - Detroit - Sarnia (Pt. Edward) - Sault Ste. Marie (C.S.L. Dock) - Port Arthur (C.N.R. Dock) - Duluth (Northern Pacific
  Dock No. 4); 901.9 mi of lane. Timetable (a screenshot from Brendan, midsummer, Eastern time, Duluth Central; the weekdays are 1948's) and the ports: noronic_1948_notes.txt,
  traces/lakes/northern_navigation_co.kmz (Brendan's points). Eastern times are shown 3 hours earlier (one Pacific clock), Duluth's Central time 2 hours earlier.
- The Detroit call is the CN Windsor - Detroit car ferry slip (Brendan: the same pier): gid CN_DETROIT_FERRY_SLIP, one station for the boat and the ferry trains. That is why this is
  a step of its own after on_build, not part of boats_build.py (which runs before on_build and would have added a second stop with the same id). Detroit is printed on one side
  only each way, so it shows "est.".
- Lanes: the Great Lakes water (water_east.json, until now drawn only) is added to the lane mask inside nn_build.py (`sea._U`); sea.py, boats_build and its lane cache are untouched
  (boats_build stays "ok"). Own lane cache nn_legs.json. Grid by leg (60 m Windsor - Detroit, 100 m Detroit - Sarnia, 250 m the lake legs). Port Arthur - Sault Ste. Marie has three
  waypoints (Passage Island, mid-lake, off Whitefish Point): the raster path bends 45 degrees and cut the Keweenaw tip, and the layer has no Isle Royale.
- Livery `csl` (Canada Steamship Lines, for every CSL service later: Brendan: "the same livery, perhaps a bright red if that isn't taken"): --csl and --csl-funnel #d93a1c light,
  #ff7048 dark (Claude's pick, a warmer vermilion than the B.C. Electric red #d7261e so the two stay apart; not confirmed), .badge.v.csl, BOAT_COLOR, readColors.
- Page: new view "Lake Superior to Detroit" (`lakes`, menu bottom right). A box this far from the central meridian (122.5 W) turns on the page's projection, and `fit()` kept every
  point in the turned box's bounding rectangle (all of eastern Canada). VIEWS entries may now end in 'q': `fit()` then keeps only the points inside the turned box itself. Other views
  unchanged.
- Checks: check_vessels 35 named vessels, 0 overlaps; check_gtfs 1 problem (old: CP-14-SKJCP13 at Minneapolis); screenshots of the lakes, the Soo, Duluth and Detroit; page errors none.
- FIXED (Brendan, 3 Nov 2026): Selkirk Navigation (Version 126) times were stored as printed (Central); boats_build now shifts them two hours earlier onto the Pacific clock
  (`DST[SNC]`, Keenora Monday noon from Redwood Dock now 10.00), the trip note says so, and agency SNC is America/Vancouver like the others.
- Not entered: any other Northern Navigation / Canada Steamship Lines service. The scan of the timetable page is not in the repo (it should go in the private sources repo, scans/boats/).

## Version 128 (3 November 2026): Canadian Pacific Great Lakes steamers Keewatin and Assiniboia
- Source: the April 1948 CP timetable (Brendan: the same one used all along). The Noronic (Version 127) is from the May 1948 Official Guide; its SRC line and notes now say so.
- New step `cp_lakes_build` (key `cpgl`, livery `cpss`, CP): Port McNicoll (the CP station, gid CP_PORT_MCNICOLL) - Sault Ste. Marie (Government Dock, the Noronic's stop, same gid PORT_SAULT_STE_MARIE_C_S_L_DOCK so they merge) - Port Arthur (CPR Dock) - Fort William (CP Docks); dock points are Brendan's (traces/lakes/cp_great_lakes.kml). The connecting trains were already in the model.
- Four sailings, Eastern time minus 3 h, all printed: westbound Keewatin from Port McNicoll Tuesday 5.30 p.m., Assiniboia Saturday; eastbound Keewatin from Fort William Saturday 11.00 a.m., Assiniboia Tuesday 4.00 p.m. (Sault 11.45 a.m. / 12.30 p.m. westbound; Port Arthur 6.45 a.m., Fort William 8.30 a.m.). One round trip a week each, no overlaps.
- Lanes: 310 mi Port McNicoll - Sault (Georgian Bay, North Channel, St. Marys River), 313 mi Sault - Port Arthur (same three waypoints as the Noronic), 4.6 mi Port Arthur - Fort William. Speeds 15 - 17 mph. The Fort William dock lies about 2 km inland of the water layer, so the vessel is drawn to the shore end of the lane and the station marker sits on Brendan's point (as for the Noronic's docks).

## Version 129 (3 November 2026): Canadian Pacific S.S. Manitoba, the Great Lakes cruise
- Source: the April 1948 CP timetable, "Every Thursday, June 24 to August 26, inclusive" (Brendan, 3 Nov 2026). New step `cp_manitoba_build` (key `cpmb`, livery `cpss`).
- Port McNicoll and Owen Sound are the CP stations (CP_PORT_MCNICOLL, CP_OWEN_SOUND; Brendan: Owen Sound is the CP station); Sault Ste. Marie and Fort William are the same stops as Version 128's, so the ships merge on the page. Trains 707 / 708 were already in the model.
- Two trips on one ship, all times printed, Eastern minus 3 h: outbound Thursday (svc W_0001000) Port McNicoll 4.00 p.m., Owen Sound 10.00 p.m. - 11.00 p.m., Sault Friday 7.30 - 8.00 p.m., Fort William Saturday 5.00 p.m.; homeward Sunday (svc W_0000001) Fort William 6.00 p.m., Sault Monday 4.00 - 6.00 p.m., Owen Sound Tuesday 2.30 - 3.00 p.m., Port McNicoll 9.00 p.m. The cruise fare includes meals and berth on the ship at Fort William, where she lies Saturday evening to Sunday evening.
- Lanes 79 / 274 / 311 mi (Port McNicoll - Owen Sound, Owen Sound - Sault, Sault - Fort William with the Noronic's three waypoints); speeds 13 - 15 mph.
- Port Arthur - Fort William track (Brendan, 3 Nov 2026): his hand-drawn path (traces/lakes/cp_pa_fw_track.kml, 4.9 mi, drawn Fort William to Port Arthur) replaces the least-cost lane for Keewatin and Assiniboia; both docks now sit on it. The Manitoba (which does not call at Port Arthur) runs the Sault lane to the Port Arthur harbour mouth and then his track to Fort William (670 mi from Port McNicoll). Both steps list the KML as an input.

## Version 130 (4 November 2026): six more CN mixed trains, Foleyet - Hornepayne - Longlac - Nakina - Armstrong
- Source: the April 1948 CN timetable (not the Official Guide), Brendan, 4 Nov 2026. Unnumbered mixed trains added as columns MFH, MHL, MNA (down) and MHF, MLH, MAN (up) in `on_cn_t075b.csv` (line oncn075b): Foleyet 7.00 a.m. Sat for Hornepayne; Hornepayne 7.30 a.m. Fri for Foleyet; Hornepayne 7.30 a.m. Wed for Longlac; Longlac 9.30 a.m. Thu for Hornepayne; Nakina 7.00 a.m. Fri for Armstrong; Armstrong 8.00 a.m. Sat for Nakina. Eastern time.
- Only departures were supplied: every other time is estimated (`~`, shown est.) at 17 mph with 3 minutes at each intermediate stop (Elsas, Oba, Nagogami River, Cavell), so the runs are 6 - 9 hours. Replace with the printed times when Brendan supplies them.
- Rebuilding on_build needs the private sources: clone BSDawe/DigitalModelRailwayPrivate and run `python3 tools/link_sources.py <clone>` first (without them on_build fails at onacr001). It took about 10 minutes; nn_build, cp_lakes_build and cp_manitoba_build re-ran after it.

## Version 128 (4 November 2026): TH&B at the NYC stations
- on_lines SHARED: ('onthb', 'welland') NYC_WELLAND, ('onthb', 'fort erie') NYC_FORT_ERIE, ('onthb', 'international boundary') the NYC Black Rock border point
  (Brendan: two Wellands on top of each other).

## Version 129 (4 November 2026): stations (Brendan, 4 Nov, after a sweep for different stops on the same point)
- Carman: CN station (-98.003927, 49.508874), CP (-98.012480, 49.509258, estimated) (sk_lines HAND): the CN line is now straight through town (it had
  been routed round the CP loop south of town to the town point).
- Roland: CN and CP each by mileage on its own line (sk_build OVER noplace for sk_cn_t184 and sk_cp_t098b): east and south of the crossing. Points to come?
- Russell: CP station (-101.291910, 50.782035); CN as it was.
- merge_stations.py: Maryfield (CP trains at the CN station), Portage Junction (CN, NP, GN one station), St. Paul (CP and GN: Union Depot for every St. Paul
  railway unless a table says otherwise), Smooth Rock, Fauquier, Moonbeam, Kapuskasing (ONR over the CN: the CN stations). New MERGE_AFTER, applied after
  split_stops (build.py): Rosedale, Alta. (CN_ROSEDALE_CN_168 + CP_ROSEDALE), placed at (-112.630350, 51.419370) in ab_cn_build / ab_cp_build (estimated).
- Kept separate (Brendan): the NYC and CN Niagara border points (to be fixed with his CN track route).

## Version 130 (5 November 2026): North America Lambert; Brendan's new water basemap
- Projection: Lambert conformal conic, standard parallels 20 and 60 N, central meridian 96 W (ESRI:102009's, on a sphere), origin still Vancouver; in P()
  (page_template.html) and PROJ (basemap/build_tiles.py), which must match. Station / line data are lon/lat and follow.
- Basemap: Brendan's QGIS water layer (water_na.geojson, 51 MB, EPSG:4326; kept on his computer, not in the repo), tiled ON HIS COMPUTER:
  python basemap\build_tiles.py --water "C:\Users\info\Documents\Doodles\DMR Basemap\water_na.geojson" (OSGeo4W Shell, in
  C:\Users\info\Documents\GitHub\DigitalModelRailway), pushed on branch na-tiles, merged here with the page change in one push. 9 levels (0-8), 120 MB.
  Borders still Natural Earth cut to 38 N (EXTENT): going south of Cape May / Cape Mendocino needs a re-cut from the full files.
- Not changed: the steamer lanes still use the old water (sea.py / water_extra.pkl); the single-file page's WATER still the old water files.

## Version 131 (5 November 2026): Huntsville and Lake of Bays; Ridgeway
- New step lob_build.py (needs on_build; lines hla, hlf, hli; GTFS agency HLB; kind 'L' / livery 'hlb', dark teal #1F5F5B, Claude's pick): S.S. Algonquin
  (Huntsville - Fairy and Peninsula Lakes - North Portage), the Portage Flyer (North Portage - South Portage, the collection's line with its switchback spur:
  out to the spur end and back, Brendan), S.S. Iroquois (South Portage - Lake of Bays - Bigwin Inn - Dorset); daily except Sunday, two round trips. A MODEL day:
  printed (1948 Guide, CN Table 126, Brendan) Huntsville dock 8.00a / 3.25p, Dorset 12.45p / 8.00p, Dorset 6.30a, Huntsville 11.40a; the calls and the
  afternoon sailing from Dorset (1.15p) from the company's 1942 summer timetable (dmr-sources scans/marine/hlb_1942_summer.png); meets at the Portages and the
  landings between (timed by distance, flag calls) estimated. Huntsville dock = CN_HUNTSVILLE (Brendan). Left out: Dwight, Glen Cove (private launch), Raymur
  Pines (no point). Points traces/ontario/brendan/lake_of_bays.kmz; the lanes over Brendan's basemap tiles (level 8, read back from basemap/tiles; lob_legs.json).
- Built: the Table 124 Ridgeway / Fort Erie Junction fix (staged 4 Nov).

## Version 132 (5 November 2026): Montreal & Southern Counties (CN electric)
- New rail 'onmsc' (kind 'M', own 'msc', CN colours, drawn as an interurban: INTER_KIND / INTER_OWN), track Brendan's KMZ only (traces/quebec/msc.kmz ->
  traces/ontario/brendan/msc_track.geojson: main line, Ste. Angele branch, Granby piece; collection pieces skipped). on_msc_t001 (Interurban Division,
  Montreal McGill & Youville - Marieville - Granby, all trains incl. 820 / 821 East End - Montreal River Road) and on_msc_t001a (432 Montreal - Ste. Angele,
  453 Ste. Angele - Marieville). OG May 1948 (April 25, 1948); scan dmr-sources og1948_cnq/msc_interurban.png. Granby = CN_GRANBY ("Granby (C.N.Ry.)").
  No. 431's "a" stops (on signal Sundays only) left out. Suburban Division (streetcars) not entered (Brendan). Script: scratchpad on/msc.py.
  46.8 / 47.5 mi, 26.1 / 25.9 (Ste. Angele), all on track.
- Built: the H&LB minor landings (staged 5 Nov). Page: KIND_BADGE / KIND_LABEL for 'L' (H&LB) and 'M' (M&SC).
- STAGED FOR THE NEXT BUILD: GTFS agency MSC (missing: check_gtfs "no agency MSC").

## Version 133 (5 November 2026): Montreal and the M&SC (Brendan)
- M&SC Montreal terminal at the end of the station stub (McGill and Youville; link added to msc_track.geojson); Granby by Westview, Cowie Street and Miner
  (the diagonal Main Street line, abandoned 1925, dropped from msc_track.geojson). Every stop on file east of Mackayville added as a minor flag stop, times by
  mileage (24; the pre-1925 Gare Granby station left out; Albani 14.0 and Bennett's 17.65 by position, Mariecourt 10.5 and Miner 46.9 estimated); none for
  express 434 between East End and Chambly Basin, nor in 431's Sunday-only stretch. 47.6 / 47.5 mi.
- on_lines _graph: the M&SC links are used by the M&SC only and the M&SC uses only its own (Victoria Bridge - St. Lambert: interurban and main-line tracks
  apart). New CN links: Brendan's Victoria Bridge trace; the St. Lambert curved connector east of the station (Table 72 and the St. Johns trains no longer turn
  onto the bridge leg and back into St. Lambert).
- GTFS agency MSC added (the V132 gap).

## Version 134 (5 November 2026): Quebec Railway, Light & Power; CN Table 53 over it; time zones
- New rail 'onqrl' (kind 'Q', own 'qrl', maroon #8C1D40, interurban style), track Brendan's KMZ only (traces/quebec/qrlp.kmz -> traces/ontario/brendan/
  qrl_track.geojson: St. Paul Street - Limoilou link, main line to St. Joachim, double track, Montmorency Falls wye; St. Joachim - Cap Tourmente as CN).
  on_qrl_t001 (39 trains; printed in daylight time, all an hour earlier; running times Brendan's: Quebec - Falls 18, Falls - Ste. Anne 30, - Beaupre 5,
  - St. Joachim 5, the rest of the printed St. Joachim - Ste. Anne time recovery at Ste. Anne; the 12.30 a.m. car moves to 11.30 p.m. the evening before,
  days back one); on_qrl_t001m (Montmorency Falls cars every 15 minutes, 6.00 a.m. - 10.45 p.m. from Quebec, to the Elevator station; a slot left out on
  the days a through train is within 7 min). Every other station a flag stop. Giffard (in the heading only) not a stop. Kent House line closed (Brendan).
  Script scratchpad on/qrl.py. The CN may use the QRL&P links (trackage rights); no other railway. CN Table 53: Palais - Limoilou - QRL&P - St. Joachim
  (87.6 / 87.8 mi), shares QRL_STE_ANNE_DE_BEAUPRE and QRL_ST_JOACHIM.
- Page: time-zone selector (Alaska -2 ... Newfoundland +4.5 h from Pacific, standard time; hidden in Hide boxes mode; remembered per browser): hm() adds
  ZOFF, so the clock, slider ticks, timetables, boards and lists follow; the day name follows the shifted clock. tzNote(): the trip notes and sources say
  the zone the timetable was printed in (no "shown in Pacific time ..."). FIX the same evening: ZOFF declared with var (hm runs above its line).
- NS&T / CN steamers page (condensed tables) saved: dmr-sources og1948_cnq/nst_cn_steamers_condensed.png. Questions out to Brendan (track KMZ, Port
  Dalhousie cars, Toronto - Port Dalhousie boat, Cobourg - Genesee points, colours).

## Version 166 (11 November 2026): through trains joined across pieces
- Fix (Brendan: CP transcontinentals showed Montreal for Toronto and the reverse; 1 / 2 still said Fort William): _spread now gives every piece of a
  chain the chain's own first and last stations, overriding the earlier per-group and REAL guesses; an end at an International Boundary takes the
  piece's 'from' / 'to' or the place named in the boundary point (e.g. Port Huron, Mich.).
- Brendan's rules (11 Nov 2026): same-numbered trains meeting at a non-major station are the same train; at the hubs numbers are reused, so joins
  there wait for his rulings. Sections as Amtrak shows them: the train keeps its number through a split; a section under a new number is a new train
  from the split to its terminus.
- real_ends.py: _auto_chain links pieces (next / prev) with the same number (M prefix ignored), at the same stop, the next leaving within 3 h, days
  agreeing (allowing for midnight), names not differing, not a turnaround, one partner only on each side, not at a hub (HUBS) unless in HUB_JOINS;
  _spread gives every piece of a chain the real ends of the whole run and its name. Then (Brendan: "Toronto - Montreal are really our only
  same number locations") HUBS = Montreal, Toronto only: 148 joins (Winnipeg, Fort William, Sudbury, Ottawa, London now joined). Before that, 110 joins; 106 chains in all (CP 45, CN 37, Grand River 18,
  Milwaukee 4, Ontario Northland 2). Then Toronto also joined (Brendan: "all Toronto through trains"): HUBS = Montreal only, 156 joins; CN 16 Montreal - Portland is a different train from The Maple Leaf.

## Version 165 (11 November 2026): Sydney and Springhill Junction stations
- Then Brendan's estimate for the S&L Sydney station, on the S&L trace (46.151544, -60.176541): the S&L trains no longer use CN track. Sydney - Louisburg
  37.6 traced / 39.0 printed (Sydney - Victoria Jct. 3.0 / 4.0).
- Brendan's points: CN Sydney (46.14140112373684, -60.189691001734985; MAR_PLACES), S&L Sydney (46.14303091246871, -60.18270581860632; SNL_PLACES; 540 m
  from the end of the Wikipedia S&L trace), Springhill Junction CN station, used by the Cumberland (45.6918113183851, -64.11175438341256; all files).
  Halifax - Sydney now 290.3 traced / 288.3 printed; Sydney - Louisburg 38.3 / 39.0; Parrsboro - Springhill Jct. 31.1 / 32.0.

## Version 164 (11 November 2026): Cumberland Railway & Coal
- Track: tools/mar_import_crc.py -> traces/maritimes/crc.geojson (Wikipedia map data, Spring Hill & Parrsborough Railway; Brendan; own crc).
  Timetable (Official Guide, table dated March 1948; staged/maritimes/crc_official_guide.png): on_crc_t001.csv, Parrsboro - Springhill - Springhill Jct., four
  unnumbered trains daily except Sunday (Springhill times and two arrivals estimated by mileage). 31.2 mi traced / 32.0 printed.
- New railway oncrc in the S&L livery (Brendan: the same parent): kind S (legend and heading "Sydney & Louisburg and Cumberland Railway"), label "Cumberland
  Railway & Coal", agency CRC; CSS --crc = --snl. Springhill Junction at the CN station (SHARED).

## Version 163 (11 November 2026): Sydney & Louisburg
- Track: tools/mar_import_snl.py -> traces/maritimes/snl.geojson (Wikipedia map data, Brendan; own snl). Timetable (Official Guide, April 1948; Brendan;
  staged/maritimes/snl_official_guide.png): on_snl_t001.csv, Sydney - Victoria Jct. - Glace Bay - Louisburg, mixed 91 / 90 (Sydney - Glace Bay) and 95 / 94
  (Glace Bay - Louisburg), daily except Sunday, Atlantic; on_snl_t001v.csv, the Victoria Branch mixed Victoria Jct. - Waterford (no numbers). 38.8 mi traced
  / 39.0 printed (Victoria Jct. - Glace Bay 9.9 / 11.0); Victoria Jct. - Waterford 6.9 / 7.5.
- New railway onsnl (kind S, own snl, agency SNL, colour #5B3A8C, Claude's pick; BOXES; links-only graph). SNL_PLACES: Sydney and Louisburg the trace ends
  (Sydney, its own station 1.7 km from CN's), Waterford the branch point nearest New Waterford, Victoria Jct., Morien Jct., Glace Bay from the names file.
  Page: kind S wired in (CSS var, badge, legend, KIND_COLOR / LABEL / BADGE, "On the line").

## Version 162 (10 November 2026): CP N.B. track gaps closed; St. Stephen, Houlton, Bonny River, CP Edmundston; CN St. Leonard
- Brendan: the missing CP lines are in his regional export. They were left out because their ways are unlabelled and the export's ways do not meet: gaps
  of 220 - 490 m. tools/mar_import_osm_cp_nb.py: new PAIRS (Woodstock - Hartland, North Devon - Keswick - Barton - Millville, Debec Jct. - Houlton, St. George -
  Bonny River) and five hand ties written as connectors (Shogomoc Trail north of Woodstock 270 m; Woodstock, the Hartland line to the station 420 m; St. George,
  Shore Line to the Bonny River line 270 m; North Devon, the Minto line to the Gibson Sub 490 m; Carr, the Southampton line to the Gibson Sub way to Newburg 220 m).
  All CP N.B. trains now on track: Edmundston - McAdam 166.5 / 161.9 (Peel - Woodstock 18.7 / 17.2, Woodstock - Debec Jct. 11.8 / 10.7: the Woodstock station
  point); Chipman - Woodstock 111.9 / 108.9 (Carr - Woodstock 15.9 / 14.1); Debec Jct. - Houlton 7.8 / 8.0; West Saint John - Bonny River 53.4 / 53.5.
- Points (Brendan): Bonny River (45.201921, -66.855218), St. Stephen (45.1927201, -67.2755409; Watt - St. Stephen now on track, the force removed),
  Houlton (46.12404535658922, -67.8224665457007; off the trace), CP Edmundston (47.3668850203416, -68.3203479621126). McKenna by mileage.
- CN St. Leonard (MAR_PLACES) moved onto the NTR (-67.92645, 47.15949), as in on_cn_t023: Table 36's M216 / M217 had swung over to the CP station.

## Version 161 (10 November 2026): Fredericton, the two stations
- Brendan: CP Fredericton is York Street Station (45 57 22.73 N, 66 38 53.41 W; CPNB_PLACES); the CN station in 1948 was the Intercolonial station
  (45 57 22.17 N, 66 38 02.69 W; MAR_PLACES, for CN Tables 23, 33 and 34). Fredericton Jct. - Fredericton 22.1 traced / 22.2 printed. CN Table 34
  Fredericton - South Devon now 0.7 mi traced against 1.7 printed (on the review list).

## Version 160 (10 November 2026): Yarmouth, two stations
- Brendan: the identical CN and DAR Yarmouth points were a copy-paste slip; the DAR station is at 43 50 21.14 N, 66 07 12.60 W (on the DAR track, north of
  the wharf). DAR_PLACES Yarmouth moved there; the CN_YARMOUTH / CP_YARMOUTH merge removed (Evangeline Wharf stays one stop for both); DAR wharf row mile -0.2.

## Version 159 (10 November 2026): CP New Brunswick and the line across Maine
- Brendan's CP Main & NB material (CP public timetable, April 1948, screenshots; two KMZ traces). Track: tools/mar_import_cp_maine.py ->
  traces/maritimes/cp_maine.geojson: the International Railway of Maine (own cp) and the Maine Central Mattawamkeag - Vanceboro (new owner mec, gold:
  Brendan, B&M / MEC maroon and gold; page CSS --mec). Ties: at Boundary (2 m) and Vanceboro (84 m) to the CP traces.
- on_cp_t010.csv rewritten Sherbrooke - Saint John (375.1 mi; 377.0 traced), the Table 12 intermediate stations for the through trains; Vanceboro row tz E/A.
  Columns 40, 204, 42, 42s (Sat: ends at Brownville Jct.), 104 (Sun, Brownville Jct. - Saint John), 256, M118 (Megantic - Brownville Jct.; was M256B), 39,
  39m (Mon, from Megantic), 41, 41s (Sun, from Brownville Jct.), 103 (Sun, Saint John - Brownville Jct.), M117 (Brownville Jct. - Megantic; was M257B), 257.
  The Boundary border estimates are gone (Holeb and Jackman times printed).
- New files: on_cp_t012 (Saint John - McAdam - Vanceboro locals 101/102/105/106 and The Gull 113/114, daily June 20 - Sept. 5), t012a (Fredericton Jct. -
  Fredericton), t013 (McAdam - Watt - St. Stephen), t013a (Watt - St. Andrews, M163/M164, Sunday 169/170), t015 (Edmundston - Woodstock - McAdam), t015b
  (Plaster Rock - Perth Jct.), t015c (Debec Jct. - Houlton), t016 (Norton - Chipman), t016a (Chipman - North Devon - Woodstock motor 155/156), t017 (West
  Saint John - Bonny River). Generator: scratch mar_tt/cpnb.py. OVER: shift -14400, places CPNB_PLACES (names-file points within 200 m of CP track, ends
  moved onto the track), force Watt - St. Stephen.
- Shared stations (on_lines SHARED): CP Saint John and Westfield Beach at the CN stations; Norton at CN's (TO CHECK).
- Gaps in the CP N.B. track (dashed straight): Gibson Sub North Devon - Barton, Woodstock - Hartland, Debec - Houlton, St. George - Bonny River.
- ab_lines: a station whose gid belongs to another railway (CN_ / CP_) is noted "<host> station; <railway> trains" when the line's railway is not the host.
- Checks: check_gtfs 1 known problem; 567 lines, 4108 trips, 6575 stops.

## Version 158 (10 November 2026): Yarmouth; Lockeport a junction station; Maccan
- Yarmouth (Brendan's small OSM export and points, 10 Nov 2026): tools/mar_import_yarmouth.py -> traces/maritimes/yarmouth.geojson: DAR (own cp) from the
  Western Counties trace end past the wharf to the station throat (way 98558732); CN (own cn) from the Halifax & Yarmouth trace end north to the throat;
  a 71 m straight tie (solid: trivially short) to the Evangeline Pier point (no spur in the export). The CN estimated link (links_estimated) removed.
  One station for CN and the DAR at Brendan's point (merge CN_YARMOUTH, CP_YARMOUTH); Evangeline Wharf at his pier point (CP_EVANGELINE_WHARF, with
  CN_EVANGELINE_WHARF merged into it); the ESL boat docks there (lo_build YAR gid from oncp900).
- CN Table 9: Lovitt Street is another name for Evangeline Wharf (Brendan): boat-day columns No87b (Tue., Thu.: wharf 5.55 p.m.) and No88b (Tue., Thu., Sat.:
  wharf 8.30 a.m.); Nos. 87 / 88 on the other weekdays. DAR wharf row mile -0.7.
- Lockeport (Brendan, 10 Nov 2026): a junction station at "Lockeport Station" (43.744518752962385, -65.09674833622664); the Lockeport Branch is 'check'
  (pruned) in mar_import_cgr.py. Halifax - Yarmouth now 252.0 mi traced to the wharf / 250.7 printed (was +9.7).
- Maccan at Brendan's point on the Intercolonial (-64.2495102409403, 45.72015983052834), for CN and the MCR&P.
- Checks: check_gtfs 1 known problem; 557 lines, 4065 trips, 6377 stops; only oncn009's trips changed.

## Version 157 (10 November 2026): Maritime Coal, Railway & Power (the first short line)
- on_mcrp_t001.csv (Official Guide, April 1948; staged/maritimes/mcrp_official_guide.jpg): Maccan 1.20 p.m. - Joggins Mines 2.20 p.m.; Joggins Mines 10.15 a.m. -
  Maccan 11.15 a.m.; daily except Sunday; Atlantic (shift -14400). No numbers printed (num "Train"). River Hebert: no time printed, mile 7.1 and times
  estimated (~1.55 p.m. / ~10.40 a.m.), at the track nearest the village. Chignecto - Maccan branch freight only: not entered. 11.9 mi traced / 12 printed.
- New railway onmcrp (on_lines RAILS: kind C, own mcrp, agency MCRP, colour #4E5D2F, Claude's pick; BOXES; links-only graph like the NFR; SHARED
  ('onmcrp', 'maccan') -> CN_MACCAN). on_build: SRC, glob, rail and rw maps, the rail regex, the agency row, OVER (places on the track).
- Page: kind C wired in (CSS var, badge, legend, KIND_COLOR / LABEL / BADGE, the "On the line" headings). Also the Thousand Islands Railway (kind K), which
  had no KIND_LABEL / KIND_BADGE and no heading: now "Thousand Islands Railway" / "TIR".
- ab_lines: a small railway's station on a CN_ / CP_ stop is noted "Canadian National station; <railway> trains" (Maccan; also the Temiscouata at
  Riviere du Loup and the like).
- Checks: check_gtfs 1 known problem; 557 lines, 4063 trips, 6378 stops, 53 agencies.

## Version 156 (10 November 2026): CP subsidiaries under their own names; the "On the line" headings
- Brendan (10 Nov 2026): an unnamed train of a CP subsidiary shows the subsidiary's name when clicked (it also tells the train numbers apart). New on_build
  OVER option label (ab_lines: the line label and "<label> station" notes): 'Quebec Central' on on_cp_t008 / t008l / t008f / t008m, 'Dominion Atlantic' on
  on_cp_t900 / t900w / t900k. Their mixed trains are named "<label> mixed" (the page's mixed test now matches a label ending in "mixed"). E&N already
  showed "Esquimalt & Nanaimo".
- "On the line" panel: E&N (kind i), Quebec Central and the DAR listed under the Canadian Pacific heading; the Spokane International (kind p, railway
  'Spokane International') has its own heading, shown only when one of its trains is running (headOf in page_template.html).
- Checks: check_gtfs 1 known problem; 556 lines, 4061 trips, 6376 stops; only the seven QC / DAR lines changed (labels, mixed names).

## Version 155 (10 November 2026): Princess Helene; joint DAR stations; the mileage review list
- C.P.S.S. Saint John - Digby (lo_build.py, line cpbof; CP public timetable, April 1948, Brendan): S.S. Princess Helene, daily except Sunday, Saint John 7.30 a.m.
  - Digby 10.30 a.m., Digby 3.15 p.m. - Saint John 6.00 p.m. (Atlantic; dry dock April 25 - May 18 is outside the modelled week). Ports at Brendan's points:
  Saint John Long Wharf (-66.068242, 45.273589) and Digby Wharf (-65.752175, 44.626581); their own stops (steamer landings), livery cpss, agency CP; BOF_BOX
  added to the water tiles; GTFS LINES[13].
- Joint stations (Brendan, 10 Nov 2026): the DAR uses the CN stations at Halifax, Bedford, Windsor Junction, Truro and Middleton: merge_stations.py (CP_HALIFAX, CP_MIDDLETON,
  CP_BEDFORD_ONCP900, CP_WINDSOR_JUNCTION, CP_TRURO into the CN ids). Windsor Junction moved to Brendan's point (-63.639806, 44.786472), about 15 m from both
  the CN and DAR traces, in every file that places it.
- TODO.md: new section "Mileage to review" (Brendan: flag big gaps between printed and traced miles), from an ON_DRY run of the Maritime files. The largest:
  Halifax - Yarmouth +9.7 mi (Liverpool - Barrington Passage), Halifax - Sydney +3.2, Stellarton - Sunny Brae +2.3.
- Bedford goes in MERGE_AFTER (the DAR's id is CP_BEDFORD_ONCP900 only after split_stops). Brendan, 10 Nov 2026: Middleton is a joint CN / DAR station too.
- Checks: check_gtfs 1 known problem; 556 lines, 4061 trips, 6376 stops (5 DAR stops merged into CN's, 2 steamer landings added). No train's times changed.

## Version 154 (10 November 2026): Dominion Atlantic timetables
- Official Guide, April 1948, the DAR page (Brendan, 10 Nov 2026; Atlantic standard). Files (the guide numbers no DAR tables; keys oncp900*):
  on_cp_t900.csv Yarmouth - Digby - Kentville - Windsor - Halifax (100, 98, 96, 34 / 95, 97, 33, 99; 217.3 mi traced / 217.5), on_cp_t900w.csv Windsor -
  Truro (1, 3 / 2, 4; 57.7 / 59), on_cp_t900k.csv Kentville - Kingsport (13 / 12; 14.1 / 14). Evangeline Wharf on boat days (No. 98b Tue / Thu / Sat, 95b
  Tue / Thu, 99b leaving Halifax Mon / Wed / Fri), times estimated. DAR_PLACES in on_build.py. short 'Dominion Atlantic', src 'Official Guide, April 1948'.
- Trip ids: the DAR's Nos. 12 / 13 repeat CP main-line numbers kept in another part (mainline_build), which the taken-set in ab_lines does not see: new spec
  option tidpfx (ab_lines.trips_of) and the DAR files use 'DAR' (DAR-12 ...). No existing trip id changed.
- Checks: check_gtfs 1 known problem; 555 lines, 4059 trips, 6379 stops. No existing line changed.

## Version 153 (10 November 2026): CP's New Brunswick track; the DAR drawn as CP
- Brendan (10 Nov 2026): the DAR looks like the other CP subsidiaries (E&N, Quebec Central): mar_import_dar.py now writes own cp; the DAR owns the Windsor Branch.
- CP's N.B. lines from the regional OSM export: tools/mar_import_osm_cp_nb.py -> traces/maritimes/cp_osm_nb.geojson (own cp, 96 lines, ~598 mi): seed = ways
  named as a CP subdivision or with a CP-family old operator, inside N.B. (Maine side left for the U.S. folders); bridges of under 4 km; fixed-point paths for
  unlabelled stretches (Fredericton Jct. - Fredericton 21.5, McAdam - Woodstock 51.9, Hartland - Aroostook 42.1, Aroostook - Grand Falls 19.8, Grand Falls -
  Edmundston 38.2, Perth - Plaster Rock 27.2, Gibson - Minto - Chipman 47.3, Chipman - Norton 44.1, Watt Jct. - St. Stephen 19.6); tie edges written out as
  short connectors. NOT in the export: Woodstock - Hartland; the Gibson Subdivision Gibson - about Upper Kingsclear.
- oncn023 had taken 1.9 mi of CP track at St. Leonard to reach the CGN point: its St. Leonard is now on the NTR (-67.92645, 47.15949); stations by mileage
  shifted a little (Napadogan, Juniper, Plaster Rock). No other line changed. check_gtfs 1 known problem.

## Version 152 (10 November 2026): CP Maritimes begins - Dominion Atlantic track
- Brendan's Wikipedia-map pull of the Dominion Atlantic (QGIS layer; the geojson staged from his computer): tools/mar_import_dar.py ->
  traces/maritimes/dar.geojson, own dar, 7 lines: Yarmouth - Digby 65.6 mi, Digby - Annapolis 20.4, Annapolis - Windsor 83.3, Windsor - Truro (Midland) 57.3,
  Windsor - Windsor Jct. (Windsor Branch) 31.4, Kentville - Kingsport (Cornwallis Valley) 13.8, North Mountain 14.8. Junction vertices put into the DAR
  lines (Annapolis, Middleton) and, on re-running mar_import_cgr.py, into the CN lines (Truro, Windsor Jct.).
- No timetables yet; no line on the page changed (rebuilt and compared with V151). Questions (livery, Windsor Branch ownership, Yarmouth) in TODO.md.

## Version 151 (10 November 2026): Brendan's regional OSM export fills the N.B. gaps
- Source: Brendan's OpenStreetMap export of N.B. and western N.S. (9 Nov 2026; "not a preferred source, but not rough"; labels inconsistent). New tool
  tools/mar_import_osm_region.py: shortest paths over the export's railway ways (rail / abandoned / razed; way ends within 80 m tied; ways of another railway
  can be made 5x dearer) between fixed points, ways of lines already on file dropped from the ends. Output: traces/maritimes/cn_osm_region.geojson (cn),
  cp_osm_region.geojson (CP Saint John Union - Westfield Beach), mcrp.geojson (Maritime Coal, Railway & Power, Maccan - Joggins Mines, 11.8 mi; not yet timetabled).
- Pieces (miles vs printed): Saint John E&NA end - Union Station 2.8 (replaces the estimated link); CP Union - Westfield Beach 13.9 (14.0); Valley line
  Westfield Beach - Fredericton 69.1 (69.8), Fredericton - Woodstock 63.6 (63.0), Woodstock - Centreville 24.4 (25.8); Kent Northern 26.2 (26.4); Nelson Jct. -
  Chatham - Loggieville (replaces the estimated Nelson tie); Oxford Jct. connector 0.2; International Railway Tide Head - St. Leonard 106.4.
- tools/mar_import_cgr.py: fid 9 (Wikipedia International Railway into Campbellton) -> check (set aside); NEW junction vertices: any end of a line in the other
  files within 30 m of a Wikipedia line gets a vertex put into that line there (the Wikipedia lines' vertices are km apart and the router ties at points).
- on_build: t024 Chatham by mileage (no force); t033 Oak Point, Gagetown, Oromocto by mileage; t036 Tide Head back to its CGN point on the Intercolonial;
  t047 Rexton by mileage. All on track: oncn033 171.3 / 172.6, oncn047 26.3 / 26.4, oncn024 17.8 / 17.7, oncn036 137.4 / 137.1.
- Changed vs V150: oncn004 (its Saint John stretch no longer broken), oncn024, oncn033, oncn036, oncn047; oncn023 stations moved < 100 m (junction vertices).
- Maccan: the MCR&P station is the CN station (Brendan, 9 Nov 2026) - for when the short lines are built (STAGED.md, TODO.md).
- Checks: check_gtfs 1 known problem; 552 lines, 4042 trips, 6348 stops.

## Version 150 (9 November 2026): Middleton - Bridgetown on the Middleton & Victoria Beach
- Brendan (9 Nov 2026): the Canadian Northern trace runs on to Port Wade. CN Table 37's Wednesday mixed trains (M255 / M256) Middleton - Bridgetown use CN's
  own Middleton & Victoria Beach Railway, not the Dominion Atlantic (Claude had assumed DAR running; wrong). The importer had the whole line 'check'; it is
  now split at Bridgetown: Middleton - Bridgetown ok (13.3 mi; 14.4 printed), Bridgetown - Port Wade still 'check' (no 1948 train found).
- Bridgetown moved onto that line (-65.29019, 44.84499). oncn037: 67.4 mi traced, 69.4 printed, all on track.

## Version 149 (9 November 2026): the Pictou County lines are CN
- Brendan (9 Nov 2026): the Nova Scotia Coal Co., Acadia Coal Co., Nova Scotia Steel and Coal Co. and Vale Railway pieces are on the Wikipedia map because they
  were part of the CGR, so CN from 1923. tools/mar_import_cgr.py: NOT_CN emptied, all four owner cn in cn.geojson; industrial.geojson removed (empty).
- Only the drawing changed: oncn029 (Pictou), oncn039 (Thorburn) and oncn045 (Sunny Brae) now run on CN track throughout; no route or station moved.
- Checks: check_gtfs 1 known problem; 552 lines, 4042 trips, 6348 stops.
- TODO.md (9 Nov 2026) merges OPEN_QUESTIONS.md and the STATE.md TO DO lists: the one list from now on.

## Version 148 (9 November 2026): CN page 1117 - the last of CN's Canadian timetables
- New: t032 Mount Stewart Jct. - Montague - Georgetown (in and out of Montague; 37.0 / 36.7); t033 Saint John - Fredericton - Woodstock - Centreville (NO TRACK
  on file: broken straight estimates, 135.5 / 172.6); t034 Fredericton - McGivney - Blackville - Newcastle (Nos. 28 / 27, which replace on_cn_t023f, and the
  Mon / Wed / Fri motors, end times only; 113.8 / 114.4); t036 Campbellton - St. Leonard - Edmundston (International Railway; 137.0 / 137.1); t037 Bridgewater -
  New Germany - Middleton - Bridgetown (Middleton - Bridgetown on the Middleton & Victoria Beach (CN), see V150); t037a Bridgewater - New Germany - Caledonia (through Caledonia
  Jct. to New Germany and back; 39.8 / 39.5); t039 New Glasgow - Thorburn (Vale Railway); t041 Bathurst - Caraquet - Shippigan - Tracadie (in and out of
  Shippigan; 89.1 / 91.1); t045 New Glasgow - Stellarton - Sunny Brae (over the NSS&C railway; forced, 16.4 / 14.1 from Stellarton); t047 Richibucto - Kent Jct.
  (no track: straight estimate).
- on_cn_t023 gains Table 32a's Moncton - McGivney stations (North Branch, Chipman, Hardwood Ridge, Bantalor).
- Track: links_estimated adds the Pokemouche Junction tie (0.2 km, solid). Places: MAR_PLACES gains the page's points (CGN within 200 m of track; track ends
  Montague, Georgetown, Caledonia, Middleton (NS Central end), Thorburn, Sunny Brae; junctions Montague Jct., Caledonia Jct., Pokemouche Jct.; no-track lines
  at CGN points), plus CN Edmundston. t041's Tracadie is N.B.'s (own places); t005 pins N.S.'s Tracadie where it was. t036: Tide Head by mileage (noplace).
- Checks: check_gtfs 1 known problem; 552 lines, 4042 trips, 6348 stops. Compared with V147: only oncn023 changed among existing lines (oncn023f gone), 10 new.
- NEXT: trip chaining across the CN Maritime files (Brendan, 8 Nov 2026: "when we get all the CN maritime files in"; plan in staged/maritimes/STAGED.md).

## Version 147 (9 November 2026): the queued fixes (Brendan)
- Steamers: the NFR Cabot Strait steamer has no number or vessel (no label until clicked); Eastern Steamship Lines: S.S. Yarmouth (num / vessel 'Yarmouth'), Boston
  at Central Wharf (-71.0497, 42.3593, approximate), notes cite the ESL page's EDT times (the same instants as CN's Eastern standard ones; times unchanged).
- Broken (dashed) estimated links: a track-bank or Brendan-folder feature with "est": true is drawn as a straight estimate (on_lines draws it as owner 'est';
  ab_lines turns that stretch into an est segment). Marked: Saint John, Yarmouth, NFR Port-aux-Basques, NFR Argentia, NTR St. Isidore gap, Mirabel - St. Raymond
  tie, Great Western through Chatham, MC Detroit River tunnel. Solid: ties under ~0.5 km and the links Brendan asked for.
- North Sydney (Brendan's map, staged/maritimes/north_sydney_route_brendan.png): tools/mar_import_cgr.py splits fid 31 (old line round Little Bras d'Or, pre1948)
  and fid 30 (old North Sydney branch by old Sydney Mines, pre1948; the ferry-terminal spur stays ok). Importer re-run on the GeoPackage. Halifax - Sydney now
  291.5 mi traced (288.3 printed).
- Mulgrave - Point Tupper: train ferry in ferries.geojson (own water; removed from links_estimated). on_cn_t005: Mulgrave and Point Tupper rows ar / lv with a
  third of the printed interval held at each slip; new row "Mulgrave switchback" (185.5, tail end of Brendan's trace 98, ~3 min from Mulgrave) so the trains run
  out to the tail and back into Mulgrave.
- Campbellton: Brendan's point (-66.678886, 48.004637) everywhere (MAR_PLACES, on_cn_t001, t001a, t001s); the stray loop onto the International is gone.
  CN Edmundston: Brendan's point (-68.335511, 47.36165) for on_cn_t023 (the Temiscouata keeps its own).
- Checks: check_gtfs 1 known problem; 543 lines, 4009 trips, 6297 stops. Changed vs V146: the lines with new broken stretches (onmc006, onnfr001, onnfr003,
  oncn004, oncn009, oncn023, oncn070, oncn090w) and oncn001, oncn001a, oncn001s, oncn005, oncn013, esl.

## Version 146 (9 November 2026): CN page 1116 (Table 23 N.B. part, Newcastle - Loggieville, Pictou, P.E.I.), Borden - Cape Tormentine train ferry
- on_cn_t023 now runs Moncton - Pacific Junction - McGivney - Edmundston - Quebec (Table 23's N.B. part added; Nos. 51 / 52 taken out of on_cn_t001s). No. 51 Mon /
  Wed / Fri from Moncton. No. 52 from Quebec Tue / Thu / Sat reaches Edmundston 4.30 a.m. and leaves 6.00 a.m. Mon / Wed / Fri, so the Saturday train lies over until
  Monday: entered as 52 (Tue, Thu, through), 52s (Sat, Quebec - Edmundston), 52m (Mon, Edmundston - Moncton). 475.1 mi traced / 473.3. on_cn_t023f: Fredericton -
  McGivney, Nos. 28 / 27 (35.0 / 35.6).
- New: t024 Newcastle - Chatham - Loggieville (motors; 20.5 / 17.7, see Nelson below); t025 Charlottetown - Souris (60.1 / 60.1); t027 Charlottetown - Vernon -
  Murray Harbor (out and back to Vernon from Lake Verde; 54.4 / 55.7); t028 Charlottetown - Borden - Cape Tormentine - Sackville (39, 40, M41, M42 through on the
  car ferry; M206 Borden - Charlottetown; 89.0 / 88.7); t029 New Glasgow - Pictou (16.1 / 15.9); t030 Hopewell - New Glasgow - Pictou Landing (17.0 / 16.2); t031
  Charlottetown - Summerside - Tignish (115.9 / 115.7); t031a Elmira - Souris (14.9 / 14.7); t031b Summerside - Emerald Jct. - Borden, M207 (29.0 / 28.8).
  Not entered: Nos. 301 / 302 P.E.I. motors (last trips May 22 / 23), Table 31a's spring-only mixed trains, Table 28's connection rows (other tables).
- TRAIN FERRY Borden - Cape Tormentine (Brendan, 9 Nov 2026: like CN at Detroit): traces/maritimes/ferries.geojson, own 'water' (dotted water line; the train itself
  crosses), straight between the pier-track ends. Rows Borden (ferry slip) 43.0 and Cape Tormentine (ferry slip) 52.5 as printed; the trains creep the 0.8 mi between
  station and slip in the printed 15 - 45 min.
- Track: fid 26 (Harmony Jct. - Elmira, 9.9 mi = Table 31a) and fid 20 (Emerald Jct. - Kinkora - Albany, the Cape Traverse branch, which the Borden branch leaves)
  set ok in the importer. links_estimated: Nelson, a 0.2 km tie where the Intercolonial and the Chatham Branch cross (no junction in the Wikipedia data); on_build
  forces Derby Jct. - Chatham onto that track (printed Nelson Jct. is 1.4 mi short of the crossing: real connection wanted).
- Places: MAR_PLACES gains the page's CGN points within 200 m of track plus hand points (track ends: Fredericton, Loggieville, Pictou Landing, Murray Harbor, Vernon,
  Elmira, the two slips; junctions: Lake Verde, Emerald Jct.; projected: Charlottetown, Summerside; as on existing lines: Newcastle, Sackville, Stellarton, Pictou).
  MAR_PE (P.E.I. files) drops N.S.'s St. Peters and Bedford. noplace: St. Charles (t025). t024: Chatham at the Chatham Branch end.
- Mixed trains entered as plain numbers with kind=mixed (the page adds the M).
- Checks: check_gtfs 1 known problem; 543 lines, 4009 trips, 6296 stops, 52 agencies. Compared with V145: only oncn023 changed among existing lines, plus the 10 new.
- KNOWN: the Pictou trains run Stellarton - Westville over the coal companies' tracks (no CN piece joins the Pictou Town Branch; 1.2 km gap). oncn023 turns in
  0.7 km to Brendan's Edmundston point (stub cut). Open questions: TODO.md (was OPEN_QUESTIONS.md).
- NEXT: the queued fixes (TODO.md "Fixes queued") when Brendan says; trip chaining across the CN Maritime files; CP Maritimes.

## Version 145 (9 November 2026): CN page 1115 (Halifax - Sydney, N.S. branches, N.B. branches), Cabot Strait and Yarmouth - Boston steamers
- Timetables (Atlantic time, shift -4 h, places MAR_PLACES; each spur its own file so trains don't detour onto it): on_cn_t005 Halifax - Sydney (5, 7, 9 /
  6, 8 Sun-Fri, 8s Sat (Truro 6.10), 10; 286.5 traced / 288.3 printed); t007 Dartmouth - Upper Musquodoboit (68.8 / 69.3); t008 Point Tupper - Inverness (61.9 /
  61.6); t008a Point Tupper - St. Peters (29.4 / 28.9); t009 Halifax - Yarmouth (259.7 / 250: Lockeport in and out); t009a Mahone Bay - Lunenburg (6.8 / 6.6);
  t010 Moncton - Buctouche, Thursday only (32.7 / 32.4); t011 Halifax - Windsor Jct. - Waverley - Dartmouth motors 385, 381, 386, 378, 382 and 247 / 248 (29.2 /
  28.2); t012 Moncton - Point du Chene (19.2 / 18.6); t013 Campbellton - Dalhousie (15.9 / 15.1); t014 Moncton - Albert (57.9 / 58.1); t015 Moncton - Elgin
  (36.8 / 36.9); t015a Moncton - Havelock (35.0 / 35.3).
- on_cn_t004 restructured: Nos. 5 - 10 moved to t005 and the Waverley motors to t011; 23 trains left (379/380/383/384, 11, 20, 39 - 42, 13, 13s, 19, 43, 12, 14,
  44, 351 - 358). New files are in on_build's LAST set so older trip ids don't move.
- Track: traces/maritimes/cn_osm_sydney.geojson, Brendan's OSM export of the Sydney Subdivision (43 ways): the main was rerouted after the Intercolonial, and in
  1948 trains briefly use the North Sydney ferry-terminal spur before going on to Sydney. The North Sydney wye trace was scrapped (Brendan). links_estimated.geojson
  adds the Strait of Canso car-ferry link (Mulgrave - Point Tupper pier ends), Newfoundland Railway trace end - Port-aux-Basques (Brendan's point 47.5807910,
  -59.1423107, own nfr; the NFR now terminates there) and Yarmouth track end - Brendan's Yarmouth station point. All three wait for traces.
- Steamers (lo_build.py, GTFS LINES[11], [12]): Newfoundland Railway North Sydney - Port aux Basques (SaTuTh east / Mo, We, Fr west; livery nfr, agency NFR;
  Newfoundland time = Atlantic + 0.5 h); Eastern Steamship Lines Yarmouth - Boston India Wharf (Brendan's points; Yarmouth TuThSu 6.30 p.m. - Boston 7.30 a.m.,
  Boston MoWeFr 3.30 p.m. - Yarmouth 7.30 a.m.; Boston on EST; livery esl, new agency ESL, placeholder colour #7a2430). Tile boxes NFS_BOX, ESL_BOX.
- Fixed: the L&PS's Yarmouth, Ont. had been given Nova Scotia's point (a duplicate key in its places dict) - back at (-81.19345, 42.811999). Compared with the V144
  page, only onnfr001 (Port-aux-Basques), ontem001, oncn001 and oncn001a moved (all intended).
- Checks: check_gtfs 1 known problem; 533 lines, 3958 trips, 6231 stops, 52 agencies.
- TO CHECK (Brendan): No. 20 Folly Lake f3.35 (f3.25?); the second No. 13 (Sunday only); the "b" sign on 379 / 380; 382 dagger vs k; No. 26 dagger; 253 / 260 "-14"
  columns at Salisbury 1.35; traces for Saint John, Yarmouth and the NFR at Port-aux-Basques; approximate points (Halifax, Newcastle, Bathurst, Oxford, the ferry
  slips); is Dartmouth fid 40 the Narrows bridge line?
- NEXT: Table 23 N.B. part, Table 6 (Pictou) connections, P.E.I.; then trip chaining across the CN Maritime files (staged/maritimes/STAGED.md).

## Version 144 (8 November 2026): CN Table 4, Halifax - Truro - Moncton - Saint John (page 1114)
- Page numbers corrected (Brendan): Tables 1, 1a, 2 are page 1113 (not 1118); Table 4 is page 1114.
- on_cn_t001: the Halifax - Moncton stops of Nos. 1, 59, 3 / 2, 4, 60 from Table 4 (Moncton: ar / lv for all six). Halifax - Montreal 843.4 / 840.0 mi.
- on_cn_t001s now Moncton - Campbellton (25 / 26) and Moncton - Pacific Junction (51 / 52): Table 4 shows the Saint John times in Table 1 are connections
  (Brendan was right): No. 44 Saint John 7.05 a.m. - Moncton for 25, No. 14 for 51, No. 13 Moncton 2.55 p.m. - Saint John for 26 / 52 (in the notes).
- on_cn_t004 (new, 34 trains, 277.7 / 278.1 mi): Halifax - Windsor Jct. / Elmsdale motor trains 378 - 385; Halifax - Truro 5, 7, 9 / 6, 8, 8 (Sunday), 10;
  Truro - Moncton 11 (ex Sat) / 20; Sackville - Moncton 39, 41 / 40, 42 (41 / 42 June 28 - Sept. 11); Moncton - Saint John 13 (Psi: daily in July), 13 (Sunday-only
  column, TO CHECK), 19, 43 / 12, 14, 44; Saint John motor trains 351, 355, 357 / 352, 354, 358. Column pairs (3-13, 14-60, 7-11, 77-19, 20-12) entered as
  separate trains. NOT entered: the Painsec Junction - Moncton pieces of the Point du Chene / Buctouche trains (77, 279, 289 / 276, 292, 78): with their own
  table. Signs: "b" on 379 / 380 read as daily except Sat and Sun (complements 383 / 384 Sat only); 'ex Sat' is written "Sun,Mon,...,Fri" (ab_table has no
  "ex Sat").
- Places: Moncton = Brendan's station point (46.083305, -64.785932); traced Painsec Jct. - Moncton 7.6 mi (printed 6.9) and Moncton - Pacific Jct. 11.3 (12.2):
  the printed miles would put the station ~0.7 mi further east (kept as given). Saint John (Table 4) = Union Station with the estimated link. CGN points within
  200 m of the line for the Halifax - Saint John stations; the rest by mileage (Truro among them).
- Track: traces/maritimes/brendan_truro.geojson, Brendan's Truro Wye (trains now take it: Halifax - Moncton 0.5 mi shorter). Brendan's later traces go in
  brendan_<area>.geojson files.
- Checks: check_gtfs 1 known problem; ab.py: oncn001 / oncn001s moved (the new stops), oncn001s' Saint John part gone, oncn004 new. 518 lines, 3901 trips, 6141 stops.
- TO CHECK (Brendan): No. 20 Folly Lake f3.35 - Londonderry 3.41 a.m. (7.6 mi in 6 min: f3.25?); the second No. 13 column (Sunday only, Moncton 4.30 p.m.).

## Version 143 (8 November 2026): the Maritimes begin (Temiscouata in N.B.; CN page 1113: Tables 1, 1a, 2)
- MARITIME TRACK BANK: pipeline/traces/maritimes/ (README there: one file per owner or provenance; properties own, name, constituent, branch, note, cost, fid, group,
  status; status says only whether the TRACK was there in 1948: ok / check / post1948 / pre1948 / quebec_overlap). Read as one set by mar_tracks.py
  (features(owner=, status=, box=, dirs=); `python3 mar_tracks.py` = what is on file, connected groups, loose ends within 1.5 km). Files: cn.geojson (Wikipedia
  Canadian Government Railways map data, Brendan's CN_Maritimes.gpkg, plus the Inverness & Richmond, Halifax & South Western, Middleton & Victoria Beach from
  cnor_all.geojson), brendan.geojson (his Mulgrave - Point Tupper, Port Hawkesbury and Halifax North Street - Deepwater Terminal traces; Wikipedia track under them
  cut), tem.geojson / tem_osm.geojson (Temiscouata: Wikipedia N.B. part; OSM export by Brendan: Edmundston station leg, Connors branch from Baker Brook Junction,
  the 1941-abandoned riverside line as pre1948), industrial.geojson (colliery railways), links_estimated.geojson (Saint John: E&NA track end - Union Station,
  4.5 km straight, until Brendan's trace). Importers (one-shot records): tools/mar_import_cgr.py, tools/mar_import_osm_tem.py.
- U.S. railways (future) get folders of their own under traces/ (traces/mec, traces/bar ...), as do Canadian railways' tracks in the U.S. (CP across Maine:
  e.g. traces/cpme); plain own codes, no region prefix. mar_tracks.DIRS / dirs= borrows them where a Maritime line meets them.
- on_lines._links() now also reads the Maritime bank ('ok' pieces; read once); BOXES['tem'] to 47.15 N. steps.json: input_globs traces/maritimes/*.geojson for
  on_build and lob_build. The Maritime lines are built in on_build (Brendan: so through trains are one trip).
- Places: places/cgn_nb_places.csv, cgn_ns_places.csv, cgn_pe_places.csv (Brendan's CGN files, cut by tools/cgn_places.py; full files to go to the private repo).
- on_tem_t001 now to St. Jacques Church and Edmundston (81.5 / 81.5 mi); on_tem_t003 mixed 3 / 4 Edmundston - Baker Brook Junction (CN NTR by trackage rights,
  drawn CN) - Baker Brook - Clairs - Connors (31.1 / 31.6). Edmundston = Brendan's point, the CP / Temiscouata station (to share with CP later); Baker Brook
  Junction (-68.4950083, 47.3039499) Brendan's.
- on_cn_t001: the N.B. rows (Halifax, Moncton ... Newcastle, Bathurst ... Campbellton, Tide Head, Flatlands); the estimated boundary row gone (843.9 / 840.0 mi).
  Nos. 1 / 2: dagger at Halifax / Moncton only, daily west of Campbellton (Brendan): through trips on six days (CN-1-ONCN001 Mon - Sat, CN-2-ONCN001 Sun - Fri) plus
  the seventh day's Campbellton - Montreal run under the same number (CN-1-ONCN001-ONCN001, CN-2-ONCN001-ONCN001). Saint John times of 1 / 59 / 3 / 2 / 60 / 4
  are connections (notes). Atlantic rows to Campbellton, Eastern beyond (tzrows; Campbellton's E.T. departures entered +1 h); OVER tznote (new key) for the
  mixed-zone note. on_cn_t001s: 25 / 26 Saint John - Campbellton, 51 / 52 Saint John - Pacific Junction (Mon, Wed, Fri; on by the NTR, Table 23 N.B. part not in
  hand); Saint John = Union Station (Brendan, 45.276776, -66.064504); Saint John's mile 99.3 is Claude's (89.4 to Moncton; traced 277.0 / 276.3).
  on_cn_t001a: 36 / 35 from / to Campbellton. on_cn_t002 Oxford Jn. - Pugwash - Pictou motor 334 / 333 (into Pugwash and back), 332 / 331 Oxford Jn. - Oxford
  (78.0 / 78.4). New files sort LAST in on_build so no older trip id changes (CN 332, 51, 52 are also Rutland / CV numbers).
- Places (on_build OVER): CGN points on the line; Halifax = end of Brendan's trace 118 (South End station, APPROXIMATE: confirm); Moncton on the line at the printed
  12.2 mi from Pacific Junction (APPROXIMATE); Newcastle, Bathurst, Oxford: CGN town snapped onto the line (APPROXIMATE). By mileage: Berry Mills, Canaan, Kent Jn.,
  Barnaby River, Bartibog, Petit Rocher, Belledune, Jacquet River, New Mills, Eel River, McLeod, Baker Brook, Ledges, Little River Mills, Pugwash Jn., Wallace,
  Malagash, River John, Meadowville, Brown Point (Brendan may send points).
- Page: view "The Maritimes" (VIEWS maritimes, turned box 'q').
- Checks: check_gtfs 1 problem (the known Minneapolis one); ab.py: only oncn001 moved (CN-1-ONCN001, the days), new oncn001s, oncn002, ontem003 and the N.B. rows.
  517 lines, 3867 trips, 6097 stops.
- STILL NEEDED (Halifax - Moncton and Saint John - Moncton came in Version 144): Table 23 N.B. part; Saint John track trace; Oxford Jn. connector (MESL - Intercolonial
  204 m: the 002 trains found track anyway); No. 26 dagger at Campbellton (kept daily); Temiscouata No. 4 Baker Brook 8.15 - Edmundston 9.15 as read.
- TO DO (Brendan, 8 Nov 2026): trip chaining across files and steps when all the CN Maritime files are in (then again for CP): plan in staged/maritimes/STAGED.md
  (railway + number at the same stop, days compatible, auto under an hour, named trains only when the names agree, review list, GTFS block_id).
- TO DO, short lines (stage 3): Maritime Coal, Railway & Power; Sydney & Louisburg. Order (Brendan): 1 CN Maritimes, 2 CP Maritimes, 3 short lines, 4 U.S. connections.

## Version 142 (7 November 2026): Chicago, Duluth and Georgian Bay Transit Co.
- New step cdgb_build.py (after cp_manitoba_build; lane cache cdgb_legs.json), four lines, one weekly sailing each, from the Official Guide, May 1948 (page supplied by Brendan):
  cdna_e North American Chicago Sat 6.30p CST - Mackinac Island - Cove Island - Parry Sound (Town Dock) - St. Clair River - Detroit - Cleveland - Buffalo Wed 11.30a;
  cdna_w Buffalo Wed 7.30p - Detroit - Mackinac - Chicago Sat 10.45a CST; cdsa_w South American Buffalo Sat 8.30p - Cleveland - Detroit - St. Mary's River - Soo Locks -
  Houghton (Keweenaw Waterway) - Isle Royale - Port Arthur (C.P.R. Dock) - Duluth (N.P. Dock No. 4) Wed 9.00a CST; cdsa_e Duluth Wed 2.00p CST - Soo - Detroit - Buffalo Sat 11.00a.
- Ports from Brendan (Buffalo = the Lackawanna (D.L.&W.) depot, for a future DL&W line); Port Arthur and Duluth are the existing CP / Noronic stops. Printed passing
  points (Cove Island, St. Clair River, St. Mary's River at De Tour, Soo Locks, Isle Royale) are page timing points only, not GTFS stops (gids PASS_CDGB_*).
- Keweenaw Waterway is in neither lane layer: traced by hand off the basemap water (KEW_IN / KEW_OUT). Livery cdgb is a placeholder teal (#1d6b6b / #6cc5c5).
- Each boat is one ship (turnarounds: N.A. Buffalo 8 h, Chicago 7.75 h; S.A. Duluth 5 h, Buffalo 9.5 h).

## Version 141 (7 November 2026): C.S.L. boats named
- The boats carry their names (shown as the boat label, like the car ferry Ontario): Cayuga (Queenston - Toronto) and Kingston (lake steamer), both from a 1949-season account (Thousand Islands Life, "Niagara
  to the Sea"); Rapids Prince (the only rapids boat running by then: Rapids King laid up 1931, Rapids Queen retired 1929). Saguenay: "One of the Bateaux
  Blancs, the white fleet" (Brendan: the four Saguenay boats, Tadoussac, St. Lawrence, Quebec, Richelieu; the timetable needs three).

## Version 140 (7 November 2026): full rebuild
- Full build after the ab_lines.py change: motor trains are now flagged in the code (142 trips), not hand-patched parts. Train 77 (on_cn_t082d) runs over the
  CP from Prescott Junction into Prescott (by the wharf). Ridgeway and the H&LB minor landings are in. check_gtfs: 510 routes, 3851 trips; one problem, already known:
  CP-14-SKJCP13 at Minneapolis (the 1947 Soo arrival, 6.30 a.m., is after C&NW 404's 6.25 departure, as the note says).

## Version 139 (7 November 2026): Canada Steamship Lines, Lake Ontario - St. Lawrence - Saguenay
- From Brendan's Sailing Schedules season 1948 pages (dmr-sources scans/marine/csl_1948_*), Eastern Standard time as printed; ports: Brendan's points; Three Rivers and
  Quebec are the existing ferry wharves (TSL_THREE_RIVERS_FERRY_WHARF, QLF_QUEBEC_FERRY_WHARF, shared stops). All in lo_build.py, livery csl, agency CSL.
- csqt Toronto - Niagara-on-the-Lake - Queenston: Mon - Fri and Sat/Sun columns (summer); the Niagara Falls - Queenston motor coach (Canada Coach Lines) is a bus, not drawn.
- cslk lake steamer Toronto - Rochester (Municipal Dock) - Kingston - Alexandria Bay - Brockville - Prescott Dock: east Sat, Mon, Wed 1.30 p.m. (no Brockville call); west
  Sun, Tue, Thu from Prescott noon, Toronto 6.45 a.m. next day.
- csrp rapids steamer Prescott - Cornwall - Montreal (Victoria Pier), DOWNSTREAM ONLY (Brendan), Sun, Tue, Thu 7.45 a.m. - 6.30 p.m. Waypoints keep it on the old river through
  Soulanges (Coteau, the Cedars, the Cascades), not the modern Beauharnois power canal. Cornwall on the Cornwall Canal remnant (in the tiles). Lane mileage is grid-jagged (147 mi).
- DONE in Version 140: the westbound CN special (train 77) Montreal 8.50 a.m. - Cornwall 10.32 - Prescott 11.40 a.m., Sun, Tue, Thu, over the CP from Prescott Junction.
- cssg Montreal - Sorel - Three Rivers - Quebec - Murray Bay - St. Simeon - Tadoussac - Bagotville (St. Alphonse): daily both ways, two nights each way.

## Version 138 (7 November 2026): Muskoka Lakes steamers
- Muskoka Lakes Navigation Co., in lo_build.py; landings: Brendan's points (Bala = the CP station, Muskoka Wharf = the CN Gravenhurst wharf station, shared stops).
  Eastern Standard time as printed (both tables). Colour --mln #1f4e79 (dark #7fb0e0), agency MLN.
- CN (Table 126, og1948_on/cn126b.png), line mlcn Muskoka Wharf - Beaumaris - Port Carling - Wigwassan - Royal Muskoka: down 7.30 a.m. ex Sun (Sun 8.30,
  sign g) and 2.00 p.m. ex Sun (55-53 column; the 41 column's 1.45, June 14 - 24 only, left out); up 8.30 a.m. and 3.10 p.m. ex Sun, 3.45 p.m. Sun (156).
- CP (marine/on_muskoka_lakes_1948.csv), READING (Claude; Brendan, 7 Nov 2026: no better source short of the archives, keep it): the dagger (ex Sun) is on exactly the Lake Joseph landings, so a Lake
  Joseph boat (line mlj: Minett - Elgin House - Natural Park, ex Sun) meets the Bala boats at Minett; the two Bala boats (line mlcp: Bala - Beaumaris -
  Port Carling - Windermere - Wigwassan - Royal Muskoka - Minett - Rosseau) run daily: 7.30 a.m. (passes Beaumaris) - Rosseau 12.00, back 2.00 - Bala 7.00;
  2.00 p.m. - Rosseau 7.30, back 7.30 a.m. - Bala 11.40. Misprint read: Beaumaris 3.30 p.m. on the boat to Bala -> 5.30 estimated.
- WATER: the Port Carling canal (locks between the two ends of the Indian River) is missing from the basemap (Brendan): added in lo_build as a 30 m
  corridor. Port Sandfield (Rosseau - Joseph) is open in the tiles. The canal is not drawn on the map, only routed.

## Version 137 (7 November 2026): Pointe au Baril Island Transport
- Fred G. Barned's island boats on Georgian Bay, from the CP guide boat schedule (dmr-sources scans/cp1948_on/pab_island_transport.png), June 1 - Sept. 6
  table, Eastern Standard time (the 3.45 p.m. boat leaves after train 25, Pointe au Baril 3.29 p.m., CP Table 58). Landings: Brendan's Google Earth points.
- TWO BOATS (Brendan): they leave the Government Wharf together. Skerryvore boat (line pabs): out 45 min; its return is by appointment, so estimated
  (leaves 15 min after arriving, 45 min back). Ojibway boat (line pabo, a loop): Pointe au Baril - Bellevue - Ojibway - Pointe au Baril; the Sunday evening
  "Lv Bellevue 6.30" read as its Bellevue call. Daily ex Sun 6.30 a.m. and 3.45 p.m.; Sunday 7.30 a.m. and 5.30 p.m. May tri-weekly service left out.
- In lo_build.py (water for a second box, PAB_BOX, from the basemap tiles; lanes at 25 m). Colour --pab #8b4a2b (dark #d68a5f), agency PABIT.
- Run alone with build.stale_reason patched to 'lo_build' only, so the 14 steps still marked stale by the ab_lines change (Version 136) were left alone.

## Version 136 (6 November 2026): motor trains drawn like interurbans
- Brendan: known motor trains look like interurbans but run on the regular track. ab_lines emits motor=1 for kind=motor (all 153 tagged trains; 142 trips
  on the page, the rest are not built: GTW 34 / 35, three unnumbered Table 77 trips fold in elsewhere); page_template carries t.motor and drawConsist treats it
  as inter: four cars, no black locomotive, direction nose, in the RAILWAY'S colour (CP red, CN green ...). Track and station drawing unchanged (line kind decides).
- This version patched parts/*.json (motor=1 where name == 'Motor train', identical to what ab_lines now emits) and ran --assemble; the next full build
  reruns every ab_lines step because ab_lines.py changed (about 70 min). Untagged files only print the sign key, or motor BUSES; sk_cn_t212 dot left untagged.

- B.C. Electric livery (Brendan, 6 Nov 2026, 23:00): red and cream. Every BCER car (KIND_COLOR 'bcer', no line livery) gets a cream band (--bcer-cream #fff0c2,
  both themes) along its middle, like the WP&Y / SI gold bands, so the unnumbered cars no longer vanish on the red track. Legend swatch: red with a cream stripe.
## Version 135 (5 November 2026): Niagara, St. Catharines & Toronto; CN steamers Toronto - Port Dalhousie; Cobourg - Genesee car ferry; Newfoundland Railway
- New rail 'onnst' (kind 'N', own 'nst', CN colours like the M&SC, interurban style; agency NST). Track: Brendan's NS&T KMZ, stitched by scratchpad
  nst/track.py into traces/ontario/brendan/nst_track.geojson (St. Catharines Terminal - Lincoln Jct. - the high line - Thorold - Substation Jct.; Niagara
  Falls line - Bridge St. - Victoria Ave. - Tower Inn terminal; the wye's north leg and the Welland Division main line to Port Colborne; Geneva, St. Paul,
  James and Lake Streets and the Port Dalhousie Division to Lakeside Park). The NS&T uses its own links only, and nobody else uses them (as the M&SC).
  NOTE: the Welland Division main line is a Placemark straight under a Folder in the KMZ; an early parse missed it (Brendan caught it).
- CSVs from scratchpad on/nst.py, printed in daylight time, all an hour earlier: on_nst_t001 Thorold - Port Colborne (36), on_nst_t002 St. Catharines -
  Niagara Falls (39; Bridge and Victoria = Stop 69, Union Bus Terminal = Stop 70 / Tower Inn; the Niagara Falls, N.Y. leg left out: a bus transfer by
  1948, Brendan), on_nst_t003 Port Dalhousie cars every 20 minutes (from May 23; first and last cars as printed, 15 min each way estimated; 210).
  Every other KMZ stop a flag stop. Port Colborne = CN_PORT_COLBORNE (printed "C.N.R. Depot"). Thorold, Merritton, Niagara Falls stay separate from the CN.
- lo_build.py (new step after on_build): CN steamers Toronto (C.N.R. wharf) - Port Dalhousie (the CN station point), as printed May 21 - June 4; signs
  from the page's footnotes (Brendan; dmr-sources og1948_cnq/nst_cn_steamers_signs.png): disc Sunday and May 24, ) Monday May 31 (left out), square
  Friday and May 31, k Saturday, double dagger daily except Saturday. Crossing 2 h 30 (from the Saturday turns); ships per sailing estimated. Out of
  Toronto by the Eastern Gap (waypoints: the water lacks the Toronto Islands). Ontario Car Ferry Co. (CN / B&O, agency OCF) S.S. Ontario, Cobourg
  (C.N.R. wharf) - Genesee Docks, summer daily, Eastern time. Water: basemap tiles + water_east.json. Livery cnss.
- Page: kind N (label, badge NS&T, colour cn, --nst, interurban sets, kinds list, legend).
- (first build attempt failed: the NF track file was written into traces/ontario/brendan/ while on_build was reading it. Do not write traces during a build.)
- Newfoundland Railway (Brendan, 5 Nov 2026): rail 'onnfr' (kind 'W', own 'nfr', bright red #C8102E, agency NFR, steam style). Track: Wikipedia's Newfoundland
  Railway map data (CC-BY-4.0), traces/ontario/brendan/nfr_track.geojson (main line, Brigus cut-off and the Harbour Grace line, Carbonear, Placentia, Bonavista
  (one piece so the trains go round the Trinity Loop, which crosses itself where Wikipedia's two pieces met: Brendan), Lewisporte). Trepassey and Heart's
  Content branches left out (not in the Guide). Argentia branch ESTIMATED (straight, Argentia Jct. 1.0 mi short of the Placentia end to the CGN Argentia
  point): ask Brendan for a trace. Stations: CGN points (Brendan's cgn_nl_csv_eng.csv) snapped onto the track (scratchpad nf/places.py); St. John's
  Brendan's point; Stephenville = Stephenville Crossing; Holyrood, Tickle Harbour, Humbermouth, Curling, Trinity Junction by mileage. Every pair 'force'd
  (the printed whole miles and the Wikipedia trace differ by a mile here and there).
- CSVs from scratchpad on/nfr.py, schedule of January 11, 1948 (May 9 change not printed), Newfoundland time (row tz 'N', TZ_SHIFT -16200; page regex
  now reads "four and a half hours"): t001 main line (1, 15 to Millertown Jct., 2, 16 from Millertown Jct.), t002 Brigus branch mixed 7/8, t003 Argentia -
  Placentia mixed 5/6 (Placentia Jct. - Argentia Jct. - Placentia, back to Argentia Jct. - Argentia), t004 Bonavista mixed 27, 11, 12, 28, 24, t005 Lewisporte
  mixed (from the side note). Port-aux-Basques - North Sydney steamer: no times on the page, not built.

## Version 167 (11 November 2026): CP through Sherbrooke
- Fix (Brendan: same-number CP trains not running through Sherbrooke): _auto_chain wanted identical day sets, but oncp010 splits trains by day
  (39 Mon-Sat from Saint John and 39 Monday from Megantic both feed the daily 39 to Montreal; daily 42 runs to Saint John Sun-Fri and to
  Brownville Jct. Saturday). Days now need only be a subset either way; several partners on one side are allowed when their days do not overlap
  (never many-to-many). Each piece's 'next' is its partner; a some-days piece points back ('prev') to the train, and _spread gives it its own
  ends (42 Saturday: Montreal - Brownville Junction) while the main train keeps its own. New joins elsewhere from the rule: CN 11 / 12
  Saskatoon, CN 10 Detroit - London - Toronto, Algoma Central 1 / 2 at Hawk Jct., CN 11 / 12 Fitzpatrick, ONR 150 Cochrane.
- Brendan: Wabash and Pere Marquette had no passenger service in Canada in 1948.

## Version 167 (11 November 2026): CP through Sherbrooke
- Fix (Brendan: same-number CP trains not running through Sherbrooke): _auto_chain wanted identical day sets, but oncp010 splits trains by day
  (39 Mon-Sat from Saint John and 39 Monday from Megantic both feed the daily 39 to Montreal; daily 42 runs to Saint John Sun-Fri and to
  Brownville Jct. Saturday). Days now need only be a subset either way; several partners on one side are allowed when their days do not overlap
  (never many-to-many). Each piece's 'next' is its partner; a some-days piece points back ('prev') to the train, and _spread gives it its own
  ends (42 Saturday: Montreal - Brownville Junction) while the main train keeps its own. New joins elsewhere from the rule: CN 11 / 12
  Saskatoon, CN 10 Detroit - London - Toronto, Algoma Central 1 / 2 at Hawk Jct., CN 11 / 12 Fitzpatrick, ONR 150 Cochrane.
- Brendan: Wabash and Pere Marquette had no passenger service in Canada in 1948.

## Version 168 (13 November 2026): CN Montreal District employee timetable
- Source: CN Montreal District employee timetable No. 16, 20 June 1948 (Brendan; comparison in ETT_MONTREAL_1948.md). Stations where a passenger
  or mixed train stops (S or F) added to the CN files with tools/add_stops.py: times estimated (~) in proportion to mileage from the train's
  neighbouring calls; F = flag. 58 stations on t059, t001, t068, t068h, t075b, t076, t076p, t077, t077a, t078a, t070, t063, t064.
- Oka subdivision (Brendan: separate trains unless the timetable says they run through): Calumet Beach portions with their own employee-
  timetable numbers split from the Montreal trains at St. Eustache (381 - 397, 382 - 396); 123 - 130, 384, 387, 398, 399 run through.
  Unnumbered additional trains numbered: 365, 379, 380 (with the employee timetable's times Val Royal - St. Eustache), C85 = 391.
- New trains: Montreal Nord locals 162 / 164 / 170 / 172, 163 / 165 / 171 / 173 (on_cn_t064m.csv; Montreal Central times estimated at 18 min
  from Gohier; Montreal Nord placed by mileage, APPROXIMATE). Golden Lake - Pembroke renumbered 193 / 194 (passenger) and 155 / 156 (mixed),
  with Woito and Locksley (on_cn_t076p.csv).
- Not added: No. 132 (St. Hyacinthe 11.58 p.m. ex Sat onto the Drummondville subdivision: its run beyond is not in this timetable). Day
  differences (30, 280, 621, 622, 100) left as the April Official Guide has them (summer timetable).

## Version 169 (13 November 2026): Atlantic steamers to Newfoundland; Quebec collection spellings
- Furness Red Cross Line (frc: New York Pier 96 - Halifax - St. John's; Fort Townshend, Fort Amherst) and Blue Peter Steamships (bps: M.V. Atlantic
  Charter, St. John's - St. Pierre - North Sydney - Halifax), from The Daily News, St. John's, 2 - 5 July 1948 (Brendan). Sub-weekly: dated
  sailings of the week of 5 July ('d0'), as the Alaska boats. ALL TIMES ESTIMATED (12.5 kn Furness, 10 kn Atlantic Charter over the drawn
  lanes); port points APPROXIMATE (Claude). lo_build ATL_BOX; liveries frc / bps (Claude's picks); agencies FRC, BPS.
- Employee-timetable stations placed on the Quebec collection's points under its spellings (on_lines ALIAS): St. Hilaire East (St Hilaire E),
  Ste. Dorothee (St Dorthee), Kasil (Kansil), Watson (Watsons Siding), Rockway (Rockway Valley). About 20 of the 58 have no collection point
  and stay by mileage (the Montreal Nord - Ahuntsic stations, Montarville, Morse, Stanhope, Carillon, Monalea, Argenteuil, St. Augustin,
  Deux Montagnes, Lake Chevreuil, Gray Valley, Cote Ste. Therese, Forester's Falls, Ruby, Green Lane, Graham Bay ...).
- Not built (Brendan: research to come): Newfoundland coastal steamers (TODO).

## Version 170 (13 November 2026): fixes
- Quebec: the 5.9-mile straight run on Table 1 (Otterburn Park - Montarville, No. 38) came from forcing the Table 59 station points onto the
  Table 1 line; the overrides are removed (Table 1's employee-timetable rows by mileage, all on track). Only change in straight (est) runs
  against V167 now: the Argentia branch (gone).
- Newfoundland Railway: Argentia branch traced from Brendan's OpenStreetMap export (abandoned railway, ODbL), replacing the straight estimate.
- Ocean lanes (frc, bps): 500 m cells with an 8 km costly band along the shore (were 2 km cells); only harbour ends touch the generalised coast.
  St. John's times in Newfoundland daylight time (Atlantic + 1.5 h in summer: CN Newfoundland folder, May 8, 1949).
- Rule (Brendan, 13 Nov 2026): a ship is a passenger service if it was advertised for passengers (e.g. the Atlantic Charter, "Passengers and
  Freight", 12 berths: kept). Freighters with a few berths that were not advertised are left out (Tudor Prince). No need to search for more.

## Version 171 (13 November 2026): ocean steamers from The Daily News, 6 - 7 July
- Fort Townshend: arrived St. John's 9 a.m. Monday July 5 (actual, Daily News July 6); Halifax departure moved to early Saturday July 3 to fit
  (estimated).
- Fort Amherst, New York - Bermuda (line `frb`, Furness livery; Brendan: "Bermuda can be on the map"): New York Wed 7 - Hamilton Fri 9, back
  Sun 11 - New York Tue 13, before her July 17 sailing for Halifax. Dates and times ESTIMATED (the paper says only "en route Bermuda").
  The open-sea leg is a straight course (the basemap has no water tiles in the open ocean: the router detoured); Hamilton point approximate.
- Atlantic Charter: inward Halifax Sat 3 - North Sydney (Sun 4 - Mon 5) - St. Pierre (Tue 6, a reading) - St. John's Wed 7; outward
  St. John's Fri 9 - St. Pierre Sat 10 - Halifax Tue 13 (leaves Halifax July 13, North Sydney July 16, due St. John's July 19: Daily News July 6 - 7).
- Movements for July 2 - 7 in nfld/steamship_movements.md. Furness Warren's R.M.S. Newfoundland (Liverpool - St. John's - Halifax - Boston;
  due St. John's July 12 from Boston and Halifax) noted, not yet drawn.

## Version 172 (15 November 2026): Newfoundland Railway coastal boats, week of 5 July 1948
- Rule (Brendan): ships go by their schedules; only the Newfoundland Railway boats, which had none, are drawn from REPORTED POSITIONS (The Daily
  News, St. John's, "Steamship movements" and the railway notices, 2 - 13 July 1948: nfld/steamship_movements.md).
- 13 lines (nfkyo ... nfcodr, livery nfr, agency NFR), 14 sailings: Kyle (Labrador, out from St. John's Sat 3, Englee Mon 5, stormbound St. Anthony,
  Cartwright Thu 8, to Hopedale; back from Sun 11), Northern Ranger (Corner Brook Wed 7 evening, Point Amour Thu 8 1 p.m., Cook's Harbour ports to
  St. John's), Burgeo (south coast westbound: St. Lawrence, Jersey Hr. Mon 5, Cape La Hune Tue 6, Port aux Basques), Bar Haven (Bay Run from Argentia
  Mon 5, Sound Island Tue 6, back), Springdale (Green Bay from Sun 4, Springdale Mon 5, Little Bay Tue 6; Notre Dame Bay Thu 8, Fogo Fri 9; Green Bay
  Sun 11), Glencoe (St. John's Thu 8, St. Brendan's Fri 9, to Lewisporte), Codroy (special trip Corner Brook - North Sydney Wed 7; return estimated).
- Ports and order: the CN Newfoundland folder of May 1949 (nfld/coastal_routes.py; Englee added to the Kyle's run). Port points: Canadian Geographical
  Names (nfld/coastal_ports.csv from nfld/geocode_ports.py; within reach of the previous port the best kind of feature wins; spelling fixes in FIX;
  Bolster's Rock, White Bears and Fishot Island not in the file, put between neighbours by the miles).
- Times: as reported at the reported calls; the rest in between by ground distance along the lane, and beyond the reports at 8 mph with half an
  hour a call (ESTIMATED). Lanes: 300 m water routing in a new NFL_BOX.
- Fort Townshend back on her schedule: Halifax Sat 3 - St. John's due Mon 5 (hours estimated), sailing Wed 7 as advertised.

## Version 173 (15 November 2026): Newfoundland outports drawn as minor stops
- Brendan: major stops only for "connections, termini, and just known significant points like Carbonear or Corner Brook". NF_MAJOR in lo_build:
  the railway connections (St. John's, Argentia, Lewisporte, Corner Brook, Port aux Basques, North Sydney), the ends of the runs (Hopedale,
  Isle Valen, Shoe Cove, Fogo, Cook's Hr., Grand Bank) and the larger towns (Claude's pick: Carbonear, Catalina, Twillingate, St. Anthony,
  Battle Harbour, Cartwright, Burin, Marystown, Fortune, Harbour Breton, Burgeo); 21 on this week's lines. The rest are minor stops.

## Version 174 (15 November 2026): the Burgeo's South Coast run drawn whole, from Argentia
- Brendan: "I don't mind including ports along the same run that aren't hit that week as part of the route." The Burgeo's line now starts at
  Argentia (the railway connection; the folder's run is Argentia - Port aux Basques, 499 miles). Leaving Argentia about Thursday July 1
  (estimated back from St. Lawrence, where she was fogbound July 2 - 3). Marystown and Burin now on the map (major stops).

## Version 175 (16 November 2026): the Cabot Strait
- The North Sydney - Port aux Basques steamer (nfss) is now named: S.S. Cabot Strait, "would generally have been the Cabot Strait" (Brendan,
  16 Nov 2026; it was unnamed since 9 Nov).

## Version 176 (16 November 2026): views with time zones, search, one spelling, speed check, STATE.md split
A review of the whole project (Brendan: "have a peek through ... suggest improvements"); he chose these.
- **Views** (page_template.html, `VIEWS`, `VIEW_TZ`): the view menu is grouped by region, west to east. Choosing a view sets the clock's zone
  (Brendan: not local time by default, but a zone assigned to each view): Pacific for B.C., Washington, the Alaska steamers and the White Pass;
  Alaska for the Alaska Railroad; Mountain for Alberta, the Rockies and (Claude's reading of 1948 railway time, to confirm) Saskatchewan;
  Central for Manitoba, the Lakehead and the Midwest; Eastern for Ontario and Quebec; Atlantic for the Maritimes; Newfoundland summer time
  (a new zone choice, Pacific + 5 1/2 h, the clock the coastal boats were entered on) for Newfoundland. "Whole map" leaves the zone alone.
  The last view chosen is remembered. New views: Montreal; Toronto, Hamilton and Niagara; Southwestern Ontario; Quebec City, the Saguenay and
  Gaspe; Newfoundland and Labrador; Atlantic steamers. Merged: the two Peace River views; Spokane International into "Spokane and the Inland
  Empire". "PGE" is now "Pacific Great Eastern".
- **Search box** in the controls: stations and landings by name, trains by number or name, ships by name. A station is centred and opened; a
  train or ship is selected and followed, on a day it runs and from when it leaves if it is not out. A train in several pieces is listed once.
- **Title box**: "Railways, Interurbans, Steamships · 1948" over "The Digital Model Railway".
- **One spelling for one place** (names.py, at assembly): Cloverbar -> Clover Bar, Cutknife -> Cut Knife, Grand Mere -> Grand'Mere,
  Port-aux-Basques -> Port aux Basques, on the page and in the feed. The timetable files keep the name as printed.
- **Speed check** (tools/check_speeds.py, run at every assembly): hops needing over 85 mph (30 for steamers) between consecutive calls at least
  3 miles apart in a straight line. Three hits, all times as printed (flag-stop times in the Official Guide), to check against the scans:
  CP M253 Wickham - Tourvilles (5.9 mi in 4 min), MC 364 St. Thomas - Aylmer (10.7 mi in 5), CN 32 Luceville - Mont Joli (8.2 mi in 5).
  Claude's first count in the review ("about 45 hops on 23 lines") was wrong: it measured along sparse route vertices. Station placement
  agrees with the timetable miles throughout.
- **STATE.md split**: STATE.md is now the current state and standing rules (about 350 lines, with "Recent versions" and "After each version");
  the history went to this file. Only STATE.md, HANDOFF.md and TODO.md are mirrored to the claude.ai project.

## Version 177 (16 November 2026): trips setting out between midnight and 3 a.m. (Pacific) shown the night before
- Brendan: at 7.30 a.m. Wednesday (Newfoundland time) the Bar Haven had already left Isle Valen (6.00) and St. Leonard's (6.50) but was not on
  the map; "should appear at those times on Tuesday late". Cause: the dial runs 3 a.m. - 3 a.m. Pacific, and a trip that starts after midnight
  but before 3 a.m. on its day was only drawn from 3 a.m. (it was never carried back to the night before). It hit 152 trips, not only the
  Bar Haven: early Montreal suburban trains (before 6 a.m. Eastern), early CN and CP trains in the east, the Kyle and the Springdale.
- Fix in the page: each such trip gets a copy a day later (`early`, id + '^') shown on the night of the day before (`NEXT[day]` in
  activeTrips). Not for a Monday sailing (Sunday night is not carried round).

## Version 178 (16 November 2026): CP No. 14 at Minneapolis
- Brendan: the 1948 C&NW timetable has the train arriving Minneapolis 6.10 a.m., leaving 6.25. The Soo leg (sk_cp_t108s.csv) had the 1947 Soo
  No. 4's 6.30 a.m. arrival, after C&NW 404's 6.25 departure: the feed's one known problem. Arrival now 6.10a; check_gtfs reports 0 problems.
  The other Soo times are still the September 1947 table's.

## Version 179 (17 November 2026): the Newfoundland Railway on its summer schedule
- Brendan: rebuild the Newfoundland timetable from the 1948 table, the newspaper clippings and the 1949 summer schedule; trains known only from
  the 1948 notices estimated from the timetables, "similar to the standard we've been using for steamships".
- The five on_nfr files are now written by tools/nfr_1949.py (see its heading): times, stations and miles of the CN folder "Lines in
  Newfoundland", May 8, 1949 (summer); trains and days of the Newfoundland Railway notices, The Daily News, 5 - 9 July 1948 (local express No. 15
  Mon. and Wed. to Corner Brook, Sat. through to Port aux Basques; foreign express No. 1 Tue. and Thu.; the Overland Limited, No. 3, Sundays;
  mixed No. 5 to Argentia Mon., Wed., Fri.). Eastbound Nos. 2, 14, 16 and the branch mixed trains: the 1949 folder only. The Wednesday 9 p.m.
  Bonavista train (sleeper Trinity) is not in 1949: estimated to Clarenville on No. 15's running times, then taken to be M27. Flag stops with no
  printed time: put in between by the miles ('~f'). New time zone code NS (Newfoundland summer time, Pacific + 5 1/2 h).
- Was: the Official Guide's schedule of January 11, 1948, replaced on May 9, 1948.
- More stations (77 on the main line, from 39), the branches' sidings, Argentia via Placentia. Stations new from the folder that the place
  files have elsewhere (Riverside, Ville Marie, Summerville, Milton) are placed by mileage.
- Connections: the Cabot Strait on the folder's summer times (North Sydney 7.30 p.m. Tue., Thu., Sat.; Port aux Basques 9.00 p.m. Wed., Fri.,
  9.30 a.m. Mon.); the Springdale from Lewisporte at 8 a.m. after the express connections (Sun. 4, Thu. 8, Sun. 11); the Burgeo's eastbound sailing
  from Port aux Basques after Saturday's express (11 p.m. Sun. 11, estimated; new line nfbue).
- Scans in the private repo: scans/nfld1949 (the folder), scans/nfld1948_daily_news (the notices).

## Version 180 (17 November 2026): ocean liners, to the edge of the map's water
- Brendan: ocean ships sail to the edge of the water file and disappear (15 Nov); look for ships calling at Halifax and at other US and Canadian ports;
  ocean liners in a step and a list heading of their own (17 Nov). Sources: the Pier 21 ship arrival database for 1948 (Brendan's download,
  marine/pier21_arrivals_1948.csv, scheduled arrival dates; tools/pier21_qgis.py and tools/pier21_arrivals.py fetch it), the CP Montreal - Liverpool
  summer 1948 list, Foreign Trade (26 June 1948), The Daily News.
- New step ocean_build.py (after lo_build; own lane cache ocean_legs.json, reads lo_legs.json): lines flagged `ocean`, listed under "Ocean liners".
  Empress of Canada (CP; Montreal Sat 3, out through the Strait of Belle Isle); Ascania (Cunard; in by Belle Isle, Quebec, Montreal Sun 11);
  Aquitania (Cunard; in to Halifax, due Mon 12, seen coming in on Sunday); Marine Marlin (United States Lines; Halifax Tue 6, New York Thu 8);
  R.M.S. Newfoundland (Furness Warren; Halifax - Boston Tue 6, Boston - Halifax Fri 9 - St. John's Mon 12). Hours and the times at the edge
  ESTIMATED from service speeds. Edge points found from the basemap tiles: about 48.5 W beyond Belle Isle, 46.9 W south of the Grand Banks.
- With the steamers (lo_build): the Clarke Steamship Co.'s Island Connector, Charlottetown Thu 8 - St. John's Sun 11 - Montreal (new livery clk);
  the Fort Amherst now sails from New York to the edge of the water on the Bermuda course (69 W, 36 N) and is gone. boats_build: the Denali sails
  from Seattle and Ketchikan to the edge of the water in the Gulf of Alaska (145 W) and is gone.
- New liveries: cun (Cunard), usl (United States Lines), clk (Clarke). New water box GULF_BOX in lo_build.
- Not drawn, no dates: Laurentia (Donaldson), Beaverford (CP freighter, 12 passengers), the Lady boats (CN). Just outside the week: Sobieski
  (Halifax July 13), Kota Inten (Quebec July 16), Marine Shark (Halifax July 16); Tabinta and Saturnia (arrived June 29).

## Version 181 (17 November 2026): Detroit and Cleveland Navigation Co.
- Brendan: the D.&C. sailing list, summer 1948 ("All ships operate on Eastern Standard Time"). New step dcn_build.py (after cdgb_build, same method;
  lanes cached in dcn_legs.json); 8 lines, livery dcn, agency DCN:
  Detroit - Cleveland daily (Eastern States; Detroit 1.00 p.m., Cleveland 12.00 night); Detroit - Buffalo daily both ways at 5.30 p.m. (City of Detroit III,
  Greater Detroit); 7-day cruise Buffalo - Detroit - Mackinac Island - Chicago - Mackinac Island - Midland, Ont. - Detroit - Buffalo (City of Cleveland III);
  mid-week cruise Detroit - Mackinac Island - Harbor Springs - Midland - Detroit and week-end cruise Detroit - Harbor Springs - Mackinac Island - Detroit
  (Western States).
- Ports: Brendan's C.D.&G.B. points for Buffalo (Main Street), Cleveland (East Ninth Street), Mackinac Island, Chicago (the D.&C. Chicago dock not
  identified); Detroit Third Street Dock, Harbor Springs and Midland are Claude's, approximate. Scans: private repo, scans/marine/dcnav_1948_*.

## Version 182 (17 November 2026): the D.&C. Buffalo boats named night by night
- Brendan: pick one of the City of Detroit III and the Greater Detroit for each sailing and mark it an estimate. Each night one ship sails each way; they
  turn and turn about: Greater Detroit east from Detroit on Mon., Wed., Fri., Sun. (back from Buffalo the next night), City of Detroit III the other way
  round. Which ship on which night ESTIMATED (in the notes).

## Version 183 (17 November 2026): Owen Sound Transportation Co.
- Brendan: add the Owen Sound Transportation Co.; no 1948 schedule found, the company's history (Wikipedia) as the guide. New step ostc_build.py (after
  dcn_build, same method; livery ostc, agency OSTC); every time ESTIMATED except the hours the history gives (1927 pattern):
  S.S. Manitoulin on the North Channel "Turkey Trail": Owen Sound Monday 11.15 p.m. - Killarney - Manitowaning - Little Current - Gore Bay - Meldrum Bay -
  Cockburn Island - Hilton Beach - Richard's Landing - Sault Ste. Marie - Gargantua Harbour - Michipicoten (Wednesday night), back Thursday to Owen Sound
  Saturday 4.30 a.m.; week-end trip Owen Sound Saturday 11.15 p.m. - Killarney - Manitowaning - Little Current - Owen Sound Monday 4.30 a.m.
  Tobermory - South Baymouth auto ferry, S.S. Norisle and M.S. Normac: four crossings a day each, about two hours (estimated).
- Ports by Claude (approximate) except the Sault (the C.S.L. dock) and Michipicoten (the Algoma Central point).

## Version 184
- The clock rolls over (Brendan, 17 Nov 2026): when it plays past the end of the model day (3 a.m. Pacific), it carries on into the next day,
  and the day menu follows it; Sunday night runs on into Monday. Before, it jumped back to 3 a.m. on the same day. page_template.html only.

## Version 185
- Ontario Northland boat service on Lake Nipissing (Brendan, 17 Nov 2026): M.V. Chief Commanda, North Bay (Government Dock) - Callander (wharf) - Keyston Lodge -
  Dokis (French River) - back to North Bay, Monday, Wednesday and Friday. New step onrb_build.py (after ostc_build; lanes cached in onrb_legs.json); water from the
  basemap tiles, as in lo_build (Lake Nipissing is not in water_east.json). Ports: Brendan's points. Livery Ontario Northland yellow (.badge.v.onr, BOAT_COLOR onr).
- HIGHLY SPECULATIVE: no regular 1948 timetable in hand. The days are pencilled in (three trips a week, Brendan's understanding); the hours, North Bay 10.00 a.m. and
  back 5.30 p.m. Eastern Daylight Time, are from the special Old Home Week schedule of August 1948 (souvenir booklet, Nipissing University ICSOH; a scan, not read
  by Claude). Calls at Callander and Keyston Lodge (ten minutes each), an hour at Dokis and the direct run home are by distance at an even speed (about 12 mph):
  Callander 10.51, Keyston Lodge 1.02 p.m., Dokis 2.00 - 3.00 p.m. (EDT). Counts: 609 lines, 4198 trips, 6944 stops.

## Version 186
- CN's Grand Trunk in New England (Brendan, 17 Nov 2026): track from the KMZ "Grand Trunk Ry" by Mississippi Rails (Tony Howe and David Price), supplied by Brendan;
  imported by tools/mar_import_gtr.py to traces/maritimes/cn_gtr.geojson (own cn): Norton - Island Pond - Bethel - Portland, the Portland station lead, the Lewiston
  and Norway branches; the Rouses Point, Fort Covington and Alburgh border stubs kept as status 'later'. The trace agrees with the printed miles (15.8 / 15.9 to
  Island Pond, 79.5 / 79.5 to Bethel, 70.0 / 70.1 to Portland); Montreal - Portland traces 295.5 mi against 294.9 printed.
- CN Table 59 (Official Guide, table of April 25, 1948): the U.S. rows entered from the scans (t059_sherbrooke, t059_us) and Brendan's image. Norton and Island Pond
  as printed for every train (the estimated boundary row removed); Nos. 16 (Mon. - Fri.) and 126 (Sat.) on from Island Pond 12.50 p.m. to Portland (Grand Trunk
  Station) 5.35 p.m.; No. 17 Portland 8.20 a.m. daily except Sunday to Island Pond 1.20 - 1.35 p.m. and Montreal. The night trains (11, 12, 111, 112) and 209 / 210
  turn at Island Pond. Not entered: the buses (sign double dagger) and the Portland Union Station connections (Boston & Maine, to Boston and New York).
- New file on_cn_t060l.csv, Table 60 Danville Junc. - Lewiston (Grand Trunk Ry. System): No. 189 Danville Jct. 9.30 a.m. - Auburn - Lewiston 9.55 a.m. and No. 188
  Lewiston 8.35 a.m. - Danville Jct. 8.55 a.m., daily except Sunday; drawn as CN, labelled Grand Trunk (a CN subsidiary, like the CP subsidiaries; Brendan).
  Lewiston station at the end of track (Brendan); Auburn 0.4 mi short of it (approximate). The trains back out of Danville Jct. to Lewiston Jct.
- Station points: by printed mileage along the trace between the anchors Island Pond, Bethel and Portland (Portland at Brendan's Grand Trunk station point,
  43.65950 N, 70.24845 W). Portland, Oxford, Shelburne and Yarmouth carry their state (Portland, Me. ...) so the Canadian stations of those names keep their ids.
- Standing rule (Brendan): U.S. traces are Mississippi Rails unless he says otherwise. Fort Covington station point noted in TODO for CN 79 / 80.
- Counts: 610 lines, 4200 trips, 6966 stops; check_gtfs 0 problems.

## Version 187
- CP Montreal - Boston built whole (Brendan, 17 Nov 2026: the CP the owner of the Red Wing and the Alouette): CP Table 24 as transcribed earlier (on_cpfull_t024.csv,
  now merged and deleted), with Table 8 for White River Jct. CP over its own track to Newport, Wells River and Woodsville (the old Connecticut & Passumpsic
  Rivers line, CP in 1948 by Table 8's railways column), the Boston & Maine beyond.
  - on_cp_t024.csv: The Alouette 212 / 211 (by Woodsville, Plymouth, Concord, Manchester, Nashua, Lowell) and 214 / 213 (Montreal - Newport); 339.6 mi traced, 338.8 printed.
  - on_cp_t024r.csv: The Red Wing 210 / 209 (by Wells River, White River Jct. ar 2.20 a.m. / lv 12.30 a.m., Concord); miles beyond Wells River from the trace
    (the printed miles are the Plymouth route's); 355.3 mi traced.
  - on_cp_t024m.csv: mixed M770 / M769 Newport - Woodsville (63.9 traced, 64.0 printed).
  - The B&M stations between Plymouth / White River Jct. and Concord are not called at until the B&M timetables come in (Brendan).
- Track: tools/mar_import_newengland.py -> traces/maritimes/newengland.geojson, from the Mississippi Rails state maps of Vermont, New Hampshire and Massachusetts
  (raw KMZ in the private repo, traces/msrails/, with the Maine map): CP (own cp) North Troy - Newport - St. Johnsbury - Wells River; Boston & Maine (own bm)
  the rest, and a straight piece from the trace end to Brendan's North Station point (42 21 56.91 N, 71 3 42.53 W). New track colour --bm (the Maine Central gold).
- Station points by printed mileage along the traces between junction anchors (NE_PLACES in on_build.py).
- Noted for later (TODO): Portland Union Station (43.652243, -70.280710) for the Gull (Maine Central / B&M-owned); Quebec Central 1 / 6 still end at the border.
- Counts: 612 lines, 4202 trips, 6989 stops; check_gtfs 0 problems.

## Version 188
- Central Vermont Railway (CN subsidiary; drawn as CN, labelled Central Vermont, trip ids CV-; Brendan, 17 Nov 2026), from CV Table 5 and CN Table 1 (Official Guide, May 1948,
  tables of April 25, 1948; Brendan's images). Montreal - Cantic times kept as CN Table 51.
  - on_cn_t051v.csv (was cut at the border): Montreal - East Alburgh - St. Albans - Essex Jct. - Montpelier Jct. - White River Jct., the B&M on to Windsor, Bellows Falls, Brattleboro,
    East Northfield and Springfield: The Washingtonian 20 (with B&M 732 to Springfield), The Montrealer 21 (B&M 733 from Springfield), The Vermonters 304 / 404 / 303 (St. Albans -
    White River Jct.), the Ambassador's New York section 74-59 / 66-77 (White River Jct. - Springfield). On this map the New York trains end at Springfield. 308.0 mi traced, 305.9 printed.
  - on_cn_t051a.csv: The Ambassador 332 / 307 Montreal - Boston (B&M from White River Jct.); 328.0 traced, 325.8 printed.
  - on_cn_t001v.csv: Table 1, Montreal - St. Johns - St. Albans by Stanbridge and St. Armand: 608-46, 46 (Sundays from St. Johns), 44, 43-605, 45-65. St. Johns - St. Alexander a straight estimate.
  - Not entered: the Burlington and Montpelier / Barre motor coaches; the B&M's own Connecticut River trains and 320 / 313 (waiting for the B&M timetables).
- White River Jct. - Boston: B&M 302 / 325 carry the Red Wing's and the New Englander's Boston cars; drawn as the CP's Red Wing for now (note on on_cp_t024r; owner later, Brendan).
- Quebec Central 6 / 1 through to Newport, Vt. (Beebe Jct. - Derby Line - Newport, Q.C. in CP Table 8; Brendan's "Beebe Jct."); CN 79 / 80 into Fort Covington, N.Y. at Brendan's station point.
- Track: tools/mar_import_newengland.py adds the Central Vermont (own cn) St. Albans - Essex Jct. - White River Jct. - Windsor, Fonda Jct. - East Alburgh, Fonda Jct. - the border
  (St. Armand line), Brattleboro - South Vernon; the B&M Windsor - Bellows Falls - Brattleboro and the Connecticut River line South Vernon - Springfield; the Quebec Central's
  Newport - Derby Line (own cp). tools/mar_import_gtr.py: the Alburgh and Fort Covington stubs now in use. Mississippi Rails state maps.
- Station points by printed mileage along the traces (NE_PLACES). Joint stations (merge_stations.py): CP and CN at White River Jct., Concord, Manchester, Nashua, Lowell, Boston North Station.
- Counts: 614 lines, 4212 trips, 7018 stops; check_gtfs 0 problems.

## Version 189
- Springfield, Mass. (Brendan, 18 Nov 2026): all trains call at Springfield Union Station (42.106238, -72.593270), on the New York Central (Boston & Albany) line. The
  Central Vermont trains now run off the Connecticut River line onto a slice of the B&A main line (own nyc; Mississippi Rails Massachusetts map, within 4 km of the station)
  and into the station. North - south through trains will reverse there once the New Haven is built; the wye track is missing from the trace (TODO).
- Barre & Chelsea R.R. (Brendan, 18 Nov 2026), CP timetable 1948, Table 26: Woodsville - Wells River - Montpelier, two trains each way daily except Sunday and one on Sundays
  (no numbers printed). New railway in on_lines.py (onbc, kind D, own bc, agency BC; colour #2E6B4F dark green, Claude's pick), page entries (badge, colours, list),
  track the Montpelier & Wells River line from the Mississippi Rails Vermont map (38.2 mi traced). Woodsville and Wells River merged with the CP stations.
- Counts: 615 lines, 4218 trips, 7019 stops; 63 agencies; check_gtfs 0 problems.

## Version 190
- Grand Trunk Western (CN subsidiary: drawn as CN, labelled Grand Trunk Western, trip ids GTW-; Brendan, 18 Nov 2026): the tables transcribed in Version 121 (Official Guide,
  April 25, 1948; Eastern time), now built as on_cn_t146 (Durand - Saginaw - Bay City), t148 (Detroit (Brush Street) - Mount Clemens - Port Huron (Tunnel)), t149 (Jackson -
  Pontiac - Romeo - Richmond, mixed), t150 (Detroit - Pontiac - Durand - Owosso - Ionia - Grand Rapids - Muskegon), t152 (Durand - Owosso - Carson City - Greenville, mixed),
  t153 (Pontiac - Imlay City - Cass City - Caseville, mixed); the on_gtwfull files removed. Station names carry ", Mich." (ids _MICH); Detroit is the CN's Brush Street station.
  Forced over the trace where it is shorter than printed: Durand - Owosso (13.4 / 11.5), Owosso - Grand Rapids, Pontiac - Rochester - Washington - Romeo (22 / 28.6).
- Track: tools/mar_import_gtw.py -> traces/maritimes/gtw.geojson: the Mississippi Rails GTW map; Brendan's Brush Street trace (Milwaukee Jct. - the riverfront) with a
  dashed link to the Brush Street station point; his St. Clair Tunnel trace (Port Huron - Sarnia); the Chicago line from his export (GTW Elsdon - the C&WI, own cwi,
  into Dearborn Station), picked by Claude; a dashed Ferrysburg - Muskegon estimate (not in the trace); a tie at Richmond (150 m).
- Station points (GTW_PLACES): anchors at trace ends, the rest by printed mileage along the trace (the collection lookup matched St. Johns, Mich. to St. Johns, Que.).
- Not built: Table 147 (the Chicago main line) is not in the scans; the through trains still end in the St. Clair Tunnel.
- Page: state and province tags hidden in station names (Brendan).
- Counts: 621 lines, 4243 trips, 7096 stops; check_gtfs 0 problems.

## Version 191
- CN / Grand Trunk Western Table 95, Port Huron - Chicago (Official Guide, April 25, 1948; Brendan's image, 18 Nov 2026), added to on_cn_t090s.csv: The International Limited
  (15 / 14), The Inter-City Limited (17 / 6), The La Salle (5) and The Ontario Limited (20; Table 95 heads it The Maple Leaf) run London - Sarnia - St. Clair Tunnel - Port Huron -
  Flint - Durand - Lansing - Battle Creek - South Bend - Valparaiso - Chicago (Dearborn Station), 397.5 mi traced / 395.7 printed. Eastern time to Battle Creek, Central beyond
  (Battle Creek's Central departures entered an hour later in Eastern). The Detroit sections are the Table 150 trains (57, 21 down; 22, 56, 28 up), already drawn.
- Fix: No. 20 is a p.m. train London - Toronto and Port Huron - London (Table 90 scan): it had been entered a.m. in on_cn_t090s and on_cn_t090b.
- Grand Trunk Western car ferry Muskegon - Milwaukee (Brendan): new step gtwf_build.py, four sailings each way daily, six and a half hours; docks approximate; unnamed ships.
- Grand Rapids - Muskegon: by trackage rights over the Pennsylvania (GR&I) from Penn Jct. (Brendan: the GTW gave up Greenville - Simpson in 1946); Mississippi Rails trace
  (traces/gtw/prr_grand_rapids_muskegon.json), own prr, PRR Tuscan red (#7C3030; Wikipedia's Tuscan red; Brendan: "a tolerably accurate livery"). The dashed Ferrysburg line removed.
- Track ties at South Bend (190 m) and Penn Jct. (110 m). Imlay City at the crossing of the Port Huron - Flint and Pontiac - Caseville lines; Capac - Imlay City - Lapeer forced.
- Counts: 623 lines, 4251 trips, 7114 stops; check_gtfs 0 problems.

## Version 192
- New York Central, St. Lawrence & Adirondack branch (Brendan, 18 Nov 2026): the Official Guide table "Malone - Montreal, via St. Lawrence and Adirondack Branch" (April 25, 1948)
  replaces the four CP Table 18 trains that ended at an estimated border point (on_nyc_t018.csv, same line key). Every station Montreal (Windsor Station) - Westmount -
  Montreal West - LaSalle - Adirondack Jct. - Chateauguay - Beauharnois - Valleyfield - Huntingdon - Athelstan - Constable - Malone, N.Y.; nine trains: the New York trains 2 and 4
  (to Malone) and 5 and 3 (from Malone), the Malone locals 25, 11 (Sundays) and 32, and the Saturday Valleyfield trains 27 and 26. 65.4 mi traced, 66 printed.
- Track: Brendan's Malone - the border and Lake Clear Jct. - Malone traces (Mississippi Rails; traces/nyc/malone.json, traces/maritimes/nyc_malone.geojson, own nyc). Malone station at
  their junction. Several small stations placed by printed mileage along the track (Kanawaki, The Heights, Woodlands, Bellevue, Maple Grove, Cecile Jct., Huntingdon, Constable).
- Counts: 623 lines, 4256 trips, 7132 stops; check_gtfs 0 problems.

## Version 193
- NYC Montreal - Malone (Brendan, 18 Nov 2026: NYC trains over the CP used the CP stations): LaSalle and Adirondack Jct. are now the CP stations (CP_LASALLE,
  CP_ADIRONDACK_JUNCTION), shared with CP Tables 23 / 24, as Montreal (Windsor Station), Westmount and Montreal West already were. Athelstan (Glen Elm) at the
  Delamere station point, as before; the Delamere file's NYC stations beyond were not reassigned.
- Queued Quebec fixes (Brendan, 18 Nov 2026):
  - CV Table 1 St. Johns - St. Alexander: the old SS&C piece (Saint-Jean - Farnham) is used up to the Montreal & Vermont Junction wye east of Iberville and cut there;
    the straight estimate on oncn001v is gone. CN Table 72 into Iberville takes the same track (0.46 mi shorter).
  - Stanbridge: one union station for the CP (Table 22) and the Central Vermont (CP_STANBRIDGE merged with CN_STANBRIDGE) at the CV point (45.11138, -73.02607);
    a short estimated CP link (about 0.7 km, drawn broken) carries the CP trains from their line to it.
  - St. Jerome: the straight "Mirabel line - St. Raymond subdivision tie" removed from the links file; the trains use the bypass piece over existing track
    (Brendan: the Mirabel bypass used a stretch of pre-existing track). oncn070 has no estimated piece now.
  - Barre & Chelsea colour: plum (#9C4F7A), as the green read as CN.
- Toronto, Hamilton & Buffalo pool trains (Brendan, 16 Nov 2026): the Toronto - Buffalo trains run through as one train each in TH&B livery and agency, with the TH&B number:
  372, 374, 380, 382 down (CP 721, 741, 801, 821) and 371, 375, 379, 383 up (CP 712, 752, 792, 832), Toronto - Sunnyside - Hamilton (Hunter Street) - Welland - Fort Erie -
  the international boundary (new on_thb_t056p.csv, line onthb056p). The CP number is in the note; the NYC numbers are still to be looked up. The columns came out of
  on_cpthb_t056.csv (CP 731, 761, 763, 732, 722, 762 stay CP Toronto - Hamilton) and on_thb_t056.csv (76 and 73, the Hamilton - Buffalo gas-electrics, stay TH&B only).
- Fix during the build: the SS&C edit had dropped the check that skips pieces already covered by other track, which moved stations and routes on lines across the map
  (Montreal West on the CP North Shore lines, a mile-long spike at Park Avenue); restored before publishing. Only oncn001v, oncn072, oncp022s, onnyc018 and the TH&B lines changed.
- Counts: 624 lines, 4248 trips, 7129 stops; check_gtfs 0 problems; check_speeds the 3 known hops.

## Version 194
- The Soo Line (Minneapolis, St. Paul & Sault Ste. Marie, with the leased Wisconsin Central), from the Official Guide, May 1948, pages 1047 - 1052 (Brendan's images, 19 Nov 2026;
  scans in the private repo, scans/og1948_soo/; table dates from December 1945 to April 1948 as printed). Drawn as CP, labelled Soo Line (Brendan: "Draw as CP, Soo label", like the
  Central Vermont and the GTW under CN); trip ids SOO; Central time printed, shown two hours earlier. 29 files, on_soo_t001 ... t026a.csv, in on_build (SOO_PLACES):
  - Table 1 Chicago (Grand Central Station) - Waukesha - Fond du Lac - Neenah - Stevens Point - Marshfield - Owen - Chippewa Falls - St. Paul - Minneapolis: Nos. 1 / 2; No. 17
    Chicago - Owen - Ladysmith - Superior - Duluth with its Twin Cities section No. 5 from Owen; No. 18 from Duluth, joined at Owen by No. 6 from Minneapolis.
  - Table 5 Spencer - Abbotsford - Prentice - Mellen - Ashland (117 / 118); Chelsea - Rib Lake and Mellen - Hurley - Ironwood - Bessemer mixed.
  - Table 6 Minneapolis - St. Paul - Dresser - Frederic - Superior - Duluth (62 / 63).
  - Table 7 Minneapolis - Ladysmith - Rhinelander - Pembine - Gladstone - Manistique - Trout Lake - Sault Ste. Marie (8 / 7, all stations; replaces CP Table 70's nine-station
    transcription, kept unbuilt); Rhinelander - Gladstone mixed; Dresser - Ladysmith (84 / 85).
  - Table 8 Argonne - Crandon - Shawano - Appleton - Neenah-Menasha mixed; Table 10 Hankinson - Oakes - Wishek - Bismarck (251 / 250), Drake - Max - Sanish (259 / 258),
    Max - Bismarck (271 / 270), Prairie Jct. - Plaza; Table 11 Wishek - Pollock, S.D.; Table 12 Duluth - Moose Lake - Bemidji - Thief River Falls (65 / 64), Lawler - East Lake;
    Table 13 Superior (21st St.) - Onamia - Brooten - Glenwood; Table 16 Manitowoc - Hilbert Jct. - Menasha - Neenah; Table 17 Barron - Ridgeland; Table 18 Gladstone - Rapid River -
    Eben Jct.; Table 20 Abbotsford - Athens; Table 21 Marshfield - Greenwood; Table 22 Cameron - Rice Lake; Table 23 Fairmount - Veblen - Grenville; Table 24 Flaxton - Whitetail,
    Mont.; Table 25 Fordville - Devils Lake - Drake; Table 26 Thief River Falls - Fordville - Egeland - Kenmare and Egeland - Armourdale.
  - Not entered: the other railways' columns printed with them (C. & N.W., N.P., G.N., Milwaukee Road; through-ticket arrangements, Brendan); the Soo Nos. 3 / 4 and 109 / 110
    (already drawn as the Mountaineer's Soo leg and the Winnipeger): connections; buses; Table 19 (freight only).
- Track: the Mississippi Rails Soo KMZ (Tony Howe and David Price) as traces/maritimes/soo.geojson (tools/mar_import_soo.py; branch ties of 150 - 600 m), and Brendan's traces
  (traces/soo/brendan_soo_pieces.json): the B&O Chicago Terminal into Grand Central Station (B&O property; own bo, B&O dark blue #1D3461, new on the page); Superior: the Soo
  connection, the Northern Pacific Grassy Point bridge (own np) and the final approach to the Duluth Soo depot; the Ridgeland and Rice Lake branches; St. Paul - Minneapolis over the
  Northern Pacific "Line A" (trackage rights from 44 57 38.70 N, 93 05 09.44 W; the Mountaineer and the Winnipeger keep the Milwaukee Road) into the Milwaukee Road station, and the Soo
  Connector past the Great Northern station; Hilbert Jct. - Menasha - Neenah over the Milwaukee Road (trackage rights; own milw).
- Stations: Grand Central Station, Superior (Winter St. and Ogden Ave.), Duluth (Superior St. and 6th Ave. W.), Menasha (probably the Milwaukee Road station) and St. Paul Union
  Depot (44 56 48.89 N, 93 05 07.30 W; moved for the Winnipeger, the Mountaineer and the GN too, sk_lines.py) at Brendan's points; Sault Ste. Marie: the CP station on the Ontario
  side (Brendan), reached by a dashed straight estimate across the International Bridge (no trace yet); No. 1 into the Great Northern station at Minneapolis (Table 1 sign "Arrives
  G.N. Ry. Station"); Hankinson, Drake, Flaxton, Glenwood, Plummer, Thief River Falls shared with the Mountaineer and the Winnipeger. Other stations by printed mileage.
- Readings to check (TODO.md): Table 7 Nos. 8 / 7 daily (Table 9 prints ex Sat / ex Mon); No. 7 Bruce printed 7.35 (left out); Table 6 St. Croix Falls section (left out);
  Table 13 No. 160 days; Table 23 La Mars state.
- Stanbridge (queued fix): the CP / Central Vermont union station at Delamere's "Gare Stanbridge Union station" (45.11758, -73.03388); the CP trains reach it over Delamere's
  Stanbridge junction siding (links file), replacing V193's dashed estimate to the CV track end.
- Counts: 653 lines, 4314 trips, 7546 stops; check_gtfs 0 problems; check_speeds the 3 known hops. Only the Soo lines, oncn001v / oncp022s (Stanbridge) and the St. Paul stop of
  skcp091 / skjcp13 / skgn007 changed.

## Version 195
- Barre & Chelsea from the Official Guide, April 25, 1948 (Brendan's image, 19 Nov 2026; private repo scans/og1948_bc/): on_bc_t026.csv now has the train numbers (1, 3, 91 to
  Montpelier; 2, 4, 90 from Montpelier), all nine intermediate stations (Boltonville, South Ryegate, Groton, Rickers, Lakeside, Lanesboro, Marshfield, Plainfield, Fairmont; by printed
  mileage) and the printed miles (Wells River 37.9 from Montpelier). Same times as the CP Table 26 version (V189); No. 4 does not call at Wells River (the CP table had f3.35).
  Barre - Montpelier and the Barre branch (to Websterville): freight only.
- Counts: 653 lines, 4314 trips, 7555 stops; check_gtfs 0 problems.

## Version 196
- Sault Ste. Marie: the Soo trains cross the International Bridge on the CP "Sault branch" piece of the Ontario collection (Delamere; Brendan, 19 Nov 2026), with a 0.6 km dashed
  straight line over the gap from the end of the Mississippi Rails trace; replaces V194's 3.3 km straight estimate. Trout Lake - Sault Ste. Marie, Ont. now 48.0 mi traced vs 44.4 printed
  (to the Michigan depot): the bridge and the run round to the CP station. The CP Sault station moved 4 m (a node of the old estimate).
- A union-station colour (Brendan: "a general union-station colour for union railways / junction railways that don't extend very far"): own 'union', warm grey (#8C8279; dark theme
  #B8AFA5; Claude's pick), for the St. Paul Union Depot approach (Union Depot is owned by the railways that use it, about 9.24 miles of track; Brendan). The Chicago & Western Indiana
  (own cwi, Dearborn Station approach) gets the same colour (it had none). The Milwaukee Road through St. Paul stays Milwaukee Road (through running; Brendan).
- Counts unchanged: 653 lines, 4314 trips, 7555 stops; check_gtfs 0 problems.

## Version 197
- The Washingtonian (No. 20) and the Montrealer (No. 21) run through to Washington: Springfield - Hartford - New Haven - Hell Gate Bridge - New York (Pennsylvania Station) - Philadelphia -
  Baltimore - Washington (Union Station). Track: Brendan's NEC2.geojson (19 Nov 2026; FRA rail network export; raw file in the private repo, traces/nec/), imported by
  tools/mar_import_nec.py as traces/maritimes/nec.geojson: main, other and industry arcs (the Hell Gate approaches are coded industry), yards and sidings left out. Owners drawn as in
  1948: the New Haven in Massachusetts, Connecticut and Westchester (own nh; burnt orange #B5651D, dark theme #E09A5C, Claude's pick: green would read as CN), the New York Connecting
  Railroad over Hell Gate (PRR / New Haven joint: the union-station colour), the Pennsylvania from the Penn Station tunnels to Washington (own prr, Tuscan red). Brendan may replace it
  later with PRR and NYNH&H traces.
- Only the New York (Pennsylvania Station) and Washington times are printed (CV Table 5's notes: No. 20 New York 7.10 a.m., Washington 12.10 p.m.; No. 21 Washington 3.10 p.m., New York
  7.45 p.m.), so the trains pass the stations between without calls; the miles beyond Springfield are the traced miles (136.2 and 222.9), not printed. Springfield is now a call on the
  way. The Ambassador's New York section still ends at Springfield (Grand Central needs the New Haven to Woodlawn and the NYC Harlem line, not in the file).
- Counts: 653 lines, 4314 trips, 7557 stops; check_gtfs 0 problems.

## Version 198
- The Duluth, South Shore & Atlantic and its Mineral Range R.R. (a CP subsidiary: drawn as CP, labelled Duluth, South Shore & Atlantic; trip ids DSSA; Brendan, 20 Nov 2026), from
  the Official Guide, May 1948 (tables dated January 1, 1948; Brendan's images; private repo scans/og1948_dssa/): on_dssa_t001.csv Mackinaw City - St. Ignace - Trout Lake - Soo
  Junction - Marquette - Champion - Nestoria - Houghton - Calumet (Nos. 1 / 2 daily except Sunday; Nos. 9 / 10 Champion - Calumet daily, the DSS&A part of the Copper Country
  Limited with the Milwaukee Road at Champion); on_dssa_t001d.csv Marquette - Nestoria - Ewen - Ashland - Iron River - Superior - Duluth (No. 7 through Sunday - Friday, Saturdays
  Marquette - Champion only; No. 8 from Duluth Sunday - Friday, Sundays Champion - Marquette only, as printed); on_dssa_t019.csv the Sault Ste. Marie (freight yard) - Soo Junction
  mixed. CP Table 74's transcription (on_dssa_t074*) kept, superseded.
- Track: Mississippi Rails DSS&A KMZ (tools/mar_import_dssa.py -> traces/maritimes/dssa.geojson). The DSS&A's own Marengo Jct. - Superior line abandoned in 1934 (Brendan): the trains
  run by trackage rights over the Soo Line into Ashland and the Northern Pacific by Iron River to Superior (Brendan's NP trace and his approach to the Soo Line station; a 2.2 km
  dashed gap between them). The Straits of Mackinac: the Mackinac Transportation Co.'s car ferry Chief Wawatam, a dashed straight line between Brendan's dock points; his lead from
  the St. Ignace dock. Ashland, Superior and Duluth are the Soo Line stations; Trout Lake one station at the DSS&A / Soo crossing (the Soo's Trout Lake moved about 300 m).
- Counts: 656 lines, 4324 trips, 7599 stops; check_gtfs 0 problems.

## Version 199
- The Straits of Mackinac car ferry (Mackinaw City dock - St. Ignace dock, the Mackinac Transportation Co.) is drawn as a train ferry (own water, like Mulgrave - Point Tupper; Brendan,
  20 Nov 2026), unnamed; the DSS&A miles from St. Ignace are entered plus 5.9 (the dock-to-dock course on the map; none printed).
- Arnold Transit Company, St. Ignace (Dock No. 1, Brendan's point) - Mackinac Island (the Arnold Dock, the D.&C. port): three round trips daily (St. Ignace 10.15 a.m., 1.45 p.m.,
  5.40 p.m.; Mackinac Island 7.55 a.m., 12.30 p.m., 4.30 p.m.; Eastern time; daily, Brendan), 30-minute crossings (Claude's estimate). New step atc_build.py (after gtwf_build and
  dcn_build), livery atc (brown #7A5C2E, Claude's pick). Mackinaw City - Mackinac Island and the Les Cheneaux route print no times: not entered.
- Counts: 658 lines, 4330 trips, 7600 stops, 64 agencies; check_gtfs 0 problems.

## Version 200
- Arnold Transit Company from the August 1950 Official Guide, standing in for July 1948 (Brendan, 20 Nov 2026: the May 1948 Guide's three St. Ignace sailings look like an
  off-season list, two of its five columns blank, and it prints no times for the Mackinaw City and Les Cheneaux routes). All daily, Eastern time:
  - St. Ignace - Mackinac Island, five each way (St. Ignace 9.00, 11.15 a.m., 1.30, 4.15, 6.15 p.m.; the island 7.55, 10.15 a.m., 12.30, 3.15, 5.15 p.m.), 35-minute crossings.
  - Mackinaw City (State Ferry Dock, Brendan's estimated point) - Mackinac Island, five each way (Mackinaw City 9.00, 11.15 a.m., 1.15, 3.15, 6.45 p.m.; the island 10.15 a.m.,
    12.15, 2.15, 5.00, 8.00 p.m.), 40-minute crossings.
  - Mackinac Island - Les Cheneaux Club - Cedarville, one round trip (1.15 p.m., 3.05, 3.40; back 3.45, 4.20, 6.15 p.m.; Brendan's points). Stops on signal Hessel - Cedarville;
    the 1948 Guide names Coryell Island as the end of the route (not drawn). The lane from the Club to Cedarville goes round the outside of the islands (the channels by Hessel
    are closed at the basemap's resolution).
  - Crossing times from the July 1958 Arnold Line brochure (none printed in either Guide).
- Counts: 662 lines, 4346 trips, 7603 stops, 64 agencies; check_gtfs 0 problems.

## Version 201
- The Ambassador's New York section (Nos. 74-59 / 66-77) runs through to New York (Grand Central): Springfield over the New Haven to New Rochelle, Woodlawn Jct. and the New
  York Central Harlem line and Park Avenue, on Brendan's traces of 20 Nov 2026 (New Haven Woodlawn Jct. - state line, NYC Harlem Mott Haven Jct. - White Plains, GCT final
  approach; tools/mar_import_nec.py, traces/nec/brendan_ny_pieces.json; KMLs in the private repo). Moved into its own file, on_cn_t051n.csv; Grand Central ar 9.08 p.m. / lv
  8.10 a.m. as printed in the trains' notes; the miles beyond Springfield are traced (134.8), not printed. Harlem and Park Avenue own nyc; Woodlawn - New Rochelle own nh.
- Arnold Transit: the 1958 name M.S. Ottawa taken off the Les Cheneaux boat; all Arnold boats unnamed (Brendan, 20 Nov 2026).
- Counts: 663 lines, 4346 trips, 7604 stops, 64 agencies; check_gtfs 0 problems.

## Version 202
- The Maple Leaf (CN Nos. 90 / 93) runs on from the Niagara River as a CN train to Buffalo (Lehigh Valley station), Brendan's plan of 20 Nov 2026 (the L.V. Buffalo - New York
  train to follow as its own connecting train). Times from the Lehigh Valley's Washington - New York table (Official Guide; private repo scans/og1948_lv/): Suspension Bridge ar 8.50 /
  lv 9.00 p.m., Niagara Falls, N.Y. 9.10, Depew (est.), Buffalo ar 10.25 p.m.; north Buffalo lv 3.50 a.m., Depew (est.), Niagara Falls 5.11, Suspension Bridge ar 5.18 / lv 5.30 a.m.
  Depew (Brendan's point) is where the section meets the L.V. New York trains (note h); its times and mileage (by the trace) are estimated. Niagara Falls, N.Y. is the N.Y.C. station
  (Brendan's point; the L.V. had none of its own); Buffalo at Brendan's L.V. station point. Suspension Bridge is put at the junction at the U.S. end of the bridge (Claude), 0.1 mi from
  the station against 1.8 printed: to check.
- Track: tools/mar_import_lv.py -> traces/maritimes/lv.geojson, the Mississippi Rails Lehigh Valley KMZ (own lv, Lehigh Valley red #A3262A, Claude's pick; the Buffalo terminal
  tracks come from the KMZ's historic-map folders), Brendan's trace from the N.Y.C. Niagara Falls station out onto the gorge line (own nyc), and a dashed straight estimate along
  the N.Y.C. from the gorge line to Niagara Jct. (North Tonawanda), where the L.V.'s Depew & Tonawanda line begins (N.Y.C. trace wanted).
- Counts: 663 lines, 4346 trips, 7608 stops, 64 agencies; check_gtfs 0 problems.

## Version 203
- Fix (published between V202 and V203): the Lehigh Valley colour had gone into the boat colour map as well as the track colour list, which broke the page's script; the
  page is tested in a browser before every push.
- The Maple Leaf at Niagara Falls and Buffalo (Brendan, 20 Nov 2026): Suspension Bridge, N.Y. is the N.Y.C. station by the bridge (his earlier point); Niagara Falls, N.Y. is
  the N.Y.C. station downtown (his point, 43 05 14.51 N, 79 03 36.82 W; CN and L.V. by trackage rights), 3.2 mi traced from Niagara Falls, Ont. against 3.3 printed. The
  N.Y.C. Niagara Falls - Gratwick - Tonawanda - Niagara Jct. comes from his Mississippi Rails NYC_Canada_Export.kmz (only those pieces for now), replacing the dashed estimate;
  Depew - Buffalo now runs on the L.V. track (was drawn straight: the length check refused the track against the printed miles; forced).
- Counts: 663 lines, 4346 trips, 7608 stops, 64 agencies; check_gtfs 0 problems.

## Version 204
- CN trains that change number at Hamilton run through as one train (Brendan, 20 Nov 2026; checked against the Table 79 scan, where each pair is printed in one column):
  101 / 102, 89 / 90 (The Maple Leaf), 187 / 184 southbound; 93 / 94 (The Maple Leaf), 91 / 92, 107 / 108 northbound. NUM_JOINS in real_ends.py (the through-train rule otherwise
  needs the same number). Not joined: 83 / 86 and 183 / 186 (sections off a London train), 95 / 6 (added to the Inter-City Limited), 9 / 84 (printed in one column, but 84 leaves
  Hamilton two hours later and only daily except Sunday).
- Counts: 663 lines, 4346 trips, 7608 stops, 64 agencies; 179 through-train joins; check_gtfs 0 problems.

## Version 205
- The Delaware & Hudson from the Official Guide, April 25, 1948 (Brendan's pages and Mississippi Rails KMZ, 21 Nov 2026; scans in the private repo, scans/og1948_dh/):
  Table 1 (Albany / Troy - Saratoga Springs - Whitehall - Plattsburg - Rouses Point), Table 2 (Fort Edward - Glens Falls - Lake George), Table 3 (Plattsburg - Lyon Mountain),
  Table 5 (Saratoga Springs - North Creek), Table 7 (Albany - Oneonta - Binghamton), Table 9 (Scranton - Carbondale). D&H colour as before (kind f).
- The New York - Montreal trains run through (Brendan): Nos. 9, 35 (The Laurentian), 7 north and Nos. 34 (The Laurentian), 8, 10 (Montreal Limited) south, New York (Grand
  Central, shared with the Ambassador) over the N.Y.C. Hudson line to Albany / Troy, the D&H to Rouses Point, the Napierville Junction Ry. and the C.P. to Windsor Station. They
  replace on_dh_t018.csv (C.P. timetable, to the border). No. 35 replaced No. 37 from June 6: New York 8.30 a.m., Troy 11.40 a.m., Montreal 6.35 p.m. from the C.P. 1948 timetable;
  its D&H times are No. 37's April times 35 minutes earlier (estimated). Nos. 8 and 10 both leave Troy 3.05 a.m. and are due at Grand Central 6.20 a.m.: drawn together from Troy.
  Other trains' New York times are N.Y.C. connections, in the notes. Train links recorded (links=) per the new transcription rule.
- Track: tools/mar_import_dh.py -> traces/maritimes/dh.geojson (the D&H KMZ; the two Saratoga Springs "old alignment" pieces are the 1948 line through the station; Erie trackage
  rights north of Carbondale kept as D&H track, unused); the N.Y.C. Hudson line, Albany Union Station and the Troy & Greenbush from Brendan's NYC export. Troy Union Station
  (Brendan's point) is reached by dashed straight estimates from Green Island and the Troy & Greenbush ends (traces wanted). Stations: Troy and Saratoga Springs at Brendan's
  points, Albany at Union Station, others at trace junctions and ends or by printed mileage. FRA arcs of the Hudson line in nec.geojson were drawn as New Haven: now N.Y.C.
- Counts: 671 lines, 4375 trips, 7687 stops, 64 agencies; check_gtfs 0 problems.

## Version 206
- Troy (Brendan, 21 Nov 2026): the D&H trains reach Troy Union Station over the Troy Union Railroad (jointly N.Y.C., D&H and B&M; Mississippi Rails Troy_Union_RR.kmz,
  own union, the terminal-railway colour) and Brendan's trace of the D&H bridge from Green Island (own dh); the N.Y.C. Troy & Greenbush tied on (0.3 km). The V205 dashed
  estimates are gone.
- Counts unchanged: 671 lines, 4375 trips, 7687 stops, 64 agencies; check_gtfs 0 problems.

## Version 207
- The Rutland Railroad (new railway, kind U, forest green with yellow badges: the known livery, Brendan 21 Nov 2026), Official Guide April 25, 1948 (Brendan's pages and Mississippi
  Rails KMZs; scans in the private repo, scans/og1948_rut/):
  - Table 1 through trains New York (Grand Central) - Troy - Rutland - Burlington - Rouses Point - Montreal (Central Station): Nos. 51 / 52 The Mount Royal, 65 / 64 Green Mountain
    (through cars by the equipment list). New York - Troy over the N.Y.C., Troy - White Creek over the B&M (Brendan's Troy & Boston trace), Rouses Point - Montreal over the C.N.;
    they replace C.N. Table 51's Rutland pieces to the border (on_cn_t051 skipped). Rouses Point: the D&H station (shared). Burlington: the two trace pieces end 0.76 km apart at
    the station (the trains reverse): a dashed estimate.
  - Table 1 locals Nos. 87 / 88 Rutland - Rouses Point; Table 4 Ogdensburg Division (Nos. 7, 3, 8, 6); Table 6 Addison Branch (Leicester Junction - Whiting - Larrabees Point).
  - Table 3 (Boston - Fitchburg - Keene - Bellows Falls - Rutland) transcribed (on_rut_t003.csv) but not built: waits for Brendan's B&M Fitchburg - Keene - Bellows Falls trace.
- Counts: 674 lines, 4385 trips, 7742 stops, 65 agencies; check_gtfs 0 problems.
- (after V207, 22 Nov 2026) Rutland colours: in dark mode the Rutland green could not be told from the C.N. (Brendan). Now light #1C3F16 (dark forest green, yellow badge text),
  dark #D4D65A (yellow-green, dark green badge text).

## Version 208
- Station names by zoom and owner (Brendan, 22 Nov 2026; station_names.py, run at assembly after real_ends):
  - Zoomed out a station is labelled with its city ("Montreal", "Toronto", "Vancouver"; one label per city); zoomed in, or selected, with its station name: a station with a
    1948 name is that name ("Windsor Station", "Union Station", "Central Station", "Grand Central Terminal", "North Western Terminal", "Union Depot", "Park Avenue",
    "125th Street"); where a city has several stations with no particular name, "Town (RR)" ("Vancouver (CPR)", "Vancouver (CN)", "Vancouver (GN)", "North Bay (CN)",
    "Minneapolis (Milwaukee)"). Train ends follow the same rule (Montreal - Vancouver zoomed out; Windsor Station - Vancouver (CPR) zoomed in). Panels, boards, search and the GTFS
    stop_name keep the city as well ("Union Station, Toronto"). Place names in their own right (West Toronto, Montreal Nord, Montreal West) unchanged.
  - Brendan's list: Winnipeg CN station "Union Station"; Seattle "King Street Station" (GN, NP) and "Union Station" (Milwaukee, UP); Duluth CN_DULUTH "Union Depot" (identified;
    not moved, Brendan); Niagara Falls disambiguated NY / ON; B.C. Electric "Davie Street" (Vancouver) and "Carrall Street" (the other Vancouver terminal).
  - CPR, not CP, wherever the railway is abbreviated: badges, "(CPR)" in names, labels and notes, the footer's "CPR Tables". CN stays CN.
  - Station owner: the owner of the track under the station (segment owner, else the line's), most common across the lines that call; station notes and GTFS stop_desc read
    "<Owner> station; also served by ..." (ports and landings left as they were). No owner colour on markers (Brendan). Joint / union owners still to check per station.
- North Bay: the Ontario Northland's "North Bay (C.N.)" and "North Bay (C.P.)" now use the CN and CPR stations (CN_NORTH_BAY, CP_NORTH_BAY) instead of a separate pair
  placed by the ONR table's mileage (Brendan): one station fewer.
- Straits of Mackinac car ferry: a course over the water (least-cost path over the basemap water, traces/dssa/straits_car_ferry_lane.json) instead of a straight line over land.
- Counts: 674 lines, 4385 trips, 7741 stops, 65 agencies; check_gtfs 0 problems.

## Version 209
- Seattle - Portland pool trains by operator (Brendan, 22 Nov 2026: "I had thought there were NP, GN and UP pool trains"): the eight pool trains of NP Table 4 were drawn
  as NP apart from the UP's 457 / 458. Now GN Nos. 401 / 402 (night) and 459 / 460 are Great Northern trains (gn_pool: GN colours, label, agency, trip ids GN-), NP 407 / 408
  stay Northern Pacific, UP 457 / 458 Union Pacific. The split is from the operator prefixes of the August 1952 Official Guide pool table (streamlinerschedules.com); the
  April 1948 tables do not say (GN Table 46 prints 401 / 402 through to Vancouver, B.C., as 401-360 and 355-402). The track stays the NP's; the GN trains use the NP stations
  (pseudo-rail gnpool in wa_lines.py).
- Saint John, N.B.: CN_SAINT_JOHN is "Union Station" (Brendan); owner by the track rule CPR, also served by CN (joint ownership to check with the union-station list).
- Counts: 675 lines, 4385 trips, 7741 stops, 65 agencies; check_gtfs 0 problems.

## Version 210
- The Michigan Central and the New York Central to New York (Brendan, 22 Nov 2026: "Can we map this out? I'm ok with the final approach to Central Station being dashed for the
  moment"). Sources: Official Guide, April 25, 1948, N.Y.C. Tables 6 and 11 (Michigan Central, in full) and 7 and 9 (Buffalo - New York, the through-Canada trains only).
  - on_mc_t006.csv now runs Chicago (Central Station) - Detroit (Michigan Central Station) - Windsor - St. Thomas - Welland - Fort Erie - Black Rock - Buffalo (Central Terminal) - Albany -
    New York (Grand Central): 32 trains, incl. The Wolverine (8 / 17), North Shore Limited (40 / 39), Empire State Express (50 / 51), New York Special (44), The Iroquois (35), The Detroiter
    (48 / 47, Pullman only, no Buffalo time printed: estimated), The Mercury (76 / 75), Motor City Special (316 / 315), and the Michigan locals (346, 341, 360, 342 / 348, 345 / 347, 323, 321,
    308 Advance Wolverine). on_mc_t006n.csv: No. 358 The Canadian - The Niagara by Niagara Falls, Ont., Suspension Bridge and Niagara Falls, N.Y. to Buffalo. on_mc_t006t.csv (new): The
    Twilight Limited (30 / 31), Chicago (La Salle Street Station) - Detroit. The Ontario border points are gone (the trains run through).
  - Track: tools/mar_import_mc.py -> traces/maritimes/mc.geojson from Brendan's Mississippi Rails NYC_Canada_Export.kmz: the Michigan Central main line Gary - Detroit and the Detroit River
    tunnel; the N.Y.C. Buffalo - Batavia - Rochester - Syracuse (the West Shore through the 1936 station, the 1948 passenger route) - Utica - Schenectady - Albany; Buffalo - Black Rock -
    Tonawanda. Albany - New York as the D&H's (dh / nec). DASHED estimates: Indiana state line - Kensington - Woodlawn - Central Station (IC, own 'ic'); La Salle Street - Englewood - the
    Michigan Central (the Lake Shore); the International Railway Bridge, Fort Erie - Black Rock.
  - Stations: Central Station (Brendan's point; Illinois Central property, the MC by trackage rights: owner IC) and La Salle Street Station (Brendan's point; NYC and Rock Island) in
    Chicago; Michigan Central Station (Detroit) and the Batavia depot and 1948 Syracuse station at the KMZ placemarks; Buffalo Central Terminal, Terrace Station, Black Rock, Woodlawn,
    Kensington, Englewood, Rochester, Schenectady APPROXIMATE; Albany, Poughkeepsie, 125th Street, Grand Central, Suspension Bridge and Niagara Falls, N.Y. shared with the stations on the
    map; the rest by printed mileage. Black Rock / Buffalo miles estimated (printed 530.7 is impossible). Names: "Central Station", "La Salle Street Station", "Michigan Central Station",
    "Central Terminal", "Terrace Station" zoomed in.
  - As printed, flagged by the speed check: No. 346 Kalamazoo - Galesburg and Ypsilanti - Wayne, No. 341 Marshall - Ceresco.
- Counts: 676 lines, 4403 trips, 7797 stops, 65 agencies; check_gtfs 0 problems.

## Version 211
- Niagara River (Brendan, 22 Nov 2026): his CN Suspension Bridge trace (own cn, tied 138 m to the N.Y.C. junction) and the N.Y.C. (Michigan Central) bridge beside it (own nyc) replace
  Claude's 0.4 km tie; each railway on its own bridge (tools/mar_import_lv.py, traces/lv/brendan_cn_suspension_bridge.json, brendan_mc_niagara_bridge.json).
- Buffalo: Brendan's International Bridge traces A (to the Black Rock line) and B (towards Tonawanda) replace the dashed estimate; his Tonawanda bypass (early 20th century) replaces the
  KMZ's old route; Buffalo Central Terminal at his point (42 53 19.54 N, 78 49 45.10 W). N.Y.C. Table 53 (Buffalo - Tonawanda - Niagara Falls - Suspension Bridge, 10 trains:
  on_mc_t053.csv); No. 358's Suspension Bridge - Buffalo times from Table 53.
- Chicago: Brendan's Mississippi Rails NYC_Chicago.kmz replaces the dashed approaches: the Illinois Central (own 'ic', IC brown #6b3e26 / dark #c8875a, Claude's shades) Kensington -
  Woodlawn - Central Station with his IC terminal track; the Twilight Limited leaves the Michigan Central at the Porter wye for the N.Y.C. (Lake Shore) main line by Englewood to La Salle
  Street (Brendan). Woodlawn, Kensington, Englewood now by printed mileage on the track.
- The Adirondack Division (Official Guide, April 25, 1948; Brendan's pages): on_nyc_t018.csv now runs Montreal - Malone - Lake Clear Junction - Tupper Lake - Utica; Nos. 2, 4, 3, 11, 5
  are through trains Montreal - Utica (Brendan's reading: the boxed Saranac Lake / Lake Placid rows are a connection at Lake Clear Junction). on_nyc_t019.csv (new): Nos. 15 / 14 Utica -
  Lake Placid and the ten Lake Clear Junction - Saranac Lake - Lake Placid connections. Track: the Mississippi Rails NYC export (Utica - Remsen by the RW&O; Remsen - Lake Clear Jct.;
  Lake Clear - Saranac Lake - Lake Placid). Utica Union Station at Brendan's point (N.Y.C.; tenants D.L.&W. and N.Y.O.&W.), shared with the Michigan Central's trains; Lake Clear
  Junction, Saranac Lake, Lake Placid at piece ends (APPROXIMATE).
- Counts: 678 lines, 4426 trips, 7835 stops, 65 agencies; check_gtfs 0 problems.

## Version 212
- CP trains through the Detroit River tunnel to Detroit (Brendan, 22 Nov 2026: "yes"): on_cp_t049w.csv's Nos. 635 The Michigan, 19 The Canadian, 37 Royal York, 21 Chicago Express (to
  Detroit) and 20, 38, 22 (from Detroit) now run Windsor - Detroit (Michigan Central Station, shared with the N.Y.C.), with the Windsor arrival / departure and Detroit times as printed.
  No. 634 starts at Windsor (Windsor Yard) and stays a Windsor train.
- Counts: 678 lines, 4426 trips, 7835 stops, 65 agencies; check_gtfs 0 problems.

## Version 213
- Chicago: the Michigan Central trains for Central Station join the Illinois Central at the end of the MC main at Kensington (Brendan, 22 Nov 2026: 41 41 00.98 N, 87 36 44.62 W);
  Kensington station there. The MC graph now counts IC track as its own (trackage rights); before, the router went round by the Lake Shore and the South Chicago branch.
- The Gull (Brendan's Official Guide pages, April 25, 1948: Maine Central Table 2, page 92, and Boston & Maine Table 8; only the Gull from the B&M page): Maine Central, kind A, label
  Maine Central, gold (#b8901c, the existing MEC token). on_mec_t002n.csv: No. 23 Boston (North Station) 9.30 p.m. - Exeter - Dover - Portland Union Station - by Lewiston (the Back Route) -
  Waterville - Bangor - Vanceboro 7.45 a.m., daily; on_mec_t002s.csv: No. 8 Vanceboro 10.30 p.m. (dagger: daily except Sunday, Brendan; the column heads "runs daily") - Bangor - Waterville
  - Augusta - Brunswick (the Lower Road) - Portland - Boston 7.45 a.m. Connections with CP Nos. 113 / 114 at Vanceboro. Oldtown 4.59 a.m.: a division sign or check mark (Brendan), as a
  flag stop. Track: tools/mar_import_mec.py -> traces/maritimes/mec.geojson from the Mississippi Rails Maine, N.H. and Mass. maps (B&M Western Route, own bm; MEC Back Route, Lower Road,
  Waterville - Bangor - Mattawamkeag, own mec); Union Station - Woodfords - Deering Jct. a DASHED estimate (not in the map). Portland Union Station at Brendan's point (separate from the
  Grand Trunk station, CN_PORTLAND_ME); Vanceboro, Mattawamkeag, North Station shared with the CP's. Lewiston, Waterville, Bangor APPROXIMATE; B&M station miles estimated.
- Counts: 680 lines, 4428 trips, 7848 stops, 66 agencies; check_gtfs 0 problems.

## Version 214
- The Gull as one train (Brendan, 22 Nov 2026), assigned to the Maine Central: Saint John - McAdam - Vanceboro - Bangor - Portland - Boston. CP Nos. 113 / 114 taken out of
  on_cp_t012.csv and their Saint John - Vanceboro times added to on_mec_t002n / s.csv (printed in Atlantic time, entered an hour earlier in Eastern). Northbound 23 / 114 daily; southbound
  113 / 8 daily except Sunday (the MEC dagger at Vanceboro; CP printed 113 daily).
- Portland, Maine: Brendan's Portland & Rochester (B&M) track Deering Jct. - Woodfords - Union Station replaces the V213 dashed estimate; the CN station renamed "Portland (Grand Trunk)".
- Waterville: Brendan's MEC track and station correction (traces/mec_waterville_brendan.json; the KMZ pieces cut back to his paths). Bangor MEC station (also used by the Bangor & Aroostook)
  at his point, 44 47 56.46 N, 68 46 01.17 W. McAdam CPR station (extant) at his point, 45.590137, -67.328776 (1.2 km from before); the stations placed by mileage from it move with it.
- Counts: 680 lines, 4426 trips, 7848 stops, 66 agencies; check_gtfs 0 problems.

## Version 215
- D&H at Albany / Troy / Green Island (Brendan, 23 Nov 2026): the passenger trains run by Cohoes (the river line Green Island - Waterford cut to the bridge access); Brendan's Green Island curve
  from the Cohoes line onto the Troy bridge; Albany is Albany Union Station. Nos. 8 / 10 run Cohoes - the curve - Troy Union Station, reverse back over the bridge to the D&H by the Green
  Island leg, Watervliet, Albany Union Station, then the Maiden Lane crossing and the Hudson line (via Watervliet; Watervliet - Troy forced). No train uses the northerly crossing at Albany
  (the Livingston Avenue position): tools/mar_import_dh.py leaves out its automatic ties there.
- Norton, N.B.: the CN station (used by the CPR, CP Table 16) at Brendan's point, 45.636956, -65.695899; no mileage remeasured from it (Brendan).
- Union stations (Brendan, 23 Nov 2026), station_names.py OWNER_FIX / OWNER_DESC: Toronto (Toronto Terminals Railway, CN and CPR), Ottawa Union (CN), St. Paul Union Depot Company,
  Troy Union Railroad (NYC 50 %, D&H 25 %, B&M 25 %), Spokane and Seattle (UP, the Milwaukee a tenant), Tacoma (NP; GN and UP tenants), Washington Terminal Company (PRR and B&O),
  Dearborn (C&WI), Saint John (CN, the CPR a tenant). Fredericton: fixed (Brendan).
- New ships (Official Guide pages, Brendan 23 Nov 2026): S.S. Milwaukee Clipper, Milwaukee - Muskegon (wmsc_build.py; docks at Brendan's points); the C. & B. Line, Chicago - St. Joseph -
  Benton Harbor and Chicago - Michigan City, and the Ashley & Dustin steamer Put-in-Bay, Detroit - Put-in-Bay - Cedar Point, Toledo - Cedar Point and the Blue Water Bridge cruise
  (glk_build.py; printed in daylight time, shown an hour earlier; docks approximate). Colours #1f6f78, #3d5a80, #8a3b12 are Claude's picks.
- Counts: 692 lines, 4449 trips, 7859 stops, 69 agencies; check_gtfs 0 problems.

## Version 216
- The Texas Electric Railway (Brendan, 23 Nov 2026), new step ter_build.py, kind X (an electric interurban: solid track, circle stations): Dallas - Denison and Dallas - Waco from the
  Dallas Interurban Building. Track and station points: Ravenna's trace (@bromaeosaur.bsky.social on Bluesky; raw KML in the private repo, traces/texas/; the passenger main lines
  and stations cut to traces/texas/texas_electric.json). Stations and miles: the company's 1948 Official Guide page (Vickery and Sterrett, which have no point, placed by the miles);
  traced 76.0 / 96.8 mi against 77.2 / 96.5 printed. Times: the March 1939 schedule (american-rails.com/ter.html; Brendan: the reference for "almost every hour from 5:30 a.m. to
  9:30 p.m." and the running times), timing points as printed, the other stations timed by distance (est.); the 1939 departures after 9.30 p.m. (Dallas 11.05 p.m., Denison 11.45 p.m.)
  left out (Claude's reading of the 1948 page). The Corsicana Division (abandoned 1941) is not drawn. 56 trips; daily and daily except Sunday as in 1939.
- Unnumbered interurban cars are labelled "Car" (num 'Car', like 'Train'). New view "Dallas, Denison and Waco" (Central time). Colour #c27c0e (dark #e8b04b) is Claude's pick.
- Counts: 694 lines, 4505 trips, 7882 stops, 70 agencies; check_gtfs 0 problems.

## Version 217
- TH&B trains on to Buffalo (Brendan, 23 Nov 2026): the eight Toronto - Buffalo pool trains (on_thb_t056p) and the gas-electric cars 76 / 73 (on_thb_t056) run Fort Erie - Black Rock -
  Buffalo (Terrace Station) - Buffalo (Central Terminal) over the Michigan Central, in place of ending at the international boundary. Times from the trains' notes (the TH&B table;
  they agree with NYC Tables 6 / 11); Terrace Station only where printed; miles beyond Fort Erie as the MC file (estimated). Black Rock, Terrace Station and Central Terminal are the
  Michigan Central's stations (SHARED in on_lines.py). Fort Erie - Black Rock forced (1.1 mi of track against 2.6 printed, as for the MC trains).
- Train panels: the source and note now show for every railway (Brendan: "no notes" on a Texas Electric car). The panel listed the kinds that get them by hand; Maine Central, Barre &
  Chelsea, Huntsville & Lake of Bays, M&SC, NS&T, QRL&P, Rutland, Newfoundland Railway and Texas Electric were missing. Any kind without its own line now gets the general one.
- Counts: 694 lines, 4505 trips, 7883 stops, 70 agencies; check_gtfs 0 problems.

## Version 218
- Clarke Steamship Co. coastal services (Brendan, 23 Nov 2026: "Let's go with the simulated schedule"), new step clk_build.py (after glk_build; lanes over the basemap water,
  cache clk_legs.json; livery clk). No 1948 timetable found; each a weekly pattern wrapping round the week, hours ESTIMATED except the printed departures:
  - s.s. North Shore: Montreal (Victoria Pier) Tuesday 7.30 p.m. - Quebec - Baie-Comeau - Franquelin - Godbout - Baie-Trinité - Pentecôte - Clarke City - Sept-Îles - Rivière-au-
    Tonnerre - Mingan - Havre-Saint-Pierre - Baie-Johan-Beetz - Natashquan, back by Havre-Saint-Pierre, Sept-Îles, Baie-Comeau and Quebec (Monday) to Montreal Tuesday morning (the
    7-night Natashquan voyage; alternate weeks 6 nights to Havre-Saint-Pierre). Tuesday from 1946 - 47 (Claude's choice over the May 12, 1948 Wednesday first sailing).
  - m.v. North Gaspé: the 5 1/2-day Gaspé cruise, Montreal Tuesday 7.30 p.m. - Quebec - Cap-Chat - Ste-Anne-des-Monts - Mont-Louis - Rivière-Madeleine - Grande-Vallée - Cloridorme -
    Rivière-au-Renard - Gaspé, back by Ste-Anne-des-Monts and Quebec (the 1945 advertisement's days). Alternate weeks the Magdalens cruise; counting from May 11 the week is a Gaspé week.
  - s.s. Magdalen (Magdalen Islands Transportation Co.): Pictou - Souris - Cap-aux-Meules Tuesdays (2 days); Pictou - Souris - Havre-Aubert - Cap-aux-Meules - Grande-Entrée and back
    Thursdays (5 days).
  - Lower St Lawrence Transportation Co. (Clarke, Rimouski), 1950 brochure and 1950s schedules standing in for 1948: m.v. Rimouski, Rimouski 9 a.m. - Forestville (Mon., Wed., Thu.,
    Sat.) and Ragueneau (Tue., Fri.); m.v. Jean Brillant, Rimouski 9 a.m. Mon. and Thu. by Baie-Comeau to Sept-Îles and back by Clarke City, and a Wednesday day trip to Baie-Comeau;
    m.v. Matane, Matane - Godbout - Franquelin - Baie-Comeau and back daily (seven days a week 1938 - 61: Matane historical society exhibition, Radio-Canada 2018; Brendan).
  - Sources: "St Lawrence Saga" (clarkesteamship.wordpress.com, ch. 9 - 11 PDFs). The Gemini note on the Matane cited the UQAR thesis, which does not support it (checked).
  - Port points APPROXIMATE (Claude); Montreal (Victoria Pier) and Quebec (Wolfe's Cove) shared with the existing lines. Not drawn (no 1948 dates): North Coaster, North Voyageur, North Pioneer.
- Counts: 703 lines, 4543 trips, 7912 stops, 71 agencies; check_gtfs 0 problems.

## Version 219
- Portland Traction Company, Oregon City Division (Brendan, 24 Nov 2026: "an additional interurban"), new step ptc_build.py, kind Y (interurban; colour #2f6f8f, Claude's pick):
  Portland (S.W. 1st & Washington) - Hawthorne Bridge - East Portland - The Oaks - Golf Junction - Milwaukie - Oak Grove - Gladstone - Oregon City (5th & Main). Time Table No. 2,
  effective February 1, 1948 (Brendan's scan; private repo scans/ptc/), Pacific Standard Time, transcribed in the script: 50 cars each way, incl. the Oak Grove and Milwaukie
  locals, East Portland-only and Golf Jct. starts; days (X, XX) and the limited cars (no stops north of Oak Grove / Island / Lakewood, southbound) as printed. The 36 stations of the
  list at their printed miles (Moorage and Harney Avenue, no miles printed, placed half-way); stations between the timing points timed by distance (est.).
- Track: Brendan's Portland Railway, Light & Power Co. KMZ (raw in the private repo, traces/oregon/); the Oregon City line joined from its pieces (traces/oregon/
  portland_traction_oregon_city.json), 14.0 mi traced against 13.94 printed. New view "Portland and Oregon City" (a turned box).
- Noted: the header's long colour list now covers part of the area every view is fitted into (insets() assumes a short header): the collapsible colour guide (TODO) fixes it.
- Counts: 704 lines, 4643 trips, 7948 stops, 72 agencies; check_gtfs 0 problems.

## Version 220
- Portland Traction Co., Gresham Division (Brendan, 24 Nov 2026; Time Table No. 2, February 1, 1948, Pacific Standard Time; WX4.org): Portland - East Portland - Golf Junction (shared
  with the Oregon City line) - Ardenwald - Stanley - Bell - Kendall - Lents - Bellrose - Linneman Junction - Gresham (Mt. Hood depot). 58 cars, incl. the Stanley, Bell and Kendall
  short workings, the East Portland starts and ends, the 5.15 p.m. limited to Wichita; days as printed. The 27 stations at their printed miles; stations between the timing points
  timed by distance (est.). Track joined from the Mississippi Rails PRL&P KMZ (traces/oregon/portland_traction_gresham.json), 17.1 mi traced against 18.45 printed: the Gresham
  depot end APPROXIMATE (Linneman Jct. traced 15.1 / printed 14.89; the printed 3.56 mi on to Gresham does not fit the trace).
- Oregon City Division: the weekend local stops modelled (Brendan): "All Oak Grove trains make Local Stops on Saturday" (the limited Oak Grove locals: limited Mon. - Fri., all stops
  Saturday) and "All Oregon City trains make Local Stops on Sunday" (the limited Oregon City cars: limited Mon. - Sat., all stops Sunday); 108 trips.
- Sources credited as Brendan gave them: WX4.org (the timetables), Mississippi Rails (the PRL&P trace).
- tools/export_track_kml.py: exports drawn lines as a KML for hand correction (pieces cut at principal stations with stable ids, shared track once, station pins; estimates red).
  First export: the Portland Traction lines (13 pieces, 60 stations).
- View "Portland, Oregon City and Gresham". Counts: 705 lines, 4709 trips, 7972 stops, 72 agencies; check_gtfs 0 problems.

## Version 221
- Portland Traction station placing (Brendan, 24 Nov 2026): Linneman Junction was placed well short of the real junction, and the stations west of it too far west (the printed
  18.45 mi squeezed into 17.1 traced). Now anchored: printed miles stretched piecewise Portland - Golf Junction - Linneman Junction (at the junction in the trace) - Gresham, so
  the Golf - Linneman stations sit by their printed miles over a stretch that traces at about the printed length; only Linneman - Gresham stays compressed. Oregon City: the
  printed 13.94 mi are to 3rd and Main (the station list), the cars run on to 5th and Main (the timetable heading): the miles are anchored at 3rd, the terminus stays at 5th.
- Counts unchanged: 705 lines, 4709 trips, 7972 stops.

## Version 222
- Portland Traction track from Brendan's hand corrections (24 Nov 2026; his returned KML kept as traces/oregon/brendan_portland_traction_corrections.kml):
  Portland station at the NE corner of S.W. 1st and Washington (the cars loop downtown, inbound on 1st, outbound on 2nd: the line is drawn from the station out by 2nd);
  East Portland moved onto dry land and the turn south re-traced; Golf Junction reworked. Read back with the new tools/import_track_kml.py into
  traces/oregon/portland_traction_pieces.json and portland_traction_points.json; ptc_build.py now joins the lines from those pieces (Oregon City 13.85 mi traced, Gresham 17.08).
- Station placing: miles anchored at Brendan's Portland, East Portland and Golf Junction pins; south of Golf Junction at the streets the stations are named for (Brendan: the
  mile-placed stations sat too far north, by track 167 m at Lakewood, 329 m Courtney, 357 m Oak Grove, 365 m Concord, 443 m Hull Avenue): those five are anchored at their streets
  and the stations between respaced by printed miles. Oregon City miles still anchored at 3rd and Main (assumed, 130 m short of the 5th and Main terminus).
- Counts unchanged: 705 lines, 4709 trips, 7972 stops, 72 agencies; check_gtfs 0 problems.

## Version 223
- Baltimore & Annapolis Railroad (Brendan, 25 Nov 2026: "another interurban"), new step bna_build.py, kind Z (interurban; colour #3c8d40, a period traction green standing out from
  the PRR and B&O: Brendan asked for green, the shade is Claude's): Baltimore (Camden Station) - Glen Burnie - Severna Park - Annapolis (Bladen Street). Official Guide, April 25,
  1948 (Brendan's scan; Eastern Daylight time, shown four hours earlier on the Pacific clock): 30 cars south, 25 north, days as printed (daily; daily except Sunday; Saturday only);
  only the ends printed, the 29 stations between timed by distance (est.). The 1.00 a.m. car from Baltimore is the 9.00 p.m. car the evening before on the Pacific clock.
- Track: the Wikipedia trace with Brendan's edits (traces/maryland/Baltimore_and_Annapolis_Railroad_Brendan_Edits.kmz): the B&A route into Baltimore, the B&O tracks into Camden
  Station (trackage rights: drawn as B&O track, a segment own bo) and the Bladen Street station approach; 25.31 mi traced (1.57 on the B&O). Camden Station (a B&O station) and
  Bladen Street (Brendan) are the ends.
- Stations: Brendan's place-name points (not station data, he says), each put at the nearest point of the track and noted approximate. Far from the track: Joyce 1177 m,
  Severnside 625, Arnold 455, Winchester 440, Pumphreys 405, Westport 318, Garland 278, Rosemont 222, West Annapolis 202 m.
- Standing rule: holidays are ignored (Brendan, 25 Nov 2026). New view "Baltimore and Annapolis" (Eastern time).
- Counts: 706 lines, 4764 trips, 8003 stops, 73 agencies; check_gtfs 0 problems.

## Version 224
- Smoother animation (Brendan, 25 Nov 2026: "levels of jerkiness seem to have increased"). Measured (headless, no GPU): frames hitched to 50 ms every few frames, and a still frame
  of a regional view took 13 - 17 ms. Causes and fixes in page_template.html:
  - the "On the line" list (about 500 rows) was rebuilt every time a minute ticked over (every second at 60x): now rebuilt at most once a second of real time;
  - the trips running on the day were filtered from all ~6,000 every frame (three times with a train selected): now worked out once per day;
  - every train on the continent was drawn every frame, wherever the view was: trains off the screen are skipped;
  - the cars are drawn with one transform each instead of save / translate / rotate / restore, and with square corners when tiny (zoomed far out).
  tools/perf.py now (desktop, still / pan): Lower Mainland 3.6 / 2.3 ms (was 13.4 / 19.4), Sound 5.1 / 4.0, Kettle Valley 4.5 / 3.1, all 10.0 / 8.3 (was 17.4 / 14.8); in a 300-frame
  playback the 90th-percentile frame is 16.7 ms (one frame at 60 Hz) in both the Lower Mainland and whole-map views (was 50 and 33).
  tools/perf.py launches Playwright's own Chromium (the old /opt path is gone).

## Version 225
- The North Shore Line, first pass (Brendan, 25 Nov 2026: "build to page 5"): the Chicago North Shore & Milwaukee's Chicago - Milwaukee trains of the Skokie Valley Route,
  new step cnsm_build.py, kind F. Times: CNS&M Timetable G-54, June 5, 1949 (Illinois Railway Museum CTA collection, irm-cta.org), pages 1 - 4, transcribed in
  timetables_cnsm/sv_north.txt and sv_south.txt; the 1949 schedule stands in for July 1948 (Brendan; the April 1948 Official Guide shows the same pattern within a few minutes:
  Sunday 6.05 vs 6.00, the evening Electroliner 4.58 vs 5.01, 5.03 vs 5.07). Trains printed "will not run during Daylight Saving Time" left out (816, 424, 436); 440 (via the
  Shore Line) waits for the Shore Line table; 444 starts at Zion on weekdays, Edison Court on Saturdays and Sundays. Stops printed for some days only (K, J, L, M, S, W) split the
  train by day. 27 trains north, 28 south (with the day splits); the Electroliners (801 - 809 north, 800 - 818 south) are named Electroliner.
- Track: Mississippi Rails' Chicago interurbans KML (raw file in the private repo); tools/chi_extract.py cuts the two routes into the public traces/chicago/cnsm_routes.json
  (88.5 mi Roosevelt Road - Milwaukee). Northbound trains go round the Loop by Wabash and Lake, southbound by Wells and Van Buren (Brendan), so each direction is its own line
  (cnsm_svn, cnsm_svs; the shared track drawn once). Roosevelt Road - Howard Street is Chicago Transit Authority 'L' track: owner cta, the new rapid-transit class (RAPID_OWN in
  the page; drawn like interurban track, dark blue #2a5c8a, no on / off control: Brendan). Livery: Electroliner turquoise #1f9e96 and salmon #f08a6c (shades Claude's).
- Stations: the file's named station polygons ('L' stations, Downey's, Waukegan Washington Street for Edison Court, Zion Salem Boulevard, Kenosha, the Milwaukee depot);
  approximate: Merchandise Mart (at the old Kinzie Street station), Dempster Street and the four Milwaukee street stops (where the line crosses the street), North Chicago
  Junction and Racine (by the running times). New view "North Shore Line" (Central time).
- Counts: 708 lines, 4819 trips, 8032 stops, 74 agencies; check_gtfs 0 problems.

## Version 226
- The North Shore Line completed from the 1949 timetable (Brendan, 25 Nov 2026: "go ahead and finish"): the Shore Line (Chicago - Evanston - Wilmette - Winnetka - Glencoe -
  Highland Park - Lake Forest - Lake Bluff - North Chicago - Waukegan 10th Street; pages 5 - 8), Chicago - Libertyville - Mundelein by the Skokie Valley (pages 9 - 10), the
  Skokie Valley trains from Waukegan (Edison Court; No. 210 from 10th Street), and the Lake Bluff - Libertyville - Mundelein branch (page 9). Transcriptions in timetables_cnsm/
  (shore_north / south, mundelein_north / south, waukegan_sv_south, waukegan10_sv_south, branch_north / south). Left out as printed for Daylight Saving time: 1, 436. Through
  trains: 3 (to Milwaukee), 201 and 611 (to Zion), 5 (to Edison Court), 608 and 440 (from Milwaukee) run between the Shore Line and the Milwaukee line, timed beyond North Chicago
  Junction from the Skokie Valley locals (estimated; 440 as printed in the Skokie Valley table); 516 (from Winthrop Harbor) shown from North Chicago Junction. Not entered: the
  Sunday Scranton Avenue connection of 427, the Sunday flag stops of 402 / 404, 435's discharge stop at Glenayre.
- Fixes (Brendan): southbound trains leave the Loop by the south-east wye (Van Buren Street to the South Side 'L'), spliced in from the file (its piece does not join the Van
  Buren track); the second, parallel track drawn north of the Loop is gone: every route north of the Lake & Wells junction is one track both ways (tools/chi_extract.py now
  cuts the Loop pieces and the northward tails separately; a southbound route is the tail reversed plus the southbound Loop), and track already drawn by another line is drawn
  once. The through trains use the Milwaukee line's own track north of North Chicago Junction.
- Stations: Evanston 'L' stations from the file; the Shore Line, Skokie Valley and Mundelein stations placed by running time between placed stations, then moved to the nearest
  unnamed station polygon of the file within 300 m (approximate, noted per station).
- 11 lines (one per route and direction), 196 trips. Counts: 717 lines, 4933 trips, 8088 stops, 74 agencies; check_gtfs 0 problems.

## Version 227
- North Shore Line: southbound trains were drawn running backwards (Brendan): each line's route already runs the way its trains go, so every trip is direction 0 on the page
  (GTFS direction_id still 1 for southbound); southbound lines label their directions southbound first.
- Winthrop Harbor (Brendan, 25 Nov 2026: 42.478751, -87.823666, a place name, not the station): No. 516 now starts there in Daylight Saving time, placed on the line at that
  latitude (the point is 1.8 km east of the line in the file) and timed back from North Chicago Junction by the locals' running times (estimated). Notes no longer end "..".

## Version 228
- The Chicago Aurora and Elgin (Brendan, 26 Nov 2026), new step cae_build.py, kind H: Chicago (Wells Street) - Wheaton - Aurora, Batavia and Elgin. Times: the Official Guide,
  May 1948 (Brendan: the May Guide, not April; the CA&E table is dated April 1948), transcribed in timetables_cae/cae_west.txt and cae_east.txt; Central Daylight Saving time.
  Each column is one train dividing at Wheaton into Aurora, Batavia (by Warrenville) and Elgin (by Lakewood) sections, and joining there eastbound: the Aurora section (or the
  Elgin one) runs through to Wells Street, the others are sections to / from Wheaton. The footnote stops (Canal Street, Marshfield, Kedzie, Laramie, Oak Park, Forest Park,
  Maywood, Bellwood) timed from the table's running times and by distance (estimated). The "additional trains" lists and the additional Sunday service timed from printed
  trains with the same stops (estimated); the Sunday "frequent service" to Wheaton (first and last trains only) not drawn. St. Charles and Geneva: CA&E motor coaches from
  Lakewood, not drawn (named in the Elgin trains' notes). E1455 (Elgin k2.55): Saturday-only Elgin and Batavia sections joining a daily Aurora - Wells Street train at Wheaton
  (Claude's reading of the mixed signs).
- Track: the same Mississippi Rails KML (tools/chi_extract.py, routes cae_aurora / batavia / elgin): Wells Street terminal and the Garfield Park 'L' (CTA track, owner cta) to
  Forest Park, then the CA&E's own line. Stations from the file's named polygons. Livery: bright red #c8102e and grey #a7a9ac (Brendan: late-period red and grey; shades
  Claude's). New view "Chicago Aurora and Elgin".
- The North Shore Line's note now says the May 1948 Official Guide.
- 297 trips. Counts: 720 lines, 5230 trips, 8109 stops, 75 agencies; check_gtfs 0 problems.

## Version 229
- Queued fixes (Brendan, 26 Nov 2026: "let's do the to-dos ... the ripe ones"):
  - Views: "Chicagoland" (Aurora / Elgin to Waukegan and Gary, Central time) replaces the "North Shore Line" and "Chicago Aurora and Elgin" views.
  - Station panels shortened (Brendan's example: "Wells Street, Chicago / CA&E Mile 0 / CTA Station, also served by Chicago Aurora & Elgin"): the railway's short name and the mile
    rounded to a tenth, no line label; "also served by" names each railway once, in full (station_names.served_by: the railway of a line, not the line's label); placement and
    source remarks (polygon, placed, approximate, estimated, Brendan's point, Mississippi Rails ...) are left out of the panel (station_names.panel_note) and kept in the feed's stop
    descriptions.
  - "On the line" is not rebuilt while the boxes are hidden (only its count shows).
  - The railway colour guide rewritten by tools/legend.py: "Railway colours", a list that opens and closes (closed by default, which also frees the area the views fit into),
    one swatch per railway (a band where the livery has a second colour), ordered by trains per week (busiest first, no counts); subsidiaries under their parents; railways whose
    track is drawn but which run no trains of their own (Pennsylvania, New Haven, B&M, C&NW, IC, LV, B&O, C&WI, the CTA 'L', union and terminal stations) last. Below it, sample
    icons: Train, Motor train, Steamer. Run tools/legend.py by hand when railways are added.
  - Buffalo (Brendan, 25 Nov 2026): trains calling at Terrace Station run through downtown on the Niagara Branch; trains for the International Bridge not calling there take the
    Belt Line round the city to the north-east to Central Terminal. Track: the Mississippi Rails Belt Line ("Buffalo to North Buffalo Jct") added to mc.geojson
    (tools/mar_import_mc.py). on_build splits each file with both kinds: the Belt Line trains make a line of their own (onmc006b: Nos. 8, 17, 33, 35, 39, 40, 47, 48, 364;
    onthb056pb: TH&B 371, 372, 374, 380, 382), without the Terrace row (ab_lines: spec 'drop') and by a point on the Belt Line (via, forced).
- Counts: 722 lines, 5230 trips, 8109 stops, 75 agencies; check_gtfs 0 problems.

## Version 230
- Scaling, step 1 (Brendan, 26 Nov 2026; planning for timetables to Panama): a large part (over 8 MB) is kept as a folder, parts/<step>/ (index.json plus one file per group of
  lines: the railway prefix and the first two table digits, oncn00, oncn01, oncp07 ...; build.save_part / load_part / part_sha). parts/on_build.json (35 MB) is now
  parts/on_build/, 66 files, the largest 2 MB: a change to one railway commits only its group. Assembly gives byte-identical viz_data.json and GTFS.
- The site: a step's data over 1.5 MB is cut into the same groups (make_site.py), so the 5.8 MB on_build file is now about 100 files; a visitor re-downloads only the groups
  that changed. 148 data files in all; the largest is the steamers' 1 MB.
- Colour guide: Mixed train icon (Brendan: locomotive, freight cars, coach) beside Train, Motor train and Steamer.
- Step signatures refreshed (sig / needs_sig) for steps whose only changes were ab_lines.py (the new 'drop' option, unused by them), mc.geojson (the Belt Line) and the re-saved
  parts: their output is unchanged.

## Version 231
- The South Shore Line (Chicago South Shore & South Bend; Brendan, 26 Nov 2026), new step cssb_build.py, kind I: Chicago (Randolph Street) - Kensington - Hammond - East Chicago
  - Gary - Michigan City - South Bend. Times: Official Guide, May 1948 (the table dated April 25, 1948), transcribed in timetables_cssb/; Central Daylight time; 48 trains.
  Holidays: the table says July 5, 1948 runs the Sunday schedule, and Brendan agreed it be treated so (an exception to the ignore-holidays rule, because the table names the
  day): on this line Monday has the Sunday service. Signal stops with a time are entered as stops; X108 / X202 join Nos. 8 / 10 at Gary; No. 602's Michigan City arrival
  (not printed) estimated; the additional Gary - Michigan City train (6.57 p.m.) timed from No. 203 (estimated). Not entered: the Michigan City - Benton Harbor motor coaches,
  the unscheduled "frequent additional local service Chicago, Gary and Tremont". Westbound Dune Acres - Wilson 3 minutes for 5 printed miles: as printed.
- Track: tools/cssb_extract.py -> traces/chicago/cssb_route.json from the KMZ Brendan sent (mapped by Doug Spurling): the main line with the 1948 East Chicago street line
  (the 1954 - 56 bypass left out) and the line into downtown South Bend (abandoned 1970); Kensington - Randolph Street over the Illinois Central (Brendan: through past
  Central Station to the IC's downtown terminals), drawn as IC track. 90.1 mi traced, 90 printed.
- Stations: Central Station, Woodlawn and Kensington shared with the Michigan Central; Randolph Street, Van Buren Street and Hyde Park approximate; the South Shore stations by
  printed mileage (approximate). Livery orange #e0701e and maroon #6e1f2a (Claude's pick, to confirm). Colour guide refreshed.
- Counts: 723 lines, 5278 trips, 8135 stops, 76 agencies; check_gtfs 0 problems.

## Version 232
- The Alaska Transportation Co.'s S.S. George Washington (Brendan, 26 Nov 2026), service bgw in boats_build.py: an 8-day Alaska cruise from Seattle (Pier 58) every ten
  days, May 31 to Sept. 30, 1948 (the company's advertisement, Official Guide, May 1948). Calls from the Daily Alaska Empire, Juneau, 25 May 1948: Ketchikan, Juneau, Haines
  and Skagway northbound, Sitka and Ketchikan on the return; 3.00 p.m. from Seattle. In the week: the 30 June sailing (Sitka Monday 5, Ketchikan Tuesday 6, Seattle about
  Thursday 8 a.m.) and the 10 July sailing (Saturday 3.00 p.m., out of the week by Ketchikan). Port days estimated. Pier 58 placed at the foot of Union Street (Claude, est.).
  Colour plum #7a2f4f with a cream funnel (Claude's pick, to confirm).
- Counts: 724 lines, 5280 trips, 8136 stops, 76 agencies; check_gtfs 0 problems.

## Version 233
- The Great Northern east of Spokane (Brendan, 26 - 27 Nov 2026), new step gnmw_build.py (helper gn_lines.py): 50 lines from the Official Guide, May 1948, pages 1067 - 1077
  (tables of February 8, 1948 and November 30, 1947), transcribed in timetables_gn/: the main lines St. Paul - Willmar - Fargo - Grand Forks - Minot (Table 1) and St. Paul -
  St. Cloud - Fargo - New Rockford - Minot (Table 2), Minot - Williston - Havre (3), Havre - Whitefish - Troy - Newport and Spokane (4), St. Paul - Duluth (53), Duluth - Grand Forks,
  Billings - Great Falls - Shelby (8), Havre - Great Falls - Helena - Butte (38), and the branch tables 7, 10 - 47. Train names from the Official Guide through-car table (Brendan):
  The New Empire Builder, The Oriental Limited, The Dakotan, The Alexandrian, The Fast Mail, The Red River Limited; The New Empire Builder also on the Washington line (wa_build).
- Chicago (Union Station, Brendan's point) - St. Paul over the Burlington for Nos. 1 - 4: the ends only, no stops, until the CB&Q tables come (Brendan, 27 Nov 2026); Burlington
  track in silver (#8d99a5; Brendan: "a sort of silver"). Burlington connections at Billings and the Canadian Pacific beyond Sweet Grass are connections, not through trains (Brendan).
- Track: tools/gn_import.py -> traces/gnmw/gn_mw.geojson from the Mississippi Rails Great Northern and CB&Q KMZs (private repo, traces/msrails/). Stations: hand points (Portland
  Junction and Superior Union Station, Brendan; Chicago Union Station, Brendan; a few town points by Claude, approximate), stations already on the map, the ends of KMZ pieces
  named for a place, else by printed mileage. The trains join the Washington line at Newport (its last Washington station) and Spokane, Duluth at the Union Depot.
- Through trains: real_ends.py prefers the section under the plain number where a train splits with both sections keeping it (the Empire Builder's Seattle and Portland
  sections at Spokane). The Empire Builder, Oriental Limited and Fast Mail now run Chicago / St. Paul - Seattle as one train each (216 joins, was 179).
- Drawn as straight estimates (no or unjoined track in the trace): Sioux Falls - Watertown, Tilden Jct. - Red Lake Falls, Moccasin - Lewistown, Milaca - St. Cloud, Garretson -
  Sioux Falls, Mossmain - Billings (NP track), Superior - Duluth (NP trackage rights, Brendan; the pieces there do not join yet).
- Page: state tags N. Dak., S. Dak., Iowa, Md., Tex. hidden like the others. Colour guide refreshed.
- Counts: 774 lines, 5437 trips, 9037 stops, 76 agencies; check_gtfs 0 problems.

## Version 234
- Great Northern corrections (Brendan, 27 Nov 2026): St. Paul - Minneapolis trains over the Stone Arch Bridge (Tables 1, 2, 53; the KMZ has no piece over the bridge: an
  estimated link from the east bank to the Great Northern station, drawn broken; a trace would replace it); Milaca - St. Cloud now on track (Table 21); Brendan's missing piece
  near Hanover (Moccasin - Lewistown, traces/gnmw/gn_links.geojson); Garretson - Sioux Falls joined across a 1.25 km gap between two KMZ pieces (estimated link). Piece ends
  150 - 800 m from other GN track tied straight.
- Toronto Union Station one stop again (Brendan: it showed as three): the CN and CPR entries of on_lines.SHARED were lost into a comment in V217 and surfaced when on_build
  re-ran in V233; joined at assembly (merge_stations), SHARED to be restored at the next on_build run.
- Names by zoom: Chicago Union Station "Union Station" (Brendan), Superior Union Station, Sioux City Union Depot.
- Still drawn as straight estimates: Sioux Falls - Watertown, Tilden Jct. - Red Lake Falls (no track in the KMZ), Mossmain - Billings, Superior - Duluth (NP traces to come, Brendan).
- Counts: 774 lines, 5437 trips, 9035 stops, 76 agencies; check_gtfs 0 problems.

## Version 235
- Minneapolis (Brendan, 27 Nov 2026): the St. Paul - Minneapolis route over the Stone Arch Bridge from Brendan's piece (the KMZ files it under "Abandoned", which the import
  leaves out), replacing Claude's estimated link; one route over the bridge, shared with the Winnipeg Limited's. Brendan's October GN traces (traces/gn/, the Winnipeg line)
  added to the GN step's track and preferred, which clears the hook north of the Great Northern station; the automatic ties between nearby piece ends removed (they made it).
- Checked (Brendan): no other Ontario shared stations were lost in V217 (only the two Toronto Union entries).
- Counts unchanged: 774 lines, 5437 trips, 9035 stops; check_gtfs 0 problems.

## Version 236
- Sioux Falls - Watertown (GN Table 18) on track: the South Dakota Central (GN property by 1948; Brendan, 27 Nov 2026), from the Mississippi Rails KMZ Brendan sent (private
  repo, traces/msrails/South_Dakota_Central_RR.kmz; the pieces in traces/gnmw/gn_links.geojson): the 1904 line into Sioux Falls (filed "abandoned" in the KMZ, in use in 1948;
  the later "new connection" left out) and Brendan's piece joining it to the Willmar line. 103.9 mi traced, 103 printed.
- Counts unchanged: 774 lines, 5437 trips, 9035 stops; check_gtfs 0 problems.

## Version 237
- GN trains over the Northern Pacific (Brendan, 27 Nov 2026; Mississippi Rails pieces he sent, in traces/gnmw/gn_links.geojson, own np, cost 1.5 so GN track is preferred):
  Tilden Jct. - Red Lake Falls by NP trackage rights (Table 19; the NP Ulen - Grand Forks line), Mossmain - Billings (Table 8; the NP main line Gold Creek - Fort Keough).
  Both now on track, drawn in NP colours. gn_links pieces may carry their own owner.
- Still straight: Superior - Duluth (NP traces to come).
- Counts unchanged: 774 lines, 5437 trips, 9035 stops; check_gtfs 0 problems.

## Version 238
- Superior - Duluth on track (Brendan, 27 Nov 2026): his "GN Path over NP Tracks" piece (own np), joined to the GN line at its south end (0.18 km), through Superior Union
  Station to the approach into the Duluth Union Depot; Claude's earlier tie at Superior removed. Every Great Northern line is now on track except the last 0.8 mi into the
  Sioux City Union Depot (end of the trace).
- Counts unchanged: 774 lines, 5437 trips, 9035 stops; check_gtfs 0 problems.

## Version 239
- The Washington, Idaho & Montana Ry. (Brendan, 27 Nov 2026): Palouse - Potlatch - Deary - Bovill, table of March 1948 (Official Guide, May 1948), Nos. 1 - 4 daily except
  Sunday (timetables_wim/wim_t001.csv; the October Palouse-only file wa_wim_t001.csv removed). Built in gnmw_build (rail wim, kind V, badge WI&M, own colour brown #8a5a2b,
  a small steam railroad, not an interurban); track from Brendan's Mississippi Rails piece (traces/gnmw/wim.geojson), 46.4 mi traced, 47 printed. Palouse is the N.P. station.
- Counts: 775 lines, 5441 trips, 9046 stops, 77 agencies; check_gtfs 0 problems.

## Version 240
- The Butte, Anaconda & Pacific Ry. (Brendan, 27 Nov 2026): Butte (Union Depot) - Rocker - Silver Bow - East Anaconda - Anaconda, Nos. 1 - 4 daily, Mountain time
  (timetables_bap/bap_t001.csv, Official Guide May 1948). Built in gnmw_build (rail bap, kind BA, badge BA&P, olive #4f6d3a, Claude's pick). Butte is the Union Depot,
  joint UP - NP (Brendan's point 46 0 3.58 N, 112 31 35.95 W). Track: NP Butte - Silver Bow from Brendan's "Butte MT to Garrison MT" piece (BA&P trackage rights;
  connection at Silver Bow, 46 0 16.90 N, 112 40 21.28 W), then the BA&P trace from Silver Bow; 25.9 mi traced, 25.7 printed.
- real_ends.py: when two sections of a train overlap, the plain-numbered section is kept (Empire Builder Seattle / Portland sections at Spokane).
- Counts: 776 lines, 5445 trips, 9056 stops, 78 agencies; check_gtfs 0 problems.

## Version 241
- The Northern Pacific east of Spokane (Brendan, 27 Nov 2026; Official Guide, May 1948, pages 1090 - 1097, tables of 1947 - 1948; timetables_np/*.csv): the main line St. Paul -
  Staples - Fargo - Bismarck - Dickinson - Billings - Livingston - Logan, then via Helena (Nos. 3 / 4, 221 / 222) and via Butte (Nos. 1 / 2, North Coast Limited) to Garrison,
  Missoula, Sand Point and Spokane, joined to the Washington lines (np_main, np_044); the Duluth sections Nos. 55 - 58 (Duluth - Brainerd - Staples); the Duluth Short Line (Nos. 66 / 65
  via Superior, 62 / 61 via Thomson; np_t006 split in two); Tables 7, 8, 11, 15 - 23, 25 - 27, 30, 30a, 34, 44 (Idaho), 66 (Gardiner, Park season). Table 14 (Manitoba Junction -
  Winnipeg) was already built in October (sknp014) and is not built again. New step npmw_build.py with np_lines.py; track from Mississippi Rails' Northern_Pacific_Ry.kmz
  (tools/np_import.py -> traces/npmw/np_mw.geojson; pieces named abandoned left out except the Breckenridge connection and Kooskia - Stites; Lincoln - Flasher left out, the Mott trains
  run by Cannon Ball) and traces/npmw/np_links.geojson (Brendan's Camas Prairie piece at Lewiston; Claude's 0.2 - 0.3 km ties at Cannonball Jct. and Central Ave., Superior).
  Stations: shared with the map at St. Paul Union Depot, the GN station at Minneapolis, Duluth Union Depot, Superior Union Station, Billings, Mossmain, Butte Union Depot, Silver Bow
  (BA&P), Spokane, Pullman, Sunshine, Manitoba Junction, Crookston; town points by Claude (approximate) for about 70 towns no KMZ piece is named for; the rest by printed mileage.
  All on track except the last 0.5 - 0.8 mi into Cloquet and International Falls; Superior - Carlton accepted at 19 mi traced against 23 printed (the Superior terminal pieces).
- The Camas Prairie in Idaho (timetables_cprr/): Lewiston - Grangeville (Table 48), Lewiston - Orofino - Stites (50) and Lewiston - Almota - Riparia (49, now with Lewiston). Its own
  colour (Brendan: NP / UP joint property, any colour): kind CR, rose #c46a8a (Claude's pick), also for the Washington Camas Prairie line.
- Colours (Brendan, 27 Nov 2026): BA&P copper #b87333 (a copper-mine railway); SP&S Pullman green #34472c with a yellow band #e8c22c (its livery), replacing the purple.
- on_lines.SHARED: the CN / CP Toronto Union Station entries restored from the comment they slipped into in V217 (on_build re-ran with the Washington change).
- Counts: 807 lines, 5541 trips, 9515 stops, 78 agencies; check_gtfs 0 problems.

## Version 242
- WI&M track restored (Brendan, 27 Nov 2026: V241 drew it dashed): the Washington rebuild moved the N.P. station at Palouse about 0.9 km from the WI&M trace's end, beyond the
  300 m the WI&M allowed for a station already on the map; Palouse now snaps within 1.5 km (gn_lines.wim_place). 45.9 mi traced, 47 printed, all on track again.
- Counts unchanged: 807 lines, 5541 trips, 9515 stops, 78 agencies; check_gtfs 0 problems.

## Version 243
- NP Table 6 (the Duluth Short Line) through St. Paul Union Depot (Brendan, 28 Nov 2026: the trains were running round by the Soo track): Minneapolis - St. Paul - Gloster forced
  through the depot (npmw_build MSP); the NP's own Gloster line beyond. St. Paul was placed by mileage 4.5 km north of the depot; now at the depot. West Duluth - Twentieth Avenue
  on track. Gloster now placed by printed mileage (5 mi from St. Paul).
- Counts unchanged: 807 lines, 5541 trips, 9515 stops, 78 agencies; check_gtfs 0 problems.

## Version 244
- GN Sand Point, Idaho at Brendan's point (28 Nov 2026: 48.2801 N, 116.5779 W; gn_lines.HAND). It had been placed by printed mileage, about 9 km north of the town (no hand
  point and no KMZ piece named for it). Newport, Wash. kept on the Washington line's station (gnmw_build OVER gn_t004 force: Sand Point - Newport is 28.0 mi traced against 34 printed).
- Counts unchanged: 807 lines, 5541 trips, 9515 stops, 78 agencies; check_gtfs 0 problems.

## Version 245
- Brendan's station points (28 Nov 2026): NP Sand Point, Idaho (48.276452, -116.545449; np_lines.HAND, was Claude's town point) and GN Bonner's Ferry, Idaho (48.695184,
  -116.313651, approximate; gn_lines.HAND, was by printed mileage). Bonner's Ferry - Sand Point accepted at 33.9 mi traced against 29 printed (gnmw_build OVER gn_t004 force).
- Counts unchanged: 807 lines, 5541 trips, 9515 stops, 78 agencies; check_gtfs 0 problems.

## Version 246
- The International Railways of Central America (Brendan, 28 Nov 2026; Official Guide, May 1948, no table numbers; timetables_irca/*.csv): Guatemala City - Ayutla (Mexican
  frontier), Puerto Barrios - Guatemala City, Zacapa - San Salvador, Texis Jct. - Santa Ana - Ahuachapan, San Salvador - Cutuco, and the San Felipe, San Jose, San Antonio,
  Champerico and Ocos branches. New step irca_build.py with irca_lines.py (its own Lambert projection); kind IR, banana yellow #e6bf1a (Brendan: a United Fruit client).
  Local time entered as Central (Brendan: fine), shown on the Pacific clock. View "Guatemala and El Salvador" (Central time).
- Track: Brendan's OSM GeoPackage (tools/irca_import.py -> traces/irca/irca.geojson; (c) OpenStreetMap contributors, ODbL) with six ties of 0.15 - 0.65 km across gaps in the
  OSM pieces (traces/irca/irca_links.geojson). All main lines and the San Jose and Champerico branches on track. No track (Brendan): the Ocos, San Felipe and San Antonio branches,
  drawn dashed. Stations: Brendan's 13 points; Claude's approximate points for Champerico, San Jose, Ocos, San Felipe, San Antonio; Cutuco at the trace's end beyond La Union;
  the rest by printed mileage. The basemap is unchanged (Brendan): no coast or water south of the U.S.
- Page: shortName drops ", Guat." / ", Salv.".
- The Salvador Railway is not in the 1948 Official Guide (Brendan): left out until a source is found.
- Counts: 817 lines, 5593 trips, 9605 stops, 79 agencies; check_gtfs 0 problems.

## Version 247
- The Bamberger Railroad, Salt Lake City - Ogden (Brendan, 28 Nov 2026; Official Guide, May 1948, table of April 4, 1948; timetables_bam/bam_t001.csv): 18 trains to Ogden and 17 to
  Salt Lake City (a: daily except Sunday; holidays ignored), the additional 10.30 p.m. train with its ends only. New step bam_build.py; an electric interurban (owner bam in
  INTER_OWN, kind BM, interurban cars), orange #e2741d with a cream band (Brendan: the 1948 livery). Track: the Bamberger pieces of Mississippi Rails' Utah_Interurbans.kmz
  (traces/bam/bamberger.geojson), 36.2 mi traced against 36 printed; terminals at the trace ends, the other stations by printed mileage. View "Salt Lake City and Ogden" (Mountain).
  The Salt Lake & Utah (ended 1 March 1946) and the Utah-Idaho Central (ended 28 Feb 1947) are left out.
- Counts: 818 lines, 5628 trips, 9615 stops, 80 agencies; check_gtfs 0 problems.

## Version 248
- The Fort Dodge, Des Moines & Southern (Brendan, 28 Nov 2026; Official Guide, May 1948, table of March 1947; timetables_fddm/fddm_t001.csv): Nos. 1 - 8, four each way daily,
  Fort Dodge - Boone - Des Moines (East 7th and Court Ave.). New step fddm_build.py (as bam_build.py); electric interurban (owner fddm in INTER_OWN, kind FD), dark green #3e6b48
  with a cream band (Claude's pick). Track: Mississippi Rails' KMZ (traces/fddm/fddm.geojson; Midvale - Newton and Goddard - Colfax, abandoned 1912, left out): 81.6 mi traced,
  84.8 printed. Terminals at the trace ends (the Des Moines end may be east of East 7th and Court Ave.); other stations by printed mileage. View "Fort Dodge and Des Moines" (Central).
- Counts: 819 lines, 5636 trips, 9636 stops, 81 agencies; check_gtfs 0 problems.

## Version 249
- FDDM&S into Des Moines on Brendan's piece (28 Nov 2026; traces/fddm/fddm.geojson, "Des Moines terminal approach"); the Des Moines terminal at its west end. 83.7 mi traced, 84.8 printed.

## Version 250
- The Illinois Terminal (Brendan, 29 Nov 2026; Official Guide, May 1948, Tables 1 - 5, table dates as printed 1941 - 1947; timetables_it/*.csv; scans in the private repo,
  scans/og1948_it/). New step it_build.py with it_lines.py (own Lambert conic for Illinois): Table 1 Peoria - Springfield - Carlinville - Staunton - St. Louis (Midwest Terminal),
  14 trains; Table 2 Springfield - Decatur - Champaign - Urbana - Danville, 14; Table 3 Peoria - Mackinaw Jn. - Bloomington - Clinton - Decatur, 12; Table 4 St. Louis - Alton
  via Granite City, 40 (departures only: the Granite City and far-end times are Claude's estimates, Limited 45 / Local 55 min, shown "est."); Table 5 Alton & Eastern Division
  rail motor bus Grafton - Chautauqua - Elsah - Alton, 6 (motor trains, departures only, 40 min estimated). The Bloomington rows of Table 1 and the Springfield rows of Table 3
  are each other's trains and are left to the other table. Names: Local / Limited, The Capitol Limited (Nos. 97 / 96) and The Illini Limited (Nos. 93 / 92), read from the
  names printed down the columns. Kind IT, indigo #5b4fa0 (Claude's pick), electric (owner it in INTER_OWN); the steam division (owner itsd) drawn as ordinary track.
- Track: Mississippi Rails' Illinois_Traction.kml (tools/it_import.py -> traces/it/it_kml.geojson: the IT folder, the Alton, Granite & St. Louis line and the city street
  railways of Peoria, Springfield, Decatur, Bloomington, Champaign - Urbana and Danville, all counted as IT track: Brendan) and Brendan's pieces (traces/it/it_brendan.geojson:
  the Midwest Terminal approach; Grafton - Elsah - Alton). Stations: Brendan's points (St. Louis, Granite City, Edwardsville, Alton, Danville, Mackinaw Junction, Grafton), the
  KML depot polygons (one labelled Staunton is at Litchfield: left out), else by printed mileage. Traced: Table 1 171.6 mi / 171.9 printed; 2 121.7 / 121.4; 3 82.6 / 82.3;
  4 24.3 / 24.0; 5 15.4 / 14.9. View "Illinois Terminal" (Central).
- Counts: 824 lines, 5722 trips, 9706 stops, 82 agencies; check_gtfs 0 problems.

## Version 251
- The Illinois Terminal's St. Louis station named Midwest Terminal (zoomed in; "Midwest Terminal, St. Louis" in panels and the feed; station_names.py; Brendan, 29 Nov 2026).
- Counts unchanged: 824 lines, 5722 trips, 9706 stops, 82 agencies; check_gtfs 0 problems.

## Version 252
- The Cedar Rapids and Iowa City Railway, the Crandic (Brendan, 29 Nov 2026; Official Guide, May 1948, table dated March, 1948; timetables_crandic/cr_t001.csv): Nos. 2 - 34
  and 1 - 33, 13 cars each way daily, Cedar Rapids - Iowa City. New step crandic_build.py (as fddm_build.py); electric interurban (owner crandic in INTER_OWN, kind CI), mustard
  brown #8a6a1f (Claude's pick). Track: Mississippi Rails' KMZ (traces/crandic/crandic.geojson: the main line and the "Cedar Rapids abandoned" piece, route approximate, into
  downtown Cedar Rapids; the Marion and Lisbon lines, abandoned 1938 / 1928, left out): 27.8 mi traced, 27.25 printed. Terminals at the trace ends (approximate); other stations
  by printed mileage. View "Cedar Rapids and Iowa City" (Central).
- Counts: 825 lines, 5748 trips, 9717 stops, 83 agencies; check_gtfs 0 problems.

## Version 253
- Crandic terminals at Brendan's points (29 Nov 2026): Cedar Rapids 41 58 46.63 N, 91 40 00.07 W; Iowa City (estimated) 41 39 08.08 N, 91 32 02.05 W; snapped to the track
  (Cedar Rapids 0.1 km, the end of the "Cedar Rapids abandoned" piece). 27.6 mi traced, 27.25 printed.
- Counts unchanged: 825 lines, 5748 trips, 9717 stops, 83 agencies; check_gtfs 0 problems.

## Version 254
- The Des Moines & Central Iowa, Beaver Valley Division (Brendan, 29 Nov 2026; Official Guide, May 1948, table dated March, 1948; timetables_dmci/dmci_t001.csv): Nos. 2, 4, 6
  Perry - Des Moines and 3, 5, 7 back, daily. New step dmci_build.py (as crandic_build.py); electric interurban (owner dmci in INTER_OWN, kind DC), steel blue #4a7a96 (Claude's
  pick). Track: Mississippi Rails' KMZ (traces/dmci/dmci.geojson: Perry - Granger - Camp Dodge - Beaver Valley Jct. and the Harris line into Des Moines; the Woodward, Urbandale,
  Colfax and Fort Des Moines pieces left out): 34.8 mi traced, 34.7 printed. Terminals at the trace ends (Des Moines approximate, 0.6 km from the FDDM&S terminal: a separate
  station for now); other stations by printed mileage. In the "Fort Dodge and Des Moines" view.
- Counts: 826 lines, 5754 trips, 9732 stops, 84 agencies; check_gtfs 0 problems.
- Des Moines terminal at Brendan's point (29 Nov 2026: 41 35 20.91 N, 93 37 12.56 W); it lies 60 m past the trace end, so the drawn station is unchanged.

## Version 255
- The Waterloo, Cedar Falls & Northern (Brendan, 29 Nov 2026; Official Guide, May 1948, tables dated March, 1948; timetables_wcfn/): Waterloo - Cedar Rapids rail trains
  Nos. 4, 18, 20 / 15, 19, 21 (the bus columns and the bus-only Washburn and Vinton left out) and Waterloo - Waverly Nos. 35, 37 / 36, 38, all daily. The Waterloo - Cedar Falls
  street car service (three round trips a.m., three p.m., no times) not entered. New step wcfn_build.py (as dmci_build.py, two lines); electric interurban (owner wcfn in
  INTER_OWN, kind WC), plum #7d3c6b (Claude's pick). Track: Mississippi Rails' KMZ (traces/wcfn/wcfn.geojson: the WCF&N folder; "Waterloo abandoned" kept as the only link to
  the Waverly line; the Cedar Rapids abandoned stub and the 1910 Waterloo streetcar folder left out). Waterloo station: Claude's provisional point where both lines' traced
  miles match the printed (Cedar Rapids 59.9 / 59.28, Waverly 22.0 / 22.09); Cedar Rapids (separate from the Crandic's station, 1 km away) and Waverly at the trace ends;
  other stations by printed mileage. View "Waterloo, Cedar Rapids and Waverly" (Central).
- Counts: 828 lines, 5764 trips, 9747 stops, 85 agencies; check_gtfs 0 problems.

## Version 256
- WCF&N Waterloo terminal at Brendan's point (29 Nov 2026: 42 30 02.34 N, 92 20 06.90 W), reached over the KMZ's 1910 Waterloo streetcar pieces (now in
  traces/wcfn/wcfn.geojson): Cedar Rapids 61.7 mi traced / 59.28 printed (the cars thread the street grid east of downtown: the 1948 route wanted), Waverly 21.3 / 22.09.
- Waterloo - Cedar Falls street cars SIMULATED (Brendan, 29 Nov 2026: "worth simulating"; timetables_wcfn/wcfn_t003.csv): the Guide prints "three round trips daily in the
  a.m., three in the p.m." without times; Claude's schedule: from Waterloo 6, 8, 10 a.m., 1, 3, 5 p.m., from Cedar Falls an hour later, 30 minutes each way, every time
  shown "est.". 7.4 mi on track; Cedar Falls at Claude's point downtown. (The service went half-hourly in 1950: Brendan.)
- Counts: 829 lines, 5776 trips, 9748 stops, 85 agencies; check_gtfs 0 problems.

## Version 257
- WCF&N Cedar Rapids terminal at Brendan's approximate 1948 point (29 Nov 2026: 41 59 04.70 N, 91 39 38.69 W) on his approach piece (traces/wcfn/wcfn.geojson,
  "Cedar Rapids terminal approach (Brendan)"). Waterloo - Cedar Rapids 61.9 mi traced / 59.28 printed: the extra is the zig-zag through the 1910 Waterloo street grid.
- Counts unchanged: 829 lines, 5776 trips, 9748 stops, 85 agencies; check_gtfs 0 problems.

## Version 258
- WCF&N Cedar Rapids cars out of Waterloo on Brendan's route (29 Nov 2026; traces/wcfn/wcfn.geojson, "route out of Waterloo (Brendan)"): the street-grid zig-zag is gone.
  Waterloo - Cedar Rapids 59.5 mi traced / 59.28 printed.
- Counts unchanged: 829 lines, 5776 trips, 9748 stops, 85 agencies; check_gtfs 0 problems.

## Version 259
- The Charles City Western (Brendan, 29 Nov 2026; Official Guide, May 1948, table dated March, 1948; timetables_ccw/ccw_t001.csv): Nos. 7 and 3 Colwell - Charles City -
  Marble Rock, No. 2 and 6 Charles City - Colwell, Nos. 4 and 8 Marble Rock - Charles City, all daily except Sunday (the natural sign, "except Sunday and holidays"; holidays
  ignored). New step ccw_build.py (as dmci_build.py); electrified, drawn as interurban track (owner ccw in INTER_OWN, kind CW), rust #9a5b2e (Claude's pick). Track: Mississippi
  Rails' KMZ (traces/ccw/ccw.geojson; the Charles City spur left out). The street railway track across Charles City is missing from the file (Brendan): a dashed straight
  link (0.8 km) joins the two pieces until his trace. 20.5 mi traced, 21.0 printed. Colwell and Marble Rock at the trace ends; Charles City and the rest by printed
  mileage. View "Charles City" (Central).
- Counts: 830 lines, 5782 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 260
- Charles City Western: the KMZ is complete for 1948 (Brendan, 29 Nov 2026): the Charles City terminal is the start of the Marble Rock piece, with a partial loop round
  the city; the Colwell line joins it just east of the terminal. The dashed link is gone; Charles City at the piece start. Colwell - Charles City 7.8 mi traced / 7.9
  printed, Charles City - Marble Rock 14.1 / 13.1.
- Counts unchanged: 830 lines, 5782 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 261
- Electrified main line (Brendan, 29 Nov 2026; IDEAS.md): electrified stretches of steam railways, and the Butte, Anaconda & Pacific, drawn solid at main-line width in the
  railway's colour (no white dashes); interurbans (L&PS, Illinois Terminal ...) keep the interurban style. New electrified.py, applied at assembly (build.finish): corridors
  between named stations / points, and every main-line track drawn within 30 m of one is marked ('elec' on the line's segments; owners unchanged), so shared track is
  marked whoever draws it (the B.C. Electric's run over the New Westminster bridge: the CN / GN track there). Stretches: CN Montreal (Central - Mount Royal Tunnel -
  St. Eustache, - Montreal Nord, - Turcot (Claude's approximate point), - Bridge Street); N.Y.C. Grand Central - Harmon; New Haven Grand Central - New Haven; New Haven /
  Pennsylvania Hell Gate - Washington; St. Clair Tunnel Sarnia - Port Huron; Detroit River Tunnel Detroit - Windsor (to Windsor Towers 2 and 3: points wanted); GN Skykomish -
  Wenatchee; Milwaukee Othello - Seattle / Tacoma; IC Kensington - Randolph Street (the South Shore zone); BA&P throughout (owner bap; not the NP's Butte - Silver Bow).
  The NP and CP are never marked (their track runs beside two stretches); runs under 300 m (crossings) dropped. Colour guide: Main line / Electrified main line / Interurban.
  Checked against Trains Magazine's list of electrifications (route miles: Detroit River Tunnel 5, St. Clair Tunnel 4, GN Cascade 73).
- The MC - IC Connector at Kensington is Michigan Central track to the IC main line (Brendan: mislabelled IC; traces/maritimes/mc.geojson, tools/mar_import_mc.py); on_build re-run.
- Counts unchanged: 830 lines, 5782 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 262
- WCF&N Waterloo - Cedar Falls street cars end at Waterloo Road and 14th Street / Utility Parkway (the CGW tracks) in Cedar Falls: the Main Street line to downtown was
  abandoned in 1941 and passengers changed to the "loop bus" (Alexander Rapp, via Brendan, 30 Nov 2026). 6.5 mi traced (the simulated schedule unchanged, 30 minutes).
- Counts unchanged: 830 lines, 5782 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 263
- Waterloo - Cedar Falls street cars half-hourly (Brendan, 30 Nov 2026: the WCF&N took more street cars in March 1948, Alexander Rapp; half-hourly by 1950): simulated, every
  30 minutes from both ends 6.00 a.m. - 11.30 p.m., 25 minutes each way, all times estimated (timetables_wcfn/wcfn_t003.csv; 72 trips).
- Page (Brendan, 29 - 30 Nov 2026): the search box moved into the title card (hidden with the boxes; results open below it); the hand zoom goes out to the whole continent
  (view.k down to 0.00025, was 0.0025); minor stations are dropped from FAR_K 0.0026 outwards (was 0.0009, below the old hand-zoom limit, so only some views reached it), by
  hand or by a view (the Regina view now thins too). Frame times unchanged (tools/perf.py: 3 - 4 ms; whole map 10 ms).
- Milwaukee Road Spokane - Marengo drawn as Union Pacific track (Brendan, 30 Nov 2026: the Milwaukee ran over the UP there; wa_lines.py _owner: the Milwaukee KMZ's Spokane -
  Cheney and Cheney - Marengo pieces own up); wa_build re-run (its readers unaffected: stations unchanged).
- New track_fixes.py, applied at assembly: the CP lines' 150 m stub west of Vancouver (CPR) pared (cp, cpm, cpc, kv start at the station); the Burnaby Lake line ends at
  Sapperton, its Sapperton - New Westminster (Columbia Street) track out of use in 1948 moved to the background interurban track (no 1942 trip went beyond Sapperton).
- Counts: 830 lines, 5842 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 264
- WCF&N Waverly cars into Waterloo by the wye a little further west (Alexander Rapp, via Brendan, 30 Nov 2026; Brendan's traced wye piece, missing from the KMZ, in
  traces/wcfn/wcfn.geojson; reference: the 1939 Black Hawk County map, Historic Map Works). 21.3 mi traced / 22.09 printed.
- Counts unchanged: 830 lines, 5842 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 265
- Sources page (Brendan, 30 Nov 2026, from the "Digital Model Railway — Sources" doc he edited): pipeline/sources.html (hand-maintained; make_site.py copies it to
  site/sources.html), headings Timetables (the Official Guide, May 1948 as the general source, linked; railway, interurban and employee timetables), Geometry, Stations,
  Marine, Additional works consulted, Inspiration, and a short Notes paragraph (Claude's, from the old footer: standard time, dated sailings, estimates, steamer lanes).
  The side-panel footer is now one line linking to it.
- Counts unchanged: 830 lines, 5842 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 266
- FDDM&S Fort Dodge terminal at the 1948 downtown station (Brendan, 30 Nov 2026: 42 30 18.80 N, 94 10 46.71 W, from CERA Bulletin 114, "Iowa Trolleys", 1975), reached over the
  KMZ's "Fort Dodge Existing" and "abandoned" pieces (the KMZ's own end, south-east of town, is 2.6 km off). Shady Oak and Roberts at Brendan's points (on the track).
  Fort Dodge - Shady Oak 4.0 mi traced / 4.8 printed, Shady Oak - Roberts 2.9 / 2.0; the whole line 85.7 / 84.8.
- Counts unchanged: 830 lines, 5842 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 267
- Milwaukee Road stations that share a town's name with another railway's station are labelled "Town (CMSt.P&P)", was "(Milwaukee)" (Brendan, 30 Nov 2026; station_names.py
  ABBR_OWN; panels still say "Milwaukee Road station"). Applies now to the Washington Milwaukee stations and to the coming Milwaukee build.
- Counts unchanged: 830 lines, 5842 trips, 9755 stops, 86 agencies; check_gtfs 0 problems.

## Version 268
- One station each at Auburn and Cheney, Wash. for the UP and the Milwaukee (merge_stations.py): Auburn (Brendan, 30 Nov 2026: "I doubt the Auburn Milwaukee and UP stations
  are separate"; 130 m apart on the same track), Cheney (Claude, with it: the Milwaukee over the UP since V263; 320 m apart). The UP ids kept.
- Counts: 830 lines, 5842 trips, 9753 stops, 86 agencies; check_gtfs 0 problems.

## Version 269
- "Tacoma (CMSt.P&P)" and "Minneapolis (CMSt.P&P)" (were "(Milwaukee)": the two hand-named Milwaukee stations in station_names.py; Brendan, 30 Nov 2026). Auburn, Wash. now
  labelled at both zooms (the UP / Milwaukee pair, 130 m apart, had hidden each other's labels; merged in V268).
- Counts unchanged: 830 lines, 5842 trips, 9753 stops, 86 agencies; check_gtfs 0 problems.

## Version 270
- The Milwaukee Road east of Washington (milw_build.py, milw_lines.py; Brendan, 30 Nov 2026): the Official Guide, May 1948, pages 984 - 998, Tables 1 - 109 (tables of February -
  April 1948; No. 10 of Table 20 from an April 1948 timetable, the May column being under the binding), 83 files in timetables_milw/ (generator scripts in timetables_milw/src/).
  Chicago - Milwaukee - St. Paul - Minneapolis (the Hiawathas, the Pioneer Limited), Minneapolis - Aberdeen - Mobridge - Miles City - Harlowton - Butte - Missoula - Avery - Spokane
  (the Olympian Hiawatha and the Columbian, joining the Washington line at Spokane), Chicago - Savanna - Omaha, Savanna - Kansas City, Sioux City - Aberdeen, the Chicago suburban
  lines (Elgin, Fox Lake), the Wisconsin, Iowa, Minnesota, Dakota, Montana, Upper Michigan and Indiana (Terre Haute) branches, motor and mixed trains.
- Track: Mississippi Rails' Milwaukee Road KMZ (tools/milw_import.py: the main folder, the Chicago, Terre Haute & Southeastern and the Minnesota lines abandoned after 1948;
  pieces abandoned before 1948 by their descriptions left out; "old alignment" pieces kept, several being the 1948 line moved later for Lake Oahe), Brendan's approach to Chicago
  Union Station, his Minneapolis - St. Paul trace, the DSS&A / Mineral Range Champion - Calumet. Estimated links (dashed): Chicago (the main line to Brendan's approach),
  Davenport, Cedar Rapids, Mankato, Council Bluffs - Omaha Union Station, Birmingham - Kansas City Union Station. No track in the traces (straight estimates): Muscatine -
  Washington, Iowa; Westby Junction - Chaseburg; Granville - North Lake; Bridge Junction - Maple Avenue (Terre Haute).
- Stations: shared with the map at Chicago Union Station, the Milwaukee Road station at Minneapolis, St. Paul Union Depot, Spokane Union Station, Sioux City Union Depot, the Soo
  Line's Pembine and Menasha, the DSS&A's Michigamme - Calumet; else piece ends, the U.S. Cities Database (places/us/us_cities.csv, MIT) snapped to the track within 3.5 km,
  and printed mileage. Electrified: Harlowton - Avery (electrified.py).
- Page: views "Iowa, Wisconsin and the Dakotas" and "The Milwaukee Road, Chicago to Spokane". Sources page: the U.S. Cities Database, the April 1948 Milwaukee timetable.
- Counts: 913 lines, 6235 trips, 10854 stops, 86 agencies; check_gtfs 0 problems.

## Version 271
- Milwaukee Road into Chicago Union Station (Brendan, 30 Nov 2026): from the main line's junction by Healy south down the Western Avenue piece to Western and Kinzie, then a
  smooth connection (drawn solid, as asked) onto Brendan's approach; the estimated link from the Savanna piece's end is gone. Union Station at Brendan's point, 41 52 43.49 N,
  87 38 20.31 W. Western Avenue station (extant) at Brendan's point, 41 53 21.1 N, 87 41 17.2 W. Chicago - Milwaukee 85.7 mi traced / 85 printed, Chicago - Elgin 37.1 / 37, all on track.

## Version 272
- Chicago Union Station at Brendan's point (41 52 43.49 N, 87 38 20.31 W) for the Great Northern / Burlington trains too: the Burlington trace is extended to it by a straight
  line (Brendan, 30 Nov 2026; traces/gnmw/gn_links.geojson, own cbq, solid; gn_lines.py HAND). The Milwaukee approach on the north side of the station is drawn in Milwaukee
  colours (was union grey). gnmw_build, npmw_build and milw_build re-run.
- Milwaukee Road Green Island, Iowa at Brendan's point (42 09 13.78 N, 90 19 03.66 W).- Cedar Rapids: the short link between the Milwaukee pieces is the Rock Island's track, used by the Milwaukee by trackage rights (Brendan, 30 Nov 2026): drawn solid as Rock
  Island track (own rock; a new railway colour, Rock Island red #A31F34, dark theme #E0707E: Claude's pick), not dashed.
- Milwaukee Road station at Cedar Rapids at Brendan's point (41.979911, -91.666032).
- Cedar Rapids labelled "(CMSt.P&P)", a Milwaukee Road station though it stands on the Rock Island link (station_names.py OWNER_FIX; CRI&P / Rock Island names added).
- Counts: 913 lines, 6235 trips, 10853 stops, 86 agencies; check_gtfs 0 problems.

## Version 273
- Milwaukee Road into Kansas City Union Station on Brendan's two pieces (30 Nov 2026): the Milwaukee south from Birmingham, then the Kansas City Terminal Railway (the operator
  of Union Station; union livery) into the station; the estimated straight link is gone. Kansas City Union Station at the end of his piece.
- Kansas City and Omaha stations named "Union Station"; Kansas City's note names the Kansas City Terminal Railway.
- Counts unchanged: 913 lines, 6235 trips, 10853 stops, 86 agencies; check_gtfs 0 problems.- Milwaukee Road into Omaha Union Station on Brendan's pieces (30 Nov 2026): Council Bluffs - U.P. Transfer (Milwaukee), the Union Pacific's Lane Cut-Off piece over the
  Missouri (Mississippi Rails) and his UP piece into the station; the estimated link is gone. Omaha Union Station at his point (41 15 04.40 N, 95 55 42.33 W), a Union Pacific
  station (station_names OWNER_FIX).- Milwaukee Union Depot (Everett Street) on the tracks through the train shed (Brendan, 30 Nov 2026; the shed polygon and the sidings-folder tracks of the Mississippi Rails
  KMZ added: the line from the south and the line west); westbound trains run through the station and out by Wauwatosa (his point, 43 02 56.44 N, 88 00 28.20 W) instead
  of backing out.
- Muscatine - Washington, Iowa on Rock Island track by trackage rights (Brendan's Mississippi Rails piece, own rock): the straight estimate is gone.
- Counts unchanged: 913 lines, 6235 trips, 10853 stops, 86 agencies; check_gtfs 0 problems.

## Version 274
- Champion, Mich.: one Union Depot for the Milwaukee Road and the DSS&A at Brendan's estimated point (46 30 47.67 N, 87 57 48.94 W; on_build DSSA_PLACES, milw_lines SHARE;
  named "Union Depot"); Champion - Michigamme 7.5 mi by the track, 6 printed (forced).
- Westby Junction - Chaseburg on the La Crosse & Southeastern (Mississippi Rails KMZ from Brendan; Westby - Chaseburg sold to the Milwaukee in 1933): on track, 40.5 mi traced /
  43 printed. Granville - North Lake on Brendan's trace (19.6 / 20). Terre Haute Hulman Street and Bridge Junction at Brendan's points; Table 27 Terre Haute - Seymour 119.9 / 120.
  Still a straight estimate: Bridge Junction - Maple Avenue (Maple Avenue point wanted).- Davenport: the Milwaukee pieces joined over the Rock Island's Bennett - Davenport line by trackage rights (Brendan's Mississippi Rails piece, own rock); Mankato: over the
  Chicago Great Western's Eagle Lake - Mankato line (own cgw, a new railway colour, corn green-gold #9AA33A / dark #C9D36A: Claude's pick, Brendan: "corn-themed") with his
  Milwaukee connecting piece. The two estimated links are gone.


## Version 275

- Butte, Anaconda & Pacific recoloured from copper (#B87333) to copper verdigris (#3A9A87; dark theme #7FD0BD): Brendan found it too close to the Milwaukee Road orange. Shade is Claude's pick.

## Version 276

- Great Northern recoloured to Omaha Orange, #E8582A (dark theme #FF8A5C; Claude's shade of the dark tint), from amber #D98A1C (Brendan, 30 Nov 2026: more distinct from the Milwaukee in light mode). The GTFS route colours of the GN (D98A1C, E07B1A) and the BA&P (B87333) are rewritten at assembly (RECOLOUR in build.py), so the GN / BA&P steps did not need re-running; their scripts still name the old colours.

## Version 277

- Butte: the BA&P used the Milwaukee Road depot, not the Union Depot (Brendan, 30 Nov 2026). Brendan's trace of the stub-end depot (traces/milw/butte_depot.geojson: south leg and west leg, the station at the east point) is in the Milwaukee graph, and MILW_BUTTE_MT is at the stub end; Milwaukee trains run in by the south leg and out by the west leg. BA&P trains leave their own track east of Rocker by a 0.2 km tie of Claude's (position not known) and run on the Milwaukee main line and the west leg into the depot (traces/gnmw/bap_butte_milw.geojson). The station is labelled Butte (CMSt.P&P). Rebuilt gnmw_build, npmw_build, milw_build.

## Version 278

- BA&P trains diverge onto the Milwaukee at Rocker (Brendan, 30 Nov 2026: about 46 0 7.82 N, 112 36 14.75 W), not by Claude's tie east of Rocker: traces/gnmw/bap_butte_milw.geojson now holds the Milwaukee main line from that point to the depot's west leg (2.6 mi) and a 0.3 km turnout from the BA&P. Butte - Anaconda 25.1 mi traced, 25.7 printed. Rebuilt gnmw_build only.

## Version 279

- NP track Butte - Silver Bow back (Brendan, 30 Nov 2026: "put the NP track back"; and his 27 Nov request to draw it beside the BA&P). NP No. 3 / 4's line (npmw003) had its Butte - Silver Bow stretch marked as drawn by another line (owner none): Butte - Rocker by the BA&P until V277, so blank after the BA&P moved to the Milwaukee depot; Rocker - Silver Bow is one line in the NP and BA&P traces. track_fixes.np_butte (at assembly) drops those owner-none segments and moves the NP 40 m north of the BA&P where the two coincide, tapering over 300 m.

## Version 280

- Bovill, Idaho: Milwaukee Road trains (Table 29) use the WI&M station, on trackage (Brendan, 30 Nov 2026): SHARE ('bovill', 'ID') -> WIM_BOVILL in milw_lines.py; one station for both railways. Rebuilt milw_build. Station panels: WI&M and BA&P owners named in full (ABBR_OWN / OWNER_NAME), and the build's duplicate "<railway> station" note dropped for them.

## Version 281 (1 Dec 2026)

- Basemap: Brendan's new water layer reaching south to Panama ("Tiling Base.geojson" from QGIS, EPSG:4326), tiled on his computer with basemap/build_tiles.py --water in the OSGeo4W Shell and pushed on branch new-tiles; merged here. 30,460 tiles, 173 MB, levels 0 - 8. Checked in the site build: Central America (the IRCA now has its coasts), Texas, the Lower Mainland, the Great Lakes, the Atlantic; page errors none. Borders unchanged (Natural Earth cut to 38 N).

## Version 282 (1 Dec 2026)

- Basemap borders (Brendan, 1 Dec 2026): Natural Earth 1:10m re-cut to EXTENT lon -170 to -50, lat 5 to 72. International boundaries kept where either side is a North or Central American country (Canada to Panama, Cuba, Haiti, Dominican Republic; Colombia - Panama kept, Colombia - Venezuela and South America left out; the Guantanamo lease limit left out). States and provinces only for Canada, the United States and Mexico; the Northwest Territories - Nunavut boundary dropped (Natural Earth group Canada_8, some pieces unnamed), so the two show as one territory as in 1948. New mode build_tiles.py --borders-only rewrites only the border lines of the existing tiles (Brendan's water from V281 kept); 782 tiles added (borders without water), one removed. The cut files in basemap/sources/ are the new ones, so Brendan's next full tiler run gives the same borders.

## Version 283 (1 Dec 2026)

- Bermuda on the map (Brendan: Hamilton, No. 1 Dock, 32.29187 N, 64.78596 W): the Fort Amherst's New York - Bermuda sailing (lo_build.py, line frb) now runs to Hamilton instead of the edge of the water: New York harbour by the lanes, open sea to the sea buoy off St. David's, the Narrows, the North Channel inside the reefs, round the west end into the Great Sound, Two Rock Passage, Hamilton (Claude's course, checked against the basemap water). Arrival estimated at 12.5 knots (about Friday 9 July).
- Kodiak on the map (Brendan: 57.78690 N, 152.40235 W): the Denali (boats_build.py, line bad) runs Seattle - Ketchikan - Kodiak, the lane to the old edge point and then straight on by hand into Chiniak Bay and St. Paul Harbor (HAND_PTS); Kodiak about Tuesday 13 (standing for the outports and Kodiak), outside the week, so in the week she is seen on the way.
- Rebuilt lo_build, boats_build.

## Version 284 (1 Dec 2026)

- Basemap: the Natural Earth province lines with Newfoundland and Labrador on one side (Labrador - Quebec, and Labrador - Nunavut at Killiniq) are drawn as international boundaries (Brendan, 1 Dec 2026: Newfoundland joined Canada in 1949). build_tiles.py keeps a 'kind' on each cut line; re-cut with --borders-only (water untouched).

## Version 285 (1 Dec 2026)

- Des Moines: the Milwaukee station is Des Moines Union Station (Brendan, 1 Dec 2026: 41 35 2.18 N, 93 37 23.66 W; jointly owned by the Milwaukee and the Wabash, used by the Burlington and the CGW). Brendan's Des_Moines_Union_Ry.kmz (private repo, traces/msrails/) is traces/milw/des_moines_union.geojson, in the Milwaukee graph as own union. Station named Union Station, owner described as the Des Moines Union Railway. Table 38 Des Moines - Spirit Lake now 178.7 mi traced against 178.0 (Clive 6.9 / 7.0; was 4.3 / 7.0). Table 46 Clive - Granger forced (15.2 traced, 12 printed). Rebuilt milw_build.

## Version 286 (1 Dec 2026)

- Milwaukee Table 46 (Des Moines - Madrid): the Granger - Madrid stretch of the KMZ piece "Grimes IA to Boone IA" (due north into Madrid) left out of the graph (GONE in milw_lines.py; Brendan, 1 Dec 2026: abandoned 1943); the trains run Granger - Woodward ("Granger IA to Woodward IA") and on the main line over the river into Madrid, with a 0.3 km tie of Claude's at Woodward (milw_links.geojson). 33.9 mi traced against 34.0 printed (was 27.9); Grimes, Granger, South Woodward placed by mileage. The Granger - Madrid force taken off. Rebuilt milw_build.

## Version 287 (1 Dec 2026)

- The Spokane, Portland & Seattle in Oregon (Brendan, 1 Dec 2026): Mississippi Rails KMZs Astoria__Columbia_River_Ry.kmz and Oregon_Trunk_Ry_Co.kmz (private repo, traces/msrails/), the 1948 pieces in traces/oregon/sps_oregon.geojson (the Oregon Trunk's own South Junction - Metolius line, abandoned 1923, and the 1912 ferry-landing pieces left out; the UP's Des Chutes line South Junction - Metolius as own up, by trackage rights), added to the Washington track (wa_lines.py). Official Guide (May 1948) SP&S Table 2, Portland - Astoria - Seaside, Nos. 21 / 22 daily, coaches (wa_sps_t002.csv; the Longview bus connection not entered), and Table 3, Oregon Trunk Ry., Nos. 102 / 103 daily, Wishram - Bend, connecting with SP&S Nos. 4 / 3 (wa_sps_t003.csv; the Portland - Wishram rows are Nos. 3 / 4 already on the map). Lines sps_002 and sps_003 in wa_build.py. Stations by printed mileage; Seaside and Bend at the trace ends (Claude). Rebuilt wa_build.

## Version 288 (1 Dec 2026)

- The Panama Railroad (Brendan, 1 Dec 2026): new step pan_build.py (pan_lines.py, its own Lambert projection for the Isthmus). Timetable: Panama Railroad Company, Condensed Time-Table between Colon and Panama, February 3, 1946 (advertisement; timetables_panrr/panrr_t001.csv): Nos. 2 - 9 daily, mixed 31 / 32 Mount Hope - Diablo daily except Sunday; local (Eastern) time, shown three hours earlier. Track (traces/panama/panrr.geojson, from Brendan's Panama_Railway.kmz, private repo traces/panama/): OpenStreetMap without the industrial branches; Brendan's 1948 pieces: the old main line near Gatun (the modern stretch it bypasses cut out), the old right of way into the Panama City station, and his piece into the 1909 Colon passenger station. 47.4 mi traced, 47.6 printed; intermediate stations by printed mileage. Colour steel blue #3B6E8F / dark #8FB8D4 (Claude's pick); view "Panama" (Eastern clock); sources page.

## Version 289 (1 Dec 2026)

- The Panama Line (Panama Railroad Steamship Co.; Brendan's advertisement, 1 Dec 2026): "4 1/2 day service from New York every Wednesday for Colon, Panama City, Cristobal, Balboa ... Steamships Ancon, Cristobal, Panama." lo_build.py line panl: New York (Panama Line pier, approximate) - Cristobal (pier, approximate, beside the Panama Railroad's Colon station), the course out of New York harbour by the lanes and then by hand (Cape Hatteras offing, east of the Bahamas, Windward Passage; checked against the basemap water). Sailings Wednesday June 30 (at Cristobal Monday July 5) and July 7, New York 4 p.m. daylight time and 108 hours (estimated); the ships unnamed (rotation not known); northbound not drawn (not advertised). Livery steel blue like the railway. lo_build's GTFS block now finds its lines by key (adding a line had shifted the Blue Peter entry by one).

## Version 290 (1 Dec 2026)

- The Pacific Electric (Brendan, 1 Dec 2026), new step pe_build.py: 14 lines simulated from the Official Guide's PE page (Los Angeles departures only, California Daylight Saving time, shown an hour earlier). timetables_pe/pe_gen.py transcribes the rail lines' departure lists as printed (with "every N minutes until" expanded) and writes the timetables, ESTIMATING running times (per line, by distance), all return trips (10 minutes after arrival), "frequent service" (every 15 min; Sundays 20), and the Union Station lines' start at Main Street Station (8 min before the printed passing time). Track (pe_lines.py, its own Lambert projection): the Wikipedia lines (traces/pe/pe_wiki.geojson, from Brendan's GeoPackage) preferred, the Mississippi Rails KMZ (traces/pe/pe_msr.geojson) supplementary at a small cost; stations at the KMZ's station points or town points. Left out: the Pasadena - Oak Knoll Line (no track for it), the motor coach lines. Colour PE red #B22234 (dark #E8707A), interurban class; view "Los Angeles"; sources page. 1,865 trips.

## Version 291 (2 Dec 2026)

- The Union Pacific east of Washington (Brendan, 2 Dec 2026: "You can start building"), new step up_build.py (up_lines.py: its own Lambert conic, 37 and 45 N, 108 W): 70 lines, 241 trains,
  from the Official Guide, May 1948, pages 832 - 851 (Tables 1 - 92 of February - April 1948; timetables_up/*.csv), with the Saratoga & Encampment Valley (May 5, 1942) and the
  Laramie, North Park & Western (July 1, 1940), UP subsidiaries drawn as UP with their own labels. Omaha and Kansas City - Cheyenne - Ogden - Salt Lake City, Salt Lake City - Los Angeles
  (Table 3 printed in two halves meeting at Leith: one line each way), Granger - Pocatello - Pendleton (Table 5's trains join the Oregon line built in October at Pendleton),
  Denver, Julesburg, the Nebraska, Kansas, Colorado, Utah, Idaho, Montana and eastern Oregon branches, Colfax - Moscow and Tekoa - Wallace.
- Track: Mississippi Rails' Union_Pacific.kmz (private repo traces/msrails/; tools/up_import.py -> traces/up/up_mw.geojson): left out the pieces abandoned or removed before 1948,
  "old route" / "Old Line" / "abandoned" pieces, the Garfield and Echo old alignments, Hinkle - Cold Springs (1951), and the Colorado Central folder (Colorado & Southern from 1898);
  kept Boelus - Pleasanton ("abandoned 1947", still in the February 1948 table) and Deweyville - Logan (only Dewey - Mendon went, 1890). The LA&SL over the Santa Fe (Daggett -
  San Bernardino - Riverside) is drawn in UP colours for now. Short links (traces/up/up_links.geojson): Ogden (1.6 km), Salt Lake City (370 m), the Los Angeles Union Passenger
  Terminal approach (0.7 km, not in the KMZ), the Loup City branch at St. Paul (230 m); Kansas City Union Station from the Kansas Pacific (dashed estimate, 2.3 km).
- Stations (Brendan, 2 Dec 2026): Los Angeles Union Station (34.05515, -118.23525), Ogden Union Station (41.220833, -111.979722; Ogden Union Railway & Depot Co., UP and SP),
  Denver Union Station (39 45 12.88 N, 105 00 02.24 W; Denver Union Terminal Railway); Omaha and Kansas City union stations shared with the Milwaukee Road; Spokane, Pendleton,
  Portland, Colfax, Tekoa shared with the October lines. Salt Lake City: the UP depot tracks at South Temple (Claude's estimate). Wells, Nev.: the KMZ piece end.
- Not built here: Ogden - Oakland - San Francisco over the SP (Tables 1e, 2b: waiting for the SP track, Brendan 2 Dec 2026); Tables 1f / 2a (condensed; Table 3 has the trains);
  the Washington and Camas Prairie tables built in October (5g - 5l, 56, 58, 60, 61, 62, 65; 74 Fort Lewis waits for wa_build).
- Straight estimates left: St. Joseph, Mo. (1.6 mi from the end of the KMZ track at Elwood, Kan., to the town point); Table 37 Ucon - St. Anthony by Menan (29 mi straight, 21 printed:
  the reading of a cramped table is in doubt).
- Table 1, No. 111 at Grand Island: printed arr. 2.45, lve. 2.40 a.m.; entered 2.40 both (check_gtfs). Table 1 Denver - Cheyenne rows (up_t001c): miles from Table 6.
- Page: view "The Union Pacific" (Mountain time); state tags Nebr., Kan., Colo., Wyo., Nev., Calif., Ariz. hidden. Station names: the three union stations named and owned 'Union'.
- B&A: the B&O track into Camden Station drawn electrified (electrified.py; Brendan, 1 Dec 2026: "in the next refresh").

## Version 292 (2 Dec 2026)

- Portland: the station all the Portland trains share (PORTLAND_UNION_STATION) is named Union Station, Portland, owned 'Union': the Portland Terminal Railroad, a joint
  terminal company (Brendan, 2 Dec 2026); it was labelled "Portland (SP&S)" (station_names.py NAMED, OWNER_FIX, OWNER_DESC). No change to position or track.

## Version 293 (2 Dec 2026)

- UP No. 105 (City of Portland) stood 24 hours at Huntington, Ore. (Brendan's screenshot, 2 Dec 2026: two No. 105s on the line). Table 5 prints arr. 12.20 a.m. Mountain time,
  lve. 11.30 p.m. Pacific time; ab_lines.trips_of counted the departure a day after the arrival. Fixed in up_lines.py (a wrapper: a stand or run of more than 20 hours on a UP
  line is taken back a day, with every later time); ab_lines.py itself is unchanged so the other steps are not re-run. Checked: no other train on the map has such a stand.
  Now arr. 11.20 p.m., lve. 11.30 p.m. Pacific.

## Version 294 (2 Dec 2026)

- The UP's San Francisco trains over the Southern Pacific, Ogden - Reno - Truckee - Sacramento - Oakland Pier (Tables 1e and 2b: Nos. 101 / 102 City of San Francisco, 27 / 28
  San Francisco Overland, 23 / 24 Gold Coast), joined to the UP pieces at Ogden. Brendan (2 Dec 2026): the Central Pacific line is good enough for now; the Harriman second
  line in the Sierra (used by eastbound trains) to be modelled later. Track: tools/sp_import.py -> traces/sp/sp_overland.geojson (Mississippi Rails Southern_Pacific.kmz, Utah west
  of Ogden, Nevada and northern California; the Lucin Cutoff is in it) and Brendan's Martinez - Benicia bridge (traces/sp/benicia_bridge.geojson). 773 mi traced, 781 / 778 printed
  to Oakland Pier. Oakland Pier at Brendan's point; its times ESTIMATED, 25 minutes from the printed San Francisco times (the ferry, not drawn yet). Stations Reno, Truckee,
  Sacramento, Oakland Pier get SP_ ids (for the SP lines to come).
- Southern Pacific track colour: Black Widow charcoal (Brendan, 2 Dec 2026), #2C2D31 (dark theme #B4B8BF; Claude's shades); owner 'sp', legend "Southern Pacific".
- Los Angeles Union Station: the UP access is Brendan's trace (traces/up/la_union_access.geojson), replacing Claude's 0.7 km link.
- Filed, not used yet: Brendan's C&NW Council Bluffs connector (traces/cnw/council_bluffs_connector.geojson), for the C&NW Chicago - Omaha trains.

## Version 295 (2 Dec 2026)

- The UP through trains run on to Chicago over the Chicago & North Western (Brendan, 2 Dec 2026: "let's extend the Chicago to coast trains to Chicago"): Tables 1 and 2's
  C&NW rows (timetables_up/up_t001x_cnw.csv, up_t002x_cnw.csv): westbound 105, 103, 101, 27, 21, 23, 1, 13, 111; eastbound 24, 22, 28, 14, 104, 102, 2, 106, 112. Only Chicago,
  Council Bluffs and Omaha are printed: the trains cross Iowa without stops on the map. Joined to the UP pieces at Omaha (one train Chicago - the coast). Chicago: the North
  Western Terminal (CP_CHICAGO, shared with the Soo / CP trains); Council Bluffs: the C&NW station (CNW_COUNCIL_BLUFFS_IA, apart from the Milwaukee's). Track: tools/cnw_import.py
  -> traces/cnw/cnw_overland.geojson (Mississippi Rails Chicago__Northwestern.kmz, northern Illinois and Iowa) with Brendan's Council Bluffs connector; 483.9 mi traced, 488 printed.
  Not entered: the C&NW Omaha - St. Paul - Minneapolis rows and the Wabash St. Louis rows.

## Version 296 (2 Dec 2026)

- City of Portland (Nos. 105 / 106) ran only to / from Glenn's Ferry, Idaho (Brendan's report, 2 Dec 2026): Table 5 prints "*" without a time at Mountain Home, where the two
  halves of the table meet, so the pieces did not join. A passing time is ESTIMATED there (~9.40 p.m. / ~6.25 a.m.; up_t005a / b / e / f): one train Chicago - Portland again.
  No. 17 Portland Rose: its Granger call is left out of Table 1 (up_t001b) so it joins Table 5's No. 17 at Green River (Laramie - Portland one train).
- Camas Prairie duplicates (Brendan, 2 Dec 2026): Nos. 74 / 73 of UP Tables 56 / 62 (line cprr, built in October to Wilma) and M74 / M73 of CPRR Table 49 (cpmw049) are
  one train between Riparia and Lewiston. track_fixes.cut_trips (at assembly, before real_ends) cuts the cprr trips at Riparia, in the page and the feed; they join the Table 49
  train there by number (Ayer - Lewiston one train).

## Version 297 (2 Dec 2026)

- Salt Lake City: Brendan's UP station approach (traces/up/slc_approach.geojson) and the UP station at his point (40 46 9.73 N, 111 54 12.84 W); Claude's 370 m link removed.
- Butte: the UP trains (Table 29) run from Silver Bow into the NP station, Union Depot (Brendan, 2 Dec 2026), on NP track (4.8 mi traced, 7.0 printed: forced).
- Wells, Nev.: the UP Wells Branch trains (Table 42) end at the Southern Pacific depot, Brendan's point (41 6 43.72 N, 114 57 47.76 W); the Central Pacific trace there is off
  (Brendan will correct it). Station id SP_WELLS_NV, owner SP.

## Version 298 (2 Dec 2026)

- Southern Pacific Overland Route, partial build-out (Brendan, 2 Dec 2026): SP Table 15, Ogden - Reno - Sacramento - Oakland Pier, every station (Official Guide, May 1948,
  page 873; March 1948; timetables_sp/sp_t015a / b.csv, scans in the private repo, scans/og1948_sp/). Westbound 27, 21, 23, 25 ("31-25", to Sacramento), 101; eastbound 28, 102,
  24, 22, 26 ("26-32"). Replaces the condensed UP Tables 1e / 2b rows. Time zones as printed: Mountain at Ogden, Pacific Standard to Fernley, California Daylight Saving from Sparks
  west (tz D, shown an hour earlier). Signs c, v, z, dot, double dagger entered as flag stops where timed. West / East Applegate entered as one station. 777.5 mi traced, 782 printed.
- SP is its own railway on the page: kind SP (badge "SP", Black Widow charcoal), agency SP (Southern Pacific Company), station ids SP_ (Ogden: the Union Station). The UP and SP
  pieces join at Ogden as one train (real_ends JOINT: Union Pacific with Southern Pacific), e.g. the City of San Francisco Chicago - Oakland Pier.
- Not built: the Oakland Pier - San Francisco (Market Street) ferry: a ferry boat, not a train ferry (Brendan, 2 Dec 2026); its times are in the trip notes.

## Version 299 (2 Dec 2026)

- Davis, Calif.: on the main line beside the SP depot (today's Amtrak station), by the Woodland branch junction (Brendan, 2 Dec 2026); the town point had put it on the Woodland branch,
  so the trains ran up the wye and back.

## Version 300 (2 Dec 2026)

- UP No. 104 showed 248 m.p.h. between Las Vegas and Caliente (Brendan, 2 Dec 2026). Not a time-zone error: the times are right (Las Vegas lve. 11.55 p.m., Caliente 2.35 a.m.,
  both Pacific), but the two halves of Table 3 eastbound (up_t003d, up_t003b) had their miles on different scales, and the panel's speed reads the printed miles. Both files now count
  miles from Los Angeles. The page also falls back to the traced track when two stations' printed miles disagree with it by more than half (segSpeed), which fixes the same fault on
  older lines (Kettle Valley at Odlum and Nelson, CN Table 209 Munson, CP Table 92 Wetaskiwin, CP Table 143w, UP Umatilla - Wallula).

## Version 301 (2 Dec 2026)

- "Lines only" button (Brendan, 2 Dec 2026), beside Hide boxes: hides trains, boats, stations and the boxes; the track, steamer lanes, water and borders stay, with city names only
  (no markers; one label per city at the mean of its stations). Cities ranked by the trains that really start or end there in the week (through trains joined; interurbans and
  B.C. Electric cars not counted; steamers counted), each line counting at most 14 a week at a city (so half-hourly ferries and suburban lines do not dominate), plus 10 for each
  railway past the first; drawn busiest first wherever a name fits. Pressing "Trains" brings everything back (and the boxes as they were). Station and train taps are off meanwhile.

## Version 302 (2 Dec 2026)

- The UP trains north of Ogden take the UP line, not the old Central Pacific Promontory line (abandoned 1942; Brendan, 2 Dec 2026): tools/sp_import.py leaves out the
  Promontory - Union Jct. - Ogden pieces and cuts the Sacramento - Promontory placemark east of Lucin. The SP trains keep the Lucin Cutoff (775.7 mi traced, 782 printed).
- Filed (not used yet): Brendan's NTAD export of the Overland Route and the Bayshore Cutoff (private repo traces/msrails/SP_Exports_NTAD.geojson; includes ex-WP paired track),
  and his Summit Tunnel No. 1 line (traces/sp/summit_tunnel_1.geojson; private TunnelNo1.gpkg), for the directional running.

## Version 303 (2 Dec 2026)

- Southern Pacific directional running (Brendan, 2 Dec 2026). The SP Table 15 lines now have their own track each way (up_lines.py: graphs sk:spw and sk:spe; the
  eastbound line is rail spme). Roseville - Lucin is NTAD (tools/sp_ntad_import.py -> traces/sp/sp_ntad.geojson, from Brendan's export) in place of Mississippi Rails' 1869
  Central Pacific line. Weso - Alazon (paired track since the 1920s): westbound on the former SP (NTAD ELKO / SHAFTER TRACK 1), eastbound on the former Western Pacific
  (TRACK 2), drawn in WP orange (#EE7F2D; dark #FFA25C; new owner 'wp'). Over Donner: eastbound on the 1925 line (NTAD), westbound through Summit Tunnel No. 1 (Brendan's
  trace). Eastbound trains stop at the WP depots (ids WP_..._NV; Golconda, Battle Mountain, Beowawe, Palisade, Elko, Halleck, Deeth): the WP track nearest the SP station.
  Across Great Salt Lake: Brendan's 1904 Lucin Cutoff trestle trace in place of the 1959 causeway. Reno: a dashed 1.5 km estimate over a gap in the NTAD export
  (traces/sp/sp_links.geojson). Station points: Golconda (the U.S. Cities point is 13 km off), Norden (at the summit junction), Alazon (east end of the paired track)
  by hand; Deeth by mileage. SP station ids at hand-placed points are SP_ ids now (Davis, Golconda, Norden). Westbound 777.6 mi traced, eastbound 772.3, printed 782.

## Version 304 (2 Dec 2026)

- Reno: the 1.5 km gap in the NTAD export east of the depot drawn as track, not dashed (Brendan: the line is straight there).
- Carlin: eastbound trains on Brendan's Western Pacific trace through the town (traces/sp/wp_carlin.geojson; the WP was built on the old Central Pacific earthworks), in place of
  NTAD's TRACK 2 there; NTAD's other Carlin tracks westbound only. Eastbound trains stop at a Carlin (WP) station.
- Elko (consolidated after 1948, Brendan): NTAD's tracks through the town cut out; westbound on Brendan's SP trace (traces/sp/sp_elko.geojson), eastbound on Mississippi Rails'
  "WP Elko original line" (traces/sp/wp_elko.geojson, from the private Western_Pacific_Tracks.kml).
- To do (Brendan, future): the rest of the Harriman line in the Sierra beyond Summit Tunnel No. 1.

## Version 305 (2 Dec 2026)

- The Western Pacific (Brendan, 2 Dec 2026; Official Guide, May 1948, table of July 6, 1947; timetables_wp/): Nos. 39 / 40 Exposition Flyer, Oakland Pier - Salt Lake City, Nos. 1 / 2
  Feather River Express, Oakland Pier - Portola, and the Loyalton Branch (Mon., Wed., Fri.). Built in up_build (keys wpmwe, wpmww, wpmwloy; rails wpme / wpmw; kind WP, badge "WP",
  WP orange). The trains start and end at the SP's Oakland Pier (Brendan: in 1948 the WP used it, with the SP ferry; San Francisco times in the notes), joined to the WP main line
  in West Oakland over the SP mole line and a 283 m dashed estimate (traces/wp/wp_links.geojson).
- Track: tools/wp_import.py -> traces/wp/wp_main.geojson from Mississippi Rails' Western_Pacific_Tracks.kml: the 1948 main line (the Feather River line abandoned for the
  Oroville dam in 1963, the original line at Tunnel 15, the 1923 reroute near Salt Lake City; not the later relocations), and the Loyalton Branch. Weso - Alazon on the
  paired track as the SP lines: eastbound on the former WP (NTAD TRACK 2, Carlin and Elko traces), westbound on the SP, where the Guide prints SP station names for the
  westbound trains (Comus, Valmy, Battle Mountain, Argenta, Shoshone; Elko at the SP depot).
- Stations: ids WP_...; Oakland (3rd & Washington) and Salt Lake City (Rio Grande depot) at Claude's approximate points; the rest by town points or printed mileage.
  921.6 mi traced eastbound, 926.5 westbound, 924 printed.
- Colour guide rerun (tools/legend.py): Western Pacific listed.

## Version 306 (3 Dec 2026)

- Sacramento (Brendan, 3 Dec 2026): the SP station at his point (38 35 3.42 N, 121 30 1.88 W) on his station track (traces/sp/sp_sacramento.geojson, replacing the Mississippi
  Rails points there); the WP station at his point (38 34 34.59 N, 121 28 50.36 W).
- Oakland: Oakland Pier station at his point (37 48 31.76 N, 122 19 49.43 W) on his pier track (traces/sp/oakland_pier.geojson); the WP station at his point (37 47 50.06 N,
  122 16 38.23 W); his WP Oakland - Oakland Pier connecting track (traces/wp/wp_oakland_pier_connection.geojson) with a 0.2 km solid tie to the SP mole line, in place of
  V305's dashed estimate; his SP access to the pier from the north (traces/sp/oakland_pier_north.geojson) added to the SP track (not used by the Table 15 trains, which stop at
  16th Street: question in TODO.md). Oakland Pier named with Oakland's stations (city Oakland zoomed out).
- Logged for later: SP Oakland station and AT&SF Oakland station points; Oakland Pier to be a joint rail - ferry station.

## Version 307 (3 Dec 2026)

- Oakland Pier (Brendan: trains should run smoothly from 16th Street): the SP trains already took his north access track after 16th Street, but stepped 25 m across onto the
  Mississippi Rails track at its end. A straight piece now carries the north track on to the start of his pier track (traces/sp/oakland_pier_link.geojson, beside the Mississippi
  Rails track, which is cut out west of -122.3103). The WP trains join it at its east end from the mole line.

## Version 308 (3 Dec 2026)

- The Southern Pacific system beyond the Overland Route (Brendan, 3 Dec 2026: "do start building"): new step sp_build.py (sp_lines.py), 58 lines from timetables_sp/ (Official
  Guide, May 1948, pages 866 - 897): the Sunset Route New Orleans - Houston - San Antonio - El Paso - Tucson - Los Angeles (by Lordsburg; Phoenix and Gila lines), the Golden State
  Route Tucumcari - El Paso, the Imperial (by Mexicali), the SD&AE San Diego - Tijuana - El Centro - Yuma, the Coast Line, the San Joaquin Valley Line, the Shasta Route (Cascade
  and Siskiyou lines), Bay Area locals (Table 135, the Newark line, Los Gatos), Reno - Mina, Hazen - Fallon, Eugene - Coos Bay, Timber - Tillamook, Houston - Dallas / Fort Worth,
  Houston - Galveston, San Antonio - Houston via Yoakum, Gonzales - Harwood, Spofford - Eagle Pass, Globe - Bowie, Tucson - Nogales, the Northwestern Pacific.
- Track: tools/sp_system_import.py -> traces/sp/sp_system.geojson (the whole Mississippi Rails SP KMZ, 1948 lines), the Overland pieces, and Brendan's pieces: Dallas spur, MKT
  Waxahachie - Dallas, the IC approach to New Orleans Union Station, NOPB (Huey P. Long Bridge; traces/sp/nopb.geojson from his KML), the NTAD Salton Sea reroute.
- Stations: Houston Grand Central Station, Dallas Union Terminal, New Orleans Union Station at Brendan's points; Fresno, Los Gatos, Lordsburg, San Francisco (Third Street)
  approximate (Claude); others by KMZ piece ends, U.S. Cities points snapped to the track, or printed mileage. Shared: Los Angeles Union Passenger Terminal, Portland Union Station,
  Oakland Pier, Sacramento, Davis and the Overland stations.
- Held for want of track: Tables 37, 39, 45, 53, 64, 68, 69, 73, 74, 77, 87, 91, 93, the Douglas line, the Imperial Valley mixed trains (TODO.md). Dashed estimates where the KMZ
  has gaps (Tucson - Mescal, Houston - Crosby, Los Angeles - Alhambra, Newark - San Jose, and others: TODO.md).
- Page: state tags La., Tex., N. Mex., Mex. hidden. Superseded transcriptions removed (the condensed Coast and San Joaquin rows of pages 867 / 868).
- Readings to check: pipeline/SP_CHECKS.md (by page and table).

## Version 309 (3 Dec 2026)
- New Orleans: the final approach to Union Station drawn in Illinois Central colours; Union Station shown as an Illinois Central station (Brendan).
- Fort Worth: Union Station (Santa Fe and SP jointly; Rock Island and Frisco tenants) at Brendan's point; Tables 62 and 75 now share it. The final approach over Santa Fe
  track (Brendan's trace, traces/sp/fort_worth_atsf_approach.geojson) is drawn in a new Santa Fe colour, Santa Fe blue (#1f4e9c; Brendan chose blue over warbonnet red,
  which is too close to the Pacific Electric).

## Version 310 (3 Dec 2026)
SP system fixes from Brendan's review:
- Stations on spurs (Brendan: town points had snapped to sidings and branch stubs, so trains ran out and back and threw off the mileage-placed stations): tools/sp_spur_fix.py
  finds every station where a line doubles back and moves it to the nearest point of the through line (traces/sp/sp_spur_fix.json, read by sp_lines.place; Claude's
  positions). Fixed: Lafayette, Beaumont, Hazen, Canby, Salem, Albany, Springfield, Tehama, Weed, Roseville, El Centro, Ventura, Palmdale, Galt, Santa Clara, Castroville,
  Cuero, Niland. Re-run until it finds none (it finds none now).
- San Jose at Brendan's point on the downtown bypass, with his bypass and station-track traces (traces/sp/san_jose_bypass.geojson).
- San Francisco: SP trains reach Third Street by the Bayshore Cutoff (NTAD, from Brendan's export; traces/sp/bayshore_cutoff_ntad.geojson); the Colma line is cut out (not
  through to San Francisco after 1942, Brendan).
- Salton Sea: the trains take the NTAD reroute; the original line along the shore is cut out (Brendan).
- Monterey branch: Brendan's Castroville connection and the Mississippi Rails Marina - Monterey - Pacific Grove pieces (the import had dropped them as abandoned in 1879,
  though rebuilt in 1880).
- Los Gatos: the South Pacific Coast line Newark - Santa Clara - San Jose - Campbell - Los Gatos (dropped by the import as narrow gauge; standard gauge by 1948) and the Los Altos
  line Monta Vista - Vasona (in the KMZ as the Permanente Quarry spur).
- Mississippi Rails pieces the import had left out only for an undated "abandoned" note, or for "yard" / "spur" in the name, now used at a small penalty
  (traces/sp/sp_system_extra.geojson, 132 pieces): Wallis - Yoakum, Strang - Galveston, Englewood - Houston, Tucson - Vail and others. No straight estimates remain on the SP lines.
- Tracy and Chandler: one station each (were two); points are Claude's (approximate, downtown on the line).
- Named stations show their name at close zoom (Brendan, the general rule): a station printed "City (... Station / Terminal / Depot)" is "Grand Central Station" zoomed in,
  "Houston" zoomed out. This also settles the queued Pacific Electric terminals ("Main Street Station", "Subway Terminal"). Steamer landings are not changed (still queued).

## Version 311 (3 Dec 2026)
- Oakland: the SP Oakland - San Jose trains no longer run through Alameda (Brendan: not on the main line in 1948; the Alameda pieces are cut out in sp_lines.CUTS). Fruitvale at
  Brendan's point (approximate), Santa Clara at his point. The track from the main line to the Newark line (not through Alameda) is not in the trace: Fruitvale - Newark is a
  dashed estimate until it comes.
- Held SP lines released, now on track with the extra Mississippi Rails pieces: Tables 53 (San Antonio - Brownsville, Houston - Corpus Christi), 64, 68, 69, 91 (Tombstone,
  Fort Huachuca), the Douglas line (El Paso - Douglas - Tucson, both ways) and Nos. 357 / 358 (Calexico - Niland). The Golden State (Nos. 3 / 4) now runs through Tucumcari -
  El Paso - Douglas - Tucson - Phoenix - Los Angeles as one train (it began at Tucson while the Douglas line was held). Still held: Tables 37, 39, 45, 73, 74, 77, 87, 91c, 93.
- Table 69 re-read from the scan: the first transcription had shifted rows, wrong miles and the wrong half of the day (No. 65 3.35 - 6.30 a.m., No. 66 9.00 - 11.50 p.m.).
  Reagan by printed mileage (its town point is off the line).
- McAllen: the Table 53 trains run Edinburg - McAllen - Edinburg as printed (a real out-and-back, kept). Dashed: Edinburg - La Blanca (7.7 mi), Marlin - Waco (22.6 mi).

## Version 312 (3 Dec 2026)
- The Sun-Tan Special (Brendan): San Francisco (Third Street) 8.17 a.m. - Burlingame - Palo Alto - San Jose - Watsonville Jct. - Capitola - Santa Cruz Casino - Santa Cruz
  11.40 a.m.; back 5.20 - 8.50 p.m. From the SP handbill (1949 season; via Santa Cruz Trains, Derek R. Whaley), run Sundays and Mondays in the model (Brendan). Santa Cruz at the
  end of the Mississippi Rails line and the Casino by mileage (Claude, approximate). timetables_sp/sp_t106s_suntan.csv. Table 106's Watsonville Jct. - Santa Cruz service is
  buses (not entered).
- Watsonville Junction moved off a spur (onto the main line).
- Oakland: the Alameda track also cut out of the Overland pieces; the Newark - Centerville branch added (dropped as narrow gauge by the import), joined to the Fremont -
  Centerville piece. Fruitvale - Newark still dashed: the Niles way is 25.7 mi against 21 printed; the link Brendan has seen is wanted.

## Version 313 (3 Dec 2026)
- The Southern Pacific of Mexico (Official Guide, May 1948, page 896): Nogales - Hermosillo - Empalme - Mazatlan - Tepic - Guadalajara (Nos. 9 / 10), Nogales - Del Rio - Cananea,
  Cananea - Del Rio - Naco, the Corral - La Dura mixed (Tonichi branch) and Quila - Eldorado. Track: MexList, by Lowell G. McManus (tools/spm_import.py -> traces/spm/: the
  existing main lines, pieces abandoned in 1948 or later or undated, the relocated older alignments the 1948 trains used, the Tonichi branch). Stations: MexList station
  buildings (Cananea, Magdalena, San Blas, Guamuchil, Tepic, Compostela, Acaponeta, Ixtlan, Naco), town centres (geonamescache) snapped to the line within 6 km, Claude's
  points for Corral, La Dura, Quila, Eldorado, Del Rio, Empalme de Orendain; the rest by printed mileage. Dashed: Empalme de Orendain - Guadalajara (no track on file; Guadalajara
  at the city centre) and Quila - Eldorado (MexList's placeholder for the Oso branch). Mountain time to Orendain, Central at Guadalajara, as printed.
- Oakland - Newark (Brendan: not by Niles): Fruitvale - the Fruitvale - Alameda cutoff - Lincoln Jct. - the bay-shore line through Alvarado to Newark (21.2 mi against 21
  printed); a 0.75 km join at Lincoln Jct. is Claude's (the junction piece is not in the Mississippi Rails file). Newark on the line.

## Version 314 (3 Dec 2026)
- SP Table 110, the Peninsula commute (Official Guide, May 1948, page 887; April 1948): 26 trains each way San Francisco (Third Street) - San Jose, every station
  (timetables_sp/sp_t110a.csv south, sp_t110b.csv north; transcribed by Claude from Brendan's images). Conditional stops (Saturday only, Sunday only, flag on Sundays and
  holidays and the like) entered as flag stops; "y" trains (Sundays and holidays) run Sundays; "will not run holidays" ignored. Not entered: the "Additional Trains" footnote
  (end times only: San Francisco - San Jose / California Avenue and back) and the Palo Alto Transit motor coach.

## Version 315 (3 Dec 2026)
- SP de Mexico: the Empalme - Guaymas shuttle printed with Nos. 9 / 10 (Empalme 1.30 - Guaymas 1.50 a.m.; Guaymas 11.30 - Empalme 11.50 p.m.), on the MexList track
  (6.5 mi; miles not printed). Brendan's rule: printed additional trains are entered. The other SP / WP "not entered" notes are stops with no times, buses, or other
  railways' connecting trains; the Table 110 footnote waits for Brendan's SP public timetable.

## Version 316 (3 Dec 2026)
- Oakland - Newark: the trains leave the main line at San Leandro for the bay-shore line on Brendan's link (traces/sp/san_leandro_link.geojson); Fruitvale - Newark 21.0 mi,
  as printed. Alameda's east tip cut out again; Claude's Lincoln Jct. join (V313) removed.

## Version 317 (3 Dec 2026)
- Train names from SP public timetables, 1948 (Brendan): Nos. 69 / 70 the Coaster, 77 / 78 the Del Monte; San Francisco - Sacramento: 224 and 223 the Senator, 248 / 247 the
  El Dorado, 229 and 243 the Governor, 245 and 241 the Sierra (14 Beaver, 57 / 58 Owl already so named).
- The West Coast northbound runs through: No. 59 Los Angeles - Sacramento (named West Coast) joined to No. 16 at Sacramento (real_ends.NUM_JOINS).

## Version 318 (3 Dec 2026)
- Oakland: SP trains no longer run on Western Pacific track (the WP lines were among the map pieces added near Oakland Pier; left out of the SP graph now).
- Sun-Tan Special note: "Sundays and holiday Mondays" (Brendan); still run Sundays and Mondays.
- SP de Mexico: Nos. 9 / 10 named El Costeño (SP public timetable, 1948); Cananea - Del Rio is 9 mi (the 14 first entered was kilometres; the forcing of that stretch removed).
- Source filed (Brendan, 3 Dec 2026): the SP public timetable of 1948, https://streamlinermemories.info/SP/SP48-1TT.pdf (it also carries the schedules of several small
  Mexican railways): differences from the Official Guide listed in TODO.md for a later pass.

## Version 319 (3 Dec 2026)
- The Peninsula commute re-entered from the SP public timetable, 1948 (Tables 164 / 165; Brendan's images): every station (23rd St., Newcomb Ave., Paul Ave., Visitacion,
  Butler Road, Castro and College Park added) and every train, including those the Official Guide gives only as end times (Nos. 162, 161, 166, 168, 170, 128, 132, 136
  south; 163, 123, 129, 125, 167, 171 north): 34 trains south, 32 north. Times agree with the Guide's Table 110 where both print them.
- Source: SP public timetable 1948 (https://streamlinermemories.info/SP/SP48-1TT.pdf), images in the private repo scans/sp_public_1948/.

## Version 320 (3 Dec 2026)
- Six held SP tables built on track: 37 (New Iberia - Salt Mine), 45 (Lake Charles - De Ridder), 73 (Houston - Shreveport, K.C.S. depot), 74 (Houston - Austin), 87 (Lordsburg -
  Clifton), 91c (Benson - Patagonia). The import's second set now also takes pieces built as 3-ft gauge and widened later (Shreveport, Clifton); piece-end names come from both
  sets (Clifton); a town point up to 4.5 km off the track snaps to it (Patagonia); De Ridder = DeRidder; Austin, Salt Mine and Cypremort at the ends of their Mississippi Rails
  lines (Claude, approximate). Still held: 39 (Baldwin - Cypremort dashed), 77 (Eustace - Crandall dashed, 35.5 mi), 93 (Solano - Tucumcari).

## Version 321 (3 Dec 2026)
- The Southern Pacific of Mexico re-entered from the SP public timetable, 1948 (Brendan: "for Mexico, let's use the public time table"): El Costeño Nos. 9 / 10 with every
  station (Agua Zarca, Llano, Morada, Roseta, Aguirre added; Compostela, not in it, dropped) and its times; Empalme - Guaymas six mixed trains each way daily; Nogales - Cananea -
  Naco and Quila - Eldorado as mixed trains (Nogales 7.47 a.m., back 4.44 p.m.); Corral - La Dura both ways on Wednesdays. Empalme de Orendain: the Central-time departure
  entered in Mountain time.
- Table 39 (Franklin - Baldwin - Cypremort) built: Cypremort at Brendan's USGS place-name point.

## Version 322 (3 Dec 2026)
- The last held SP tables built:
  - Table 77 (Beaumont - Jacksonville - Dallas): the transcription had misread the Frankston - Mabank rows (Eustace mile 225, not 220; La Rue 199; times at Frankston, Poynor, La
    Rue, Eustace, Seagoville); corrected from the scan, it traces on track (294 / 291 mi). Brendan's two Dallas wye tracks added (traces/sp/dallas_wyes.geojson).
  - Table 93 (Dawson - Tucumcari): Brendan's straight link joining the Dawson line to the El Paso - Tucumcari line (traces/sp/tucumcari_link.geojson); Tucumcari Union Station
    (joint SP - Rock Island) at his point.

## Version 323 (3 Dec 2026)
- Waco: Union Station at Brendan's point on the Cotton Belt (destroyed by the 1953 tornado), with the Cotton Belt Corsicana - Waco trace he sent (traces/sp/cotton_belt_waco.geojson,
  Mississippi Rails). Table 69 (Bremond - Marlin - Waco) now on track (44.9 / 44 mi): the dashed Marlin - Waco is gone. (The cause: Perry, Riesel and Harrison had taken their
  points from the previous build's dashed line.)

## Version 324 (4 Dec 2026)
- State tags hidden on the page for the Mexican states (Son., Sin., Nay., Jal.) and South Dakota as the Soo Line prints it ("S.D."; Brendan). Found by listing every station whose
  trailing tag the rule missed: no others ("Niagara Falls, NY" keeps its tag on purpose, to tell it from Niagara Falls, Ont.).

## Version 325 (4 Dec 2026)
- The Southern Pacific ferry, San Francisco (Ferry Building) - Oakland Pier (Brendan: from the times printed with the individual Oakland Pier trains): 15 sailings to San
  Francisco and 16 from it, each the boat printed with an SP, WP or UP train (named in the sailing's note); 20 minutes across as printed; SP times are California Daylight Saving
  (shown an hour earlier), WP / UP times Pacific Standard. One estimated: the 8.30 a.m. boat for the Owl (No. 57: no ferry time printed). Sundays only / daily except Sunday where
  every train it meets runs so. Boats unnamed; course straight past the south end of Yerba Buena Island (Claude). Oakland Pier is one station for the trains and the ferry. New step
  sf_ferry_build.py (after sp_build); livery spf (SP charcoal).

## Version 326 (4 Dec 2026)
- Views (Brendan): a California group in the view menu: California (Sacramento - San Diego), San Francisco Bay, and Los Angeles (moved from under Utah). Pacific time.

## Version 327 (4 Dec 2026)
- San Francisco (Third Street): the SP depot at Third and Townsend at Brendan's point (37 46 42.23 N, 122 23 33.16 W); Claude's earlier point was on the later 4th and King
  station. The Peninsula commute now traces 46.9 mi, as printed.

## Version 328 (4 Dec 2026)
- UP No. 19 (Spokane - Portland) is no longer joined to SP No. 19, the Klamath, at Portland (Brendan): the automatic join of same-numbered pieces had linked them across the two
  railways. UP - SP pieces now join only at Ogden (real_ends._auto_chain).

## Version 329 (4 Dec 2026)
- SP station points from Brendan's KMZ (traces/sp/sp_station_points_brendan_20261204.kmz): Gilroy, Salinas, Del Monte, Monterey, Pacific Grove (all within 60 m of the track).
  The Del Monte (Table 885d) traces 124.3 mi against 124 printed; Monterey - Pacific Grove forced onto the track (2.3 mi between his points; the Guide prints whole miles 123 / 124).

## Version 330 (4 Dec 2026)
- Inter-California Railway (SP subsidiary; Brendan's Official Guide image, March 1948): the Yuma - Calexico rows of the Imperial (Nos. 39 / 40) and the SD&AE trains (Nos. 362 /
  363) now have every station: Araz Junction, Cantu (Calif.), Algodones, Paredones, Hechicera, Cocopah, Packard, Mexicali (all by printed mileage). Its own mixed trains added:
  No. 358 Mexicali 9.25 a.m. - Algodones 12.01 p.m., No. 357 Algodones 1.25 - Mexicali 4.00 p.m., daily (timetables_sp/sp_tic01.csv, labelled Inter-California).
- The Condon, Kinzua & Southern Railroad (Brendan: an independent short line): the motorcar Condon - Kinzua, 24 mi on the Mississippi Rails trace (24.2 traced). Out 7.00 a.m.
  daily except Sunday; back 5.00 p.m. Saturdays, 5.30 p.m. Monday - Friday. New step cks_build.py; kind CK, pine green #5C7A3A (Claude's pick). Condon and Kinzua at the trace
  ends; the UP Condon branch (the connection) is not on the map yet.

## Version 331 (4 Dec 2026)
- The Condon, Kinzua & Southern motorcar drawn as a motor train (Brendan); its badge reads CK&S.

## Version 332 (4 Dec 2026)
- Four short lines from the Official Guide, May 1948 (Brendan's images; track from Mississippi Rails), new step shortlines_build.py (colours Claude's picks):
  - Valley & Siletz (VS): Independence - Valsetz, Ore., one round trip daily except Sunday.
  - Yreka Western (YW): Yreka - Montague, Calif., two round trips daily, sharing the SP Montague station.
  - Virginia & Truckee (VT): the mixed train Reno - Carson City - Minden, daily except Sunday; the auto-stage columns and the Virginia City table are not entered. Reno shares the SP station.
  - California Western (CA, badge CWR): Fort Bragg - Willits, Nos. 1 / 2 daily and Nos. 3 / 4 summer only (entered as daily with a note); a short piece of NWP track takes it into Willits depot.
- SP Montague moved to the depot at the Yreka Western junction (was 3.7 km south), and Willits (NWP) to the depot (was 6 km north).

## Version 333 (4 Dec 2026)
- Two more short lines in shortlines_build.py (Brendan's Official Guide images and Mississippi Rails track):
  - Quincy Railroad (QU, rose red, Claude's pick): Quincy - Quincy Junction, two round trips daily; Quincy Junction is the WP station; Quincy at the downtown end of the (later abandoned) piece. 4.8 mi traced, 6 printed.
  - Tidewater Southern (a WP subsidiary, no longer an interurban; drawn as WP, labelled Tidewater Southern): mixed Nos. 102 / 101 Ortega - Escalon - Modesto (9th & D St.), daily except Sunday (the WP key, page 777). Ortega and 9th & D at Brendan's points; Escalon's mile (19.4) from the trace. Stockton - Ortega and the other branches freight only.
- The colour guide now lists the six short lines.

## Version 334 (4 Dec 2026)
- Tidewater Southern: Escalon at mile 19.8 as printed (Brendan; was 19.4 from the trace).

## Version 335 (4 Dec 2026)
- Pacific Electric Pasadena - Oak Knoll Line (Brendan's Oak Knoll trace, 4 Dec 2026): Los Angeles - Huntington Drive - Oak Knoll - Pasadena, 13.7 mi, from the Official Guide page's leaving times (Union Station passing times, as the other Union Station lines), simulated as the other PE lines (running time 42 min, returns estimated). Its printed times repeat many of the Pasadena Short Line's: entered as printed.

## Version 336 (4 Dec 2026)
- PE Venice Short Line: Culver City and Palms added, as printed (Brendan). Culver City at the KMZ's Culver City Depot (filed under the Redondo Beach - Del Rey Line, but on the Venice Short Line track: V290 looked for a town point and missed it). Palms: the KMZ's Palms point is the Air Line station, 1.1 km north; the stop is at the nearest point of the Venice Short Line's track, in the part of Palms it passes through (Claude, approximate; a point from Brendan would replace it).

## Version 337 (4 Dec 2026)
- New step us_boats_build.py: five steamer services from the Official Guide, May 1948 (Brendan's images), on the basemap water (lanes by sea.py, cache usb_legs.json). Ports are Claude's approximate points.
  - Norfolk and Washington, D.C. Steamboat Co., steamer District of Columbia, Washington - Alexandria - Old Point Comfort - Norfolk on alternate days. July dates are Claude's reading: Washington on even dates (as June, by continuity), Norfolk on odd dates.
  - Hudson River Day Line, New York (42nd and 125th St. piers) - Albany and - Poughkeepsie, the Sunday Indian Point and Newburgh trips; daylight time printed. Boats unnamed (which of the four makes which run is not printed).
  - Catalina Island Steamship Line, Wilmington - Avalon, daily; hours ESTIMATED (none printed): Wilmington 10.00 a.m., Avalon 4.00 p.m. daylight time.
  - Matson Lines, S.S. Lurline: in from Honolulu (July 3) to San Francisco July 8, out July 9 at 5 p.m. (Brendan), to and from the edge of the map's water; 20 knots (Claude).
  - Isle of Pines Steamship Co., Batabano - Nueva Gerona; the Batabano hour and the crossing ESTIMATED. Nueva Gerona is up the Las Casas river, 3.6 km beyond the water layer (a straight last stretch).
- Liveries: Claude's picks.

## Version 338 (4 Dec 2026)
- Eastern Steamship Lines, S.S. Evangeline (Brendan, the ESL Official Guide page): 8-day cruises New York (Pier 18, N.R.) - Bermuda - Nassau - New York, 4.00 p.m. E.D.T. sailings. In the week: the end of the June 28 cruise (Nassau to New York, Tuesday July 6) and the July 7 sailing (Bermuda Friday 9 - Saturday 10, Nassau Monday 12). Port days and hours estimated (Claude, about 16 knots); course by hand (Bermuda as the Fort Amherst's, the Northeast Providence Channel into Nassau). In us_boats_build.py; ESL colours.

## Version 339 (4 Dec 2026)
- Matson Lurline at Pier 30/32, San Francisco (Brendan's point).

## Version 340 (4 Dec 2026)
- SP Table 53: Edinburg - La Blanca on the 1927 Edinburg - Rogers Lacy line (Mississippi Rails, already on file; Brendan): forced onto the track (printed 13 mi, the track about 8.5); was a dashed straight line. Open: Edinburg is drawn at two points (by mileage on the main line for the first call, the town point on the 1927 line for the second); a depot point would make it one.

## Version 341 (4 Dec 2026)
- SP Los Altos trains Nos. 132, 170 and 129 were drawn twice, once from the Peninsula commute tables and once from Table 107 (Brendan): now one train each, from Table 107 with their Peninsula stops from the commute tables (sp_t107.csv; sp_build EXCL).

## Version 342 (5 Dec 2026)
- SP Table 104: No. 255 has no Santa Clara stop; the 5.20 p.m. there is No. 149's ("Via Redwood City" column), misread into No. 255.

## Version 343 (5 Dec 2026)
- SP Nos. 71 / 72 named the Coast Mail (Brendan). Times rechecked against the page 885 scans: as printed (incl. No. 71 Oceano 1.09 - Pismo 1.10 p.m.).

## Version 344 (5 Dec 2026)
- Key System transbay trains (Brendan): the Bridge Railway lines A (Havenscourt), B (Underhill), C (Oakland Ave.), E (Claremont) and F (Solano & The Alameda), Transbay Terminal - East Bay, weekday, Saturday and Sunday, from the public timetables effective January 25, 1948 in the Western Railway Museum archives (sent by Cambridge Lutece; scans private). New step key_build.py, helper key_lines.py, generator timetables_key/key_gen.py. Each route is two lines (into the terminal from the south side, out round the loop). Times at the timing points as printed; the stops between estimated from the average minutes; stop positions approximate. Daylight time printed, shown an hour earlier.
- Track: Brendan's Bay Bridge railway and terminal loop, A connector and C extension; the Wikipedia 1927 Key System and SP East Bay Electric maps (public extract traces/key/key_1927_wikipedia.geojson): the A over the Dutton Ave. line to Havenscourt, the F over the SP Shattuck line through the Northbrae tunnel (the post-1941 routing as Alexander Rapp explained it).
- New kind KY (Key System), colour #CF3A1C (Claude's pick). Credits: WRM in sources.html, CREDITS.md and every Key train note; Thanks: Alexander Rapp (also the post-1941 routing), the Western Railway Museum, Cambridge Lutece, Interurban Era. CREDITS.md gains a Thanks section.

## Version 345 (5 Dec 2026)
- Key System stops at Brendan's hand-placed points (his key_system_Revised.kmz; traces/key/key_brendan_points.json); the stops he did not move (1st Ave., Auditorium, Oak St., Berryman & Henry) re-spaced by the timetable's minutes between his points. Poplar St.: his pin sat beside 32nd St., out of the printed order (12th & Poplar, between 16th St. and Adeline St.), so it is spaced by minutes instead (to check). His reroutes (B to Underhill, E to Claremont, two short pieces on the E and the F) in traces/key/key_reroutes_brendan.geojson. A and B share one 32nd St. station. Key track densified to 20 m so stops sit on the pins.

## Version 346 (5 Dec 2026)
- Key A Poplar St. (12th & Poplar) at Brendan's point, 37 48 32.37 N, 122 17 21.11 W (his guess, within 100 m).

## Version 347 (5 Dec 2026)
- Sun-Tan Special: the train panel reads "Sundays and Holiday Mondays" (Brendan); DAY_TEXT in the page template, by trip id (the trips still run every Sunday and Monday).

## Version 348 (5 Dec 2026)
- Four U.S. short lines from the Official Guide, May 1948 (Brendan's images and Mississippi Rails KMZs; with these, every railway before the Bangor & Aroostook in the Guide is done except the Cuban ones), added to shortlines_build.py:
  - Tucson, Cornelia & Gila Bend: Ajo - Gila, Ariz., mixed trains Nos. 1 / 2, daily except Sunday (March 1948 table; Mountain time, shown an hour earlier). Gila is the SP station (gid SP_GILA_AZ); the 1.6 km from the junction to the station is drawn as SP track (tools/shortlines_import.py EXTRA). 45.1 mi traced, 43.3 printed.
  - Manistee & Northeastern: main line Manistee (River St.) - Kaleva - Traverse City (Nos. 1 - 4), Northport Branch (Nos. 8 / 9), Cedar City Branch (Nos. 6 / 7, Tuesday, Thursday and Saturday). Eastern Standard time, shown three hours earlier. Freight-only stations (Filer City, Onekama, Rennies) and the Pere Marquette Depot (no train calls) left out. Kaleva - Traverse City is a DASHED straight estimate (32.9 mi straight, 38 printed): the Guide says the Chesapeake & Ohio was used between Kaleva and Traverse City, and the M&NE's own line on file is far longer; a C&O trace is wanted. Manistee - Kaleva 18.1 mi traced, 20 printed.
  - Manchester & Oneida: Manchester - Oneida, Ia., three round trips daily except Sunday (January 18, 1948 table; Central time). Oneida is the Milwaukee Road station (gid MILW_ONEIDA_IA).
  - Stewartstown: New Freedom - Stewartstown, Pa., the mixed train only (the other trips and all of Stewartstown - Fawn Grove are motor buses). Eastern time. 7.1 mi traced, 8 printed.
- New kinds TG, MN, MO, ST; colours Claude's picks (#B8692E copper, #2E6B5E, #A8324F, #4F6D2A). Feed agencies carry their own time zones. ab_lines.TZ_SHIFT gains 'E' (Eastern, -3 h) at run time in shortlines_build.py. New tool tools/shortlines_import.py (KMZ to traces/shortlines/<key>.geojson). KMZs and scans in the private repo.
- Approximate points (Claude): Ajo, Manistee (River St.), Kaleva, Traverse City (the C&O station printed), Cedar City; the other intermediate stations by printed mileage.

## Version 349 (5 Dec 2026)
- Manistee & Northeastern Nos. 1 / 4 run Kaleva - Traverse City over the Chesapeake & Ohio (Mississippi Rails Baldwin - Traverse City trace, sent by Brendan; KML in the private repo, the Kaleva - Traverse City part in traces/shortlines/mne.geojson): 37.1 mi traced, 38 printed; the dashed estimate is gone. Kaleva moved to the C&O / M&NE crossing (approximate).
- New track-only owner 'co', Chesapeake & Ohio, dark blue #1F3F8F (dark theme #8FA8E8; Claude's pick); in the colour guide (tools/legend.py TRACK_ONLY) and station panels (C&O).
- All the short-line traces of Versions 348 - 349 are Mississippi Rails (Tony Howe and David Price), as Brendan confirmed.

## Version 350 (5 - 6 Dec 2026)
- Cuba, first build (Brendan's Official Guide pages 76 - 78, May 1948, and his OSM rail and place-name exports; Brendan: "build if it looks good to build" before going to bed). New step cuba_build.py, timetables in timetables_cuba/.
  - United Railways of Havana (kind UH, colour #8E2B3A, Claude's pick): Northern Line main division Havana - Matanzas - Jovellanos - Santo Domingo - Santa Clara (Nos. 1 - 4, 352 - 355), Western Line Havana - Pinar del Rio - Guane (Nos. 13 - 20), Southern Line Havana - Guines - Union (Nos. 7 - 10, 21, 22; "via Guines Line": the San Felipe rows dropped, the Guines Line traced 31.2 mi against the 45 printed by San Felipe), Sagua - Cifuentes - Esperanza - Santa Clara (389 - 394), Carreno - Rodas - Cienfuegos (21, 22, 113, 114), Cienfuegos - Cruces - Santa Clara (29 / 30).
  - Guantanamo & Western (kind GW, colour #3E7A6E, Claude's pick): San Luis - Guantanamo (Nos. 1 - 10), Guantanamo - Boqueron (U.S. Naval Sta.) (15 - 20); kilometre tables (converted at run time).
  - Track: Brendan's OSM export (rail and abandoned ways; yards and sidings at a higher cost). Stations: the OSM place of the name in each line's box (towns first), today's names for Union (de Reyes), Sagua (la Grande), Consolacion (del Sur), (La) Salud, (Las) Canas, (Paradero de) Mangas; Havana Central Station at Brendan's point; Cienfuegos (station yard) and Carreno points Claude's. Others by printed mileage.
  - Cuban time = U.S. Eastern Standard (75th meridian), shown three hours earlier; feed agencies America/Havana. Views "Cuba" and "Havana, Matanzas and Pinar del Rio" (Eastern clock). ", Cuba" tags hidden like the state tags.
  - Estimated: Havana Central - the Western Line track (3.3 mi dashed: no OSM connection from the station to the line by Luyano).
- Transcribed, NOT built (timetables_cuba/, each file's head says what is unclear): URH Southern Line beyond Union (urh_t002b / c: the Alacranes and Jaguey / Guareiras rows do not read as one line), the Eastern Division block (urh_t004), Nos. 23 / 24 (with 3 / 4 via Santo Domingo), the Batabano and Alquizar footnote services (departures only); the Consolidated Railroads of Cuba pages (crc_p77_raw.csv, crc_p77b_raw.csv: raw positional transcriptions, the column-to-train reading to settle; crc_t_ponupo.csv); Hershey Cuban Railway (hershey_p78_raw.csv; an interurban, Brendan: Hershey chocolate brown); Guantanamo Railroad (departures only).

## Version 351 (6 Dec 2026)
- Hershey Cuban Railway (Brendan: build; an interurban in Hershey chocolate brown, #5C3317, dark theme #C08A5C; kind HC, interurban stations and track): build tables hcr_t001 - t005 from the raw transcription. Main line Casa Blanca - Hershey - Jibacoa - Matanzas (Nos. 1 - 8), Hershey - Jaruco (with 507, 509, 511, 518), Hershey - Caraballo - Bainoa (No. 5 from Bainoa), Jibacoa - Sta. Cruz del Norte, the hourly Cojimar branch (Nos. 400 - 435; the numbers between first and last are Claude's, by twos). Trips printed in a column whose number belongs to a train elsewhere (a * start) are unnumbered, the column named in the note. Additional trains (departures only) entered with times estimated from the table's trains (Brendan's footnote-train rule). No. 2's starred Matanzas arrival read as a stray mark.
  - Not drawn: the Wednesday-only Hershey - Central San Antonio trains (Central San Antonio not located). Casa Blanca - Cojimar is a dashed straight estimate (no branch in the OSM export). Hershey at Claude's point on the main line by the mill town (today Camilo Cienfuegos); Casa Blanca at the west end of the OSM line.
- Guantanamo Railroad (kind GT, #456990, Claude's pick): Guantanamo - Caimanera, three each way, arrivals estimated (40 min for 12.5 mi; departures only printed). Not drawn: Guantanamo - Jamaica - Isabel (Isabel not located).

## Version 352 (6 Dec 2026)
- Cuba: station points from Brendan's Overpass export of Cuban railway stations, current and former (traces/cuba/Cuba_OSM_Stations.geojson, private; 1,184 features). cuba_build.py now looks for the station of that name inside the line's box first (prefixes Estación / Apeadero / Paradero / Terminal and a "Central" suffix ignored; today's names: El Gabriel, San Nicolás de Bari, Aguada de Pasajeros, Zulueta Sur, Mella (Miranda), San Antonio de Río Blanco, El Cristo, Santa Cecilia), then the place names. Hershey's Matanzas is the Matanzas (Versalles) station; the URH's is Matanzas Central.
  - Fixed by it: the Western Line now runs from Havana Central on track (the dashed 3.3 mi is gone); Hershey, Casa Blanca, Cienfuegos and Carreño at OSM stations (Claude's points dropped); most stations once placed by mileage are at their stations.
  - Still by mileage: Mazorra, San Juan, Mendoza (Western Line; the San Juan match is another San Juan), Esperanza (Sagua line; the station does not fit the printed miles), Cruces and Ranchuelo (Cienfuegos - Santa Clara), La Maya, Almeida, Ermita (G&W), El Maquey (Boqueron). Hershey - Jaruco traces 9.2 mi against 7.5 printed. Casa Blanca - Cojimar still dashed.

## Version 353 (6 Dec 2026)
- Hershey trains drawn as interurban cars (Brendan): kind HC added to the page's hard-coded interurban-car list (renderTrain `inter`; V351 had added it only to INTER_KIND). A new interurban kind needs BOTH lists in page_template.html.

## Version 354 (6 Dec 2026)
- United Railways of Havana, more lines (Brendan: build 1 - 3 of Claude's list). Build tables made from the transcriptions, read with the OSM station points:
  - Southern Line through to Cardenas (urh_t002s; replaces the Havana - Union line): Havana - Guines - Union - Navajas - Jovellanos - Cardenas, Nos. 7 - 10, 21, 22. Build miles = printed less 14 from Guines (the printed column is by San Felipe). Alacranes (3 mi south-west of Union, off the line) is a connecting branch: its times not entered.
  - Navajas - Guareiras - Aguada - Carreno - Rodas - Palmira - Cienfuegos (urh_t002m): the Cienfuegos sections of 21 / 22, the Aguada sections of 7 / 8. The printed miles do not fit the ground (Aguada 6 mi past Guareiras; really about 19); build miles adjusted from the times and track. 21 / 22 taken off the Carreno - Cienfuegos line (113 / 114 stay there). No. 22's starred Aguada 8.24 read as the same train.
  - Navajas - Jaguey (Jaguey Grande) sections of 9, 21, 7 / 10, 22, 8 (urh_t002j): DASHED straight (no OSM track found).
  - Nos. 207 / 210 Cardenas - Guareiras (ends only; traced on the shortest track, by Perico).
  - Eastern Division (urh_t004): Cienfuegos - Cruces - Santo Domingo - Sagua - Camajuani - Remedios - Caibarien, Nos. 25 - 28, 3, 4, 23, 115, 116 (29 / 30 stay on the Cienfuegos - Santa Clara line); Camajuani - Placetas sections of 3 / 4 (urh_t004p). Santo Domingo - Sagua DASHED (no OSM track; forcing found a 45 mi detour). Sleeper and through-car links to Nos. 1 / 2 / 3 / 4 left in the notes.
  - Havana - Batabano (urh_t006b, six each way, arrivals estimated at 80 min; route the shortest track, 37.9 mi) and the Havana - Alquizar gas cars (urh_t006a, motor trains, calls and times from Nos. 15 / 14).
- Still placed by mileage: Union and Navajas on the through line (their stations do not fit the traced miles), Aguada, Rodas, Palmira, Camajuani.

## Version 355 (6 Dec 2026)
- Hershey Jaruco trains end at the Hershey's own Jaruco station (OSM station, north of the diamond with the United Railways; Brendan: no wye there, the connecting track probably not used), not at the URH station over the connecting track. Hershey - Jaruco now 8.4 mi traced, 7.5 printed.

## Version 356 (6 Dec 2026)
- Brendan's Cuban gap traces (traces/cuba/brendan_links.geojson, public; fed into the Cuban track graph): the Cojimar branch (Hershey Casa Blanca - Cojimar now on track, 4.1 mi traced; Cojimar at the trace end; the table's 7 km had been entered as miles, fixed), a Navajas - Jaguey piece and two Santo Domingo - Sagua pieces.
- Still dashed, one piece missing each: Torriente - Jaguey Grande (about 11.7 km; the export's old line runs Navajas - Torriente) and the Santo Domingo end of the Sagua line (about 4.2 km, between 22.672 N 80.196 W and Brendan's piece at 22.706 N 80.1755 W). Jaguey now at the OSM track at Jaguey Grande (Claude, approximate; no station mapped), not the town point 6.6 km off the track.

## Version 357 (6 Dec 2026)
- IRCA Ocos branch on Brendan's trace (Google Earth; in traces/irca/irca_links.geojson, src brendan): Ayutla - Ocos 12.7 mi traced, 13.0 printed (was a dashed straight estimate). Ocos at the trace end. San Felipe and San Antonio branches still dashed.

## Version 358 (6 Dec 2026)
- Navajas at its OSM station (node/2834328923) on every line (Brendan): the Havana - Cardenas line had rejected it and placed Navajas by mileage about 4 km east, because Union's station did not fit the traced miles. Union de Reyes, Navajas and Jovellanos are now hand points on that line (OSM stations), routed through them; 107.8 mi traced, 106.0 (adjusted) printed.
- Brendan's Torriente piece filed (brendan_links.geojson): the old line now reaches about 22.568 N 81.203 W; about 7.0 km to the Jaguey Grande track (22.537 N 81.144 W) still missing, so Navajas - Jaguey stays dashed.

## Version 359 (6 Dec 2026)
- Santo Domingo - Sagua on track (Brendan sent OSM ways 997577387, abandoned, and 613951977, disused, missing from his export; filed in brendan_links.geojson): the Eastern Division traces 114.5 mi against 108 printed, no dashed stretch. Only Navajas - Jaguey (about 7 km near Jaguey Grande) is still dashed in Cuba.

## Version 360 (6 Dec 2026)
- Navajas - Jaguey on track (Brendan's Torriente - Jaguey Grande piece): 20.9 mi traced, 22.0 printed. No dashed track left on the Cuban lines built so far. (cuba_build.py also now accepts disused, narrow-gauge and razed OSM ways, for Brendan's fuller re-export: his first export has none.)

## Version 361 (6 Dec 2026)
- Cuba: Brendan's fuller OSM track export (Cuba_Export_2.kml, private; 306 more ways than the first: 268 disused, 14 under construction, 11 narrow gauge, lifecycle-tagged), converted into traces/cuba/Cuba_OSM_Export.geojson. cuba_build.py takes rail, abandoned, disused, narrow gauge, razed, preserved, and ways with abandoned: / disused:railway=rail.
- Only change on the map: Nos. 207 / 210 Cardenas - Guareiras (route not printed) now take the shortest track, 34.1 mi (was 39.3; 45 printed).

## Version 362 (6 Dec 2026)
- Consolidated Railroads of Cuba built from page 77 (April 1948 tables), new agencies CRR (Cuba Railroad, kind KC, purple #6A3D9A) and CNR (Cuba Northern Railways, kind KN, orange-brown #C46A1B); colours are Claude's picks. Build tables timetables_cuba/crc_t001-005.csv and cnr_t001-004.csv (kilometres from Santa Clara); crc_t_ponupo.csv now built too.
  - Cuba Railroad: main line Santa Clara - Camaguey - Alto Cedro - Santiago (Nos. 1 / 2 through; 3, 4, 20, 21 Santa Clara - Camaguey; 5, 6, 107 Camaguey - Santiago); Trinidad / Casilda (18 / 19 through from Santa Clara); Sancti Spiritus / Tunas de Zaza; Bayamo - Manzanillo; Camaguey - Santa Cruz del Sur; Ponupo - La Maya - Santiago.
  - Cuba Northern: Santa Clara - Moron - Woodin - Puerto Tarafa (39, 31, 38 through; 34 / 44 and 32 / 48 each joined as one train); 33, 47; Moron - Ciego de Avila - Jucaro (both pages; 44 kept as printed on the Cuba Railroad page); Woodin - Florida; Moron - San Fernando (Sat and Sun).
  - Reading: the * (daily) is printed at the first time of every block, so it does not start a train; a column keeps its train until a new number is printed; branch-block trips in a main-line train's column without their own number are entered as unnumbered connections. A.M. read for Nos. 166 and 83 (not printed) and for No. 39 beyond Moron.
  - Places: Woodin at the Florida-branch junction at Esmeralda (OSM track); Puerto Tarafa at the OSM place Tarafa (Nuevitas); La Maya and Ponupo hand points. Santa Clara is one station for URH, Cuba RR and Cuba Northern; San Luis shared with the G&W; Ciego de Avila and Florida shared by the two Consolidated companies.
  - Dashed: Ponupo - Cristo (9.2 mi; no OSM track at Ponupo or into La Maya) and Moron - San Fernando (4.4 mi).
  - Held: Nuevitas branch (no A.M. / P.M.), the Bayamo Line and Bayamo - San Luis block (numbers don't follow the column rule), No. 108 and the Holguin / Antilla shuttles at Alto Cedro, Cunagua.
- Route descriptions: specs with per-row time zones and their own time-zone note (Cuba, the short lines) said "Pacific time."; they now give their note (ab_lines.py).

## Version 363 (6 Dec 2026)
- Consolidated Railroads of Cuba drawn as one company (Brendan: subsidiaries share the parent's livery, trains and stations name the subsidiary): the Cuba Railroad, the Cuba Northern Railways and the Guantanamo & Western are all kind KC, track owner crr, purple #6A3D9A (Claude's pick); the G&W teal and the Cuba Northern orange are gone. "On the line" heading and colour guide: Consolidated Railroads of Cuba. Train panels give the subsidiary (line label); station panels "Cuba Northern Mile ...", "G&W Mile ...", "Cuba Northern Railways station" (LABEL_BADGE in the page; ABBR_LABEL / OWNER_NAME in station_names.py). GTFS agencies stay separate (CRR, CNR, GW).

## Version 364 (6 Dec 2026)
- Station panels name CP subsidiaries for themselves (Brendan): "DAR Mile 145", "E&N Mile 39.7", likewise Soo Line, DSS&A, QC, GRR, LE&N, and the Spokane International ("SI Mile"; Brendan: the SI was independent of the CP in 1948) (LABEL_BADGE in the page); was "CPR Mile". Page only.

## Version 365 (6 Dec 2026)
- Consolidated Railroads of Cuba, review of the V362 readings against the page 77 scans (Brendan: readings off). The raw transcriptions (crc_p77_raw.csv, crc_p77b_raw.csv) check out against the scans; the build tables had these errors, now fixed:
  - Cuba Northern No. 39 was 12 hours out: A.M. is printed at its Santa Clara 11.10 and P.M. at Woodin, so it runs Santa Clara 11.10 a.m. - Moron 3.32 p.m. - Puerto Tarafa 8.15 p.m. (was 11.10 p.m. - 8.15 a.m.).
  - Nos. 34 / 44 and 32 / 48 were joined into two through trains at Moron. The numbers say otherwise: No. 44 (Sola 4.10 a.m. - Moron 7.05) goes on to Ciego de Avila (7.25 - 8.20 a.m.) and No. 48 (Sola 12.50 p.m. - Moron 3.48) to Ciego and Jucaro (4.40 - 6.30 p.m.); Nos. 34 (Moron 7.20 a.m. - Santa Clara 11.40) and 32 (Moron 4.00 p.m. - Santa Clara 8.30) are their own trains.
  - Cuba RR No. 166 (Santa Cruz branch) P.M., not A.M.: no A.M. printed in the column after No. 21's Camaguey 4.40 p.m., so Camaguey 5.10 - Litoral Sta. Cruz 8.00 p.m.
  - Two unnumbered Cuba RR trains added: Ciego de Avila 5.30 a.m. - Camaguey 7.55 a.m. and Camaguey 3.00 p.m. - Ciego de Avila 5.25 p.m.
  - No. 5 at Cacocum: ar 10.37 / lv 10.47 a.m. (waits for its Holguin section; was 10.37 only).

## Version 366 (6 Dec 2026)
- Cuba RR Ponupo branch: Brendan's five pieces Cristo - La Maya - Ponupo (brendan_links.geojson). Ponupo at the end of his trace (the Ponupo mine), La Maya at the OSM station where his pieces meet; Ponupo - La Maya on track (1.2 mi). La Maya - Cristo still dashed (7.3 mi straight, 8.1 printed): about 0.6 km is missing between OSM track ends at 20.1717 N 75.6757 W and 20.1691 N 75.6709 W; force La Maya - Cristo set for when it comes.

## Version 367 (6 Dec 2026)
- Cuba RR Ponupo branch all on track: Brendan's gap piece (20.1717 N 75.6757 W - 20.1691 N 75.6709 W) filed in brendan_links.geojson. La Maya - Cristo 10.0 mi traced against 8.1 printed (forced; the OSM line winds); Ponupo - Santiago 22.8 / 19.3. No dashed track left on the Consolidated lines but Moron - San Fernando.

## Version 368 (6 Dec 2026)
- Cuba Railroad, A.M. / P.M. by the type (Brendan: light face A.M., bold P.M.), read from the page 77 scan:
  - Nuevitas Branch built (crc_t008, line crrn): Nos. 159, 97, 85, 89 (p.m.), 87, 109 (a.m.) down; 88, 160, 110, 98 (p.m.), 82, 86 (a.m.) up. Camaguey - Pastelillo 48.2 mi traced, 48.5 printed.
    Lugareno at the Cuba RR station (OSM), apart from the Cuba Northern's Lugareno (Linea Norte); Pastelillo at Claude's approximate point at the wharf tracks east of Nuevitas.
  - Bayamo Line built into crc_t004 (line crrm, now Camaguey - Marti - Bayamo - Manzanillo; Brendan: separate trains, strung together where they make sense): No. 16 one column
    Camaguey 5.00 p.m. - Bayamo - Manzanillo 11.15 p.m. (was entered 10.00 a.m. Bayamo - Manzanillo: P.M. by the type); No. 91 Manzanillo 10.45 a.m. - Bayamo - Camaguey 5.30 p.m.;
    No. 15 Marti - Bayamo (from No. 1), No. 14 Bayamo - Marti (to No. 6); unnumbered Camaguey 4.00 a.m. - Bayamo 8.45 a.m. and Bayamo 4.50 a.m. - Camaguey 9.25 a.m.
  - Bayamo - Palma Soriano - San Luis built (crc_t007, line crrb): the block prints no numbers; 12 unnumbered trains (incl. Palma Soriano 5.13 a.m. - San Luis and San Luis 11.30 p.m. -
    Palma Soriano). 60.9 mi traced, 60.3 printed.
- URH and Cuba RR Nos. 1 / 2 joined at Santa Clara as one Havana - Santiago de Cuba train (Brendan: the timetable runs them between Havana and Santiago); real_ends.py JOINT, those numbers at Santa Clara only.
- Cuba Northern Moron - San Fernando on track (Brendan's piece): 4.6 mi traced, 5.0 printed. No dashed track left on the Consolidated lines.

## Version 369 (6 Dec 2026)
- As printed (Brendan, 6 Dec 2026: timetables, placement and speed as printed, not as measured):
  - URH Southern Line: miles as printed (Guines 45 ... Cardenas 120; were less 14). "Via Guines Line" read as the Havana - Rincon - Bejucal - San Felipe - Melena - Guines line
    itself (Brendan): the trains run by it without calls (123.0 mi traced, 120 printed). Was the shorter line by the east (31 mi to Guines).
  - URH Navajas - Cienfuegos: miles as printed (Aguada 126, Carreno 143, Rodas 162, Palmira 181, Cienfuegos 183; were adjusted). Aguada and Palmira's OSM stations do not fit
    the printed miles, so they are placed by mileage; Aguada - Carreno is now 17 printed miles in 10 - 11 minutes (check_speeds flags it).
- URH Alacranes sections of Nos. 9, 21, 7 / 10, 22, 8, Union - Alacranes (urh_t002al, line urhal): Alacranes times as printed, Union times the main train's (estimated).
  No track Union - Alacranes in the OSM export: dashed (2.9 mi straight, 4 printed).
- URH Nos. 207 / 210 Cardenas - Guareiras: already by Jovellanos and Perico (34.1 mi traced); no mileage is printed for the run (the 45 in the build table was Claude's; now 34).
- Hershey Wednesday trains Hershey - Central San Antonio at Brendan's point (22 54 25.81 N, 81 52 27.39 W).
- Guantanamo Railroad Isabel train (gtr_t002, line gtr2): Isabel = Honduras today (Brendan), at the OSM station Honduras; Jamaica at the OSM station node/5301245956 (passed, not
  timed). Jamaica - Isabel no track in the export: dashed (1.6 mi straight).

## Version 370 (6 Dec 2026)
- Cuba Northern Woodin - Florida additional locals from the Woodin row of the Cuba Railroad table (cnr_t003): Woodin 5.30 a.m. - Florida 6.58 a.m. and Woodin 9.05 a.m. - Florida
  11.56 a.m. (the Florida end at the time printed on the Florida row in the same column: Brendan); Florida 2.05 p.m. - Woodin 3.50 p.m. and Florida 7.10 p.m. - Woodin 8.55 p.m.
  (Woodin arrivals printed; the Florida departures estimated 1.45 before, No. 58's running time, since the same-column Florida times, 11.07 a.m. and 3.54 p.m., would make
  runs of 4 3/4 and 5 hours). The column's other Woodin times are Nos. 58 and 55 (built).
- Guantanamo RR Isabel train on track Jamaica - Isabel (Honduras): the track was in the export; Jamaica's mile (6, Claude's: not printed) made the stretch fail the mileage check. Now
  forced onto the track (8.5 mi traced, 10 printed). No dashed track left on the Guantanamo Railroad.

## Version 371 (6 Dec 2026)
- URH Southern Line back on the direct line to Guines (Brendan, second reading: "Via Guines Line" is the direct route; the mileage column is printed by Rincon - San Felipe,
  which no train in the table takes, hence the gap). Miles stay as printed (Guines 45 ... Cardenas 120): 107.8 mi traced, 120 printed. The V369 routing by Rincon reverted.

## Version 372 (6 Dec 2026)
- IRCA San Felipe branch on Brendan's trace (irca_links.geojson); San Felipe at the trace's end (was Claude's town point, and the build's own last position: irca_lines.place
  no longer reuses it). Mulua - San Felipe 9.6 mi traced, 9.4 printed. Still dashed on the IRCA: San Antonio.

## Version 373 (6 Dec 2026)
- The Bangor & Aroostook Railroad (shortlines_build.py, rail bar, kind AR, B&A blue #3A5FA0: Claude's pick), from the Official Guide, May 1948, pages 89 - 90 (tables of April 26, 1948;
  Brendan's images) and the Mississippi Rails KMZ (Brendan), with Brendan's connecting track at Northern Maine Junction. Eastern time as printed; all trains daily except Sunday but No. 162.
  - Table 1: Nos. 1 / 2 and 7 / 8 (Aroostook Flyer) Bangor - Northern Maine Junction (over the Maine Central, from Bangor Union Station) - Milo - Brownville - Millinocket - Houlton - Presque
    Isle - Caribou - Van Buren; the mixed trains in the columns of Nos. 1 / 8 Van Buren - Fort Kent (joined to Nos. 1 / 8 at Van Buren) and Caribou - Limestone (sections), Nos. 91 / 92 Caribou -
    Limestone. Brownville Junction (CP) passed without calls (freight service only). Northern Maine Junction times of Nos. 1 / 2 and Derby of No. 1 from Table 6. Buses not entered.
  - Table 3: Nos. 21 / 22 Oakfield - Ashland - Fort Kent; Nos. 97 / 98 Fort Kent - St. Francis. Table 4: mixed Nos. 85 / 86 Squa Pan - Washburn - Stockholm - Van Buren. Table 6: mixed Nos. 9 / 12
    Derby - Dover-Foxcroft - Greenville (Table 6 prints them from / to Bangor with Nos. 1 / 2; the CP rows Greenville - Megantic not entered). Table 7: No. 61 Phair - Fort Fairfield (no train
    printed the other way). Table 9: mixed Nos. 161 - 164 Millinocket - East Millinocket.
  - Stations: Bangor shares the Maine Central's Union Station; piece ends of the KMZ for the junctions and termini (Claude, approximate); Derby and East Millinocket by printed miles from them;
    the rest by printed mileage. Houlton (B&A) kept apart from CP Houlton. No. 92 Goodrich 8.30 read from a blurred figure.

## Version 374 (6 Dec 2026)
- B&A Fort Fairfield: two trains Fort Fairfield - Phair, numbers not printed, 6.00 a.m. and 2.00 p.m. (Table 1, columns of Nos. 2 and 8; Brendan: trains unless the table says otherwise),
  times after Fort Fairfield estimated from No. 61's. No. 92 Goodrich 8.30 a.m. confirmed (Brendan). Houlton: B&A and CP stations stay apart (Brendan: no track connection).
- Rulings (Brendan, 6 Dec 2026): numbered mixed trains always show as "M" + number (the TC&GB M1 / M2 stay so). Times in another train's column: judged in context case by case (Brendan; not a fixed rule).

## Version 375 (6 Dec 2026)
- Train names (Brendan, 6 Dec 2026: catch train names where listed): B&A Nos. 7 / 2 The Aroostook Flyer (printed); Nos. 1 / 8 The Potatoland Special (outside sources, Brendan), Bangor -
  Van Buren only: the Van Buren - Fort Kent mixed pieces joined to them keep "Mixed".
- ab_lines.py: a #train line's name= is now used as the train's name (it was dropped; the operator precedence put it only on mixed trains). real_ends._spread: a mixed piece (M number)
  does not take the name of the train it is joined to. ab_table timetables with name= in other steps pick their names up when those steps are next run.

## Version 376 (6 Dec 2026)
- B&A station panels said "B&A" / "Baltimore & Annapolis" (the abbreviation was already the Baltimore & Annapolis's): now "BAR Mile ..." and "Bangor & Aroostook station"; the badge "BAR".
- B&A mixed trains printed in the columns of Nos. 1 and 8 (Van Buren - Fort Kent, Caribou - Limestone) are separate unnumbered mixed trains (Brendan), no longer joined to Nos. 1 / 8.

## Version 377 (7 Dec 2026)
- St. Johnsbury and Lake Champlain Railroad (Official Guide, table of April 25, 1948; Brendan's image): St. Johnsbury - Cambridge Junction - Swanton, Nos. 51, 52, 74, 75 (ex Sunday)
  and 77 (Sunday). Named as the Guide prints it. A Boston & Maine subsidiary in 1948 (Brendan): drawn in B&M colour, trains and stations name the St. J. & L.C. ("StJ&LC").
  Track: Brendan's Mississippi Rails KMZ (6 pieces; Victory - East Haven not used by any train). No. 75 leaves St. Johnsbury 2.00 p.m. (dagger sign, not 12.00).
  No. 74 shows Wolcott and Hardwick both 1.30 as printed (check_speeds flag kept). Morrisville - Johnson track 6.8 mi, printed 7.5. Stations between the piece ends placed by printed mileage.
- Belfast & Moosehead Lake Railroad Company (Official Guide, table of April 25, 1948; Brendan's image and KMZ): Burnham Junction - Belfast, 33.1 printed miles, 33.0 traced.
  Nos. 6 / 5 daily except Sunday; mixed M2 / M1 daily except Sunday and Monday, M4 / M3 Monday only, M28 / M27 Sunday only. Eastern Standard time as printed.
  Colour sienna #A0522D (Claude's pick). Burnham Junction at the trace's start (the Maine Central has no stop there on file). Intermediate stations by printed mileage.

## Version 378 (7 Dec 2026)
- The Maine Central Railroad (Official Guide, May 1948, pages 91 - 94, tables of April 25, 1948; Brendan's images): Tables 1 (Portland - Farmington), 2 (Portland - Brunswick - Augusta -
  Waterville - Bangor, Bangor - Vanceboro, Bangor - Ellsworth), 4 (via Lewiston), 5 (Brunswick - Bath - Rockland), 6 (Lewiston - Mechanic Falls - Rumford; Livermore Falls - Rumford),
  7 (Bangor - Ellsworth - Machias - Calais), 8 (the Mountaineer, Boston - Littleton, B&M - MEC), 10 (the Mountain Division, Portland - Crawford Notch - St. Johnsbury). 10 lines, 58 trains,
  in shortlines_build (timetables_shortlines/mec_t*.csv, written by Claude's transcription; traces/shortlines/mec.geojson by tools/mec_import.py). Tables 3, 9?, 11?, 12: buses (3, 12) not entered.
- Rulings (Brendan, 7 Dec 2026): B&M and MEC trains run through (shared management): the Boston - Portland B&M runs drawn; trains printed at the same time are one train there
  (a shared B&M run drawn once, for the train to the largest city: Nos. 1, 11, 12, 14, 16, 19, 21, 1046); two-number headings change at the junction (213 / 215 and 212 / 214 at Livermore
  Falls; 7-205 and 226-20 meet at Rumford Junction; 11-93, 92-12 at Bangor; 1-55, 701-775, 56-48, 776-1046 at Brunswick). Names: the Kennebec, Pine Tree, Flying Yankee, Penobscot,
  Bar Harbor Express, Down Easter, Mountaineer (printed). Connections and buses not drawn.
- Joint stations: St. Johnsbury Union Station at Brendan's point for the CPR, MEC and StJ&LC (one gid; the StJ&LC reaches it by a 0.8 km broken tie from its trace); Burnham Junction
  (MEC / B&ML, Brendan); Danville Junction (MEC / CN Grand Trunk, Claude's reading); Northern Maine Junction one gid for MEC and B&A (the MEC trains place it by mileage, not at the B&A point).
- The Gull (on_build): Lewiston 12.59 / 1.15 a.m. from Table 4. on_build re-run: the V375 train names now show (CN 64 / 65 The Green Mountain Flyer, MC 30 The Twilight Ltd.).
- Track: Bangor - Brewer across the Penobscot a 0.8 km broken tie (Claude). Mountaineer miles estimated (the table prints none). Approximate points: most stations by printed mileage.

## Version 379 (7 Dec 2026)
- Brendan's corrections to the Maine Central: Yarmouth Junction one station with the Grand Trunk (CN_YARMOUTH_JUNCTION; an official shared station); Northern Maine Junction at the MEC end of
  his connecting track (MEC and B&A one station there); North Conway two stations at his points (B&M station, the Mountaineer's "No. Conway"; MEC station, approximate); Bangor - Brewer over the
  Bangor - Bucksport piece (the Penobscot bridge) in place of Claude's straight tie; Dover at the Gull's point. Danville Junction stays one station (two depots, effectively one: Brendan).
- St. Johnsbury: the station panel names the StJ&LC as owner (Brendan: StJ&LC-owned Union Station); it had taken the owner from the CP track under the station.

## Version 380 (7 Dec 2026)
- St. Johnsbury: the StJ&LC and MEC trains run into Union Station over the CP track from their junctions (trackage rights; Brendan): the CP pieces there added to their track sets; Claude's tie gone.
- Bangor: the Calais trains run out east to the end of the Bucksport line's stub and reverse onto the Penobscot bridge (no wye towards the bridge: Brendan); a 'via' point in the mec_ca spec.
- North Conway (MEC) at Brendan's point (forced from Portland and to Intervale; Intervale 0.8 mi traced against 2.1 printed); the Mountaineer's Dover at the Gull's point (forced; its miles are estimates).
- Union Pacific south of Salt Lake City (Brendan): the Los Angeles trains (Table 3) run south of the station over the 'Passenger line' and the Leamington Cutoff by Tooele, not by Lehi Jct. -
  Tintic: Garfield, Warner, Stockton, St. John, Faust and Lofgreen had taken wrong town points (Garfield near Midvale); now on the cutoff by printed miles (up_lines HAND, Claude).
  up_build re-run: the V375 train names now show there (UP Nos. 19 / 20 "Spokane").

## Version 381 (7 Dec 2026)
- UP - SP through trains at Ogden joined again (Brendan): Nos. 101 / 102 City of San Francisco, 27 / 28 San Francisco Overland, 23 / 24 Gold Coast, 22 Pacific. real_ends allowed the UP - SP join
  only where the station name began "Union Station, Ogden", but at joining time the stop is still named "Ogden, Utah" (the display name comes later), so no join was made: the test is now
  "Ogden" in the name. The handoff was already missing in V377 (compared by assembling V377's parts); every other join of V377 is still made (checked: no join lost; the special joins,
  CN Hamilton number changes, SP 59 / 16 at Sacramento, Cuba 1 / 2 at Santa Clara, are in place).

## Sources (7 Dec 2026)
- Added to sources.html, Additional works consulted (Brendan): the USGS Historical Topographic Map Collection on ScienceBase (historical quadrangles), https://www.sciencebase.gov/catalog/item/4f5543b2e4b018de15819c9d.

## Version 382 (8 Dec 2026)
- The Arcade & Attica Railroad (Official Guide, May 1948, page 95, table of April 25, 1948; Brendan's image and KMZ): Attica - Arcade, Nos. 2 / 1 daily except Sunday (26.2 mi traced, 26.29 printed).
  Arcade Junction (28.36, the PRR connection) has no times: not entered. Colour teal #2F8F83 (Claude's pick). Intermediate stations by printed mileage.
- Rulings recorded (Brendan, 8 Dec 2026): unnumbered connecting trains are shown without a number, the connection named in the note; CN Table 116 (Longlac): no through chains of that kind, item closed.

## Housekeeping (8 Dec 2026)
- TODO.md tidied (Brendan): done, answered and closed items moved to TODO_DONE.md (archive, not mirrored); stale items closed (build-out order, the on_build split, the GN / Burlington, Chicago interurbans, SP Sunset and Overland items, the SP held-table list), the scaling item cut to region loading, leftovers of closed items kept as short open items (Key System stop checks, ocean-liner dates, Quebec Central 1 / 6).

## Version 383 (10 Dec 2026)
- Lines used only by mixed trains (every trip "M..." / "Mixed" or a name with "mixed") drawn thinner: track 1.8 px (was 3.2), white dash 0.8 (was 1.6); colours unchanged (Brendan, 9 Dec).
- MEC Mountaineer terminus named Littleton and Bethlehem (the station is in Littleton; the name a legacy of the Bethlehem branch).
- Cuba: Union - Alacranes track piece (Brendan's trace, 3.77 mi); CNR Table 3 Woodin - Florida trains: Florida 7.40 p.m. / 2.35 p.m., Santa Isabel ~8.25 / ~3.20 (estimated from No. 55's running time).
- 1185 lines, 9964 trips, 13400 stops; check_gtfs 0 problems.

## Version 384 (10 Dec 2026)
- Catalina Island Steamship Line on its time table of July 3 - September 12, 1948 (Brendan): Wilmington 9.30 and 10.00 a.m., Avalon 4.30 and 5.00 p.m. daily, and an evening
  round trip (6.45 p.m. / 9.15 p.m.) on Monday July 5 and Sunday July 11; Daylight Saving Time as printed. The two ships (Avalon, Catalina) not assigned to sailings.
- S.S. Richelieu weekly Saguenay cruise (csrc, lo_build.py; CSL 1948 Day-by-Day Program, Brendan): Montreal Mon 9.30 a.m. - Quebec - Tadoussac - Chicoutimi - Ha Ha Bay -
  Tadoussac - Murray Bay - Quebec - Montreal Sun 5.00 a.m., one leg a day. Eastern Standard read; Chicoutimi times (tide) and the Quebec arrival Monday estimated; Chicoutimi wharf approximate.
- Bateaux Blancs named (Brendan): cssg as dated trips, one a day each way, St. Lawrence / Tadoussac / Quebec in a fixed three-day rotation (Claude's assignment, noted in each trip).
- 1186 lines, 9988 trips, 13401 stops; check_gtfs 0 problems.

## Version 385 (10 Dec 2026)
- Richelieu cruise (csrc) redrawn as out and back (Brendan): one line Montreal - Quebec - Murray Bay - Tadoussac - Ha Ha Bay - Chicoutimi; out Mon 5 - Tue 6 (no calls at
  Murray Bay or Ha Ha Bay), back Wed 7 - Sun 11 as one dated sailing lying at Tadoussac, Murray Bay and Quebec between legs. The page carries dated sailings up to eight days
  (STATE.md had said three: corrected).

## Version 386 (12 Dec 2026)
- The New York Central system in the United States (Brendan's NYC build-out, 11 Dec 2026): nyc_build.py / nyc_lines.py build the transcribed Official Guide tables
  (on_nycfull_*, on_pe_t024, on_ple_t172/173; Tables 5 - 152): 62 lines, Lake Shore, main line, Boston & Albany, Big Four, Michigan Central in Michigan, Ohio Central,
  St. Lawrence Division, West Shore, Harlem, Hudson and Putnam locals, P&E, P&LE, and the D&M Bay City - Alpena (NYC grey for now). Track from tools/nyc_import.py (both NYC
  KMZs) and Brendan's terminal tracks (Cleveland Union Terminal Co. and east access, B&O into Cincinnati Union Terminal, TRRA St. Louis, Boston South Station approach);
  terminals by Brendan's points (Cleveland, Cincinnati, Columbus, Indianapolis, St. Louis, Boston South Station). Not built again: trains already on the map via Ontario,
  Table 53, Table 65's No. 11; Table 60 waits for Brendan. Straight estimates and open items: NYC_CHECK.md ("The NYC build").
- nyc_ferry_build.py: the West Shore ferries Cortlandt St. / West 42d St. - Weehawken as boats (Brendan), sailings from the printed slip times, crossings estimated.
- electrified.py: Grand Central - North White Plains and Linndale - Collinwood (Brendan). TH&B: the Buffalo (Terrace Station) times of the pool trains (Brendan's check).
- on_mc_t028/037/042 renamed on_nycfull_mc028/037/042 (kept out of on_build's glob).

## Version 387 (12 Dec 2026)
- NYC fixes from Brendan's look at V386: the long-distance trains (Chicagoan, Century, Pacemaker, Commodore Vanderbilt, Cleveland Limited, Southwestern Limited, New England States)
  get a Buffalo time (printed in the other table, or estimated by miles: "est.") so they run through instead of ending at Harmon / Toledo; the Montreal trains' New York - Troy runs
  (61, 62, 143, 144, 145) left out (D&H / Rutland already drawn); Troy dropped from the Table 7 / 9 line (main-line trains were drawn up to Troy and back; Troy cells were connections);
  Cleveland trains by Brendan's CUT approach and the Short Line to Collinwood (the LS&MS lakefront and the Big Four's abandoned piece out of the graph); the MC Air Line
  (Niles - Three Rivers - Jackson) out of service: Table 28 by Kalamazoo; trackage rights drawn in the owner's colour from the KMZ descriptions (IC Kensington - Kankakee, PRR,
  B&O, D&H, C&O); the interurban track (IT McKinley Bridge, South Shore) no longer shared; Peoria Union Station at a hand point.

## Version 388 (12 Dec 2026)
- Origins and destinations always the city (Brendan: the boards mixed "Chicago", "Grand Central, New York" and "Union Station"): endName uses the station's city zoomed in as well
  as out, and the ends beyond the map (real_ends) drop their bracketed station ("Chicago (La Salle St. Sta.)" -> "Chicago"). Street-named interurban stops keep their names.

## Version 389 (12 Dec 2026)
- NYC trains that run only inside the 1948 electric zone (Grand Central - Harmon, Grand Central - North White Plains) drawn as electric multiple-unit trains (motor style, named
  "Electric train"): all 153 Harlem locals of Table 89 and 14 Hudson locals of Table 85 (Brendan's rule). The Hudson locals to Croton-on-Hudson (one mile past Harmon, with the
  printed 10 - 15 minute waits at Harmon: an engine change) stay locomotive-hauled: flagged for Brendan.
- The same NYC train printed in several tables over the same stretch is drawn once (Brendan: three 12s and two 212s out of St. Louis): nyc_build._plan keeps the table timing it at
  the most stations and leaves the others the junction station only (81 train-table pairs, Big Four St. Louis - Indianapolis - Cleveland / Cincinnati / Detroit, the main line
  and Lake Shore, Harlem and Chatham, B&A branches).

## Version 390 (12 Dec 2026)
- The NYC electric-zone trains of V389 keep their labels as before (no "Electric train" name; Brendan: other electric trains exist, these are the only EMUs): drawn with the motor-train icon only.

## Version 391 (12 Dec 2026)
- Mixed-only lines (V383, drawn thin) no longer thin the track they share with passenger lines (Brendan: Woodstock - Zorra, CP Table 69a's mixed train on the Toronto - Detroit trains' track, was drawn as mixed): the page grids the passenger lines' track near the mixed-only lines and splits each mixed run where it lies on it (page_template.html, after TRACK).

## Version 392 (12 Dec 2026)
- West Shore ferries (Brendan: duplicates): sailings leaving at the same time are one sailing, on the union of its trains' days (they had been split by day pattern, and doubled where Tables 79 and 80 print the same train): 147 sailings -> 121.

## Version 393 (12 Dec 2026)
- Harbour ferries (water lines under 15 km: the West Shore ferries, the SF ferry, Arnold Transit, Pointe au Baril and others) keep the landing in their origin / destination (Brendan: the Cortlandt St. and West 42d St. ferries both read "New York" and looked like duplicates); longer sailings still name the place only.

## Version 394 (12 Dec 2026)
- South Bend: one station, Union Station (41°40'9.59"N 86°15'17.10"W, Brendan), a New York Central station used by the Grand Trunk Western. The GTW point moved there (on_build GTW_PLACES); the NYC shares its id (CN_SOUTH_BEND_IND) and station_names gives it to the NYC (OWNER_FIX).
- St. Louis: the NYC (Big Four) trains run from Relay over the Eads Bridge and the downtown tunnel to 14th Street (Brendan); the TRRA pieces "Eads Bridge to Relay" and "14th St to Eads Bridge", filed as abandoned, are back in the NYC graph (nyc_lines EADS). Was over the bridge 1.7 km south.
- The same train in two tables (nyc_build _plan) is matched row by row: the old key dropped the bracket, so New York (Grand Central) and New York (125th Street) were one place and Grand Central stayed doubled on the Harlem / Putnam trains (Brendan: two No. 362s). Tables 87, 87r, 91, 88, 7 and 9 now lose the doubled stretch.
- A train printed only inside the electric zone in one table but carried beyond it by another (Nos. 301, 304, 306, 362 in Table 89) is no longer drawn as a motor train.

## Version 395 (12 Dec 2026)
- St. Louis: one path for every NYC table, built as traces/nyc/stlouis_nyc_route.geojson: Union Station (Brendan's access trace), the TRRA McArthur Bridge - Union Station piece to 14th St., the downtown tunnel and Eads Bridge (TRRA pieces), and Brendan's trace (12 Dec) from the bridge to the end of the NYC track (38°38'19.86"N 90°9'46.85"W); the rest of the TRRA web is out of the NYC graph (it let each table pick its own way, some north up TRRA track to Venice). Brendan's KML in the private repo.
- West Shore upstate: weighted x3 outside the Syracuse line (Brendan's rule). Palmyra was placed on the West Shore (150 m off the main line, pulling Tables 7 / 9 onto the West Shore Palmyra - Fairport): now on the main line. The West Shore tables (79, 80) unchanged.
- Oneida: Brendan's 1948 line through the city spliced in place of the 1966 bypass (tools/period_fixes.py, into nyc_mw.geojson and maritimes/mc.geojson, so the Ontario through trains too); Oneida station on it (approximate point).
- Herkimer: the old alignment dropped (the 1943 southern line was the main line in 1948).
- One station each: Herkimer (Mohawk-Ilion) = Herkimer, Fonda (Fultonville) = Fonda (both NYC, 0.7 / 0.5 km apart), Poughkeepsie (NYC and the Rutland id, 0.1 km).

## Version 396 (12 Dec 2026)
- New: the Liberty Bell Route, Lehigh Valley Transit (lvt_build.py, kind LB, livery lvt: dark red with a cream band, Claude's pick). Times: the LVT timetable of December 15, 1946
  (Brendan's choice of the three; transcribed by Claude in timetables_lvt/: 62 southbound, 61 northbound trips, rail only). Easton - Bethlehem - Allentown - Norristown: the Easton rows
  run through under the same trip numbers (Brendan: an interurban; dashed straight estimates, no track on file; Easton and Bethlehem points approximate). Left out: the P&W Norristown - 69th St.
  rows (Brendan: end at Norristown), the Chestnut Hill row, the bus trips. Track and most stations: Mike Szilagyi's map (credited); Center Valley, Coopersburg, Souderton by town point,
  Center Square approximate. Monday July 5 a weekday.

## Version 397 (12 Dec 2026)
- Liberty Bell Route: northbound No. 3's x note ("Sundays 15 minutes earlier") is now modelled (Brendan: the map is a whole week): No. 3 Mon. - Sat. as printed (Center Valley 6.54, Summit Lawn 7.22,
  Allentown 7.39 a.m.), and a Sunday trip (Summit Lawn 7.07, Allentown 7.24; Center Valley unmarked, 6.54).

## Version 398 (12 Dec 2026)
- Liberty Bell Route extended over the Philadelphia & Western, Norristown - Villa Nova - Bryn Mawr - 69th Street Terminal (Brendan: the LVT ran through, per mdasilva.bsky.social and
  bensh3.bsky.social; track: SEPTA's Route M geometry, not realigned since; credited). Times: the P&W rows of the 1946 table (timetables_lvt/lvt_south_pw.txt, lvt_north_pw.txt), with their
  day marks: d Sat. / Sun. (Nos. 7, 9, 38 south; 11, 38, 40 north), x except Saturday (54 south), s Sunday (56 south; 59, 61 north); No. 39 south leaves Norristown 6.12 p.m. Mon. - Fri.
  (printed in a note; the rest of that leg estimated). On the other days those cars end at Norristown. The P&W stretch is drawn in a P&W colour (navy, Claude's pick); Villa Nova and
  Bryn Mawr at their town points (approximate); northbound No. 6's p mark not found in the key.

## Version 399 (13 Dec 2026)
- Liberty Bell Route: Easton - Bethlehem - Allentown (8th St.) on Brendan's reconstruction of the missing LVT track (traces/lvt/easton_allentown_brendan.geojson; KML in the private repo):
  16.7 mi, drawn solid (was a dashed straight estimate, 15.3 mi). Easton at the end of his trace (Brendan); Bethlehem (Broad & New, Claude's approximate point) 59 m off it, placed on it.

## Version 400 (13 Dec 2026)
- Fort Dodge, Des Moines & Southern: the Des Moines terminal at the post-1933 station, the Des Moines Western Railway freight house (Brendan: 41 35 15.5 N, 93 36 28.2 W; fddm_build HAND).
  The line now ends there (it had run on 1.3 km to the end of the approach piece, Claude's stand-in for East 7th and Court Ave.).

## Version 401 (13 Dec 2026)
- FDDM&S: the Des Moines approach to the post-1933 terminal on Brendan's trace (traces/fddm/des_moines_approach_1933.geojson; built by Brendan, referencing Alexander Rapp from
  CERA Bulletin 114, "Iowa Trolleys", 1975), 2.2 km from the Midvale line's end; it replaces his 28 Nov 2026 approach piece (which ran north of it and on 1.3 km west). The V400 build had
  reached the terminal by an 800 m straight hop from that piece.

## Version 402 (13 Dec 2026)
- Cedar Rapids & Iowa City (Crandic) terminals (Brendan):
  - Cedar Rapids: his approach trace (traces/crandic/cedar_rapids_approach_brendan.geojson; from information via Alexander Rapp), the station at its end; the Mississippi Rails
    "Cedar Rapids abandoned" piece (route approximate) kept only up to where the trace leaves it. Was his 29 Nov point, 0.3 km away.
  - Iowa City: at his point, 41 39 27.47 N, 91 32 21.11 W (was his 29 Nov estimate, 0.75 km south-east; the line no longer runs on past the station).

## Version 403 (13 Dec 2026)
- Toledo from the south (Brendan): his trace of the gap missing from Mississippi Rails (traces/nyc/toledo_south_brendan.geojson; the Toledo - Millbury piece to Stanley, 2.1 km, own nyc).
  The straight estimates are gone: Big Four Fostoria - Toledo (Tables 14 / 19; now 34.4 mi traced, 35.5 printed) and Ohio Central Toledo - Dunbridge (Table 33; Toledo - Bowling Green
  19.9 traced, 22.0 printed).

## Version 404 (13 Dec 2026)
- Cleveland (Brendan): NYC trains passing Cleveland without a scheduled stop bypass the Union Terminal and run straight through on the Lake Shore lakefront (as in 1948). nyc_build
  splits Tables 5 and 10 into two lines each: the stopping trains (nycust005 / 010, through the terminal, electrified Linndale - Collinwood) and the 14 through limiteds
  (nycust005x / 010x: 22, 26, 28, 2, 68, 66 eastbound; 25, 27, 1, 67, 65, 59, 63, 97 westbound) on a graph that keeps the lakefront (nyc_lines sk:nycus_lf; the V387 cut-off
  applies to the terminal graph only). The lakefront lines are not electrified (Brendan). Brendan's note: the V387 problem was the missing terminal track, not the lakefront.
- The Cleveland Union Terminals Co. tracks (Brendan's trace) drawn in joint (union) livery (Brendan); the NYC access from the east stays NYC.
- Cleveland Union Terminal named in full (queued fix, Brendan): the tables' "Un. Term." / "Union Term." rows now "Cleveland (Union Terminal)"; shown as "Union Terminal, Cleveland".

## Version 405 (13 Dec 2026)
- New: CN Cartierville short trains, Montreal (cartierville_build.py, line cncart): ten each way, Central Station - Mount Royal - Vertu - Monklands - Val Royal - Cartierville, all stops
  (Brendan), motor trains (the line is electrified: electrified.py), Monday - Saturday (the list gives no days; Claude's reading). Source: Alexander Rapp's list of a 1950 CN Montreal
  suburban timetable (credited), a stand-in for 1948; listed time kept (Central dep. outbound, Mount Royal inbound), the rest estimated at the 1948 all-stop locals' running times, plus 3 min to Cartierville.
  Track: the CN Table 77 line to just west of Val Royal (reused), then the Cartierville station spur from Paul Delamere's map file (1.3 km; sent by Brendan); Cartierville station at its end.
- Left as they are (Brendan): the St. Eustache trains the 1950 list marks "via Cartierville" (unconfirmed; see TODO).

## Version 406 (13 Dec 2026)
- Cartierville short trains: unnumbered as the project's other unnumbered trains (num "Train": the panel shows "Train", the map label no number); V405 showed the internal ids (CNCART-O1 ...).
- The Cartierville spur credited to Paul Delamere's map file (Brendan: not his trace), in the build, the station note, the source line and the credits.

## Version 407 (14 Dec 2026)
- New: Montreal & Southern Counties Suburban Division (msc_suburban_build.py; Brendan): three lines, streetcars shown as "Car", all stops, kind M (M&SC interurban style):
  - Montreal (McGill & Youville) - West End - East End - St. Lambert - Elm Street - Montreal South: every 20 min, 4.57 a.m. - 12.30 a.m. daily except Sunday, a Sunday list (236 trips).
  - Montreal - East End - Ranelagh - Greenfield Park - Cote Noire Road - Mackayville: through cars in the rush hours; off-peak an East End - Mackayville shuttle meeting the Montreal
    South car at East End (the folder's "will transfer at East End" hours); weekday, Saturday and Sunday lists (347 trips).
  - Mackayville (Cote Noire Road) - Mackayville (Elizabeth Street): the weekday and Saturday shuttle as printed (64 trips).
  Sources: the May 1948 Official Guide's line under the interurban table (20-minute service; "twenty and forty minute service to Greenfield Park and Mackayville"), with the
  departures, hours and turns from the M&SC public timetable of April 1951 (Rolly Martin Country, D. J. Gagnon; credited) as a stand-in for 1948 (Brendan). Only end-point
  departures are printed: the other times estimated (Montreal - East End 15 min as the interurban, Montreal South 25, East End - Mackayville 10). The 1951 folder runs Mackayville
  every 20 min all day; the 1948 Guide's 20 / 40 min may mean fewer in 1948 (not modelled). Track: Brendan's M&SC KMZ (routes over its lines; the Montreal South and Mackayville
  loops joined at 51 / 55 m); Montreal - East End - Elizabeth Street shared with the interurban (drawn once); Montreal and East End stations shared with it.

## Version 408 (14 Dec 2026)
- New: the Detroit & Mackinac Railway (Brendan's image and KMZ), an independent railway in its own colour (burnt orange #C0472B, Claude's pick), in shortlines_build (lines dm, dm_rc):
  - Main Line Bay City - Alpena - Posen - Cheboygan (table dated February 1, 1948): Nos. 1 / 12 Bay City - Alpena daily; mixed Nos. M41 / M42 Alpena - Cheboygan daily except Sunday
    (No. 42 has no printed sign: entered like No. 41); M42 waits at Posen 12.15 - 3.05 p.m. as printed.
  - Rogers City Branch: mixed Nos. M51 / M52 Posen - Rogers City, daily except Sunday (worked during No. 42's wait at Posen).
  - Track: Mississippi Rails D&M KMZ (the 1948 main line, including the Bay City - Michie piece marked abandoned: abandoned after 1948, Brendan), plus Brendan's NYC connecting track into
    the Bay City NYC station (drawn in NYC colour). 196.2 mi traced against 196.5 printed; the branch 13.5 against 14.8 (the trace ends short of Rogers City).
  - Stations: Bay City, the NYC station (the D&M used it); Cheboygan, a joint NYC - D&M station at the end of the D&M trace (Brendan), the NYC's Cheboygan moved there too; Pinconning, the
    D&M's own station at Brendan's point. National City, Black River, La Rocque, Onaway, Rogers City at piece ends, Posen 1.2 printed miles before Rogers City Junc.; the rest by printed mileage.
    Not entered (no times): Foss, North Bay City, Alpena Junc., Rogers City Junc., Calcite; No. 52 at Orchard (flag, no time).
  - Replaces the D&M Nos. 1 / 12 drawn from NYC Table 36 (dmt036, dashed in NYC grey); Table 36 is no longer built.
- NYC Pinconning at Brendan's point (the NYC station; separate from the D&M's).
- Colour guide: the Liberty Bell Route and the P&W swatches named in tools/legend.py (a rerun would have dropped them).

## Version 409 (14 Dec 2026)
- New: the National Railroad of Honduras (Ferrocarril Nacional de Honduras), Puerto Cortes - San Pedro - Potrerillos (fnh_build.py, line fnh, kind HN), from its Official Guide
  notice dated April 1948 (Brendan's image). Colour #58C0DB, the railway's present livery (Brendan's swatch). A Honduras view (Central time).
  - Trains (unnumbered, "Train"): daily Puerto Cortes 6.40 a.m. out, back Potrerillos 12.15 p.m. through San Pedro (1.35 / 1.50) to Puerto Cortes 4.20 p.m.; Mon., Wed., Fri. 5.30 a.m.
    out, back 3.00 p.m. to San Pedro 7.00; Tue., Thu., Sat. 6.45 a.m. out, back 4.30 p.m. to San Pedro 7.45; San Pedro 4.30 a.m. - Puerto Cortes 9.00 a.m. daily except Sunday
    (read as the a / b trains' run on next morning).
  - Estimated (Claude): all intermediate times and the outbound arrivals (the daily train from its own return times; the a / b trains from the 4.30 a.m. run and their own return
    times); "Pimienta Puente" read as one station.
  - Track: Brendan's Overpass export of OpenStreetMap (Ferrocarril Nacional; private traces/honduras/), his Puerto Cortes station approach, Potrerillos station track and three gap
    fills; routed into traces/honduras/fnh_route.geojson, 59.5 mi against 59 printed. Stations: Puerto Cortes and Potrerillos at Brendan's points, San Pedro at the OSM station,
    Baracoa Empalme at the Tela-line junction, Choloma / Chamelecon / Villanueva at Claude's approximate town points, the rest spaced evenly (points wanted).

## Version 410 (14 Dec 2026)
- New: the Prescott & Ogdensburg Ferry Co. Ltd., Prescott, Ont. - Ogdensburg, N.Y. (pofc_build.py, lines pofc_s / pofc_n, livery pofc #2B5F75, Claude's pick), from
  Brendan's summary of the company's notice in the Ogdensburg Journal, 14 August 1948 (Brendan's request: an exception to the "no road ferries" rule). Landings at Brendan's points; straight course, 15 minutes across.
  - Prescott every 30 minutes 5.45 a.m. - 11.15 p.m. and a last boat 12.30 a.m. (Ogdensburg 12.45); Ogdensburg 6.00 a.m. - 11.30 p.m. every 30 minutes (estimated: the boat
    turning round on arrival). Daily. Entered as Eastern Standard time. Boat unnamed.

## Version 411 (14 Dec 2026)
- Prescott & Ogdensburg ferry: times read as Eastern Daylight Saving time (Brendan: likely, the source being an August 14 issue), shown four hours earlier on the Pacific clock
  (was three). Source described correctly: a column in the Ogdensburg Journal marking the company's 100 years of service, with service details (not a notice or timetable).

## Version 412 (15 Dec 2026)
- New: the Cotton Belt Route (St. Louis Southwestern Railway, SP subsidiary), from Official Guide pages 906 - 907 (Brendan's images): ssw_build.py, timetables_ssw/, drawn as SP,
  labelled Cotton Belt (13 lines, 45 trains):
  - Table 1: Nos. 5 / 6 Morning Star St. Louis - Brinkley - Texarkana - Dallas with Memphis sections (unnumbered) joining / leaving at Brinkley; Nos. 1 / 2 Lone Star Memphis -
    Dallas. Table 2: Nos. 201 / 202 Lewisville - Shreveport. Table 3: Mt. Pleasant - Tyler - Corsicana - Waco (105 / 101 / 106 / 102). Table 4: motor trains 401 / 402 Tyler -
    Lufkin. Table 6: Malden - Deering - Hornersville - Trumann and the Caruthersville trips (read as one train set alternating days). Tables 7 - 12: the mixed branch trains
    (Paragould - Blytheville, Addison - Hodge, Waco - Gatesville, Commerce - Sherman, Stuttgart - Gillett, Pine Bluff Shops - North Little Rock Yard; paired numbers as two trains).
  - Held: Table 5 (day signs to rule on) and Table 6's Rivervale trips (no Rivervale point or track).
  - Track: Brendan's St. Louis Southwestern KMZ (private traces/ssw/; tools/ssw_import.py), Thebes - Valley Junction on Missouri Pacific track (trackage rights: own mp, a new
    colour #3A78C2, Claude's pick); Brinkley - Memphis on Brendan's Rock Island trace (own rock); St. Louis by Union Station - Eads Bridge - Relay (the NYC route) and the TRRA to
    Valley Junction (Brendan: the Eads Bridge over TRRA tracks; 7.4 mi traced, 4.3 printed). Dashed: Memphis (the river crossing) and the last 2.4 km into Dallas Union Terminal.
  - Shared stations: St. Louis Union Station (the NYC's), Dallas Union Terminal and Waco Union Station (the SP's).
- The Southern Pacific and its affiliates (T&NO, NWP, SD&AE, SP of Mexico, Inter-California, the SP ferry, now the Cotton Belt) in the Pacific Electric red, #B22234 (dark
  #E8707A) (Brendan, 15 Dec 2026; was Black Widow charcoal); the GTFS route colours too (up_build, sp_build, sf_ferry_build rebuilt).

## Version 413 (16 December 2026): the queued fixes

- Cotton Belt (ssw_build): Memphis Union Station over Brendan's Memphis Union Station Co. trace (own union), replacing the dashed river crossing; Dallas Union Terminal over
  his access trace (own sp), replacing the dashed 2.4 km; St. Louis by the MacArthur Bridge (Brendan), not the Eads Bridge: Union Station - TRRA - MacArthur Bridge - Alton &
  Southern yard, then 0.5 mi dashed to Valley Junction (4.8 mi, 4.3 printed; no longer forced). Table 5 built (Nos. 159 / 160 Malden - Lilbourn - Wyatt; the Lilbourn - New
  Madrid mixed as a separate train); the Rivervale branch on Brendan's trace (Nos. 991 / 992); Texarkana Union Station (Brendan's point); Shreveport Union Station, reached
  over Brendan's Illinois Central Monroe - Shreveport trace (own ic), shared with the SP (T&NO) Table 73, whose "K.C.S. Depot" now reads Union Station. tools/ssw_import.py
  writes traces/ssw/stlouis_approach.geojson and ssw_brendan.geojson.
- SP of Mexico (sp_lines, sp_build): on to Guadalajara over Brendan's Nacionales de Mexico trace from Empalme de Orendain (own ndem, a new colour, Mexican-flag green #006847);
  the Quila - Eldorado branch on Brendan's trace (the MexList placeholder dropped); station points from the 1960 FC del Pacifico timetable points (32 stations), the MexList
  station buildings first (8); Morada by its printed mileage. Nogales, Ariz. at Brendan's point, apart from Nogales, Son. tools/spm_extra_import.py.
- Nacozari Railroad (spm_t006, drawn as SP, labelled Nacozari Railroad): the unnumbered mixed trains of the March 1948 notice, Nacozari - Agua Prieta Mon / Thu, back Tue / Fri,
  all stops at the 1951 timetable points, intermediate times estimated; on the MexList track (77.4 mi traced, 78 printed).
- Through trains across the SP family's labels (real_ends JOINT: SP, T&NO, SP of Mexico, SD&AE, NWP, Inter-California, Cotton Belt, Nacozari): the Sunset Limited and the
  Argonaut (Nos. 1, 2, 5, 6) now run through El Paso.
- State tags: Ark. and Tenn. hidden; the page and station_names lists made the same (Md., D.C., Guat., Salv.).

## Version 414 (16 December 2026): the Hagerstown & Frederick (Potomac Edison), Frederick - Thurmont

- New step hf_build (Brendan, 16 Dec 2026): The Potomac Edison Company, formerly the Hagerstown and Frederick Railway, Frederick - Montevue (Camp Detrick) - Yellow Springs -
  Lewistown - Catoctin - Thurmont, from the Official Guide, May 1948 (table dated March, 1948; timetables_hf/hf_t001.csv). 14 unnumbered trips: 7 each way (daily, daily except
  Sunday, Sunday only 9.10 p.m. / 10.40 p.m., Saturday only 10.20 p.m. / 7.05 p.m.). Eastern Standard Time. An electric interurban (kind HF, owner hf), labelled Hagerstown &
  Frederick; colour #2E7D32 (dark #81C784), Claude's pick. Track and all six station points from Brendan's Potomac_Edison.kmz (traces/hf/hf.geojson): 17.9 mi traced, 17.6
  printed. Frederick and Thurmont stand alone (no PRR, B&O or Western Maryland on the map yet).

## Version 415 (17 December 2026): the Illinois Central

- New step ic_build (Brendan, 17 Dec 2026): the Illinois Central from the Official Guide, May 1948, pages 653 - 662 (private repo scans/og1948_ic/), 14 tables in timetables_ic/
  (transcribed by Claude, one table at a time): Table 1 Chicago - Memphis - New Orleans (22 trains: Panama Limited, City of New Orleans, Louisiane, Seminole, City of Miami, Illini,
  Chickasaw, Southern / Northern Express, Miss Lou), Table 4 St. Louis - Carbondale by Murphysboro and Fulton - Birmingham (Seminole, City of Miami), Table 5 Chicago - Sioux City
  (Hawkeye, Iowan, Land O' Corn), Table 6 Cherokee - Sioux Falls (mixed), Table 10 St. Louis - Du Quoin - Carbondale, Table 18 Chicago - Springfield - St. Louis (Green Diamond,
  Daylight, Night Diamond), Table 28 Louisville - Fulton (Irvin S. Cobb), Table 31 Henderson - Hopkinsville (mixed), Table 40 Memphis - Greenville - Vicksburg - Baton Rouge -
  New Orleans (the Planter), Tables 43 / 43a, Table 59 Meridian - Vicksburg - Shreveport (the Southern's through trains), Table 62 Jackson - Gulfport. All labelled Illinois
  Central: the Y&MV and G&SI were merged in 1945 - 46 and no table names a subsidiary (Brendan: a subsidiary only where the timetable names it). IC brown (#6B3E26), already the
  IC track colour; the IC now a railway in the colour guide. City of Miami every third day from the equipment pages (Nos. 53 Tue. / Fri., 52 Mon. / Thu. / Sun. in the week).
- Track: the Mississippi Rails Illinois Central KMZ (tools/ic_import.py: 7,356 pieces; sidings weighted; pieces built after 1948 or abandoned before it left out), plus the NYC
  St. Louis route (Eads Bridge), the TRRA, Brendan's Litchfield & Madison trackage-rights piece at Madison (new owner lm, colour Claude's pick) and the IC approach to New Orleans.
  St. Louis - Carbondale trains run Union Station - MacArthur Bridge - Valley Junction (Brendan); the printed East St. Louis (R.D.) stop placed by its mileage. Chicago - St.
  Louis trains run Madison - L&M - TRRA - Relay Depot - Eads Bridge (Brendan). Dashed: Birmingham terminal (2.1 km), Henderson (480 m).
- Stations shared: Chicago Central Station, Woodlawn (63rd Street), Kensington, Harvey, Kankakee, St. Louis Union Station, New Orleans and Shreveport Union Stations; Memphis
  Central Station apart from Union Station. Not built: the Gulf Coast Lines trains over the IC (ic_t040gcl.csv, held); Table 21 (Champaign - Decatur is the Illinois Terminal).
- Cotton Belt: the St. Louis approach now uses the TRRA "East Approach to Valley Jct", in the TRRA file all along (Brendan): Union Station - Valley Junction 4.2 mi, all on
  track (no dashed piece).

## Version 416 (17 December 2026): Henderson, Ky.

- Henderson Union Station (shared with the L&N) at Brendan's point; his track piece there (shared with the L&N, drawn as IC) replaces the dashed 480 m link (traces/ic/ic_brendan.geojson).

## Version 417 (18 December 2026): the Illinois Central electric suburban service; Central Station cleaned up

- IC Electric Suburban Schedules No. 379, in effect September 26, 1948 (the whole folder photographed, courtesy of eBay user Eriewestend; private repo
  scans/ic_suburban_1948_09/): transcribed page by page (timetables_icsub/sb_p03 - sb_p16, nb_p17 - nb_p31) and turned into three tables by tools/icsub_gen.py:
  Randolph St. - Kensington - Harvey - Matteson - Richton (216 trains), Randolph St. - 67th St. - South Chicago (225), Randolph St. - Kensington - Blue Island (109). Trains
  that divide at Kensington give an unnumbered Blue Island section; where a Matteson & Blue Island Special repeats an Express's Blue Island column it is entered once.
  Electric multiple units (motor trains). Daily / Ex. Sun. / Sun. / Ex. Sat. & Sun. as printed; the h (Sunday only) and y (Saturday only) stops run every day the train runs.
- Track (icsub_build, Brendan: "IC electric is essentially a parallel electric railway next to a steam/diesel line"): its own line, tools/icsub_track.py ->
  traces/ic/ic_electric.geojson, drawn solid (electrified) in the IC brown, 50 m east of the steam line from just south of Central Station to Richton, with the South Chicago and
  Blue Island branches. The South Shore runs on it into Randolph Street. electrified.py: the IC suburban lines are electric throughout without marking other track.
- Central Station: the IC's steam / diesel trains run in on the Michigan Central's straight track (owner none: already drawn), and the KMZ's station and yard tracks there
  are left out of the IC graph, so the extra spurs are gone; the steam line is drawn as a main line (dashed), no longer as electrified where it ran under the South Shore.
- Stations: Randolph St., Van Buren St., Roosevelt Rd. (Central Station), 53rd St., 63rd St., Kensington and Harvey shared; the others at Chicago street-grid points on the
  electric line, named as the folder prints them ("39th Street (Oakland)").

## Version 418 (18 December 2026): the Atlanta & St. Andrews Bay, and its through Pullman to Atlanta over the Central of Georgia

- Atlanta & St. Andrews Bay Railway (asab_build), Panama City - Cottondale - Dothan: Official Guide, May 1948 (table dated January 4, 1948; Brendan's image), Nos. 4 and 1
  daily, Central Time. Track: Brendan's Mississippi Rails KMZ and his own trace into Dothan (tools/asab_import.py). Panama City and Dothan at the trace ends; Alford,
  Cottondale, Campbellton at U.S. Cities points moved onto the track; Youngstown by printed mileage (its town point is about 4 km off the line). Colour #12586E (Claude's pick).
- Central of Georgia (cofg_build), Dothan - Albany - Macon - Atlanta: the through Pullman's run from the same table (Albany, Macon and Atlanta printed only; Eastern Time), on
  Brendan's two Central of Georgia KMZs (tools/cofg_import.py). Nos. 4 and 1 run through Panama City - Atlanta (joined at Dothan, real_ends JOINT). Dashed: Dothan, the A&StAB
  station to the C. of Ga. line (0.8 km); Atlanta, East Point to Terminal Station (8.5 km, no trace). Atlanta Terminal Station at Claude's approximate point. Miles not printed:
  from the trace. Colour #6B2FA0 (Claude's pick).

## Version 419 (18 December 2026): Macon - Atlanta a separate train

- Central of Georgia (Brendan): Macon - Atlanta is a separate train, the through Pullman changing trains at Macon. Nos. 4 / 1 now run Panama City - Dothan - Albany - Macon;
  Macon 4.05 a.m. - Atlanta 7.00 a.m. and Atlanta 10.45 p.m. - Macon 2.00 a.m. are unnumbered C. of Ga. trains (numbers not in the table), the Pullman named in their notes.

## Version 420 (18 December 2026): Boston & Maine, first build

- Boston & Maine (bm_build, 16 lines, 407 trips; kind BX, badge B&M): Official Guide May 1948 Tables 6 (Fitchburg route, Boston - Troy - Albany), 7 (Boston - Lowell -
  Nashua - Concord, weekday and Sunday), 8 (Western Route to Portland), 11 (Eastern Route), 12 (Boston - Salem - Beverly), 14 (Boston - Salem - Danvers), 17 (Springfield -
  Greenfield), transcribed from Brendan's page images (tools/bm_gen.py). Trains already drawn by other builds (MEC through trains, the Ambassador, CP Montreal trains) left out
  for now; how to join them is to be settled with Brendan.
- Track: Brendan's Mississippi Rails Boston & Maine KMZ (tools/bm_import.py; pieces completed after 1948 or abandoned before it left out). Claude's joins at Hoosick Falls and
  Troy; Troy - Albany over the NYC's route. Station points: the stations shared with other railways at those railways' points; others at U.S. Cities points moved onto the
  track, Salem, Peabody and Wakefield at Claude's points, the rest by printed mileage. Table 7's Winchester Highlands row moved so the miles run in order.

## Version 421 (18 December 2026): B&M Troy - Albany connections

- B&M Table 6 (Brendan): the Troy - Albany times printed under Nos. 54, 55, 57, 58 and 67 are those of the New York Central's Troy - Albany trains (NYC Table 86 Nos. 705,
  724, 706, 711, 724), so those B&M trains now start or end at Troy Union Station, the connection named in their notes. No. 59 (the Minute Man, Troy 7.50 - Albany 8.15 p.m.),
  with no matching NYC train, runs through to Albany. No. 58's Troy departure read as 12.00 noon.

## Version 422 (18 December 2026): no B&M trains on the Eastern Route north of North Berwick

- Brendan: no trains used the Eastern Route north of North Berwick in 1948. That stretch of the trace (Mississippi Rails "Portland, ME to ME/NH State Line") is left out
  of bm_build's track, so the Table 11 trains join the Western Route at North Berwick for Portland (Table 8 now traces 114.7 mi, as printed; Table 11 114.9 against 111.8).
  No other railway's line used it.

## Version 423 (18 December 2026): Boston North Station on Brendan's track

- Brendan's trace of the North Station approaches (boston_north.gpkg: the station throat, the Western / Eastern Route line north, the Fitchburg line west, the Lowell line
  north-west and the Eastern Route branch north-east; traces/bm/boston_north_brendan.geojson). New assembly pass terminal_track.py (after track_fixes): every line that starts or
  ends at North Station (B&M, Maine Central, CP, Central Vermont: 23 lines) has its route from the station out to the end of the approach it uses replaced by the path over the
  trace, the rest of its chains shifted. North Station's point is the station end of the trace. The GTFS shapes keep the steps' own geometry.

## Version 424 (18 December 2026): North Adams Union Station

- North Adams, Mass. (Brendan): one union station, B&M owner, New York Central (B&A North Adams branch, Table 91) a tenant, at Brendan's point 42 41 49.42 N, 73 06 49.42 W
  (moved onto the B&M track, 17 m). merge_stations joins BM_NORTH_ADAMS_MA and NYC_NORTH_ADAMS_MASS; terminal_track.extend carries the NYC line on from its old end to the
  station (a straight 220 m, drawn solid). Version 423's deploy also fixed: terminal_track no longer needs networkx (the deploy lacks it).

## Version 425 (18 December 2026): joint trains handed off (B&M with the MEC, CV and CP)

- Brendan's general approach to joint trains (18 Dec 2026): like the UP - SP handoff at Ogden, each railway draws a through train over its own track in its own colour,
  and at the handoff the train passes to the next railway; clicking it shows the whole timetable and lights the whole route. New assembly pass handoffs.py (before
  real_ends): the foreign piece is cut at the handoff station (page and feed), its unused stations and track beyond dropped, and joined (next / prev) to the train that
  meets it there (same time at the handoff, else the same number within an hour, else the nearest; days must agree).
- Applied: Maine Central through trains (mec, mec_lw, mec_ro, onmec002n / s) handed off from the B&M at Portland Union Station; the Montreal trains (CV Ambassador
  307 / 332, CP Alouette 211 / 212 and Red Wing 209 / 210) at Concord for now (the B&M north of Concord comes with its tables). 23 joins: MEC 21 / B&M 25, 711 / 1005,
  721 / 1001, 1 / 101, Sunday 14 / 10, 702 / 1042; CP 211 / 5, 212 / 20, 210 / 302, 209 / 325; the rest by the same number.
- bm_build: the trains it left out (SKIP) are now built (24 more trips); ab_lines.IGNORE_DRAWN lets it draw its own track where the cut-back lines used to.
- Not yet: the Mountaineer (mec_mt) still runs over the B&M in MEC colour (to do).

## Version 426 (18 December 2026): B&M Guide Tables 36, 37, 38

- Gloucester Branch (Table 36: Boston - Beverly - Gloucester - Rockport, 50 trains), Manchester and Lawrence Branch (Table 37: rail trains only, the buses left out;
  trains marked "change at Lawrence" entered Lawrence - Manchester), Portsmouth Branch (Table 38: Concord - Manchester - Rockingham - Portsmouth). All on track.
  Readings in the files' heads (No. 1500 non-stop Manchester - Methuen; No. 1502 from Derry; Concord times of Nos. 3600 / 3605 read as connections).
- Brendan (18 Dec 2026): the 1949 public timetable is used only to fill gaps the May 1948 Guide leaves (not imported whole). Table 33 (the Conway branch and the
  Mountaineer) is left for the Mountaineer to-do.
- handoffs.py: the partner must run from the far end (No. 211 had matched a Portsmouth Branch train at Concord).

## Version 427 (19 December 2026): B&M Guide Table 19 (Concord - Plymouth - Woodsville - Whitefield - Berlin)

- Table 19 in eight files: Concord - Plymouth - Woodsville, Woodsville - Littleton - Whitefield - Berlin, Woodsville - Whitefield - Fabyan (the New York trains No. 71 Night
  White Mountains Express, No. 75 / 70 North Wind, No. 76), Sunday Woodsville - Lancaster (Nos. 6051 / 6056). Buses (■) left out. All on track; Ashland, Rumney, Warren,
  Sugar Hill, Jefferson, Randolph by printed mileage (town points off the line); Whitefield - Fabyan forced (traced 18.9 mi by Wing Road, printed 14.5).
- The Alouette (CP 211 / 212) now hands off at Woodsville (B&M Nos. 5 / 20 Concord - Woodsville); Table 19's renumbered trains joined at Concord (313-413, 1-4301,
  402-310, 404-320, 4308-24) and Woodsville (6056-26) in real_ends NUM_JOINS. Shared stations: Woodsville, Plymouth (the CP's), Littleton and Bethlehem, Whitefield, Fabyan
  (the MEC's).

## Version 428 (19 December 2026): B&M Guide Tables 22 and 16; the Ambassador, Red Wing and Montrealer handed off

- Table 22 (Concord - Franklin - Lebanon - White River Jct.) and Table 16 (Connecticut River line: Springfield - Brattleboro - Bellows Falls - White River Jct. -
  Wells River - Woodsville), B&M track only (New Haven / Pennsylvania legs and the CV north of White River Jct. are other railways'). All on track; the CV's own track
  on the line (White River Jct. - Windsor, Brattleboro - East Northfield) drawn in CV colour from its Ambassador line.
- Handoffs (Brendan's joint-train approach): the Ambassador hands off to the CV at White River Jct. (B&M No. 307 / 332 Concord - White River Jct.); its New York section
  (CV 77 / 74) at Springfield (B&M Nos. 777 / 744 Springfield - White River Jct., the summer numbers); the Red Wing (B&M New Englander, Nos. 325 / 302) to Wells River,
  where the CP takes over (CP 209 / 210); the Montrealer / Washingtonian (CV 21 / 20) split at Springfield and White River Jct., the B&M (Nos. 733 / 732) between.
  handoffs.MID: a through line split in two at the B&M's ends (the feed keeps one trip with the B&M stops dropped).
- Table 22 numbers Nos. 313, 310, 320 run on past Concord under the same numbers, so Table 19's 313-413, 402-310, 404-320 are sections (no longer joined).
- Readings: the 6.20 a.m. White River Jct. - Woodsville train has no number printed (unnumbered); No. 727 Valley Express (Fridays June 25 - Sept. 3) first printed at
  East Northfield; No. 75 / 70 North Wind at East Northfield; No. 76 leaves White River Jct. after midnight (Mon and Tue).

## Version 429 (19 December 2026): B&M Guide Tables 20, 23, 26, 27, 28, 30

- Ashuelot Branch (20: East Northfield - Keene), Claremont Branch (23: Concord - Newport - Claremont Junction), Bennington Branch (26: Troy - North Bennington, the Rutland's
  New York trains), Worcester - Peterboro (27), Cheshire Branch (28: Fitchburg - Keene - Bellows Falls - White River Jct., The Cheshire streamliner), Nashua - Worcester
  (30: rail trains only: the State of Maine Nos. 81 / 83 / 88 Worcester - Lowell - Lawrence, joined to Table 8, and motor coaches 3318 / 3327). All on track. Table 21
  (Pemigewasset Valley) is buses only and Table 25 (Maine Central connections) repeats trains already drawn: not entered.
- The Rutland's New York trains (51 / 65 / 52 / 64) split at Troy and North Bennington (handoffs.MID), the B&M (Nos. 5600 / 5606 / 5603 / 5609) between; Table 6's partial
  Nos. 5606 / 5609 moved to Table 26. Troy - North Bennington track from the Rutland's line (the trace lacks the Hoosick Jct. - North Bennington branch).
- bm_build reads on_build's lines from its part (before the assembly cuts) for shared stations and borrowed track. Claude's approximate points: Claremont Junction,
  Peterboro; by printed mileage: Ashuelot, Hinsdale, Warner, Newbury.

## Version 430 (19 December 2026): B&M Guide Table 33 (Conway Branch); the Mountaineer handed off

- Table 33: Dover - Rochester - Sanbornville - Conway - Intervale (Nos. 2917, 2915, 2907 / 2914, 2918, 2956, the Table 8 trains from Boston connecting at Dover) and the
  Wolfeboro mixed trains (Rochester - Sanbornville - Wolfeboro, unnumbered). All on track.
- The Mountaineer (Brendan's to-do): B&M Nos. 2909 (weekdays) / 2951 (Sundays) / 2924 run Boston - Dover - Conway - Intervale in B&M colour and hand off to the Maine Central
  at Intervale (MEC Nos. 166 / 766 / 167 to Littleton and Bethlehem). The B&M prints no times Boston - Sanbornville ("see note"): drawn through.
- By printed mileage: Somersworth, Milton, Union, Ossipee, Mt. Whittier (the MEC point did not fit); Rochester at Claude's point.

## Version 431 (19 December 2026): B&M branches from the April 1949 public timetable

- Brendan (18 Dec 2026): the B&M's April 24, 1949 public timetable (Wikimedia Commons) fills only what the May 1948 Guide leaves out. The Guide's Tables 39 - 51 list
  branches without schedules. Built from 1949 Tables 38 (Boston - Wakefield Jct. - Danvers - Topsfield), 39 (Marblehead - Salem - Boston), 41 (Saugus Branch), 42 (Medford
  Branch), 49 (Swampscott Branch to Marblehead), 66 (Lexington Branch to Bedford, the Paul Revere and the Patriot), 67 (Stoneham Branch), 76 (Boston - Waltham - Hudson -
  Clinton - Lancaster) and 77 (South Acton - Maynard, joined to Table 6's Nos. 5205 / 5202). All on track. Trains carry the 1949 source in their notes; the 1949 holiday signs
  (which name July 4) ignored.
- Buses by 1949, not entered: Amesbury (34), Portsmouth - York Beach (35), Portsmouth - Dover (36), North Berwick - Sanford (33), Lakeport / Alton Bay - Laconia (53),
  Ayer - Nashua (65), Nashua - Milford - Peterboro - Keene (55), Hoosac Tunnel - Wilmington (78). The Suncook Valley Railroad (54) is a separate company: not entered.
- Wakefield Jct.: Claude's 370 m join from the Danvers branch trace to the Western Route. Sources page: the B&M entry.

## Version 432 (19 December 2026): B&M trains drawn twice taken out

- Gloucester trains (Table 36) that are also in Table 12 start / end at Beverly, joined by number to Table 12's Boston - Beverly runs (the Boston - Beverly run was drawn twice).
- Swampscott Branch (1949 Table 49): the trains the Guide's Table 12 carries to Swampscott (Nos. 2203, 2205, 2217, 2219, 2221, 2223 / 2204, 2206, 2208, 2210, 2214, 2220)
  entered Swampscott - Marblehead only, joined by number, with the Guide's days.
- Stoneham Nos. 3404 / 3408: Stoneham - Winchester from 1949 Table 67, on from Winchester by the Guide's Table 7 (its Winchester Highlands start dropped: the trace's branch
  joins at Winchester).

## Version 433 (19 December 2026): the Guide's B&M additional trains filled in from the 1949 timetable

- Western Route additional trains to Reading Highlands (Boston 11.45 a.m., 3.55, 5.17, 8.55 p.m. Sundays; 5.05 workingmen's, 5.20 Mon. - Fri.): the 1949 timetable has
  trains with the same Boston departures (Nos. 1009, 1021, 1025, 1037, 163, 165); their numbers and times between used in place of Claude's estimates.
- Lowell line additional trains Boston 4.30 and 5.00 p.m. "for Winchester Highlands" are the Stoneham trains (1949 Nos. 3413 / 3417, built in V431): the duplicates
  taken out of Table 7, the Stoneham trains given the Guide's days.
- Checked without a match (estimates kept): the Eastern Route additional trains (Boston noon Sat., 8.45 p.m. Sun.; Portsmouth 7.20 a.m., 2.10 p.m., 1.50 p.m. Sun.);
  Reading Highlands 12.31 p.m. Sun. (1949: 12.33).

## Version 434 (19 December 2026): B&M local stations minor; the Woburn extras

- Brendan: the local stops were all shown as major. Claude's B&M transcriptions from Table 16 on and the 1949 tables had marked every station principal; tools/bm_gen.py now
  works them out (the table's ends, a list of towns, and stations the Guide's own bold type marks in Tables 6 - 17); the rest are minor stations.
- The 1949 Lowell-line trains Nos. 3331, 3316 and 3338 are the Guide's Woburn-loop additional trains (Boston 4.05 p.m. to Woburn; Woburn 7.53 a.m. and 5.00 p.m. to Boston):
  not extra service. They now carry those numbers and the 1949 times between (Winchester, Wedgemere, West Medford, Woburn Highlands) in place of Claude's estimates.

## Version 435

- 1949 numbers and running times for four more Guide 'additional trains': Sunday Reading Highlands–Boston (1020), weekday Portsmouth–Boston 7.20 a.m. (224), Sunday Boston–Portsmouth 8.45 p.m. (2025) and Sunday Boston–Salem 8.45 a.m. (2007). The 1949 suburban comparison is finished: Fitchburg, Danvers, Gloucester, Manchester–Lawrence, Lowell and the Eastern and Western Routes now hold every 1949 train that the May 1948 Guide implies; only Sunday No. 1011 (Boston 12.15 – Lawrence 12.50) has no 1948 counterpart and is left out as probably new in 1949.

## Version 436

- The B&M main line's old alignment at Andover (the Andover & Wilmington RR line, abandoned 1848) taken out of the track; the Boston - Dover - Intervale trains (Table 33), which had taken it, now run on the 1848 line (138.7 mi traced against 139.6 printed). Brendan, 19 Dec 2026.

## Version 437

- The Lowell & Lawrence (Lowell - Lawrence direct) taken out of the B&M track: gone by 1944 (Brendan, from a 1944 USGS topo). The State of Maine (Table 30, Nos. 81 / 83 / 3318) now runs Lowell - Lowell Jct. - Western Route - Lawrence, 14.6 mi; Lawrence's mile (Claude's estimate, the table prints none) moved to 58.8 to match.

## Version 438

- Waltham: the Central Massachusetts crosses the Fitchburg main line on a flyover, not a wye (Brendan, 20 Dec 2026). bm_build FLYOVER cuts the graph's ties between the two lines there. The Fitchburg trains (Tables 6, 28) had been running along the Central Mass from the wye east of Waltham and switching back at the crossing; they now stay on the Fitchburg, and Waltham (Fitchburg) is on its own line downtown, no longer beside Waltham North. Waltham (Fitchburg) at Brendan's point (42 22 27.93 N, 71 14 05.45 W).

## Version 439

- The Lake Superior & Ishpeming (shortlines_build: lsi, lsi_mq, lsi_bb): Munising - Lawson - Little Lake - Princeton (Nos. 2 / 3), Lawson - Marquette (Nos. 10 / 11), the Big Bay Branch (Nos. 11 / 12, Tue., Thu., Sat.), from the Official Guide page dated March, 1948 (Brendan's image) and his Mississippi Rails KML; Central time. Eben shares the Soo's Eben Junction station. Iron-ore brown #7A5C1E is Claude's pick. Not drawn: West Yard (No. 11 9.08 a.m., No. 10 5.05 a.m., Big Bay No. 12 12.37 p.m.; no LS&I Marquette - West Yard track on file); dash-only stations Merriam, Munising Junc., Vail, Dixon; the East Branch (no trains). Marquette (LS&I) at the trace's Marquette end (approximate), separate from the DSS&A's Marquette.

## Version 440

- The Duluth, Missabe & Iron Range (shortlines_build: dmir, dmir_vr, dmir_co, dmir_ev): Duluth - Proctor - Iron Junction - Hibbing (Nos. 1 / 2), Duluth - Two Harbors - Allen Junction - Tower - Ely - Winton (Nos. 5 / 6), the Coleraine Branch (Nos. 3 / 4, Alborn - Coleraine, Calumet - Coleraine over the GN) and Iron Junction - Eveleth - Virginia (Nos. 11 / 12 / 14), from the Official Guide tables dated November 30, 1947 (Brendan's images) and his Mississippi Rails KMZ; Central time; iron grey #5A6068 (Brendan's suggestion). Duluth Union Depot shared; its approach drawn as NP track (Brendan: trackage rights; track_fixes OWN_FIX also recolours the CN line's stretch). Hibbing: a GN station (GN_HIBBING_MN) at Brendan's 1948 point, reached by a 1.7 mi dashed link (GN track wanted). Iron Junction at Brendan's point. Two undated 'abandoned' pieces (McKinley, Virginia) kept per the 12 Dec 2026 rule. Tower: the trains run in from Tower Junction and back out. Readings as printed: No. 6 Winton 1.23 - Ely 2.00 p.m.; No. 14 Rainy Junction f1.09 - Largo 1.30 p.m. Not entered: the GN's Mesabi service (buses in 1948).
- Hibbing: the DM&IR trains run into the station over the GN's Hibbing line from the GN track file (traces/gnmw/gn_mw.geojson; Brendan, 20 Dec 2026), drawn in GN colour, in place of the dashed link (Iron Junction - Hibbing now on track, 84.1 mi against 84 printed).

## Version 441

- Three New York short lines (shortlines_build): the Fonda, Johnstown & Gloversville steam train Gloversville - Broadalbin (one round trip, daily except Sunday; the rest of the FJ&G table is motor coaches, Brendan), the Grasse River (Childwold - Conifer, Nos. 2, 5, 6, 7, 8; table of April 25, 1948; Childwold shared with the NYC) and the Norwood & St. Lawrence (Norwood - Waddington, Nos. 2 - 8; table of April, 1948; Norwood shared with the Rutland), from Brendan's Official Guide images and Mississippi Rails KMLs (the FJ&G electric lines left out). Colours teal, forest green, plum: Claude's picks. Readings: N&StL No. 8 Norfolk 12.10 - Norwood 2.30 p.m. (4 mi) as printed; Grasse River West Yard (no times) left out; FJ&G times Eastern (not printed). The Grasse River's key is grsr (grr is the Grand River Railway).

## Version 442

- Trains at the end of their line are drawn standing at the terminal: the consist is pulled back onto the line (there was no track behind the locomotive for the cars, so a train starting or ending at a terminal showed only its number until a few hundred metres out). Brendan, 20 Dec 2026: LS&I No. 11 vanished at Marquette. Every railway.

## Version 443

- LS&I No. 11 (Brendan, 20 Dec 2026): split by days, Tue., Thu., Sat. joined to the Big Bay No. 11 (which now stands at Marquette 8.40 - 8.55 a.m.) and Mon., Wed., Fri. ending at Marquette (it had shown its route on to Big Bay on days the Big Bay train does not run). Page: V442's pulled-back consist taken out (Brendan was not sure of it); instead a train starts at its first arrival (a wait at its first station is shown; 81 trips have one) and cars that would run off the end of the line are drawn at the end, so a train standing at its terminal shows there.

## Version 444

- The Lehigh Valley Railroad (new step lv_build; kind LH, LV red): Official Guide Tables 1, 2, 3 and 5 (April 25, 1948; Brendan's images), transcribed in timetables_lv/ (tools/lv_gen.py).
  - Main line westward and eastward (Nos. 25, 21, 9, 31, 127, 23, 29, 39, 19, 15, 11 / 10, 4, 128, 28, 24, 26, 20, 32), New York (Pennsylvania Station) - Newark - Bethlehem - Wilkes-Barre - Sayre - Ithaca - Geneva - Buffalo; the Maple Leaf Nos. 7 / 8 (not via Ithaca) to Niagara Falls and Suspension Bridge, handed off to CN Nos. 90 / 93 at Suspension Bridge (handoffs.py); the Rochester sections (unnumbered); Hazleton Branch; Auburn & Ithaca Branch Nos. 301 / 302; Cortland Branch mixed Nos. 322 - 325.
  - Track: Mississippi Rails Lehigh Valley (Brendan's KMZ, traces/maritimes/lv.geojson), the PRR Northeast Corridor Penn Station - Newark (nec.geojson), and Brendan's Lehigh Valley Connection at Hunter (PRR track, Brendan 21 Dec 2026); Suspension Bridge - Buffalo on the CN Maple Leaf's route.
  - Shared stations: Pennsylvania Station New York, Buffalo L.V., Depew, Niagara Falls, Suspension Bridge; Newark Penn a new PRR station.

## Version 445

- Allentown, Pa. (Lehigh Valley) at Brendan's station point, 40.6040 N, 75.4643 W (21 Dec 2026; moved about 45 m onto it).

## Version 446

- The Lehigh Valley's Maple Leaf (Nos. 7 / 8) runs New York - Depew - Buffalo. Through passengers change at Depew to the CN Maple Leaf, as the CN train was drawn before (Brendan, 21 Dec 2026). The Niagara Falls and Suspension Bridge times printed in the No. 7 / 8 columns of Table 1 (5.11 / 5.18 a.m., 9.00 / 9.10 p.m.) are the CN train's times and match it, so they are left out of the L.V. trains. The V444 handoff is removed, and the CN line runs to Buffalo L.V. again. The empty Niagara Falls / Suspension Bridge rows are dropped from Table 1 westward.
- Hillside, N.J. is placed on the main line at Brendan's point (40.696711 N, 74.217000 W).
- An unnamed Mississippi Rails spur at Clark - Garwood (40.6338 N, 74.3129 W) is taken out of the L.V. track. Brendan spotted that the trains were taking it. Hillside - Clark and Clark - South Plainfield now match the printed miles.

## Version 447

- Lehigh Valley fixes (Brendan, 21 Dec 2026):
  - Brendan's station points: Slatington (40.7524 N, 75.6048 W), Tunkhannock (41.536667 N, 75.949921 W), Towanda (41.783400 N, 76.442208 W, on the main line by North Towanda, no longer on the spur into the town), and Rochester Court Street (43.153447 N, 77.608231 W). Court Street comes with his approach trace (traces/lv/brendan_rochester_court_st.json).
  - Spencer is placed by printed mileage.
  - Four ties made by tools/mar_import_lv.py are left out (lv_build _DROP). The North Towanda tie (not in the file) is one. The other three were between the branches north of Wilkes-Barre; without them, Wilkes-Barre trains run to Pittston on "Wilkes-Barre existing".
  - The main line now traces 451.6 mi against 447.6 printed (was 458.8). Still longer than printed: Newark Penn - Hillside (the print looks short), and Interlaken - Romulus - Geneva (the print is shorter than the straight line).

## Version 448

- Lehigh Valley Flemington Branch (Brendan, 21 Dec 2026: the explanation of signs marks nothing there as a bus). Table 1's "Arr. / Lve. Flemington" rows (mile 52.7) are entered as unnumbered L.V. trains between Flemington Junction and Flemington: ten out-and-back runs, each meeting the main-line trains in its column (lv_t001f, lv_t001fe, written by hand).
  - The Junction times are estimated (7 minutes for the 1.7 miles).
  - Pairs printed in both tables are entered once.
  - Westward 5.35 / 5.53 and eastward 5.33 / 5.50 are read as one run.
  - Flemington station is at the end of the branch.

## Version 449

- State and province tags (Brendan, 21 Dec 2026: the standing rule had been missed for new states).
  - ", N.J.", ", Miss.", ", Ky.", ", Ala.", ", Fla.", ", Ga.", ", W.Va.", ", NY" and ", ON" were showing on the page (665 name entries, counted line by line).
  - Added to station_names.TAG and the page's shortName, together with the remaining U.S. states, provinces and territories and the postal codes in use (Del., Va., N.C., S.C., Okla., P.E.I., Nfld., N.W.T., Y.T., NJ, PA, QC, BC), so later railways are covered.
  - build.py now checks at every assembly: "state tags: N not hidden", with "!!" naming any tag not on the list, or a difference between the two copies.

## Version 450

- The New York, Susquehanna & Western Railroad (Brendan, 21 Dec 2026; new steps nysw_build and nysw_ferry_build; kind SQ, amber): Official Guide tables dated April 25, 1948, transcribed in tools/nysw_gen.py.
  - Butler and North Hawthorne - Jersey City (the Erie's Pavonia Terminal, Brendan), and the additional service Paterson City (Straight St.) - Susquehanna Transfer. Six lines, 109 trips (weekday, Saturday, Sunday and holiday patterns).
  - Eastern Daylight Saving time as printed, shown four hours earlier. The table names July 5 as a holiday, so Monday runs the holiday service.
  - Track: Mississippi Rails (Brendan's KMZ). Croxton - Jersey City, over the Erie, is a straight dashed estimate. Printed miles fit the track to about 0.1 mile, so most stations are placed by them. Susquehanna Transfer is at Brendan's point (40.776306 N, 74.041889 W). Ridgefield Park is shared with the West Shore.
  - The Chambers Street ferry sailings printed with the trains are drawn as boats, like the West Shore's; the Times Square motor coaches are not drawn.

## Version 451

- The Erie Railroad into Jersey City on Brendan's traces (21 Dec 2026; traces/erie/erie_jersey_city.geojson: Rutherford Jct. - Jersey City and Jersey City track 1), in the Erie's own colour (green, Claude's pick), replacing the dashed estimate. The Susquehanna's line meets it by the "Marion abandoned" piece and a 150 m tie. Butler - Pavonia now measures 36.9 mi, as printed.
- The terminal is called Pavonia Terminal at every zoom and as a destination: the Jersey terminals take their customary names, not the timetable names (Brendan).
- The Chambers Street boats are headed "Erie ferry", in the Erie's colour (they had the Southern Pacific ferry's).

## Version 452

- Ferries run by railway companies are named for the railway (Brendan, 21 Dec 2026): "NYC Ferry" (West Shore, Cortlandt Street and West 42d Street), "SP Ferry" (Oakland Pier - San Francisco), "Erie Ferry" and "GTW Ferry" (Muskegon - Milwaukee car ferries) in the panel, the lists and the landings' boards, in place of "Steamer".
- The West Shore ferries are in the New York Central's colour; they had the Southern Pacific ferry's.

## Version 453

- Boats are headed by the ship's name wherever it is on file (Brendan, 21 Dec 2026): Milwaukee Clipper, Put-in-Bay, the Clarke and Lower St. Lawrence ships, and the river ferries Cite des Trois-Rivieres and Laviolette. "Steamer" stays the default for unnamed boats of non-railway companies and for railways' long-distance boats.
- Boats entered from railway-style tables without a number were headed "Train"; now the ship's name or "Steamer".

## Version 454

- The New York, New Haven & Hartford, first part (Brendan, 21 Dec 2026; new step nh_build; kind NN, the burnt orange its track already had): Official Guide Tables 9, 10 and 11 (April 25, 1948), transcribed in tools/nh_gen.py.
  - New York (Grand Central and Pennsylvania Station) - Stamford - New Haven - Hartford - Springfield, and the New York - Stamford locals with their footnote trains. The three tables print the same trains with different stops: merged, each train drawn once.
  - July 5 is named in the tables: Monday runs the holiday service.
  - All on track: Grand Central - Springfield 134.2 mi, 134.3 printed. Electrified New York - New Haven.
  - The Ambassador (Nos. 66 / 59), the Montrealer (168) and the Washingtonian (169) are the New Haven's own trains between New York and Springfield, joined to the B&M, CV and PRR pieces (handoffs._new_haven).
  - Nos. 384, 52 and 48 become 64, 62 and 58 at New Haven (one train).
  - Held for track: the Boston trains and the branches.

## Version 455

- The New Haven, second part (Brendan, 21 Dec 2026): Official Guide Tables 1, 4, 7, 12, 14, 15, 16, 19, 23, 31 and 32, transcribed in tools/nh_gen2.py and tools/nh_gen3.py.
  - New York - New London - Providence - Boston (Shore Line), with the New Haven - New London and Providence - Boston locals. Each train merged from every table that prints it.
  - Through trains on the Pennsylvania (Table 4): the Colonial, Senator, Patriot and Federal to and from Washington; the Quaker, Pilgrim and William Penn to and from Philadelphia (Broad Street). The Federal's No. 172 leaves Washington the evening before.
  - The State of Maine (Nos. 124, 126, 125) to Worcester, joined there to the B&M's Nos. 81, 83 and 88: one train New York - Portland.
  - Branches: Danbury and Pittsfield; New Canaan; Waterbury, Winsted and New Britain - Hartford; Providence - Worcester; Boston - Blackstone - Willimantic - Hartford - Waterbury.
  - The Springfield - Boston trains of Table 2 are the New York Central's, already on the map.
- Track: Brendan's Mississippi Rails KMZ (tools/nh_import.py, traces/nh/nh.geojson). All on track: New York - Boston 228.8 mi, 229.0 printed; Danbury - Pittsfield, Winsted, Hartford and Willimantic lines within a mile. Short links by Claude at Stonington, Worcester, Willimantic, Pittsfield and New Britain. Broad Street Station, Philadelphia: a dashed straight line from 30th Street (no track on file).
- Electrified: the Danbury and New Canaan branches.
- Bus columns are not drawn; the trains they connect with between Bridgeport and Waterbury are (numbers not printed).

## Version 456

- The New Haven, third part (Brendan, 21 Dec 2026): the Massachusetts branches and Cape Cod, Official Guide Tables 24, 25, 27, 28, 35, 37, 38, 40, 41, 42 and 45, transcribed in tools/nh_gen4.py. The passenger service in the Guide's tables is now all on the map, except the buses and the island steamers.
  - Boston to New Bedford and Fall River, Dedham, North Easton, Needham Heights, West Medway, Greenbush, Plymouth, West Hanover, Braintree, Middleboro, Hyannis and Woods Hole. The same trains recur across the tables: each merged and drawn once.
  - New York - Cape Cod (Table 38): the Day Cape Codder, the Night Cape Codder and the Neptune, renumbered at Taunton and joined there; the Woods Hole sections run from Buzzards Bay.
  - Monday runs the July 5 holiday service, as the signs give it.
- Providence: the old Union Station right-of-way on Brendan's trace, with the station at his point; the relocated line of the 1980s is out.
- Estimated: Atlantic, Norfolk Downs, Wollaston and Quincy Adams (Table 42 names them without times); the Quincy and far-end times of its additional trains; three misprints (No. 721 at Kingston and Cordage, No. 780 at Monument Beach).
- 58 New Haven lines, all on track except the Philadelphia Broad Street approach.

## Version 457

- The Martha's Vineyard and Nantucket steamers (Brendan, 21 Dec 2026: "with the schedule info we have"; new step msl_build, Massachusetts Steamship Lines): Woods Hole - Oak Bluffs - Nantucket and Woods Hole - Vineyard Haven.
  - The eleven sailings printed in the New Haven's Table 38 (Official Guide, May 1948), the only summer times on file; Eastern Standard Time. Each is drawn on the days its connecting train runs (Claude's reading; it may have run on others).
  - The line's own Guide page (April 16 - May 21) and Table 45's May and June boat times are not used. No New Bedford leg.
  - The ships are not named in the tables: "Steamer". Landing points, lanes and the slate-blue livery are Claude's.

## Version 458

- Two New England short lines (Brendan, 21 Dec 2026; shortlines_build, Official Guide, May 1948):
  - The Narragansett Pier Railroad, Kingston - Narragansett Pier, R.I. (new kind NA, sea blue): seven trains each way printed, unnumbered. Brendan's Mississippi Rails KMZ, 8.2 mi traced, 8.0 printed. Kingston shared with the New Haven.
  - The Suncook Valley Railroad, Concord - Suncook - Pittsfield, N.H. (new kind SU, purple): independent of the Boston & Maine since 1924 (Brendan); track from his B&M KMZ, the B&M's as far as Suncook. The Guide prints the end times only; the stops, the numbers 1 - 4 and the mixed trains (Nos. 1 and 4) are from Table 54 of the B&M timetable of April 1949, whose end times are the same. The run south of Suncook and back is the line's switchback at Allenstown. The bus on to Barnstead is not drawn.
- build.py: a part that rewrites the whole stops file (nysw_build) keeps the header row first (the first assembly failed on it).

## Version 459

- Faster start-up (Brendan, 22 Dec 2026: the page must still load at full size; step 1 of 2). Two places in page_template.html compared everything with everything: the meets (each held train against every train) and the "Lines only" cities (each station against every city). Both now look up by station or by name. The results are the same (checked: every trip's meets, all cities, stations and track runs). Ready in 3.0 s instead of 12.6 on the test machine, 11 s instead of 60 with a phone's processor simulated.

## Version 460

- Track detail by view (Brendan, 22 Dec 2026; step 2 of 2 for loading at full size). New coarse.py, used by make_site.py: each main line and steamer lane starts with a simplified route (about a sixth of the points; no point of the line more than 120 m out at the same mileage, so trains too), and its full route sits in site/data/route/<line>.<hash>.json, fetched when the line is in view and the map is zoomed in past DETAIL_K (0.004 px per metre: before the difference could show). Beyond 700,000 points the lines longest out of view go back to the simplified route. All trains, stations and boards are still loaded at the start.
  - Stations stand exactly where they did (the route points either side of each are kept). The thin stretches of mixed-only lines are worked out in coarse.py, as they need the full routes. The single-file page keeps the full track.
  - Checked against Version 458 in the browser: 15,789 stations unmoved, owner and thin lengths the same on every line, eight zoomed-in pictures identical pixel for pixel. A few preset views (Cuba, Panama, Utah, Illinois) are framed up to 12 % differently.
  - First download 3.9 MB compressed (was 8.9); ready in 1.7 s on the test machine (12.6 before Version 459), 4 s with a phone's processor simulated (60). With the data tripled: 3.3 s and 11 s.

## Version 461

- Trains left out earlier and now added, after Brendan asked for other skipped branches like Flemington (22 Dec 2026):
  - Soo Line: Dresser - St. Croix Falls (on_soo_t006f.csv, line onsoo006f), Table 6: one unnumbered train out and back, daily except Sunday, St. Croix Falls ar 3.12 / lv 3.15 p.m.; the Dresser times estimated (2.55, 3.32). On track (the branch was already in the Soo file).
  - Union Pacific: the National Parks Special (up_t004w / up_t004e, lines upmw4w / upmw4e): No. 15 North Platte 1.40 a.m. - Denver 7.45 a.m. (after No. 1 from Chicago; the times between estimated from No. 53's) and No. 16 Denver 5.05 p.m. - North Platte 10.10 p.m. (for No. 2).
  - Consolidated Railroads of Cuba (tools/cuba_conn_gen.py): Brendan's ruling of 8 Dec 2026 (unnumbered connecting trains) was filed for the next cuba_build and missed. Built: Camaguey - Cacocum - Holguin (crrh: Nos. 117, 118, the morning No. 108, ten Holguin connections), Holguin - Alto Cedro - Santiago (crrl: No. 78, the evening No. 108, the afternoon train, four San Luis - Santiago locals that had also been missed), Alto Cedro - Antilla (crra, twelve connections), Velasco - Cunagua (cnrc, four). Light figures A.M., bold P.M. Junction times not printed are estimated. Cunagua traces 20.1 mi against 13.0 printed (the branch leaves the main line west of Velasco in OSM).
  - Gulf Coast Lines Nos. 34, 35, 37, 38 Baton Rouge - New Orleans over the Illinois Central (ict040gcl), held by Claude since V415: built on IC track in IC colour.
- Scans reread for skipped branches (all the UP pages from 843 on, the Milwaukee Road tables and the NYC tables but the main-line, Harlem and Hudson commuter ones): nothing else missing; the unnumbered columns left out are buses by the pages' signs. No other line changed.
- New tools: coverage.py (timetable files against the map), find_doubles.py (one train drawn twice: 473 pairs before handoffs).

## Version 462

- Unnumbered connecting trains (Brendan's ruling of 8 Dec 2026, filed for the next on_build run and not applied in Version 461): the eight Lunenburg runs (CN Table 9), the two Midland runs (Table 126) and the Camp Borden run (Table 137) no longer carry the number of the train they meet; the connection is in the note. The Ontario Northland Cochrane sections and Soo Line No. 5 have numbers of their own and keep them. Still to do when those steps are rebuilt: TODO, Work for Claude.

## Version 463

Trains drawn twice (Brendan, 22 December 2026). The Guide repeats a train's times in every table that uses it, under other numbers too; the map drew each printing. New pass doubles.py (after real_ends):
74 trains taken out and 92 cut back to the part they ran by themselves; 245 stops printed only in the second table given to the train that is kept; the note of each says which train it ran with. Matched by
printed times, never by number. New York Central: the Paul Revere with the Water Level from Albany, 111 / 11, the Detroit - Toledo - Cleveland and Indianapolis - Cincinnati / St. Louis sections, the Niagara Falls
connections (Table 53 trains, repeated in 17 main-line columns), Catskill Mountain trains from Kingston, Lake Mahopac trains from Golden's Bridge, the Pittsfield - Chatham repeats, No. 52 by the Old Road. The D&H and
Rutland Montreal trains share one N.Y.C. train below Troy (Table 7, Nos. 62 and 144); No. 7 starts at Albany and Rutland No. 65 at Troy. Also UP (Salt Lake City - Pocatello and branches), SP, GN, NP, Milwaukee / DSS&A,
CN, CV, CP, IC, B&M, Cuba, Guatemala. Track drawn by a line that was cut is handed to another line on it.
Days corrected in the N.Y.C. tables: 34 trains that the table says do not run July 5 no longer run that Monday, and Nos. 100 and 120 run only then; Nos. 537, 545 and 557 do not run on Sunday; trains that ran only on May 28, July 2 and September 3 are out.
New tools: find_shadows.py (trains side by side minute by minute), check_undrawn.py.

## Version 464

Buffalo times that were ours, not the Guide's, no longer shown (Brendan, 22 December 2026). The New York Central's limiteds that ran through Buffalo without stopping (Nos. 1, 2, 25, 26, 28, 57, 58, 66, 67, 68, and
The Detroiter, 47 / 48) had an estimated time there, added in V387 to join their two pieces. passing.py marks it as a passing point: the trains run as before, but Buffalo is not in their timetable, not on their route
as a stop, and they are not on Buffalo's departure board; "Next" names the next real stop. In the feed no boarding or alighting is allowed there.
Nos. 12 and 82 checked against the scans (TODO).

## Version 465

The New York, Ontario & Western (Brendan, 22 December 2026: his image of the Guide page and Mississippi Rails KMZ). New step nyow_build, two lines: Table 1, Weehawken - Middletown - Summitville - Liberty - Cadosia -
Walton (Nos. 11 and 6 daily except Sunday, 37 and 12 Sundays), and Table 2, Walton - Delhi (801, 802, daily except Sunday). North of Walton and Tables 3 - 8 are freight only: not drawn; Monticello is by taxi. Weehawken -
Cornwall over the New York Central's West Shore by trackage rights. 179.1 mi traced, 179 printed; 16.7 against 17 on the branch. Stations at the O&W Railway Historical Society's mileposts. The connecting ferry sailings
join the N.Y.C.'s (nyc_ferry_build: three new, two on more days).

## Version 466

The Delaware, Lackawanna & Western, main line and branches (Brendan, 22 December 2026: his images of Guide pages 146 - 151 and Mississippi Rails KMZ). New step dlw_build, 14 lines: Table 1, Hoboken - Scranton -
Binghamton - Buffalo by Morristown and by Boonton, the old road Dover - Washington - Portland (mixed No. 47; 585 / 586 Delaware - East Stroudsburg), the Interstate Express Scranton - Binghamton; Tables 8 and 9, Binghamton -
Syracuse - Oswego; Table 10, Binghamton - Utica; Table 11, Scranton - Northumberland - Sunbury. Buffalo is the Lackawanna Depot the lake steamers use, at Brendan's point; Utica the Union Station. Traced miles against printed: Hoboken -
Scranton - Buffalo within 1 per cent, Scranton - Sunbury 82.3 / 82.3. Trains whose stops differ by day are entered once for each (Nos. 5, 7, 8, 1906); Monday 5 July as the signs say. Hoboken - Morristown - Dover is
drawn as electrified. Northumberland - Sunbury (1.7 mi, Pennsylvania track) is dashed. The suburban tables (3, 4, 6, 16, 17) follow.

## Version 467

The Lackawanna's suburban service (Brendan, 22 December 2026; Guide Tables 3, 4, 6, 16, 17; tools/dlw_sub_gen.py, whose notes list every choice): 441 trains in 11 more lines of dlw_build. Boonton line to Dover, Netcong and
Washington; the Sussex Branch to Branchville; Montclair; Morristown and Dover; Gladstone. The 367 trains inside the electric district are motor trains (Brendan); Montclair and Gladstone branches drawn electrified. Monday 5 July runs the
Sunday schedule (the table's note). A train printed in two tables is entered once: beyond Dover Table 6 repeats Table 3's trains; Gladstone trains with a Morristown train's times start or end at Summit. The "additional trains" of the
footnotes have only their first time printed: the rest is estimated from the locals, and they carry no number. New step dlw_ferry_build: the DL&W ferries Hoboken - Barclay Street and Christopher Street, 370 sailings (those printed).
Hoboken Terminal at Brendan's point (40 44 05.57 N, 74 01 39.24 W).

## Version 468

The New York, Susquehanna & Western's 800-number trains, Paterson City - Susquehanna Transfer (with the few that go on to Hawthorne and North Hawthorne or run short to Hackensack), are drawn as motor trains (Brendan, 22 December 2026). The Butler and
Pavonia Terminal trains (900 numbers) are unchanged.
The Lackawanna runs into Sunbury by trackage rights over the Pennsylvania: Brendan's trace (Sunbury - Whetham, traces/prr/), drawn as Pennsylvania track in place of the dashed line from Northumberland.

## Version 469

Lackawanna station points (Brendan, 22 December 2026): Northumberland is the Pennsylvania's station, at the end of the DL&W trace (the DL&W comes in facing west, so its Sunbury trains reverse there); Washington, N.J. at the diamond (40 45 30 N, 74 58 06 W);
ferry slips at Barclay Street, Pier 15 (40 42 53.17 N, 74 01 02.12 W) and Christopher Street, Pier 44 (40 43 59.06 N, 74 00 50.34 W). The D.&H. and DL&W stations at Binghamton and Scranton are separate (confirmed).

## Version 470

Two railways of mixed trains (Brendan, 22 December 2026: Guide pages and Mississippi Rails KMZs; tools/tpw_gbw_gen.py). The Toledo, Peoria & Western (tpw_build; table dated September 1942, still in the May 1948 Guide): Effner - Peoria
Yard (Nos. 24, 25, not on Saturday nights), Peoria - La Harpe - Keokuk (120, 122, 123), Hamilton - Warsaw (101, 102); 107.7 mi traced against 108.0 printed, 112.3 against 112.8; Peoria - Hollis over the Peoria & Pekin Union (union colour).
The Green Bay & Western (gbw_build; August 17, 1947): Green Bay - Wisconsin Rapids (7, 8), Wisconsin Rapids - Winona (5, 6), daily except Sunday; 96.0 against 95.5 and 117.9 against 118.4. Freight-only branches not drawn.
Dashed for want of track: Hamilton - Keokuk (the Mississippi bridge, 1.1 mi) and the last mile into Winona.

## Version 471

The Wabash and its subsidiary the Ann Arbor, in the Lehigh Valley's red (Brendan, 22 December 2026: Guide pages 249 - 253 and the Ann Arbor's page, Mississippi Rails KMZs; tools/wab_gen.py, aa_gen.py, wab_build). Wabash: St. Louis - Decatur -
Chicago, Detroit and Toledo; St. Louis - Kansas City, Omaha and Des Moines; Columbia; Decatur - Hannibal (motor trains); Gary - Montpelier (mixed). Ann Arbor: Toledo - Frankfort (table still dated June 24, 1945). The columns headed "Fht." are
transcribed but not drawn until Brendan rules. Chicago: Brendan's trace to the C&WI at 76th Street, then the C&WI main from his GTW export; his B&O Chicago Terminal trace (Clarke Junction - State Line) is filed, no passenger train in these tables
uses it. St. Louis: by Delmar, Wellston and the Merchants Bridge. No. 11 / 14: the through train is the Omaha one, the Des Moines part runs from Moberly. New step ann_ferry_build: the Ann Arbor's Lake Michigan car ferries (Kewaunee, Manitowoc,
Manistique, Menominee), arrivals estimated from the printed running times. The City of St. Louis runs through between St. Louis and Denver (Wabash - Union Pacific at Kansas City); the U.P. had the name on No. 39, it belongs to No. 9 (page 841 scan).
The T.P. & W.'s Hamilton - Keokuk bridge is now on track, from the Wabash KMZ.

## Version 472

Two railways side by side are both drawn (Brendan, 22 December 2026: the Wabash vanished beside the Illinois Terminal west of Decatur). The builders treated any line within 20 m of track already drawn as the same track, whoever owned it. New assembly
pass parallel.py draws 124 km of it again (Wabash and New York Central beside the Illinois Terminal, New York Central beside the Canadian National, and others) and the page moves such a line and its trains up to 3 px aside so that neither covers the other. The Western
Pacific - Southern Pacific paired track stays as it was. Detroit: Fort Street Union Depot (C&O and Wabash jointly, Pennsylvania a tenant) at Brendan's point, by his trace along the river. The Chicago - Detroit trains of Wabash Table 13 run whole: new line prr_t013, Fort
Wayne - Chicago Union Station over the Pennsylvania, dashed (no track on file). Names from the consolidated Tables 1, 2, 3, 10, whose times all agree: Detroit Limited, Detroit Special, St. Louis Special, St. Louis Limited, The Red Bird, The Chicago Arrow, The Detroit
Arrow. Nos. 1 and 4 at Fort Wayne: the through train is the Chicago one, the St. Louis train starts and ends there. Delmar station at Brendan's point. The "Fht." columns are left out for good (his ruling).

## Version 473

Kansas City, Toledo and Winona (Brendan, 22 December 2026). Kansas City: his trace Birmingham - Hannibal Bridge (two parallel tracks, one the Wabash's, one the Burlington's; the Wabash's is drawn), then the Kansas City Terminal (his Mississippi Rails KMZ, traces/kct/)
into Union Station from the west; St. Louis - Kansas City 277.9 miles traced, 278.1 printed. The U.P. joins the Terminal at Armstrong and enters from the west too (up_build), no longer by a dashed line. The stop shown as "Kansas City (UP)" is the table's own row
Kansas City, Kan., two miles out: now "Kansas City, Kansas", on the Terminal's track by printed miles. Toledo: the Wabash into Union Station by his trace; the station's mark at his point (station_names.MARK), an N.Y.C. property with the Wabash, B&O and C&O as tenants;
the Ann Arbor's station is Cherry Street Station. Winona: the G.B.&W. to its station by his trace; the bridge, the line west of the Burlington and the station joint with the C.B.&Q. (union colour). Wabash Table 24 is freight only: left out.

## Version 474

Queued fixes (Brendan, 22 December 2026: "go ahead with any other ripe fixes"). East St. Louis: the Relay Depot at his point; the St. Louis - Carbondale trains (I.C. Tables 4, 10) run by the MacArthur Bridge to the Relay Depot, reverse there and go on by the I.C.'s own line to
Belleville; they had been drawn past Valley Junction with the stop two kilometres south. Chicago: the Big Four and Michigan Central trains use the steam / diesel track between Kensington and Central Station, not the electric one; 87th and 91st Street are shown
as South Chicago; the I.C. electric trains are called Illinois Central Electric instead of Motor train. The Hagerstown & Frederick is Potomac Edison, its 1948 name, in blue (Claude's pick). Boat landings in cities with a railway station show the pier alone at
close zoom. Green Bay: the G.B.&W. station by his trace; its depots are its own but for Winona (C.B.&Q.) and Merrillan (C.&N.W.), so Black Creek and Amherst Junction are no longer shared with the Soo Line. Geismar and Ethel, La., checked: the
stub-end runs agree with the printed miles.

## Version 475

Illinois Central Table 40 (Brendan, 22 December 2026): Geismar, La. moved to the main line, by its printed mileage: the branch it stood on is an industrial spur built after 1948. Ethel, La. at his point on the main line (30 47 24.19 N, 91 7 52.82 W), from
topographic maps of the time. Trains no longer run out and back at either. St. Gabriel falls back beside its town; Baton Rouge - Burnside 28.0 miles traced, 27.9 printed.

## Version 476

The Pennsylvania's track is in (Brendan's Mississippi Rails KMZ with his edits, 22 December 2026; tools/prr_import.py, traces/prr/): 11,680 miles, 88 lines gone before 1948 left out by the years in the file's own descriptions, joins at junctions and union
stations in prr_links.geojson. First uses: the Wabash's Chicago - Detroit trains run Fort Wayne - Chicago on it (148.1 miles traced, 148.0 printed), no longer on straight dashed lines, and the New Haven's Philadelphia trains reach Broad Street Station on it.
The Pennsylvania's own trains wait for the Guide's tables. New rule: Corridor trains that go on to another railway carry that railway's colour.

## Version 477

The Pennsylvania Railroad's trains (the Official Guide of May 1948, pages 270 - 341, tables of April 25, 1948; Brendan's images): some 1,100 of them on 84 lines, from New York, Philadelphia and Washington to Chicago, St. Louis, Cincinnati, Louisville, Cleveland, Detroit, Buffalo, Erie and Mackinaw City, with the Delmarva Peninsula, the New Jersey shore and the suburban lines of Philadelphia, New York, Baltimore and Pittsburgh; and the Schuylkill line to Reading (pages 357 - 360).
Each train was put together from its division tables (tools/prr_lines.py): columns with one number that meet at a station within 75 minutes are one train, with every stop its tables print. The stations are laid along Brendan's track by the printed miles (tools/prr_places.py); the traced and printed miles agree within about one per cent on nearly every line. Only 47 miles are straight dashed estimates or borrowed joins: Huntingdon - Mt. Dallas (the Huntingdon & Broad Top Mountain), Norwood - Winton Place and the last mile into Louisville.
The Pennsylvania-Reading Seashore Lines (pages 351 - 356) with the New York - Atlantic City trains, by Brendan's Camden and Winslow Junction traces; the shore trains divide at Tuckahoe and Wildwood Junction. Colour between the Pennsylvania's red and the green the Reading is to have. The Pennsylvania's Camden ferry, the 94 boats printed with the trains.
The trains New York - Washington that go on over the Atlantic Coast Line, the Seaboard and the Southern carry those railways' colours (which is whose is Claude's reading of Table 20: the Richmond station used). The New Haven's and the Central Vermont's through trains stay theirs.
Electric track New York - Washington, Philadelphia - Harrisburg, South Amboy and the Philadelphia suburban lines; the electric suburban trains are motor trains.

## Version 478

The Long Island Rail Road (the Official Guide of May 1948, pages 343 - 350, Tables 243 - 254; Brendan's images): 1,351 trains on 22 lines, New York (Pennsylvania Station) and Brooklyn (Flatbush Avenue) to Montauk, Greenport, Port Jefferson, Oyster Bay, Babylon, Hempstead, West Hempstead, Long Beach, Far Rockaway, Rockaway Park and Port Washington, all on the trace. The Guide prints it in daylight time; it is drawn at the right hour beside the Pennsylvania's standard time.
The tables do not say whether the New York or the Brooklyn part of a train is the one that ran through past Jamaica, and print one city train under several branches. Each city train is drawn once: it goes on over the branch whose other city part is already spoken for, and otherwise runs to Jamaica (Claude's sharing out). Where only leaving times are printed (Port Washington, West Hempstead, Rockaway Park and the lists of additional trains) the other times are estimated.
The trains round the Rockaway loop, printed once outward and once inward under two numbers (1126 / 1127), are one train that changes its number at Far Rockaway: 55 of them. Trains wholly in the electric district are motor trains.
The Pennsylvania's Princeton shuttle (79 trips), and its Belvidere train on to Delaware, N.J., where it joins the Lackawanna's 585 / 586 for East Stroudsburg.

## Version 479

The summer trains to Maine (the Official Guide of May 1948, page 284; Brendan's image): The East Wind (192 / 193, daily), the Bar Harbor Express (184 on Monday, Wednesday and Friday, 185 on Sunday, Tuesday and Thursday) and the Down Easter (122 on Friday, 123 on Monday and Sunday, with its Plymouth, N.H., section), by the New Haven to Worcester and the Boston & Maine by Lowell and Dover to Portland, joined to the Maine Central's trains for Bangor, Ellsworth and Waterville. Worcester and Lowell times of the night trains are estimated: the table prints none.
South of New York the East Wind's cars ran in the Pennsylvania's own trains (202, 182, 137, 227; the printed times are the same), so it starts and ends at New York; the Bar Harbor Express runs through to and from Philadelphia.
The name Down Easter taken off two Pennsylvania trains, 122 and 123, that only share its numbers.

## Version 480

The Pennsylvania corrected (Brendan, 22 Dec 2026).
Missing trains: the expresses' New York - Philadelphia part stands only in the condensed Table 13 (the Broadway Limited began at North Philadelphia), Nos. 108 and 161 only in Table 19; the Montrealer and Washingtonian now carry the Pennsylvania's stops Washington - New York. Also found missing by a new check (tools/prr_audit.py: every printed column against one train on the map): No. 11 Pittsburgh - Columbus, No. 155, the Grand Rapids trains 506 / 509 / 510 / 537, a Marion - Chicago piece. The New York - Atlantic City trains 1070, 1073 and 1077 run through Burlington - Haddonfield.
30th Street has two levels: trains to Broad Street and Suburban Station use the upper, east and west; through trains the lower, north and south. Broad Street and Suburban Station at Brendan's points on their own tracks.
Track: the Bala - Ardmore line of before 1850 out; Brendan's curve onto the Harrisburg bridge and his New Castle wye in; expresses kept to the main line (Trafford, Wilmerding, Conemaugh, Wilmington); the Lower Montauk line out (no wye to the East River tunnels). Buffalo trains into Central Terminal over the New York Central (joined where the two cross: Claude's estimate). Camden - Millville electric. The way into Chicago Union Station from 16th Street in the joint colour. Englewood Union Station.

## Version 481

Trains that ran in and out of a branch at a junction (Brendan, 23 Dec 2026, Frankford Junction): the station stood on the branch. Moved to the junction itself: Frankford Junction, Sea Girt, Glassboro, Winslow Junction, Jamesburg, Morrow, Bradford, Hudson and Ravenna (the printed miles agree). The Chestnut Hill trains have their own platforms at North Philadelphia, on the curve. Winslow Junction has a short link from the main line to the Cape May line (Claude, estimated).
Nineteen westbound expresses, the Broadway Limited (29) among them, were drawn down to 30th Street and back though they pass it by; 710 and 732 into Exchange Place by way of Pennsylvania Station: both corrected.
Left as real reversals, the printed miles agreeing with the station: Logansport, Emporium, Baltimore (Harrisburg - Washington trains), Lock Haven, Bellefonte. tools/find_reversals.py lists places where a line turns back on itself.

## Version 482

The Huntingdon & Broad Top Mountain Railroad (Brendan's track and Official Guide table of April 25, 1948): Huntingdon - Saxton - Mt. Dallas, eight trains with every stop, steel blue (Claude's pick). Nos. 2, 22, 3 and 23 go through to and from Bedford as the Pennsylvania's 776, 780, 777 and 779, joined at Mt. Dallas; the straight estimate is gone.
Three pieces of track at Pittsburgh from Brendan (Mississippi Rails, Pennsylvania state file): the west leg of the Brilliant Cut-off at East Liberty and its curves to the Allegheny Valley line and to the Aspinwall side. The Oil City and Apollo trains (Tables 135 and 141) now run by the main line through Shadyside, Roup and East Liberty and over the cut-off, no longer along the river.

## Version 483

Englewood Union Station, Chicago, at Brendan's point (41 46 46.92 N, 87 37 36.84 W; 23 Dec 2026), where the New York Central and the Pennsylvania meet; each railway's trains stop on their own track beside it. It had stood about 300 m to the north-west (Pennsylvania) and 370 m north (New York Central). South Chicago (both railways) and the Pennsylvania's Whiting and Indiana Harbor, placed by printed miles, moved a little with it. The Wabash's own 63d Street station is unchanged. No. 710 stays on Monday 5 July (Brendan).

## Version 484

The Reading (Brendan's images of pages 357 - 371 and his KMZ, 22 - 23 Dec 2026): 544 trains on 20 lines, 301 stations, all of Tables 1 - 19 and 21; green #3a8a2e. New York - Philadelphia by West Trenton, Philadelphia - Reading - Pottsville, Shamokin - Williamsport, Allentown - Harrisburg, Bethlehem, Newtown, New Hope, Lancaster, Coatesville, Slatington, the Perkiomen Branch, Lebanon - Lykens (Saturdays) and the electric suburban lines (356 motor trains). The B. & O.'s sixteen trains Communipaw - Wayne Junction - 24th and Chestnut Streets, in the B. & O.'s blue, by the Cheltenham cut-off and Brendan's trace.
Monday July 5 has the Sunday and holiday trains (the Guide names Independence Day 'or days celebrated as such').
Bound Brook - Communipaw, the Central R.R. of N.J., is a dashed estimate until its track comes. Notes on what is estimated: TODO, The Reading. The Pottstown - Barto mixed trains do not run in the week.

## Version 485

The Central R.R. of New Jersey's track (Brendan's Mississippi Rails KMZ, 23 Dec 2026; 114 pieces with the Lehigh & Susquehanna, traces/cnj/) replaces the straight estimate Bound Brook - Communipaw: the Reading's and the B. & O.'s New York trains run on it, 90.2 miles Reading Terminal - Communipaw against 90.3 printed. The rest of the system waits for its Guide pages.

## Version 486

The Long Island Rail Road's folder LI-8 (July 19, 1948, from trainsarefun.com; Brendan, 23 Dec 2026). Long Island City - Hunterspoint Avenue - Jamaica: 16 weekday trains without numbers, three of them by the Lower Montauk line (Penny Bridge, Haberman, Fresh Pond, Glendale, Richmond Hill), as steam trains. The Far Rockaway Branch is taken from the folder in place of the Guide's January tables: all trains numbered with every stop, the Sunday trains no longer estimated; the folder's notes settle which part runs through at Jamaica. New stations Wave Crest, Frank Avenue, Locust Manor. Connecting trains a few minutes apart in the two sources are one train. The New York Connecting Railroad's colour is kept to its own length, Sunnyside - Hell Gate - Port Morris (Brendan's map): the Bronx north of it is the New Haven's, the East River tunnels and Sunnyside the Pennsylvania's. The tunnels are one alignment (two before), and no train gets from them onto the Lower Montauk line.

## Version 487

The curve at the Falls of Schuylkill, Philadelphia, between the Reading's line on the west bank and the Port Richmond Branch, on Brendan's trace (23 Dec 2026; traces/rdg/brendan_falls_curve.geojson): the B. & O.'s New York trains take it in place of a sharp corner.

## Version 488

The Central Railroad of New Jersey (Brendan's Guide pages 375 - 382, 23 Dec 2026; timetables_cnj/, tools/cnj_gen, tools/cnj_lines.py, cnj_build.py): 287 trains on 14 lines, New York (Communipaw) - Allentown - Mauch Chunk - Scranton, the suburban trains to Dunellen and Raritan, the shore trains to Bay Head Junction, Atlantic Highlands and Highlands, Barnegat, Freehold, Flemington, Chrome, Newark and Kearny; Monday July 5 has the Sunday and holiday trains. The New York - Harrisburg trains run through on the Reading at Allentown, the Philadelphia - Scranton trains at Bethlehem. The ferry Liberty Street - Communipaw (cnj_ferry_build.py), the boats printed with the trains. The New York & Long Branch (pages 383 - 386) drawn as joint track; its pages take the Pennsylvania's 707, 710, 712, 730, 731, 734, 735 and 739 off Monday July 5. The Reading's Trenton locals end at Bound Brook, where the Jersey Central's trains connect.

## Version 489

The Jersey Central's Liberty Street ferries in its blue: the boats' hulls and their label, which had fallen back to the Canadian Pacific's red (Brendan, 23 Dec 2026). The Pennsylvania's Camden ferry had the same fault in its label: now the Pennsylvania's colour.

## Version 490

The Hudson & Manhattan Railroad (Brendan, 23 Dec 2026; hm_build.py): Hudson Terminal - Newark, Hudson Terminal - Hoboken, Hoboken - 33rd Street and Journal Square - 33rd Street, 8 lines (one a direction), about 1,620 trains a weekday. The Official Guide prints only running times and headways, so the trains are SIMULATED (choices listed at the top of hm_build.py: heavy hours 7.00 - 9.30 a.m. and 4.30 - 7.00 p.m. daylight time, 3 minutes, Newark 6; by day 6, Newark 10; evenings, early mornings and Sundays 10; midnight to 5 every 30; Monday July 5 as a Sunday). The Newark trains are fitted to the Hudson Terminal times printed in the Pennsylvania's Table 21 and the Lehigh Valley's Table 1 (timetables_hm/newark_connections.txt). Track: New Jersey D.O.T.'s PATH line (Brendan); Hudson Terminal's loop at Church Street estimated; west of Waldo on the Pennsylvania's track. Rapid transit style, dark grey.

## Version 491

Birdsboro, Pa.: the Reading had two stations (Brendan, 23 Dec 2026; pointed out by Charles Fulton, @goodbyeplease.com on Bluesky). The Philadelphia - Reading main line's stands north of the Schuylkill, at Brendan's point (40 16 13.44 N, 75 48 30.48 W), the Wilmington line's in town (40 15 48 N, 75 48 29 W). One point in town had sent the main line's trains over the river and back. The Coatesville trains take the east leg of the wye, on Brendan's trace (traces/rdg/brendan_birdsboro_wye.geojson).

## Version 492

The limits of the Pennsylvania's electrification (Brendan, 23 Dec 2026, from the railway's map of its electrified lines, January 1, 1947; private repo scans/og1948_prr/prr_electrified_lines_1947_map.png): added Monmouth Junction - Jamesburg - Perth Amboy, Lancaster - Columbia, Harrisburg - Lemoyne - Wago Junction on the west bank, the Delair bridge (Frankford Junction - Delair) and Delair - Pavonia. electrified.py can now end a stretch at a point between stations. Nos. 2500, 2507, 2509 and the Trenton - Jamesburg 814 and 815 now run wholly under the wires: motor trains, by the standing rule.

## Version 493

The Baltimore & Ohio (Brendan's Guide pages, Tables 1 - 58, and Mississippi Rails KMZ): bo_build, 34 lines, 184 trains, Philadelphia - Washington - Pittsburgh - Chicago, Cumberland - Cincinnati - St. Louis, Cincinnati - Toledo - Detroit, Pittsburgh - Buffalo and the branches; joined at Philadelphia to the trains from Communipaw (rbo_001). A train with no time at the station where two tables meet (Nos. 1, 3, 5, 25, 75 ... at Cumberland) is joined by its number, the miles and the clock. The Pittsburgh & Lake Erie's 23 and 24 are the Washingtonian (B. & O. 21, 22) and are drawn once. Dashed for want of track: the Erie Youngstown - Cleveland, New Albany - Louisville, Guyandotte - Kenova, West Marietta - Marietta. The Howard Street Tunnel wires, Camden Station - Waverly. Louisville: Central Station at the 7th Street depot, for the Illinois Central too. The Staten Island Rapid Transit (sirt_build), electric, in the B. & O.'s colour under its own label: St. George - Tottenville leaving times printed, running times estimated; South Beach and Arlington simulated ('at frequent intervals').

## Version 494

Baltimore & Ohio corrections (Brendan, 23 Dec 2026). Trains for the P. & L. E. Station at Pittsburgh ran up to Glenwood and Hazelwood and back: Table 8 is now laid twice, by the P. & L. E. (08p) and by the B. & O. Station (008). Trackage rights over the Pittsburgh & Lake Erie from McKeesport to New Castle Junction only; the B. & O.'s own track beyond, and its New Castle stop at the junction. His Washington wye (Metropolitan Branch) and Chicago wye (Western Avenue). Cleveland: into the Union Terminal tracks from the south-east at his point (his best guess). In-and-out moves taken out at Clarksburg, Millwood and Monroe, Mich. (the last for the N.Y.C. too, nyc_lines HAND). Washington: one line, in the joint colour, from the B. & O. / Pennsylvania junction into Union Station for every railway (terminal_track.washington).

## Version 495

The Laurel Line, the Lackawanna & Wyoming Valley Railroad (Brendan's Official Guide image and OpenStreetMap export, 24 Dec 2026): lwv_build, Scranton - Pittston - Wilkes-Barre, 36 trains south and 37 north on weekdays from the printed leaving times and the specimen train's running times; Sundays simulated hourly (the Guide says only 'Frequent Sunday Service'). Laurel green, Claude's pick.

## Version 496

Three Pennsylvania short lines (Brendan's Official Guide images, KMLs and Overpass export, 23 Dec 2026), in shortlines_build: the Monongahela Railway, Brownsville - Morgantown - Fairmont (No. 806 through from Pittsburgh with the Pennsylvania's 806, No. 833 on to Pittsburgh as its 815; flag stops without a printed time estimated), the Ligonier Valley, Latrobe - Ligonier (13 trains; the additional Sunday trains' stops estimated), and the Unity Railways, Unity Junction - Renton (one train each way). The Pennsylvania's Brownsville trains now cross the river at Brownsville Junction to the station shared with the P. & L. E. and the Monongahela.

## Version 497

24 December 2026. Brendan's list of 23 December (page fixes, water, an error scan, a shorter to-do list, credits).

Page
- "Hide boxes" / "Show boxes" no longer moves the map; nor does turning a phone or resizing the window.
- "On the line" lists what is on the part of the map in view: up to 40 trains by railway; more, and the railways with their counts, busiest first, each opening to its trains. The panel changes only
  the rows that differ. A rebuild costs 2 - 8 ms (it was about 90 ms, once a second), and a frame looks only at the trips of its ten minutes.
- Newfoundland summer time is out of the clock menu; the trains and boats printed in it are shown in Newfoundland standard time, and say so.
- Views added: New York and New Jersey, New England, Boston, Philadelphia, Pittsburgh, Ohio - Indiana - Michigan; Baltimore and Annapolis takes in Washington.

Water (basemap/patch_water.py, basemap/sources/water_patches/)
- The coast from Barnegat to Portsmouth, N.H., with New York and Boston harbours, from GSHHG full resolution fitted to the two cities' own shorelines.
- The Yukon in Alaska, the Tanana below Nenana and the Nenana (World Data Bank II). The other Alaskan rivers stay out.

Boats (boats.py, tools/boats_afloat.py, boat_fixes.json)
- 1,040 stretches where a boat cut across land now go round by water; every boat line is measured on the ground (the ripe item: distances were 10 - 32 per cent long in the east).

Stations and track
- About 390 station placings of small U.S. towns that stood 2 - 10 km out moved to their towns (station_moves.py, tools/town_moves.py; GeoNames): Palmdale, Lancaster, Kokomo, Grants Pass, Del Rio,
  Roundup, Mobridge ... Impossible hops went from 30 to 20 with this and the readings below, none new.
- About 100 stations that two tables put at two places on one track are at one.
- 378 out-and-back pieces of track that no train needs cut (155 km; spikes.py).

Readings corrected
- Milwaukee No. 11, The Sioux: Marquette - Murdo was twelve hours out (a.m. for p.m.); it reaches Rapid City at 9.00 p.m. of the same day. B.&M. 5551 (Cheshire Branch) and 2559 (Gloucester
  Branch): the same slip.
- S.P. Tables 54, 57, 64, 68, 73, 74, 77 and 119 read again against the scans: rows one off, miles and times wrong. New stops: Runge, Simonton, Fulshear, Flewellen, Gaston, Clodine, Alief,
  Jeannetta, Bellaire, Hills, Daffan, Pasadena, San Leon.
- "ar 7.50p / lv *11.40p" and "ar ~4.35a / lv ~5.10a" lost their arrival (ab_table.cell): Houston, San Antonio and about 90 Long Island and New Haven stops now show the wait.
- Five printed impossibilities entered as estimates (TODO.md, "Confirm"). The S.P.'s Sacramento and the N.P.'s Tacoma sections are unnumbered trains (his ruling of 8 Dec 2026).

Documents: TODO.md rewritten short, the old one kept as TODO_ARCHIVE.md; README, CREDITS, the Sources page, STATE and HANDOFF brought up to date; tools/audit.py.

## Version 498

24 December 2026. The rest of the error scan: one railway's station standing at two places 1 - 25 km apart (tools/twin_stations.py, new). Ten, all corrected; what is left is two real pairs.

- Great Northern 200 and 209 went straight from Vance to Nolan with "Casselton" on the main line 25 km from the town. They run down to Casselton and back (the printed times fit it): gn_t002c.csv, gn_t012c.csv.
- Pennsylvania 9 and 10, The Akronite, were laid by Alliance with Youngstown and Niles beside it: now by Youngstown, Niles and Ravenna as printed.
- Northern Pacific 55 - 58, 65 and 66 into Superior ran along the Minnesota side: now by Pokegama and Central Avenue, then the Grassy Point bridge to West Duluth (Pokegama - Anton, 5.8 mi, is a straight estimate).
- Milwaukee: La Crosse at its 1927 station, east of the river (it stood on the west bank); La Crescent, Marquette and Austin each at one place; the La Crosse line's trains go into Austin from Ramsey and out
  again. The Sioux (11, 22) is now one through train Chicago - Rapid City: its pieces did not meet at Marquette.
- U.P. Table 37 (Idaho Falls - St. Anthony) read again: Iona is mile 9 on the branch from Orvin, 398 starts from St. Anthony at 10.50, Newdale 10.20 / 11.15, by Menan 46 miles.
- S.P. Table 57: Eagle Lake is mile 179 (170 before); Glidden at one place. Cuba: Camajuani at its station.

## Version 499

24 December 2026. Four of the five improvements Brendan took up ("Improvements 1-5 sound excellent"); the fifth, the S.P. tables, follows.

- The widest zooms (DOT_K, under 0.00125 pixels a metre: about half the continent and out): every train is a dot, every boat a diamond, in its railway's colour; the track is thin and pale, without station marks, and the
  larger cities are named. A frame of the whole map takes 7 ms (it was 53). A selected train keeps its cars.
- "Copy link": the place, day, time, time zone and the selected train or station (and follow, paused, lines only) in the address: #at=lon,lat,km&day=wed&time=1435&zone=3&train=... The km is across the shorter side of the map, so
  a link opens alike on a phone and a desk; the time is on the Pacific clock. A train that no longer exists is left out. The reader's own time zone choice is not written over.
- "Railway colours in view": the colour guide lists only the railways on the part of the map in view (track drawn there, or trains on a line there). Four railways listed twice are listed once; Erie added.
- The Hudson & Manhattan runs on its own track beside the Pennsylvania as far as Journal Square and joins it just west of there (Brendan, 23 Dec 2026); from Grove Street on it is moved aside by up to 3 pixels
  on the south-west side ('par_hand', kept by parallel.py).
- Pennsylvania train names cleaned: 40 transcriber's remarks ("from No. 47 ...", "psi: bus between ...", "no coaches") that stood as names are notes now, and four Seashore Lines trains no longer carry the name of a
  Pennsylvania train with the same number (tools/prr_lines.py split_name).

## Version 500

24 December 2026. The fifth improvement: every S.P. table (and the Northwestern Pacific's, the S.P. of Mexico's, the San Francisco commute tables) read a second time against its scan; each file says so in its
header. About 90 tables; some 30 had something to correct, most of it in the pages scanned sideways (879 - 897).

- Days: Nos. 243 and 244 (Sacramento - Oakland) are Sunday trains; Nos. 65 and 66 (Bremond - Waco) and No. 227 (Spofford - Eagle Pass) run daily; Nos. 974 / 975 on the Ajo branch run on alternate days; 406 daily.
- Night for day: No. 228 leaves Eagle Pass at 10.45 p.m., not 10.45 a.m.; No. 379 leaves Nogales at 2.45 p.m., not 12.45.
- The Owl: its times from Bakersfield to Glendale (before, "too faint to read") are on file: Tehachapi 5.08, Mojave 5.44, Saugus 7.54, Burbank 8.34; seven more stops, and No. 57's times at Richmond, Martinez, Dos Palos and Mendota.
- The West Coast, No. 15: all of its stops between Sacramento and Los Angeles, from page 888.
- Stations and times: misreadings on Tables 37, 39, 87, 90, 91, 93, 150 (Wendson, Walton, Booth), 153 (Jetty; Mayo, Belding, Barview, Garibaldi miles), the Inter-California (451, 452), the Northwestern
  Pacific (Novato, Geyserville, Dos Rios). Table 91: the returns from Fort Huachuca and Patagonia are Nos. 943 and 945.
- Table 7: East Bridge Junction, West Bridge Junction and High Bridge are "for information only": the trains no longer stop there.
- Added from the other tables on file: flag stops at Pinole, Port Costa and Elmira (Table 135); San Mateo, Redwood City and Mountain View for the Coast Mail and the Del Monte; Galt for the Sacramento Daylight (Table 140).
- Eastbound, the S.P.'s table prints "North Battle Mountain", as the Western Pacific's does: the depot 7.6 km from the town is right, and has that name now.

## Version 501

24 December 2026. The Alaska Railroad's river boat and her connection (Brendan; planned 20 October, waiting for the river's course).

- The steamer Nenana, Nenana - Marshall (ak_river_build): away Tuesday 6 July 4.00 p.m., after the train from Fairbanks; Marshall Friday 2.30 p.m.; back from Saturday 8.00 a.m., due at Nenana on Friday 16 July. Calls at Minto,
  Tanana, Ruby, Galena, Koyukuk, Nulato, Kaltag, Anvik, Holy Cross and Russian Mission. A model: the Guide prints the service and the boat, no times. The time between landings is shared out by the railroad's own river miles.
- The Agulleit, Northern Commercial Co., Marshall - St. Michael by Pilot Station, St. Mary's, Akulurak, Sheldon Point, Alakanuk, Kwiguk and Kotlik: at Marshall Friday 10.00 a.m., before the Nenana; away 8.00 p.m.; St. Michael
  Sunday 10.30 a.m. A model too. She was a 45-foot gasoline boat, so not called a steamship.
- The lower Yukon at its true width: what Version 497 drew as two channels are its banks. The delta's passes added (Kwikpak, Apoon, Kwiguk; Akulurak and the Andreafsky by hand).
- View "The Yukon below Nenana".

## Version 502

24 December 2026. Two more railways (shortlines_build).

- The Bessemer & Lake Erie, Erie - Greenville - Mercer - Butler - North Bessemer, Pa.: Nos. 13, 12, 1 and 2, daily except Sunday (Official Guide, May 1948; table of March 1948). In the D.M. & I.R.'s livery, as both were
  U.S. Steel's (Brendan). Over the Nickel Plate from Wallace Junction to Erie, in the Nickel Plate's colour (Claude's pick). Trains run into Mercer and out again on its spur. Unity Junction is shared with the Unity Railways.
  Track: Brendan's Mississippi Rails files (tools/ble_import.py); the Nickel Plate's file is kept whole for its own trains.
- The Detroit, Toledo & Ironton, Springfield - Washington C. H. - Waverly - Jackson, Ohio: Nos. 1 and 2, daily except Sunday (the Guide's table is dated 1 August 1942). In the Pennsylvania family's red, with the Lehigh Valley
  and the Wabash (Brendan). Track: tools/dti_import.py. Its Springfield station stands at the end of the track on file, about a mile from the Pennsylvania's (approximate).

## Version 503

24 December 2026. The Erie Railroad (Brendan's Guide pages 435 - 445 and his Mississippi Rails file).

- 309 trains on 12 lines: New York (Pavonia Terminal) - Port Jervis - Binghamton - Hornell - Salamanca - Youngstown - Akron - Marion - Chicago; Hornell - Buffalo; Buffalo - Jamestown; Cleveland - Youngstown - Sharon; Salamanca -
  Bradford; the suburban trains to Suffern by Paterson and by the Bergen County line, the Newark branch, the Greenwood Lake line (Wanaque-Midvale, Essex Fells, West Orange), the Northern Railroad of New Jersey (Nyack)
  and the New Jersey & New York (Spring Valley; its own name, as the Guide gives it its own heading). Tables 2 - 37 and 55; Tables printed "freight service only" are left out.
- Monday July 5 is a holiday in these tables (Independence Day observed; Table 37 names the date): the trains that will not run on holidays do not, the holiday trains do.
- Stations (Brendan): its own Cleveland station, Youngstown in Commerce Street shared with the Pittsburgh & Lake Erie, a tenant in the Lehigh Valley's Buffalo terminal, Marion Union Station, Akron Union Depot, Dearborn Station.
- The P. & L. E. trains reach Commerce Street over the Erie; those that meet the N.Y.C.'s Ashtabula trains stop at the New York Central station instead, as Table 172 prints it, and run through (Nos. 5 / 282, 7 / 272, 33 / 284,
  279 / 38, 251 / 10, 283 / 34). The Cleveland - Pittsburgh trains run through by both railways, and the Washingtonian by the Erie and the B. & O.
- The Chambers Street ferry: the boats printed with the Erie's trains, both times printed, with those of the N.Y.S. & W. on the same clock.
- The Newark branch trains that connect at Paterson (Nos. 307, 311, 313, 317, 321; 300, 302, 304, 308) end or start there: beyond, the table repeats the main-line trains (157, 235, 161, 127, 139; 150, 104, 108, 158).
- Printed errors: No. 6's column (page 437) is one line too low from Mansfield to Marion: moved up a line, it matches No. 5. No. 689 at Spring Valley (3.30, one minute after Nanuet): 3.39, estimated. The Essex Fells train that
  meets No. 523: Verona 5.15 for 5.12, estimated.
- Dashed, no track on file: Griffith - Hammond - State Line, and the Chicago & Western Indiana from there to 81st Street; Buffalo, the last mile of the Jamestown line. Corning by the old line through the town (the bypass is of 1952).
- Files: tools/erie_gen (tables as printed; gen.py), tools/erie_lines.py, erie_track.py, erie_build.py, timetables_erie/, traces/erie/.

## Version 504

24 December 2026. The Erie between Griffith, Hammond and the Illinois line on its own track, solid instead of a dashed straight line (Brendan's trace from Mississippi Rails; traces/erie/erie_links.geojson).
Hammond station moved to the printed 8.3 miles from Griffith (timetables_erie/lines.json). The second piece he sent, Griffith to Merrillville, was in the file already. The Chicago & Western Indiana from
State Line to 81st Street is still dashed.
- Buffalo, on Brendan's two traces (same day): the Erie's trains cross to the Lehigh Valley's line at about Babcock Street and run over it into its terminal (they had run on to the Erie's old station tracks and then
  square across); the Jamestown trains come up beside the Pennsylvania (his line kept 13 m west of the Pennsylvania's, so that both are drawn) and join the Erie's main line, no longer by the harbour branch. Nothing dashed is left in Buffalo.
- The Arcade & Attica is orange (#C9661A, Claude's pick): its teal was too near the Erie's green, which it meets at Attica (Brendan).

## Version 505

24 December 2026. The Western Maryland and the Monon (Brendan's images and Mississippi Rails KMZs); the Erie off its yard tracks.

- Western Maryland, Tables 1 - 4 (April 25, 1948): Baltimore (Hillen Station) - Union Bridge - Hagerstown - Cumberland - Elkins and the mixed trains to Durbin. From Pennsylvania Station to Fulton Junction it runs on the
  Pennsylvania's track, drawn in its colour. The columns 3-9 and 10-2 are one train each way, numbered 3 / 2 east of Cumberland and 9 / 10 west of it (joined there; where the number changed is not printed). Nos. 21, 121
  and 20 do not run on Monday, July 5 (the page's holiday sign). Emmitsburg and Waynesboro (buses), Thurmont - Frederick (the Potomac Edison's, on the map already) and the Chesapeake & Ohio's motor train at Durbin are left out.
- Monon, Table 1 (April 25, 1948): The Hoosier, The Tippecanoe, The Thoroughbred, The Bluegrass, and Nos. 23 / 24 Bloomington - French Lick with the Bluegrass's through cars. The motor buses are left out. No. 6 stops at
  Shelby on Sundays only. It uses Dearborn Station by the Chicago & Western Indiana, Indianapolis Union Station by the New York Central, and Union Station, Louisville (10th and Broadway). Dashed: Dyer - Hammond - State Line, the
  C.&W.I. to 81st Street, New Albany - Louisville.
- Colours, Claude's picks: Western Maryland amber #C8741A, Monon gold #B08900.
- The Erie ran over yard tracks at Middletown, Attica, Buffalo, Marion and Cleveland: every piece of the file counted the same. tools/erie_import.py now marks the yard pieces and erie_track.py makes them dearer (Brendan).
- parallel.py: a railway that crosses a pair of side-by-side railways no longer breaks the pair (V504, Buffalo).
- Files: tools/wm_monon_import.py (track), tools/wm_monon_gen.py (tables as printed), timetables_shortlines/wm_*, monon_*, traces/shortlines/wm.geojson, monon.geojson.

## Version 506

24 December 2026 (Brendan).

- Havana: the harbour, with its wharves, the entrance and the bay arms, and the coast from Cabanas to Cardenas (Mariel, Matanzas and Varadero with it), which the map had as a coarse line without any harbour. The shore is the
  edge of the municipalities (OpenStreetMap by way of geoBoundaries, ODbL): basemap/sources/water_patches/havana_harbour.py, patch "havana". It is today's shore. Beyond the two ends the old outline goes on, run together over 3 km.
- Port McNicoll: the C.P. track ran to and fro over loose yard tracks for the last mile; now straight up to the wharf station (track_fixes.REROUTE). Eight more such places are listed in TODO.md.

## Version 507

24 December 2026 (Brendan: "ok", to the list of V506). Track that ran to and fro beside a station, taken out where the printed miles say so (track_fixes.REROUTE). Miles printed / before / now:
Don - Oriole 9.2 / 10.12 / 9.21; St. Lambert - St. Johns (Central Vermont, round the Brosseau wye) 19.2 / 20.03 / 19.22; Trenton Junction - Brighton 9.2 / 9.80 / 9.22; Bedell - Oxford 4.3 / 4.79 / 4.39; Val Alain - Villeroy
6.3 / 6.96 / 6.28. Brosseau (C.N. local) tidied; small kinks out at St. Prosper and McGregor Bay. Oban, Sask. is left: the run down to the station and back is what its printed miles have (4.2; track 4.18).
- Philadelphia (Brendan): the New York - Washington trains came in on three traces of the Pennsylvania (its own, the New Haven's, the Central Vermont's) side by side from Zoo through 30th Street to Arsenal, and cut across from the Media
  branch beyond. One track now, for all of them (philadelphia.py, an assembly pass). Left: the lower level; the main line and the upper level into Broad Street, with Suburban Station's approach; the curves at Zoo; the leg from the
  upper level to Arsenal for the Media and Wilmington locals; the Media branch.

## Version 508

24 December 2026 (Brendan: "a whole system scan for track duplicates, misleading spurs (NYC near Sandusky?), unclean junctions"; "sometimes it's a real junction and sometimes it's not, gotta be careful").

- tools/track_scan.py goes over every line on the map for runs out and back, corners no train could take, one railway's track drawn twice, drawn track that stops short, and drawn track without a train. The fixes are a list,
  track_tidy.json, put on at assembly by track_tidy.py:
  - misleading spurs at 89 places, Sandusky first. Cut only where the line runs straight past and the printed miles are no worse without the run in and back; the longest are Val Alain, Austin, Reynaud, North Transcona, Paducah, Epping, N.H., Cantic.
  - wye curves that were on file, or that another line already used, now used at 31 places: Bank Street, Ottawa, Bradford, Ohio, Brosseau, Cap Rouge, Carman (CPR), Dent, Colo., Filion, Fort Erie (CN), Fulton, Ky., Guelph (CN), Hamilton (TH&B), La Grande, Ore., Lampman, Lathrop (SP), Lowell, Mass., Macklin, Merrickville, Montreal West, Morinville (CN), Palais Station, Quebec, Point of Rocks, Md., Portage la Prairie (CN), Romford, Saskatoon (CN), Sharbot Lake, St. Albert, St. Gregoire, St. Henri, Tyrone, Pa., West Toronto (CPR), Wymark.
  - sideways jogs of under 45 m between two traces straightened at 185 places.
  - one track for one railway's lines at Newark, Baltimore, Odenton, Pembroke, Jersey City, Minneapolis, Benwood and Batavia.
  - 1,300 junctions closed up: a line leaving another's track was drawn only from where the two were 30 - 90 m apart.
  - track without a passenger train in its table no longer drawn: Richland - Oswego (NYC Table 61) and Colfax - Tekoa (UP).
- Philadelphia: Suburban Station's track leaves the Broad Street line at the river bridge, further west than before (Brendan).
- Not touched: a run in and back that the printed miles agree with, and the doubtful ones (TODO.md). tools/junction_list.py writes the junctions where a curve is probably missing as a KML for Google Earth, for Brendan to trace.

## Version 509

24 December 2026 (Brendan's images and KMZ files).

- Norfolk & Western Railway (nw_build, 25 lines, 104 trains; Official Guide, May 1948, April 25, 1948): Tables 1, 2, 4 - 9, 11, 12, 14, 16, 17, 23 - 27. Norfolk - Roanoke - Bluefield - Portsmouth - Cincinnati and Columbus (The Powhatan Arrow, The Pocahontas,
  The Cavalier), Hagerstown - Roanoke, Lynchburg / Roanoke - Bristol, Winston-Salem, Durham, Norton, and the coal branches. Freight-only tables (3, 10, 19, 20, 28, 29) left out. All on track; every line within a mile or two of its printed miles.
  - 1948 track: the old line over the Elkhorn Tunnel (the new one is of 1950); by Farmville, Lynchburg and Petersburg, not the freight cut-offs. Clare - Cincinnati over the Pennsylvania and the B. & O.; Columbus by the Pennsylvania.
  - Nos. 1 / 2 run through with the Pennsylvania's 645 / 638 at Hagerstown (Harrisburg - Roanoke; Table B).
  - The Birmingham Special, The Tennessean and The Pelican run Lynchburg (Kemper Street) - Bristol for now: the rest is the Southern's.
  - No. 23 goes into Radford and back, No. 51 to Widemouth and back, as printed. Table 1's note of a local service Radford - Walton for Nos. 15 and 16 has no bus sign: entered as unnumbered trains.
  - Dashed: Lynchburg, Union Station - 12th Street - the Durham line, and Kemper Street - the main line. Colour, Claude's pick: dark maroon #5A2740.
- Nickel Plate Road (nkp_build, 4 lines, 10 trains; pages 474 - 475): Chicago (La Salle Street) - Cleveland Union Terminal - Buffalo (the Lackawanna's terminal), St. Louis - Cleveland by the Merchants Bridge, Lima - Peoria, and the mixed trains East St. Louis -
  Charleston. Freight-only tables (4, 6 - 9) left out. Dashed: 95th Street - Grand Crossing, Chicago.
- Mixed trains of the Pennsylvania (909, 910) and the B. & O. (81, 82) read "MM909": now M909.

## Version 510

24 December 2026 (Brendan).

- The Norfolk & Western's electric division, 1915 - June 1950, drawn as electrified: Bluefield - Iaeger over the Elkhorn Tunnel (52 miles), Bluestone - Pocahontas, Bluestone - Montcalm and up Crane Creek, Welch - Wilcoe up the Tug Fork Branch. Where the wires
  ended on Crane Creek is not in the sources (american-rails.com: 17 miles of branches in all): Crystal, by the miles.
- The Nickel Plate is electric at Cleveland only on the Union Terminal's track; its own line beside the wires, 4 miles, no longer is (electrified.NEVER).

## Version 511

24 December 2026 (Brendan: "Not sure about two Washington Avenue stations in St. Louis?").

- One Washington Avenue station in St. Louis, at the west end of the Eads Bridge, for the New York Central (Nos. 427 and 431, by the tunnel and the bridge) and the Nickel Plate (Nos. 9 and 10, by the levee and the Merchants Bridge). The Central's had stood half a mile
  west: its table prints no mile, and 1.0 had been entered only so that the file would load.

## Version 512

24 December 2026 (Brendan: "We gonna do santa fe", with 38 images of the Official Guide, May 1948, pages 939 on, and the Mississippi Rails KMZ; then "the Chihuaha Pacific was built out of this linked railway", with an image and two KMZs).

- The Santa Fe system: 269 trains on 99 lines, 1,372 stations, Chicago - Kansas City - California, Oklahoma and Texas, Colorado, New Mexico and every branch with a passenger or mixed train in Tables 1 - 104. The Gulf, Colorado & Santa Fe and the Panhandle &
  Santa Fe, which the timetable names, have their own labels in the same blue.
- How it was done: some thirty agents, each transcribing one group of tables from the images in a form that a checker reads (tools/atsf_gen/FORMAT.md, gen.py). The condensed Tables A - U and page 939 were transcribed apart and compared by program: 1,569 times,
  every difference explained by the print (arrival against departure, branch and motor coach rows, a minute or two between the tables). Where they differ the numbered table stands.
- Track: tools/atsf_import.py. The 1948 line is kept through Ash Fork (the Crookton cut-off is of 1960), by the old main line Boron - Mojave (moved in 1953), and Ash Fork - Drake - Prescott by Drake; the track agrees with the printed miles within one per cent on
  nearly every table. Towns by GeoNames (tools/prr_places.py, for this railway only): the U.S. Cities file is often miles out in the West.
- Over other railways: the Chicago & Western Indiana into Dearborn, the Kansas City Terminal, the Southern Pacific Bakersfield - Mojave, Rosenberg - Houston, into Galveston and Alpine - Paisano, the Texas & Pacific Fort Worth - Dallas (Nos. 111, 112).
- Dashed, no trace on file: Geuda Springs - Anthony, Enid - Blanton Junction, Fort Worth - Dallas, Houston Union Station, El Paso Union Depot, St. Joseph Union Depot, Fort Worth to the Rio Grande Division.
- Trains the timetable marks "Motor" are drawn as motor trains. Left out: motor coaches and buses, freight-only branches (Tables 59 - 62, 67 - 69, 84, 89, 90), the Oakland - San Francisco coach.
- The Union Pacific's trains Daggett - Barstow - San Bernardino - Riverside now run on track in Santa Fe blue (track_fixes.OWN_FIX; Brendan, 2 Dec 2026).
- The Ferrocarril Kansas City, México y Oriente: Ojinaga - Chihuahua, La Junta - Creel and San Pedro - Los Mochis - Topolobampo, twelve mixed and motor trains on their days, on the line as it was before 1963 (tools/kcmo_import.py). It meets the Santa Fe's Presidio line.
  "Mexico time" is taken as Central Standard. Teal is Claude's pick. The Mexico North Western between Chihuahua and La Junta prints no times and is not drawn beyond Tabalaopa - Chihuahua and La Junta - Miñaca.

## Version 513

24 December 2026 (Brendan: "another tool drawing directly from the digital model railway files ... a sort of routing app between any two points").

- The journey planner, planner.html: from and to (a city with any of its stations, one station, or a tap on the map), leave after or arrive by, the day and time; the journeys with their trains, stops, changes and waits, drawn on the map; each train
  opens on the main map at the moment it is boarded. The address keeps the question. It reads the map's published data files and nothing else, so it needs no work when a railway is added.
- "Plan a journey" beside "Copy link" on the map.
- Claude's choices, to confirm: 10 minutes to change; the walking and cross-town times; the time zone boundaries; connections by bus are not offered, as buses are not on the map.
- tools/check_planner.js: 900 random pairs, no journey that cannot be ridden, none beaten by a second search written another way.
- Seen on the way, not changed: a CN station on the Gaspe line (-65.5, 48.1) is named "Bonaventure Station, Montreal": it is Bonaventure, Que.

## Version 514

24 December 2026 (Brendan: "I generally read motor as motor train. Double numbers are generally multiple trains, though in some cases they are the same train over two railways. Fix the gaspe"; "the station in San Diego is a Santa Fe owned station and is also served by the SP/SD&AE").

- Bonaventure, Que., on the Gaspe line has its own name again (station_names.py gave it Montreal's Bonaventure Station).
- San Diego: one station, the Santa Fe's, at Brendan's point (32.717059, -117.170028); the San Diego & Arizona Eastern's trains run on to it over the Santa Fe's track (traces/sp/san_diego_atsf.geojson).
- "Motor" printed = a motor train. All the railways' notes were searched for it: the S.P.'s 381 / 382 (Globe - Bowie) and 309 / 310 (Kenedy - Houston, black square) were not drawn so, and now are.
- Columns headed by several numbers are cut where the number changes, each train under its own number and joined to the next (tools/atsf_gen/gen.py '@change', real_ends.NUM_JOINS): Santa Fe 170 - 117 and 118 - 181 (Matthie), 114 - 13 - 14 and 13 - 14 - 113
  (Cherryvale; Winfield inferred, not printed), 80 - 87 and 88 - 79 (Ripley), 86 - 85 (Byars); C.N. 124 - 263 (New Glasgow) and 262 (printed 262-5; whether it goes on as No. 5 is not known).
- A mistake in the days: a train printed to leave after 11 p.m. Central on some days only was drawn a day early (tools/prr_lines.py kept the printed day on the Eastern clock): the Pennsylvania's 44 and 144 from Chicago (11.45 p.m.) and the Santa Fe's mixed trains 88 from Guthrie and 26 from Blythe put right.
- "The super chief seems to turn into the texas chief somewhere?" (Brendan): the timetables were right, but the page let go of a chosen train when the day turned over at 3 a.m. Pacific, just as the Super Chief comes into Newton ten minutes behind the Texas Chief.
  A chosen or followed train now carries on over the change of day (page_template.html, frame()).

## Version 515

24 December 2026. A reader could not tell light type from heavy at a glance and asked for a switch to 24-hour time. Brendan did not want another switch: the journey planner's times now have a small "am" or "pm" after
them, set low, and keep the light and heavy type (planner/page.js clock(), planner/page.html). The map's own boards are unchanged.

## Version 516

24 December 2026 (Brendan: "Need province and state designations for stations in this tool").

- The journey planner names the state, province or country of every place ("Vancouver, B.C. (GN)", "King Street Station, Seattle, Wash."): in the search, the journeys, the stops, trains' destinations and the
  labels on its map's journey ends. A place can be searched with its state, short or full ("portland oregon"). Small station names on the planner's map stay bare.
- Worked out from the station's position when the site is assembled (planner/states.py; U.S. Census 1:500,000 and Natural Earth boundaries, planner/boundaries.json), so new railways need no tagging. Against the 11,269
  names already tagged it agrees on 99.5 %; 29 stations on river banks or on the line are set by hand (planner/states_by_hand.json).
- Tags in the timetable data that look wrong (not changed): Steubenville "W. Va." (Ohio), Williamson "Ky." (W. Va.), Wellsburg and Warwood "Ohio" (W. Va.), Frenchtown, Byram, Raven Rock and Riegelsville "Pa." (N.J.),
  Bigheart "Kan." (Okla.), South St. Joseph "Kan." (Mo.), Arapahoe "Kan." (Colo.), and the N. & W.'s "Bluefield, Va., Va.".

## Version 517

25 December 2026 (Brendan's Official Guide pages 484, 485 and 487 - 493 and his Chesapeake__Ohio.kmz, Pere_Marquette.kmz, Buffalo_Creek__Gauley_RR.kmz and Campbells_Creek_RR.kmz).

- The Chesapeake & Ohio (co_build: co_001 - co_064): Phoebus and Washington - Cincinnati, Detroit and Louisville, the James River line, the Hot Springs, Greenbrier and mine branches, and the Pere Marquette District
  under its own label, "Pere Marquette". 183 trains. Eastern time (Wisconsin and Chicago Central) as printed. Table 2 (page 486) is not on file.
- The C. & O.'s boats (co_ferry_build): the car ferries Ludington - Manitowoc and Ludington - Milwaukee (12 crossings a day) and the steamer Norfolk - Newport News. Ludington - Kewaunee has no printed times: left out.
- The Buffalo Creek & Gauley (Dundon - Widen) and Campbell's Creek Railroad (Reed - Rensford - Putney).
- Mine-branch trains that change number where they turn are one train to follow (Cabin Creek - Kayford - Hazy Creek - Colcord; Hellier; Man - West Gilbert): real_ends NUM_JOINS.
- Mixed trains of every railway are drawn with their boxcars again: the page looked only for the word "mixed" in the name; it now knows them by their "M" number too (Brendan saw it on the Santa Fe).
- Estimated or set right, with a note on the train: No. 46 at Buckner, P.M. No. 1 at Scottville, No. 36 at Marrowbone, No. 158 at Ligon. Nos. 240 - 243 taken as motor trains.
- Straight links where no trace is on file (tools/co_hosts.py): the Southern Washington - Orange, New Buffalo - Porter, the L. & N. into Louisville, the Cincinnati bridge, Lexington, Richmond; Monroe - Detroit on the P.R.R.'s way.

## Version 518

25 December 2026 (Brendan: the C. & O.'s blue "is a little close to the B&O"; yellow agreed).

- The Chesapeake & Ohio, the Pere Marquette and their boats are drawn in the C. & O.'s yellow (#E8B400; #FFE14A in the dark view), train numbers and badges in dark blue. The Monon's gold is a little darker in the dark view, to stay apart from it.

## Version 519

25 December 2026 (Brendan's Official Guide table of April 1948 and the trace made with him from the U.S.G.S. quadrangles: traces/arpr/porto_rico_railways_1940s.geojson, notes in the project's PUERTO_RICO_TRACE.md).

- Puerto Rico (arpr_build): the American Railroad Company of Porto Rico, San Juan - Ponce (Nos. 1 - 6), Mayaguez - Sabana Grande (21, 22) and the San Juan and Humacao Line; the Ponce & Guayama, a train each way a day. Atlantic time as printed.
- The Humacao train runs on trackage rights over the Fajardo Development Co. and the Ferrocarriles del Este, drawn in their own colours. Only its leaving times and "about 5 hours" are printed: the rest is estimated by distance.
- Ponce & Guayama: only the end times are printed. Its printed 75 km is the whole system with branches (Brendan); the passenger line is 59 km by the trace.
- Ponce station at Brendan's point (18 0 23.38 N, 66 36 57.24 W); the P. & G. trains are run into it. Other stations by town and printed kilometre (Claude); Santurce is approximate. Nos. 21 and 22 call at San German on the loop north of the town.
- Not drawn: Boqueron (km 222, no train timed there), the Northern Porto Rico (Carmen - Dorado, no times), sugar and military track.
- A view of Puerto Rico; the planner knows its state and Atlantic time.

## Version 520

26 December 2026 (Brendan's traces).

- Nickel Plate: 95th Street - Grand Crossing, Chicago, on Brendan's trace (traces/nkp/chicago_access_brendan.geojson), no longer dashed. Chicago - Buffalo now measures the printed 523.8 miles.
- Monon: Dyer - Hammond - State Line on Brendan's trace (traces/shortlines/monon_dyer_state_line_brendan.geojson) in place of straight lines; a short join at State Line on to the Chicago & Western Indiana (which is still dashed from there to 81st Street). The branch to the north-west at the end of his first piece (41.5436 to 41.5463) is not used.
- The Louisville trains no longer draw Monon gold over the C. & W. I., nor the Erie its green (parallel.py GUEST).
- Red Deer: Brendan's corrected traces filed (traces/red_deer/), not built.
- co_build changes only its own rows of the feed's routes.txt (it rewrote the whole file, which put the header out of place when an earlier step was rebuilt).

## Version 521

26 December 2026 (Brendan: "I thought I sent up the whole C&WI trace?").

- The Chicago & Western Indiana from 81st Street to Pullman Junction (95th Street) on the path in Brendan's Chicago export of November (Chicago_GTW_Export.kmz, an "Untitled Path" that had been overlooked), in place of Claude's straight dashed line. Erie and Monon trains.
  Still beside the Nickel Plate and dashed: Pullman Junction - State Line; it is in none of his files.

## Version 522

26 December 2026 (Brendan's points).

- Hammond, Ind.: the Monon's station (41 37 9.28 N, 87 31 12.95 W); one station for the Erie and the Chesapeake & Ohio (41 37 7.40 N, 87 31 8.82 W; ERIE_HAMMOND_IN), 750 m north of the Erie's old point; the Nickel Plate's (41 37 1.49 N, 87 31 1.97 W).
- Lynchburg, Va.: the Chesapeake & Ohio uses Union Station with the Norfolk & Western (Brendan); Kemper Street is the Southern's.

## Version 523

26 December 2026 (Brendan).

- The Chicago & Western Indiana, State Line - Pullman Junction (95th Street), beside the Nickel Plate, is drawn as solid C. & W. I. track, no longer dashed.

## Version 524

26 December 2026 (Brendan's edits to the junction file, Junctions_to_trace_EDITS_Version_508.kmz).

- 24 junctions on his curves: Arverne (Long Island), South Station, Boston (N.Y.C.), Jersey City (Erie), Greenfield (B.&M.), Newark (C.N.J.), Toledo (three), St. Louis Union Station and Delmar (Wabash), Los Angeles (S.P. Coast Line), Wayne Junction (B.&O.), Tucannon (U.P.),
  Central Station, Chicago (I.C.), Abilene, Bickerdike and Stratford (C.N.), Sabula (Milwaukee), Agnew (S.P.), Detroit and Saginaw (M.C.), Lacombe (C.P.), Wishram (S.P.&S.), Portola (W.P.), Indiana Harbor (N.Y.C.); and the Terminal Railroad's connecting track at St. Louis.
  Traces: traces/junctions/brendan_v508.geojson; tools/junction_traces.py turns them into entries of track_tidy.json.
- Stations at his points: Ghent, N.Y. on the main line (its trains no longer run out and back); Alix, Alta., C.N. and C.P.; Summit Street, Toledo (41 38 52.81 N, 83 32 7.76 W), 800 m on from the end of the Pennsylvania's trace, dashed.
- Taken as real reversals, his sketches taken out: Alix (M321, M322), Brodie, the C.P. south of Red Deer, Summit Street.
- Filed, no train uses it: the south side of the wye at Arverne.
- tools/junction_list.py keeps the pin numbers from file to file (junction_pins.json) and leaves out what is settled (junctions_done.json); the new railways' junctions are added. tools/junctions_v524.kml is the file sent.

## Version 525

26 December 2026 (Brendan).

- Red Deer on his corrected traces (traces/red_deer/): the C.P. main line from the north; C.N. trains come down it past the spur's junction and back up to the C.N. station; Rocky Mountain House trains run 2.8 km south, to a junction that points toward Calgary (the curve
  carried on by Claude to meet the line at a shallow angle), and reverse. Red Deer Junction - Red Deer (C.N.) is 10.4 miles for 8.4 printed.
- His notes in the junction file, read late: Summit Street, Toledo, is a through station where the line comes off the bridge (his pin, 41.658482, -83.521879), not V524's typed point; no run in and back, and the C. & O. takes the same curve (drawn by Claude). Brodie, B.C.: the
  train does not back into the station. Alix: it did, no wye. Nicola: correct as it is, off the junction list.
- Los Angeles: the Santa Fe curves into Union Station beside the Southern Pacific on its north side; from where the lines meet to the station it is joint track.

## Version 526

26 December 2026 (Brendan).

- The map's search box shows the state, province or country after each station and at each end of a train's run, as in the journey planner, from the same file (data/states.json); "portland ore", "vancouver bc" work.
  Results go by the city as well as the station's name, the busiest first.
- Wrong state tags put right (state_tags.py, the last assembly pass that touches names): 52 stations, as Williamson and Ada, W. Va., South Portsmouth, Ky., Trenton, N. Dak., the Lower California stations ("B.C." before).
  Station ids keep their old letters: joins, merges, hand lists and saved links use them. The states in the planner itself were wrong for 12 stations by a river or border (Harper's Ferry, White River Jct., Lemmon,
  Tijuana, Agua Prieta ...): planner/states_by_hand.json. Least sure: Corral (N. Mex. or Tex.), Seymour and W. V. C. Junction (Md. or W. Va.), Lindsey (Ky. or W. Va.), Delmar (on the line).
- The planner marks journeys "Segregated rail travel", in red, where they go by rail through a state whose law required it in July 1948, and names the states in the opened journey. Fourteen states (JIM_CROW in
  planner/page.js; sources on the Sources page). Maryland only for journeys within the state on steam railways: its courts held that the law went no further (Hart v. State, 1905). Boats are not marked.

## Version 527

26 December 2026 (Brendan). "Segregated rail travel" is marked for every journey by steam railway through Maryland, not only those within the state; the note in the opened journey says that the courts had limited the law. No source found yet for how the
railways seated interstate passengers in Maryland in 1948 (accounts speak of the change of cars at Washington).

## Version 528

26 December 2026 (Brendan). The Long Island in the Pennsylvania's red (--lirr has the values of --prr; it was an orange-brown of Claude's): in 1948 still a core P.R.R. property. It keeps its own name on trains and stations. The Seashore Lines keep their colour.

## Version 529

26 December 2026 (Brendan's images and Mississippi Rails KMZs). In shortlines_build; tables, points and traces by tools/ebt_pn_gen.py.

- The East Broad Top (ebt): Mount Union - Orbisonia - Robertsdale - Alvan, Pa., narrow gauge, 6 trains daily except Sunday; 32.8 miles of track for 33 printed. No. 7 is headed A M at Alvan, a misprint for P M (heavy type).
- The Piedmont & Northern (pn, pn_sc), an electric interurban: Charlotte - Gastonia (8 trains daily; 23.1 miles for 23.4; by the old line at Paw Paw and the abandoned piece into Charlotte) and Spartanburg - Greenville - Greenwood (4 daily; 89.2 for 89.4).
  Belmont and Anderson branches freight only, not drawn.
- Stops printed "- -" or "f -" have times estimated by the miles. Only the ends, Orbisonia, Robertsdale and Belton stand on known points; the rest by the printed miles. The East Broad Top's Mount Union station is its own, at the end of its track, 200 m from the Pennsylvania's. Colours (green, orange) are Claude's.

## Version 530

26 December 2026 (Brendan's images and Mississippi Rails KMZs). In shortlines_build.

- The Tennessee Central, Eastern Division (tc; tools/tc_gen.py): Nashville - Lebanon - Cookeville - Harriman, 4 trains daily; 166.1 miles for 165.8. "f -" estimated by the miles, "- -" no stop. Nos. 3 and 4 went on over the Southern to Knoxville (50 miles): not drawn, no
  track. The Western Division's table is not on file.
- The Virginian (vgn, vgn_w; tools/vgn_gen.py): Norfolk - Roanoke (242.8 miles for 243.1) and Roanoke - Mullens - Charleston (223.1 for 223.0), a train each way daily on each. West of D. B. Tower on the New York Central's track into its Charleston station; the columns 3-103 and 104-4 cut
  and joined there (Claude: the table does not say where the number changed). At Norfolk the Terminal Station on Main Street, shared with the N. & W.; the two miles from it to the Virginian's line drawn by Claude, dashed: by the printed miles the trains came in from the north of Carolina, not
  over the N. & W. No. 3 at Bud: "f1200 Noon" cannot be (3.3 miles in 2 minutes), 12.08 p.m. estimated.
- Electrified Roanoke - Mullens (Brendan).
- Colours (magenta, teal) are Claude's.

## Version 531

26 December 2026 (Brendan). The Virginian in gloss black with a bright yellow stripe (it was teal): along the cars, as dashes on the track, unbroken where it is electric. In dark mode the black turns to near-white, as the locomotives do.

## Version 532

26 December 2026 (Brendan). The Virginian's yellow stripe off its track (V531 had put it there): the track is black with the usual pale dashes, solid where electric; the stripe stays along the cars. Coloured stripes on track are to be reconsidered when the railways are all in (TODO, "Later").

Norfolk (Brendan, the same day): the Terminal Station moved 540 m west to his point (36.8431, -76.2819) for the Virginian and the Norfolk & Western. The Virginian reaches it over the (original) Norfolk Southern, on trackage rights, by his trace and his connecting curve
(traces/ns/norfolk_brendan.geojson), drawn as Norfolk Southern track (own nsr, violet: Claude's pick); Norfolk - Roanoke now 243.3 miles for 243.1 printed. The N. & W.'s own track into the station and the
Norfolk Southern's junction with it are his too: nothing dashed is left at Norfolk.

## Version 533

26 December 2026 (Brendan's images, Official Guide pages 920 - 931, and Mississippi Rails KMZs).

- The Rock Island system (ri_build): Tables 1 - 54, 284 trains on 54 lines, with the Burlington-Rock Island (Table 57, its own label). Transcribed by train (tools/ri_gen/tables1.txt, tables2.txt); track by tools/ri_import.py and ri_hosts.py. Joined with the S.P. at Tucumcari
  (Golden State 3 / 4, Imperial 39 / 40, 43 / 44; the S.P.'s 48 is the Rock Island's 44); the Zephyr Rocket's columns 561-62 and 61-562 cut and joined at Manly.
- Colour (Brendan): the sky blue of the late "Route Rock" boxcars for the Rock Island, on its track and trains; it was a red hardly to be told from the S.P.'s. Train numbers in a darker blue (rock-ink).
- Suburban trains: Chicago - Blue Island by the main line and by the suburban line through Beverly Hills. The table prints only their end times: Englewood and Beverly Hills estimated. The additional Joliet trains: the stops between estimated from the time they take.
- Caboose service (Tables 7, 12, 21, 29, 36, 39, 40, 42 - 46, 52, 54) drawn as mixed trains.
- Readings: No. 18 at Iowa Falls is printed 2.00 a.m., 35 minutes for the 76 miles from Des Moines: 3.00 estimated. Manhattan, Kan., printed mile 418.2, read 421.8. Table 11's miles beyond Postville Junction count the run to Postville and back: taken off. No. 814's What Cheer - Thornburg
  is No. 815's own run: not drawn twice.
- Ainsworth - Allerton on the new line of 1944 - 48; the timetable still prints the old line's miles (6 more Eldon - Allerton, 5 more Ainsworth - Eldon).
- Dashed, no trace on file: the Burlington-Rock Island Dallas - Houston (by the towns; Dallas - Waxahachie the M.-K.-T.), Des Moines - Gowrie (M. & St. L.), St. Louis - Rock Island Junction by Carrie Avenue, Leeds Junction - Sheffield (Kansas City), South Omaha - Omaha, Kent - Camden,
  Lecompte - Alexandria, Keokuk.
- Not drawn: freight only (Tables 14, 24, 24a, 26, 30, 31, 55, 56, 58), buses (8, 10, 16), Tinsman - Warren (the Warren & Ouachita Valley, no track).
- The Louisiana Southern (lsr): New Orleans (Elysian Fields and St. Claude, Brendan) - Braithwaite, motor trains 1 and 2. 17.6 miles of track, 14.6 printed: the difference is all between New Orleans and Meraux. The North Louisiana & Gulf (nlg): Hodge - Bienville, Nos. 9 and 10. shortlines_build, tools/la_short_gen.py.
- Joliet, St. Joseph, Atchison and Houston union stations named so. Brinkley, Ark.: the Cotton Belt's station moved 1 km north to the crossing with the Rock Island.

## Version 534

26 December 2026 (Brendan: the general rule is to use the printed times). Rock Island No. 18 leaves Iowa Falls at 2.00 a.m. as printed, not the 3.00 estimated in V533. Des Moines - Iowa Falls, 76 miles in 35 minutes, joins the list of impossible hops.

- The Burlington-Rock Island on Brendan's Trinity & Brazos Valley KMZ: Houston - Teague - Waxahachie, and Dallas - Waxahachie over the Missouri-Kansas-Texas (own mkt, green: Claude's pick). Into Houston Union Station by his Houston Belt & Terminal KMZ (traces/hbt/), by the West Belt, only the mile and a half across Buffalo Bayou and half a mile at Belt Junction dashed; the Santa Fe's trains from Alvin on it too. A joint property of the Burlington and
  the Rock Island (Brendan): kept in the Rock Island's blue under its own label.
- Chicago: the Rock Island on its own track beside the New York Central's from La Salle Street to Englewood (Brendan), 14 m west of it, and straight through Englewood instead of round by the other platform.
- St. Louis: the Rock Island's trains over the Terminal Railroad's track by Carrie Avenue Yard, at Brendan's point (38.685914, -90.213608): 6.86 miles from Union Station, 6.9 printed. It was dashed.
- Kansas City: the trains from St. Louis over the Missouri Pacific from Leeds Junction and its wye to the Kansas City Terminal, on Brendan's traces (traces/rock/kansas_city_mopac_brendan.geojson). It was dashed.
- "CRI&P" on the station boards' badges (Brendan); "Rock Island" elsewhere.
- Memphis: the Rock Island's trains on the Illinois Central's track into Central Station (they had run on to Union Station's); the curve joining the two is Claude's.
- Des Moines: the station on the track (the link to Gowrie had started from the building, 30 m off); the Rock Island drawn beside the Fort Dodge's line north of the junction, where it had gaps.

## Version 535

27 December 2026 (Brendan). Covington, Ky.: the C. & O. from the Licking River line to the south end of its Ohio River bridge on Brendan's trace (traces/co/covington_brendan.geojson), and the station at his point (39.082694, -84.513511): C. & O. owned, the L. & N. a tenant.
Cincinnati: the viaduct from the bridge into Union Terminal, and the connection on the west side to the Chicago line, on his traces too. Only the river bridge itself is dashed, less than a mile.
The B. & O.'s and the N.Y.C.'s trains to and from the southwest leave Union Terminal round Brendan's curve (traces/nyc/cincinnati_southwest_brendan.geojson, five relays in track_tidy.json) instead of a straight line cutting across.

## Version 536

27 December 2026 (Brendan). The C. & O. bridge over the Ohio at Cincinnati on his trace ("C&O Cincinnati"), in place of the dashed line. It was in none of the files on hand: the C. & O. KMZ ends at the Licking River and Kentucky Central Junction, Covington.

## Version 537

27 December 2026 (Brendan). Norwood, Ohio: the Pennsylvania's trains have trackage rights over the B. & O. from East Norwood to Cincinnati Union Terminal, and the N. & W.'s use the same route. Both of his traces are in (traces/prr/east_norwood_brendan.geojson): the B. & O. to the
Pennsylvania's main line by Norwood station, and the leg from Hamilton. Norwood station at his point (39.162464, -84.437614). Seven relays in track_tidy.json; "clear" on an entry (track_tidy.py) takes out the dashed stretch it replaces. The dashed line Norwood - Winton Place is gone.

## Version 538

27 December 2026 (Brendan). Rendcomb Junction, Cincinnati (J571 of the junction file) on his trace (traces/prr/rendcomb_curve_brendan.geojson). The Pennsylvania's Columbus trains take the curve and no longer run down to the junction and back. The junction is grade-separated, so the N. & W. trains no longer turn at the crossing: they go onto the Pennsylvania just west of Clare, where the two lines run 35 m apart (that crossover, about 400 m, is Claude's), and take the same curve.

## Version 539

27 December 2026 (Brendan). Richmond, Va.: the dashed line from Main Street Station towards Fulton is gone. It was Claude's, and not needed: the C. & O. KMZ has the curve from the station onto the James River viaduct and on to the Newport News line. Both Richmond links are out of tools/co_hosts.py and co_links.geojson, and the station is on the traced track. The James River Line has no track straight into the station (Brendan): its trains run past the junction, about 330 m along the viaduct (the distance is Claude's), and back in (a relay for co_005 in track_tidy.json); they had been cutting across.

## Version 540

27 December 2026 (Brendan's images of pages 769 - 771 and Mississippi Rails KMZ). The Denver & Rio Grande Western (drg_build, 10 lines, 28 trains): Table 1 (the Royal Gorge route: Nos. 1, 2, 3, 4, 15, 16), Table 2 (the Moffat Tunnel route: the Exposition Flyer 5 / 6, the Prospector 7 / 8, the Mountaineer 19 / 20,
on to Montrose as 320 / 319), Table 3 (115 / 116 to Alamosa, the narrow gauge 215 / 216 to Durango and the Thursday mixed 461 / 462 to Silverton), Table 4 (Denver - Craig, 9 / 10 daily, 23 / 24 three times a week), Table 27 (Salt Lake City - Marysvale, 11 / 12). The other tables are Rio Grande
Trailways buses or freight service only. Stops shown by a letter without a time (for certain passengers) are not entered. All on track; traced against printed miles: Craig 231.0 / 231.0, Marysvale 196.4 / 196.4, Salt Lake City by Moffat 566.5 / 570.0, Durango 326.6 / 327.3.
The Exposition Flyer runs through Chicago - Oakland Pier (Brendan): Rio Grande 5 - Western Pacific 39, 40 - 6, from and to Chicago; the Burlington east of Denver is not on the map yet.
Denver - Pueblo: the paired track of the Rio Grande and the Santa Fe, southbound trains on the western line, northbound on the eastern. Both railways' tables print whose station each direction uses, and the letters agree with it at every place. The Santa Fe's trains are on the same two tracks now (atsf_029, atsf_029s).
Denver Union Station moved some 660 m to the tracks behind the building, the lines that ended short of it carried on (terminal_track.STATIONS); the same at Salt Lake City, the Rio Grande depot (490 m), for the Western Pacific. The old line by Thistle (landslide, 1983) and by Swallows (Pueblo Reservoir, 1970s).
Dashed (Claude's): Denver Union Station - the Moffat line (0.5 mile), Salt Lake City north of the depot (0.5 mile). Colour, green: Claude's pick, the railway's gold being the Union Pacific's here.

## Version 541

27 December 2026 (Brendan's images of Guide pages 513 - 526 and Mississippi Rails KMZ). The Southern Railway System (sou_build, 45 lines, 157 trains): every rail table of Tables 1 - 98, with the subsidiaries of page 526, the Danville & Western and the Blue Ridge, under their own labels (DV, BZ). The Alabama Great Southern, the C. N. O. & T. P., the N. O. & N. E. and the Georgia Southern & Florida bear the Southern's name: the tables run their trains through. Green, the colour the page had for the Southern's trains on the Pennsylvania.
Joined (real_ends.py): the Crescent 149 - 37 and 38 - 118, the Southerner 157 - 47 and 48 - 148, the Peach Queen 139 - 29 at Washington with the Pennsylvania's trains to New York; the Birmingham Special 17 / 18, the Pelican 41 / 42 and the Tennessean 45 / 46 at Lynchburg (Kemper Street) and Bristol with the Norfolk & Western; the Carolina Special 27 - 28 at Oakdale; the Kansas City-Florida Special 7 / 8 at Atlanta.
Nos. 23 and 24 (Columbia) and 7 and 8 (Atlanta) are printed with the same times between Jesup and Jacksonville, one train: drawn once, in 7 and 8.
The Chesapeake & Ohio's trains run Alexandria - Orange on the Southern's own trace now, in place of a dashed line from Natural Earth (tools/co_hosts.py); the stations there are the Southern's.
Trackage: Hardeeville - Savannah - Jesup and Jesup - Jacksonville over the Atlantic Coast Line, in its colour; Wauhatchie - Stevenson over the N. C. & St. L. (L. & N. colour). The 1948 alignments where the KMZ has them: the old C. N. O. & T. P. line, Seneca - Purvis.
Printed miles missing beyond Jesup (54.4 and 94.9 taken). Table 88's intermediate stops are estimated. The Danville & Western's table is dated 1942.
Dashed (Claude's links): Pinners Point - Portsmouth - Shoulders Hill, Louisville, Cochran - Hawkinsville, Jellico - Holton, Elberton, and the union stations of Savannah, Charleston and Mobile. Charlotte: the Columbia line is reached by running past the junction and back (28.4 miles traced, 25.0 printed). Station points were placed by Claude.
drg_build's part holds the C. & O.'s lines as well, so it now needs co_build (steps.json): otherwise a rebuilt C. & O. is overwritten by the old one.

## Version 542

27 December 2026 (Brendan: "make the station naming consistent"). station_style.py, the last pass of the assembly on names; ids, trips and the timetable files (names as printed) are not touched. 483 stations and landings changed:
- Abbreviations in names spelled out: Street, Avenue, Junction, Station, Boulevard, Mount, Fort, Harbour; 22nd for 22d.
- One short form for each railway, without full stops and with "&" where the railway's name has "and" (B&O, P&LE, WCF&N, FDDM&S, DM&CI, H&F, CSS&SB, C&GT), unless the usual form has none (CRANDIC, BAR). Lake Erie & Northern is LE&N, no longer the same as the Louisville & Nashville's L&N. White Pass badge WP&Y (was WP, the Western Pacific's).
- Two railways' stations that came out alike are told apart (Kingston, Oshawa, Muskegon, Newton Falls, Corsicana and others).
- A named station or a street never stands in brackets after the town: Mount Royal Station, Baltimore; Federal Street, Camden; Euclid Avenue, Cleveland. A station named only for its railway is "Town (RR)": Pittsburgh (B&O), Cleveland (Erie), Youngstown (NYC).
- The Jersey terminals are station names (replaces the rule of 21 December): Pavonia Terminal, Exchange Place and Communipaw are in Jersey City, Hoboken Terminal in Hoboken; trains are shown to Jersey City.
- Landings the same way: the pier alone at close zoom where the place has other stations or landings, the place where it has none; "Colman Dock, Seattle" in panels. A sailing still goes to the place, a harbour ferry to the landing.
- A train with both ends in one city names the stations ("67th Street to Randolph Street").
- Station notes: "Southern Railway station", not "SOU station, also served by Southern"; full names for 40 railways; "Car" and "WATER" gone.
- Union and terminal stations named by Claude, to be checked by Brendan: Terminal Station at Atlanta, Chattanooga, Macon, Birmingham, New Orleans (Southern); Jacksonville Terminal; Union Station at Columbia, Savannah, Charleston (S.C.), Augusta (Ga.), Winston-Salem, Durham, Meridian, Dayton, Columbus (O.), Springfield and Worcester (Mass.), Providence, New London, Hartford, New Haven, Bangor, Burlington (Vt.), South Bend, Grand Rapids, Terre Haute, Erie, Wichita, Phoenix, San Diego; Union Depot at Pueblo and Tulsa; Mount Royal Station. Looked up: Winston-Salem, Erie, Birmingham.
The Royal Palm (410 - 3, 4 - 437) and the Ponce de Leon (303 - 1, 2 - 312) run through at Cincinnati, New York Central and Southern (Brendan). The southbound Carolina Special (406 - 27) too, one name in both tables (Claude).

## Version 543

27 December 2026 (Brendan: "not a huge fan of reporting marks for this purpose"). Train badges and station names use one form of each railway: CMSt.P&P (was MILW on badges), Reading (RDG), NYNH&H (NH on badges, New Haven at stations). By the same rule (Claude): Nickel Plate, Rutland, Virginian, Maine Central, North Shore, Temiscouata, Camas Prairie, Yreka Western, California Western, Suncook Valley, Narragansett Pier, Grasse River, Ligonier Valley. The Alaska Railroad is Alaska RR and the American Railroad of Porto Rico ARR of P.R. (both were ARR).

## Version 544

27 December 2026 (Brendan's answers on the Southern).
- Nos. 3 and 4 (Danville) between Boone and Pinners Point on the Atlantic Coast Line, on Brendan's traces: the Southern's West Norfolk line to the diamond (Boone), then the Coast Line by Portsmouth (his point) to the end of Pinners Point. Pinners Point - Boone 7.7 miles for 7.2 printed. No dashed line left there.
- Louisville: Central Station kept. Sources say the Southern left it for a new station on Fourth Street in 1948, month not found (Louisville Times, 1960; chicagorailfan.com); the May Guide's miles fit Central Station: New Albany 8.8 (7.4 drawn), Buechel 6.8 (7.2 drawn). The trains now come from New Albany by the Kentucky & Indiana bridge and round the city (dashed, as the Monon), not along the river (3.5).
- Birmingham: Terminal Station at 26th Street and 5th Avenue North (it stood 700 m south, on the main line), on the Birmingham Terminal Company's track, joint colour; the Illinois Central's trains run into it, dashed for the 3 miles of the Frisco's line from the end of the Jasper trace to 9th Avenue (41.5 miles from Jasper, 41.9 printed).
- Charlotte unchanged: Brendan's trace Griffith - Charlotte is on file (traces/sou/griffith_charlotte_brendan.geojson) but not used: it appears to be the Berryhill cutoff of 1950 (Wikipedia, R-Line), and makes Charlotte - Rock Hill 28.6 miles for 25.0 printed; the old line through South End is 24.8 to the middle of town.

## Version 545

27 December 2026 (Brendan's images from the May 1948 Guide and his KMZs of the Mississippi Rails maps). Five short lines, all in shortlines_build (tools/sct_tfc_mpa_gen.py); the colours are Claude's picks.
- Maryland & Pennsylvania, Baltimore - Bel Air - Delta - York, 78.2 miles (77.6 printed), four trains, daily except Sunday. Trains run into Dallastown and back out (Dallastown is printed after Yoe's mile). The Baltimore station at North Avenue is placed approximately and the last 0.6 mile is dashed; the York station is placed by the printed miles, apart from the Pennsylvania's. "Minefield" as printed.
- Sumter & Choctaw, Lilita - Bellamy - Choctaw City, Ala., 22.5 miles (23.0), six trains; Nos. 3 and 4 run Bellamy - Choctaw City on Sunday.
- Trans Florida Central (the Fellsmere Railroad), Fellsmere - Sebastian, 10.3 miles (9.9), four unnumbered trains.
- Live Oak, Perry & Gulf, Live Oak - Perry and Mayo Junction - Mayo, 44.7 and 12.2 miles (44.0, 12.0), all mixed, daily except Sunday. No. 2 stands at Mayo Junction 10.15 - 11.43 a.m. while its train runs to Mayo and back as Nos. 5 and 6: joined as one train, 2 - 5 - 6 - 2. Foley is on a mile-long spur, not on the trace: dashed, and run in and out. Mayo is placed by the printed miles. Fenholloway and Perry - Springdale (freight service only) left out.
- Birmingham & Southeastern, Milstead - Tallassee, Ala., 6.8 miles (7.0), six daily motor trains. Tuckabatchie has no times and is left out.

## Version 546

27 December 2026 (Brendan's images from the May 1948 Guide, his KMZs of the Mississippi Rails maps and his own trace). Four short lines in shortlines_build (tools/tg_hb_gen.py); the colours are Claude's picks.
- Tremont & Gulf, Tremont - Winnfield, La., mixed trains Nos. 15 and 16, daily except Sunday. The trace stops 1.2 km short of the Illinois Central's Tremont station; the trains run on to it beside the main line, which makes the 49.0 printed miles exactly. Its own station at Winnfield. West Monroe line (freight only) left out; Menefee Junction - Rochelle - Grandstaff has a mixed train "except Sunday" but no times printed: left out, on the list.
- Hampton & Branchville, Hampton - Cannadys, S. C., one train each way, daily except Sunday, 36.1 miles (36). H. & B. Junction's times estimated; Cannadys placed by the printed miles.
- Sandersville, Sandersville - Tennille, Ga., three trains each way daily. Only leaving times are printed: 20 minutes assumed for the 4 miles.
- Talbotton, Talbotton - Junction City, Ga., one train each way, daily except Sunday, on Brendan's trace from the 1950 U.S.G.S. sheet: 6.9 miles for "8 miles" printed.

## Version 547

27 December 2026 (Brendan's image, his trace of the Rosslyn branch, and the line in Mississippi Rails' Southern Railway file). The Washington & Old Dominion, Rosslyn - Bluemont Junction - Purcellville (shortlines_build; tools/wod_gen.py): six trains, daily except Sunday, Nos. 4, 5 and 8 mixed, Nos. 2 and 3 only to Leesburg. An ordinary railway: the wires came down in the 1940s (Brendan). Herndon, Hamilton and Purcellville at their depots, the other stations by the printed miles. Alexandria - Bluemont Junction (freight service only) left out. The colour, plum, is Claude's pick.

## Version 548

27 December 2026 (Brendan: in the planner "Chicago" should mean one of the downtown terminals, not any station with Chicago in its name). Choosing a large city now means its downtown terminals and landings: a station is left out when nearly all its trains also call at a more central one, or when it is more than 5.5 km from the busiest terminal (downtown() in planner/router.js). Chicago went from 67 stations to 11. Changed in 16 cities: also New York (no 125th Street), Philadelphia, Newark, Boston (no Back Bay), Montreal, Brooklyn, Milwaukee, Baltimore, Pittsburgh, Buffalo, Cleveland, Detroit, Indianapolis, Atlanta and Duluth. The other stations can still be chosen by name.

## Version 549

27 December 2026 (Brendan's trace). The Maryland & Pennsylvania runs into its Baltimore terminal on Brendan's trace, solid; the dashed 0.6 mile and the approximate station point are gone. 78.3 miles Baltimore - York for 77.6 printed. His KML files for the short lines (Talbotton, Rosslyn, Baltimore) are now kept in the repository: .gitignore had left them out.

## Version 550

27 December 2026 (Brendan's 14 pages of the Official Guide, May 1948, pages 1027 - 1040, and his Mississippi Rails KMZ). The Burlington Lines: 91 lines, 284 trains, 1,175 new stations.
- Labels: Burlington (254 trains), and by their own tables Colorado & Southern (8), Fort Worth & Denver City (18) and Wichita Valley (4), all in one steel grey (Claude's pick, the Zephyrs' stainless steel; badges CB&Q, C&S, FW&DC, WV).
- Steps: tools/cbq_import.py (KMZ > traces/cbq/cbq.geojson, 308 of its 500 pieces), tools/cbq_hosts.py (other railways' tracks, links), tools/cbq_gen/ (tables1-5.txt, gen.py, pts.py, make_lines.py), tools/cbq_lines.py, cbq_track.py, cbq_build.py.
- Through trains joined: the Empire Builder and the Oriental Limited (49, 53, 44, 54) with the Great Northern, the North Coast Limited (51, 50) with the Northern Pacific, at St. Paul; the Exposition Flyer (39 / 40) with the Rio Grande and the Western Pacific, its cars standing in Denver from 8.20 a.m. to 2 p.m. westbound; the Zephyr Rocket (15 / 8) with the Rock Island at Burlington; the Texas Zephyr and 7-27 / 8-28 at Texline; 29 / 30 at Wendover, Billings - Denver; the Hannibal train with 5 and 2 at Burlington; the motor car Childress - Sterley - Plainview - Sterley - Lubbock; motor cars at Viele, De Witt and Palmer.
- gnmwt001ccbq, the Great Northern's trains Chicago - St. Paul without stops, is gone: the Burlington's own trains take its place.
- Tracks of others: Denver - Pueblo southbound on the Rio Grande's and northbound on the Santa Fe's, each with its own Colorado Springs station (the note at Table 83); Fort Worth - Dallas on the Rock Island's; Davenport - Clinton on the Milwaukee's; East St. Louis - Alton on the Alton's; Laurel - Huntley on the Northern Pacific's; Bloomfield - Moulton on the Wabash's; Mediapolis - Burlington on the Rock Island's.
- Dashed links, no trace: Rulo - Napier over the Missouri (9.2 miles with 0.4 to the bridge), into Fort Worth (2.8), the Crescent Bridge Rock Island - Davenport (1.0), Quincy along the river (1.1), Sioux City (0.7), Keokuk and St. Joseph.
- Left out: Table 38 (out of service), 47, 59 and 68 (buses), 48 and 69 (freight trains), 85 (freight only); Table 73's Santa Fe trains and Table 84's Burlington-Rock Island trains are on the map already. The Chicago - Aurora suburban trains are not on the pages.
- The Rock Island at Colorado Springs uses the Rio Grande's station (Brendan, 27 Dec 2026), 2.1 miles on from Roswell on the Rio Grande's track.
- tools/check_planner.js: its plain search stops at 14 days; a longer journey is no longer reported.

## Version 551

28 December 2026 (Brendan noticed No. 47 running only St. Paul - Minneapolis). The Black Hawk, Nos. 47 and 48, shows its whole journey Chicago - Minneapolis: it is one train with the North Coast Limited (51 / 50) between Chicago and St. Paul (columns 47-51 and 48-50, Burlington Table 2), and its cars run on their own from there. SPLIT_OFF and PUT_ON in real_ends.py: a part taken off or put on a train that runs on; the same way can serve other sections.

## Version 552

28 December 2026 (Brendan sent the folder). The Burlington's suburban service Chicago - Downers Grove - Aurora: 116 trains and 26 new stations, line cbq_096, from the folder of July 2, 1949 (Tim Zukas collection, WX4.org), standing in until one of 1948 turns up. tools/cbq_gen/suburban.py writes tables6.txt.
- Printed in Chicago daylight time, entered as Eastern Standard, which is the same clock; shown in Pacific standard time, three hours earlier. The Guide's Burlington times are standard time.
- Its through trains are not taken from the folder: they stay as in the May 1948 Guide, so a few of their times against the suburban trains are a year apart.
- A train with the same times on Sunday as on weekdays is one train. Numbers with an X (X115) are the Saturday or Sunday form, as printed.
- Monday 5 July on the weekday schedule, by the holiday rule (the folder has Sunday service on July Fourth).
- Not entered: signal stops at Western Austin, east of Aurora; No. 4's Sunday local calls east of Naperville.
- Halsted Street, Western Avenue, Cicero, Berwyn, Riverside, La Grange Road, Hinsdale, Main Street, Lisle and Naperville placed by Claude, the others by the printed miles.

## Version 553

28 December 2026 (Brendan). Steam railway stations are hollow circles like the interurbans', a little larger, in place of squares: in the colour of the station's owner, and in the joint colour (union grey) where it was owned jointly.
- `oc` on each station (station_names.token): the owner as the station's panel names it. OWNER_FIX and OWNER_DESC decide where the track does not: a station is joint when a joint company or joint owners are known, never because it is called Union Station (Brendan, the same day). Most stations of that name keep one owner's colour.
- Owners put right in the panels too, where the railway with most lines had stood for the owner: Grand Central Terminal and 125th Street (New York Central), Springfield and Worcester, Mass. (New York Central), Portland, Me. (Maine Central), North Western Terminal, Chicago (C.&N.W.), East Winona (Burlington), Louisville Union Station (L.&N., in grey until that railway is on the map); the New York & Long Branch's stations joint.
- Joint, by Claude's knowledge of the terminal companies: Chicago Union Station, Cincinnati, Indianapolis, Columbus, Dayton, Peoria, Marion (Brendan), Englewood, Akron, Dallas, El Paso, Phoenix, Pueblo, Atlanta and Macon Terminal Stations, Meridian, Durham, Winston-Salem, Norfolk Terminal Station.

## Version 554

28 December 2026 (Brendan). How far can one get? Isochrones in the journey planner: with a start and no destination, the track is coloured by the earliest time it can be reached.
- A slider sets the time, 1 hour to 1 week, in 25 even steps that grow with the time (half an hour at the left, a day at the right). The five shades stretch to the time chosen: breaks near 1/12, 1/6, 1/3 and 2/3 of it, at round times.
- Ways in: leave "To" empty; "How far from here?" on a station in the planner; "How far can you get from here?" in a station's panel on the map, which carries the map's day and time.
- Tapping a station gives the time to it, and the journey there; a button over the journeys goes back. The address keeps the question (`within=`, hours).
- Waiting for the first train and at changes counts. The train that arrives first is followed, whichever line it is on.
- `reach()` in planner/router.js: one scan from the start to everywhere. tools/check_planner.js compares it with the independent search on 40 pairs.
- Also: Kingston (CN) and Oshawa (CN) said Canadian Pacific station in their panels; the key on the map showed a square for a railway station.

## Version 555

28 December 2026 (Brendan). In the planner the nine 'L' stations on the Loop that the North Shore Line called at count as Chicago (ALSO in planner/router.js). A journey uses the Loop stop that serves best (Clark & Lake northbound, Randolph & Wells inbound) and no longer runs on to Roosevelt Road. Grand Avenue and Merchandise Mart, north of the Loop, are still chosen by name.

## Version 556

28 December 2026 (Brendan). The railways of Mexico, from the Official Guide, May 1948, pages 1181 - 1186 and the short lines, on MexList's track: 74 lines, 281 trains, 383 stations.
- National Railways of Mexico, Tables 1 - 49; under their own names the Tehuantepec National (12) and the Veracruz to Alvarado (14); the Mexican Railway; the Mexico North-Western; the Mexican Northern; the Camargo & Western; the Coahuila & Zacatecas; the Minatitlan al Carmen. Each in its own colour (Brendan); the Mexican Railway Tyrian purple, its wires Esperanza - Paso del Macho (103 km) drawn solid.
- The National's tables carry dates of their own, 1935 - 1948; used as printed, the date in each line's source. All Central time, El Paso Mountain. Tables marked "Traffic suspended" (32, 44, 48) are left out.
- Table 37's narrow-gauge trains Oriental - Jalapa - Veracruz (August 1946) are left out: the Short Line of February 1948 (Table 33) had taken over that road. Kept behind '#-' in tables2.txt.
- Valley of Mexico: Buenavista at Brendan's point; today's suburban track stands for the old way into it; the Mexican Railway goes out by La Villa, dashed out of the station (1 km) and La Villa - Xalostoc (4 km). The Short Line goes by Lecheria, El Rey and San Agustin, which fits its printed 99 km; San Agustin's times are estimated.
- Trains that change number in a column are joined: 9 - 94, 93 - 10, 301 - 6 and 313 - 334 at Guadalajara, 202 - 204 and 203 - 201 at Ixtepec, 33 - 3 and 4 - 34 at Tultenango, 46 - 48 at Cuernavaca on Sunday, 273 - 504 and 503 - 274 at Hipolito (Claude's reading).
- Dashed, no trace on file: San Luis Potosi - San Felipe - Dolores Hidalgo - San Miguel Allende (the old main line), the Mexican Railway's four branches, Rio Verde, El Mante, Tlahualilo and Torreon - Matamoros - Gregorio Garcia, La Boquilla, the last mile to Guanajuato; and track rebuilt after 1948 south of Saltillo, near San Luis Potosi and near Jalapa.
- El Paso Union Station moved 1.2 km west to the depot; the National's trains cross the river to it.

## Version 557

28 December 2026 (Brendan). In the planner one can cross the Suchiate between Suchiate, Chiapas (National Railways of Mexico) and Ayutla, Guatemala (I.R.C.A.), 1.6 km apart: CROSS in planner/router.js, 60 minutes allowed (Claude's estimate). Vancouver - San Salvador is about ten days by train.
- Suchiate was tagged Guatemala by its position; now Chiapas. Jimulco (Coahuila), Tlancualpican and Beristain (Puebla) put right the same way (planner/states_by_hand.json).

## Version 558

28 December 2026 (Brendan). His second junction file (Version 524's list; traces/junctions/Junctions_to_trace_EDITS_Version_524.kmz, brendan_v524.geojson): 29 traces, notes and station points.
- Curves on his traces: J020, J022, J033, J036, J040, J046, J060 (J066 with it), J072, J146 (grade-separated), J153, J175, J221, J252, J315, J316, J359, J374, J455, J568 (the Wabash's track, for the C. & O. and P.R.R. trains), J570, J574.
- Syracuse: the main line on the 1947 alignment (from the U.S.G.S. quad), J012 on his trace; Oswego and Watertown trains come out on the main line and back in to the station.
- Guelph Junction: Hamilton - Guelph trains come in by the east leg of the wye, run through the station and leave by the west leg (J269, J270, his through track). Philadelphia, N.Y.: J271, J282 and the station at his point.
- Pembroke Junction: trains that do not serve Pembroke run straight through (J266), on a line of their own (oncn075bx); Pembroke's mixed trains still go up the spur.
- Williamsport, Pa.: the P.R.R. through its downtown station north of the river, no longer over the freight line south of it. Franklin, Ohio: the station on the main line, no spur to the town. Hagerstown: the W.M. and the P.R.R. / N. & W. stations at his points. Burlington, Ont.: trains stay on the main line. Foster, Que.: straight through the station.
- Winton Place, Cincinnati: one station for the B. & O., N.Y.C., P.R.R. and N. & W.; the B. & O.'s other one on its Dayton line, whose trains (Louisville - Cincinnati - Detroit) now run down that line and into the Union Terminal by Brighton.
- Dothan, Ala.: the Central of Georgia by his curve and the A. & St. A. B. up to the station, no longer across country.
- Meadow Bridge, W. Va. (J575): real switchbacks, left. J346 and J629: he took the sketch out and drew nothing: taken as no curve.
- Jasper, Ala.: the I.C.'s station moved on to his curve (Claude's point).

## Version 559

28 December 2026 (Brendan).
- Peoria: Union Station at his point (40.685211, -89.596392), and the New York Central (Peoria & Eastern), the Nickel Plate, the T.P. & W. and the Burlington into it on the Peoria & Pekin Union (his Mississippi Rails file, traces/ppu/), in the joint colour. The N.Y.C. from Pekin and the Nickel Plate from East Peoria share it from Wesley Junction over the bridge. Before, the N.Y.C. ran in a straight line across the river. The station's panel names the owners: Illinois Central, Peoria & Eastern, Nickel Plate, Chicago & North Western, Pennsylvania, Chicago & Illinois Midland.
- Chicago & Western Indiana suburban trains, Dearborn Station - Dolton: 9 trains from its Suburban Time Table of September 28, 1947 (Jon Roma's collection), in the joint colour. The folder says no trains on Independence Day; holidays are ignored, so they run on Monday 5 July. No. 71's 26 minutes from Sheldon Park to Kensington are as printed. The Dolton Branch south of 88th Street has no trace: straight and dashed, stations by street and printed miles (within 0.2 mile throughout).
- Planner, "How far from here?": a change of stations across a city no longer costs an extra ten minutes, as in the journeys.

## Version 560

28 December 2026 (Brendan).
- Chicago & Western Indiana: the Dolton Branch from 81st Street on his trace (traces/cwi/dolton_brendan.geojson); no dashes left. Sheldon Park, Kensington and Dolton by the printed miles.
- National Railways of Mexico on his OpenStreetMap export (tools/ndm_osm.py): the old main line San Luis Potosi - San Felipe - Rio Laja - San Miguel Allende, the Rio Verde branch, and the line into Guanajuato but for the last 500 m to the old station (dashed). The track agrees with the printed miles.
- Torreon - Matamoros on OpenStreetMap (the road took the old line), Matamoros - Coyote - Gregorio Garcia on the path he drew in the same export: Torreon - Tlahualilo 58.1 miles for 57.8 printed. Gregorio Garcia - Tlahualilo has only roads in the export: still straight and dashed.
- San Luis Potosi: the station at the end of its stub (his point, 22.153122, -100.97138); every train runs in and backs out. The stub's last 500 m to the main line dashed.
- Table 37, Oriental - Jalapa - Veracruz: Nos. 3, 4, 33 and 34 are in, beside the Short Line's trains (Table 33). All the tables are in the May 1948 Guide, whatever date is printed over them (Brendan). Nos. 6 - 4 and 3 - 5 through at Oriental.
- Jasper, Ala.: the Illinois Central ran from Haleyville over the Southern by trackage rights: that track in the Southern's green, and one station, the Southern's.

## Version 561

28 December 2026 (Brendan's images of Guide pages 594, 596, 597 and 618, and Mississippi Rails KMZ).
- Richmond, Fredericksburg & Potomac (rfp_build; Washington - Richmond, 31 trains, table of April 25, 1948): its own Nos. 10, 14, 16, 23 and 29 in a new blue (Claude's pick), the Atlantic Coast Line's (Broad Street Station) and the Seaboard's (Main Street Station) in the colours they had over the Pennsylvania.
- Through at Washington with the Pennsylvania's numbers, by its Table 20: Champion - East Coast 105 - 1 and 2 - 104, Champion - West Coast 195 - 91 and 92 - 194, Miamian 133 - 7 and 8 - 106, Palmetto 78 - 122, Havana Special 141 - 75 and 76 - 110, Silver Meteor 113 - 57 and 58 - 114, Silver Comet 197 - 33 and 34 - 196, Camellia 127 - 107 and 108 - 2d 176. No. 77 also takes passengers off 133, drawn with No. 7. Trains whose sleeping cars alone went on (the Palmland, No. 89, ...) are not joined. No. 141 stays in the Pennsylvania's colour: it also carried passengers for Washington.
- Hours not on the page: the Silver Meteor at Richmond (8.57 p.m. from the Seaboard's part of the page, 3.25 a.m. from the Pennsylvania's Table 20). Estimated: stops on signal at Potomac Yard and Woodford. No. 94's Sunday-only stops are drawn every day.
- Track: his file; 113.0 miles to Broad Street (113.5 printed), 116.5 to Main Street (116.5), the Seaboard's track from Acca to the station on his own trace. Dashed, Claude's: the last 0.4 mile into Broad Street Station.
- Washington - Alexandria for the Southern and the C. & O. on the same track, in place of a straight dashed line; the Pennsylvania's, wired, to Potomac Yard, the R.F. & P.'s beyond. Doswell is one station, at the crossing with the C. & O.
- Old Bay Line, Baltimore - Old Point Comfort - Norfolk, nightly each way (daylight time printed, shown an hour earlier). The two ships are not told apart: the page does not say which sails when.
- S.S. Florida, Peninsular & Occidental, Miami - Havana: from Miami Mondays and Fridays, from Havana Thursdays and Sundays. Wharf points and the course outside the reef are Claude's.
- Chicago & Western Indiana: the track ends at Dolton station; it ran 240 m past it.

## Version 562

29 December 2026 (Brendan's images of Guide pages 547 - 555, Mississippi Rails KMZ files, his traces at Lexington and Atlanta).
- Louisville & Nashville (ln_build; Tables 1 - 74, 36 lines, 128 trains, 782 stations): Cincinnati, Louisville and St. Louis to Nashville, Birmingham, Mobile, New Orleans, Memphis, Knoxville and Atlanta, with the branches. In the slate blue its track already had (Claude's pick). Table lengths come out within a mile or two of the printed miles.
- Mobile & Gulf, Artemus-Jellico and Tables 24 and 25 are freight service only: not drawn.
- Through with the Pennsylvania: the South Wind at Louisville (308 - 15, 16 - 309) and the Southland at Cincinnati (200 - 33, 32 - 201). Nos. 46 - 85 and 86 - 47 at Anniston, 55 - 155 and 156 - 56 at Evansville, 164 - 166 and 167 - 169 at Shelbyville are one train each.
- South Wind and Dixie Flagler ran every third day; the dates are on page 543, not on file. South Wind: from Louisville southbound Wednesday and Saturday, northbound Tuesday and Friday, by the Pennsylvania's pages. Dixie Flagler: the days its two partners leave over (Claude).
- Track: his file, over other railways where the L. & N. ran on them: the C. & O. bridge at Cincinnati, the Eads Bridge at St. Louis, the Southern's bridge at Decatur and its track Attalla - Gadsden. Lexington, and Atlanta over the Nashville, Chattanooga & St. Louis, on Brendan's traces. Dashed: Memphis (Aulon - the Southern), Attalla.
- Atlanta: Union Station and Terminal Station at Brendan's points.
- Louisville: the Kentucky & Indiana Terminal from Mississippi Rails, in place of straight dashed lines, for the Monon, the Southern and the B. & O.; joint colour. The C. & O. between Lexington and Louisville on the L. & N.'s own track, in its colour. Crescent Hill moved to its place.
- Frankfort & Cincinnati (Frankfort - Georgetown - Paris, four motor cars) and Oneida & Western (Oneida - Jamestown, two motor cars, two mixed trains), page 555. Bronze and brick, Claude's picks.
- Georgetown, Ky.: the Southern's station moved to where the Frankfort & Cincinnati crosses it.

## Version 563

29 December 2026 (Brendan's traces and Guide page 543).
- Memphis: the Louisville & Nashville by his connection to the Illinois Central (drawn in its colour; the Illinois Central's own file calls the piece trackage rights on the L. & N.), his second one to the Nashville, Chattanooga & St. Louis, along that past Union Station, and backing in. Bowling Green - Memphis is now 266.0 miles, as printed. No dashed line left there.
- Atlanta: the curve from the Peachtree line toward Terminal Station; the Southern's trains ran past the junction and back.
- Page 543: South Wind from Chicago July 7 and 10, from Miami July 5 and 8; Dixie Flagler from Chicago July 5, 8 and 11, from Miami July 6 and 9. The days on the map were already these.

## Version 564

29 December 2026.
- Memphis: in Version 563 the Louisville & Nashville's trains still turned straight into Union Station; now they run past it and back in, as Brendan has it (track_fixes.REROUTE).

## Version 565

29 December 2026.
- Nashville, Chattanooga & St. Louis (nc_build; Guide pages 560 - 562): 10 lines, 34 trains, 199 stations, on Mississippi Rails' track. Same colour as the Louisville & Nashville, which controlled it. Its trains go on as the L. & N.'s at Nashville under the same numbers; the City of Memphis changes number at Bruceton (6 - 106, 105 - 5). At Memphis its trains run past Union Station and back in. Not drawn: freight-only tables (below Huntsville, Metropolis), the taxi columns of Table 17. Flag stops printed without a time are not entered.
- West Point Route (Atlanta & West Point, Western Railway of Alabama; page 566) and Georgia Railroad (page 567), wpr_build: 6 lines, 26 trains, 112 stations, one colour (Brendan: effectively one company), each with its own name. The two halves of the West Point Route have one name, as in the Guide, so that through trains are not split at West Point. The Monroe Branch and the Tuskegee Railroad carried no passengers by the tables.
- The Crescent (New York - New Orleans) and the Piedmont Limited (Washington - New Orleans) are whole trains now: Southern, West Point Route, Louisville & Nashville; Nos. 35 and 36 run Washington - Montgomery.
- The Central of Georgia runs East Point - Atlanta over the A. & W. P.'s track, not a dashed line. Dashed: the Western Railway of Alabama over the river into Selma (2.9 miles; the file stops short).
- Checks: GTFS 0 problems, 0.0 km undrawn, planner 0 problems, 21 impossible hops (none new).

## Version 566

29 December 2026.
- Atlantic Coast Line (acl_build; Guide pages 572 - 586), from Brendan's images, on the track in his folder: all its passenger and mixed tables, Richmond - Tampa, Sarasota, St. Petersburg, Fort Myers and Naples, with the former Atlanta, Birmingham & Coast. The Havana Special, Champions, Miamian, Palmetto and Everglades are whole trains from New York or Washington. The Dixie Flagler and South Wind run through from the N. C. & St. L. and L. & N. to Jacksonville; with the City of Miami they share Nos. 5 and 6 south of Waycross, one each day. Their July dates are carried on from the May and June lists.
- Charleston & Western Carolina (page 589) and Columbia, Newberry & Laurens, in the Coast Line's colour under their own names; Clinchfield; Georgia Northern, Georgia, Ashburn, Sylvester & Camilla and Albany & Northern (one management, one colour); Atlantic & East Carolina; Apalachicola Northern, whose diesel motor train runs through to Climax over the Coast Line (Nos. 31 and 34); St. Marys; Mississippi & Alabama.
- Not drawn: freight-only tables, buses (Norfolk - Portsmouth, Charleston City Market, Tampa - Fort Myers). Flag stops printed without a time are not entered.
- Dashed: Grimes - Abbeville, Ala.; Havelock - Cherry Point, N. C.
- Savannah Union Station moved to the end of the Coast Line's lead; the Southern's trains reach it on real track.
- Journey planner: "Arrive by" jumped back to "Leave after" when only a starting place was filled in; now it stays, and the page asks for the destination.

## Version 567

29 December 2026.
- Richmond, Broad Street Station, on Brendan's traces (traces/rfp/broad_street_brendan.geojson): the station on its loop track, no longer dashed. The Coast Line's through trains come in by the west side and go out by the east (northbound the other way about), without backing; trains that end there use the west side both ways. Which way round the trains really ran is not known here.
- The missing wye track from the station lead to the James River bridge line: the Coast Line's trains no longer reverse at Acca.

## Version 568

29 December 2026.
- Richmond, Broad Street Station: every train goes round the loop counterclockwise (Brendan). Southbound trains come in by the west side and go out by the east; northbound trains the same, by way of the wye.
- Tennessee, Alabama & Georgia (Chattanooga Union Station - Gadsden, motor cars), Nelson & Albemarle (Esmont - Schuyler, Va.), Atlantic & Western (Sanford - Lillington, N. C.), Guide tables of March 1948 (Brendan's images); track from the state maps of Mississippi Rails. All in acl_build. Congo, a flag stop printed without a time, is not entered.
- United Fruit Company, Great White Fleet (us_boats_build, `ufc`): a 17-day cruise from New York every Friday, New York - Havana - Cristobal - Puerto Barrios - New York, folder effective June 4, 1948 (Brendan). Arrivals are printed only as a.m. or p.m.; the hours, piers and courses are Claude's. Four ships are at sea in the week; none is named in the folder.

## Version 569

29 December 2026.
- Florida East Coast (acl_build, 16 trains; Guide pages 622 - 624, schedules effective May 8, 1948, Brendan's images), Table 1, Jacksonville - Miami, on Mississippi Rails' track from Brendan's folder. Nos. 29 and 30 go by East Palatka, all the others by the Moultrie Cut-off, whose miles are the printed ones less 20 south of Bunnell.
- Through trains at Jacksonville: the Champion and the Miamian from New York; the Dixie Flagler, City of Miami and South Wind from Chicago, one each day as Nos. 3 and 4 (Nos. 5 and 6 on the Coast Line); on the map the South Wind runs from Chicago, the Dixie Flagler from Evansville and the City of Miami from Albany, Ga., until the Chicago & Eastern Illinois and the Central of Georgia are built. Page 622 prints their July dates: the ones carried on from May and June in V566 were right. Arrivals at New Smyrna Beach are from page 622 too.
- The Havana Special's Miami part (Nos. 75 and 76) starts at Jacksonville: the Coast Line's own Nos. 75 and 76 go on to Tampa. The Gulf Stream carries only through cars from other trains.
- As printed: No. 30 leaves Fort Pierce 10.40 a.m. and stops on signal at St. Lucie, 3 miles on, at 10.41. Flag stops without a time are not entered.

## Version 570

30 December 2026.
- Sebastian, Fla.: the Trans Florida Central uses the Florida East Coast's station (Brendan); its trains run the last third of a mile on the F. E. C.'s track. The F. E. C.'s other tables are freight only (Brendan).
- Chattanooga Union Station (Brendan's point): on its own stub tracks, from the Sidings folder of the N. C. & St. L. file, nos. 181, 183 and 184 of it. Trains from Nashville go in by the west side and out by the east, and the other way round; the Tennessee, Alabama & Georgia by the east side. The station point is on the platform tracks, 70 m from the point given.
- Selma, Ala.: the Western Railway of Alabama over the Alabama River on the Louisville & Nashville's track (Brendan), no longer dashed.
- McGregor Bay, Ont.: moved a mile up the line, by the printed 3.5 miles from Birch Island (station_moves.json, a "hand" entry: keep it when tools/town_moves.py is run again).
- C. N. Table 180: the motor train headed 77-71-75 cut into No. 77 (Hudson Bay Junction - Crooked River), No. 71 (- Prince Albert) and No. 75 (- North Battleford), joined; that 75 is the last leg's number is read from the heading (Claude). The Tuesday and Thursday train North Battleford - Prince Albert, printed in No. 16's column, has no number of its own and is shown without one.
- S.S. Evangeline: out of Hamilton by the channel and round the east and south of Bermuda (the course Claude's), no longer across the islands.

## Version 571

30 December 2026.
- Old Bay Line (Brendan's question): its course ran into Curtis Creek and other creeks near Baltimore for no timetable reason (the Guide has only Baltimore, Old Point Comfort and Norfolk). The shoreline used for the U.S. steamers stopped at 38.95 N., short of Baltimore, so the course was found on wrong water. The box now reaches 39.40 N.; the leg runs down the Patapsco and out into the Bay. The Bay steamers keep further offshore.
- The U.S. steamer courses (us_boats_build.py) are rounded at the corners ("less angular", Brendan): soft(), which keeps the ports and never adds land.
- Pacific Cruise Lines, S.S. Corsair (brochure, season 1948, Brendan): the cruise that left Vancouver (Canadian National Dock) Friday July 2 at 9.00 p.m., back July 14 at 3.00 p.m., by Ketchikan, Juneau, Sitka and Whittier, the ports on the brochure's map. Only the Vancouver hours are printed; the calls, two and a half days at Whittier, and the way home by Sitka and Ketchikan are estimated (Claude). Skinner & Eddy owned both this line and the Alaska Steamship Co.: the same livery, its own name. The special train Whittier - McKinley Park is not drawn (no times).

## Version 572

30 December 2026.
- The Chicago & North Western System (Brendan's images, Official Guide, May 1948, pages 798 - 819; his KMZ): 404 trains on 97 lines, every table that prints times. Not entered: tables without times or marked irregular (36, 40, 41, 75, 77), freight only (66, 82a, 94), buses (57a, 96a, Oral - Hot Springs, Deadwood - Lead). The Omaha Road (Chicago, St. Paul, Minneapolis & Omaha) goes under the C. & N. W.'s name: the Guide prints it as one system.
- The streamliners and Overland trains Chicago - Omaha, until now drawn as the Union Pacific's (upmw1x, upmw2x), are the C. & N. W.'s to Omaha Union Station, joined there to the Union Pacific's. The Mountaineer is C. & N. W. 403 / 404 to the Milwaukee Road's station at Minneapolis, joined there to the Soo Line's 13 / 14 (sk_cnw_t017 no longer used).
- Trains sharing a station: Mankato, Clinton, Cedar Rapids Union Station, Omaha Union Station, St. Paul Union Depot, the Great Northern Station at Minneapolis, Stillwater. Everywhere else the C. & N. W. has its own (Claude).
- Dated trains by their real dates: The Flambeau north daily from July 6 except Monday 5 (R), south daily except Tuesday 6; the Wisconsin Lakes Special north Friday July 9, south Monday 5 and Tuesday 6; the Mountaineer daily (first trips June 29 and July 5).
- Table 90's "Additional Trains" Chicago - Waukegan (37), printed with leaving times only, take the running times of Nos. 311 and 454 (estimated).
- As read (Claude): several numbers over one column are cut where the train changes (52 - 15 - 23, 24 - 14 - 57; 11 and 16 between Eagle Grove and Fox Lake). Kaukauna and Appleton have a second station on the Manitowoc line, "(South)", not printed so.
- Printed oddities kept: Blair 7.5 miles from Missouri Valley (13 on the ground); Bingham Lake 10.50 / 10.20; No. 22 starts at Fall Creek though No. 21 ends at Altoona. No. 364's arrival at Hudson is estimated (7.55 p.m.).
- Dashed: Trempealeau - Galesville, in neither the C. & N. W. file nor the Wisconsin state map.
- S.S. Brazil, Moore-McCormack Lines (Brendan; brochure of January 1948): every second Friday from New York, 38 days. She sailed on June 4, 1948 (Brooklyn Eagle), so Trinidad is Wednesday July 7, 2 a.m. - 5 p.m., and New York Monday July 12, 7 a.m. She comes in at the edge of the map's water. The Uruguay and the Argentina are off the map all week.
- Found on the way: Eau Claire, Ont. (Canadian Pacific) had shared a stop in the GTFS feed with Eau Claire, Wis.; it has its own again. The Milwaukee Road draws its own main line in Wisconsin, which the Mountaineer's line had drawn.

## Version 573

30 December 2026.
- Duluth (Brendan): the Chicago & North Western (Omaha Road) had its own depot at 200 Fifth Avenue West, beside Union Depot, and the Duluth, Winnipeg & Pacific's trains used it (Wikipedia, american-rails.com, west2k.com agree). The C. & N. W. now runs to it on Brendan's trace (traces/cnw/system/duluth_brendan.geojson; it had stopped 0.9 mile short), and C. N. Nos. 19 and 20 end there instead of at Union Depot. Union Depot keeps the G. N., N. P. and D. M. & I. R.
- track_tidy.early(): before the stations are named, a line can be given another railway's station ('early' in track_tidy.json: 'end' the track, 'restop' the station).

## Version 574

30 December 2026.
- The Seaboard Air Line (Brendan's images, Official Guide, May 1948, pages 605 - 616; the KMZ in his folder; sal_build): every table with times, from Richmond (Main Street Station) to Miami, St. Petersburg, Venice, Port Boca Grande, Chattahoochee, Atlanta, Birmingham, Montgomery and Rutherfordton. Joined to its trains over the R. F. & P. at Richmond (its 95, 93, 107, 110, 96, 108, 94 are the Seaboard's 5, 3, 7, 10, 6, 8, 4) and so to New York, and at Chattahoochee to the Louisville & Nashville's 60 - 63 (New Orleans - Florida Limited and Express).
- With it the Macon, Dublin & Savannah (the Seaboard's: its livery, its own name), the Savannah & Atlanta, the Aberdeen & Rockfish (its "rail-bus" a motor train: Brendan), the Cadiz, the Smoky Mountain, the Fernwood, Columbia & Gulf, the Rockdale, Sandow & Southern, the Alabama, Tennessee & Northern and the Tennessee Railroad. Colours by Claude.
- Not drawn: freight service only (tables 8, 8a, 9, 10, 30, 32, 39 - 44, 48, parts of 46 and 47), buses (Yulee - Fernandina, Monticello, Lake Wales, Venice - Fort Myers, the St. Petersburg - West Lake Wales parlor bus), the Useppa Island yacht, the Aberdeen & Rockfish's freights 21 and 22.
- Shared stations (Claude): Main Street Station, Richmond; Union Stations at Durham, Savannah, Montgomery, Tampa, Ocala, Plant City and Wilmington; Jacksonville Terminal; Terminal Stations at Atlanta, Birmingham and Macon; Chattahoochee. Raleigh is the Seaboard's own station of 1942. Mobile (A. T. & N., Telegraph Road at the State Docks) and Knoxville (Smoky Mountain, 848 West Main Street, over the L. & N.'s bridge) after chicagorailfan.com.
- Several numbers over one column are cut where the train changes: 28 - 427 and 428 - 27 at Plant City, 26 - 257 at Durant, 30 - 321 at Valrico (the main line's numbers run the other way: Claude).
- Printed oddities: Ocala's 734.7 miles is taken as 740.7, Luray's 146.4 as 446.4; Marietta - White House, 3.6 miles in 2 minutes, stays as printed. Nos. 9 and 10 stop at Avon Park and Sebring without a time: not shown. No. 5's flag stops at Sanie and Parsons are Saturdays and Sundays only: left out.
- Duluth's depot is named as the C. & N. W.'s.

## Version 575

30 December 2026.
- Planner (Brendan: the Sunbeam did not show, Houston - Dallas): a train that goes through without a change is listed also when another leaves later and arrives sooner, if it takes no more than half as long again as the quickest journey; at most six such trains beside the usual journeys (planner/router.js, EXTRA). The Sunbeam leaves Houston at 4.45 p.m. for 9.10; the Twin Star Rocket leaves at 5.00 and is in at 9.00, and had hidden it.

## Version 576

30 December 2026.
- The Gulf, Mobile & Ohio (Brendan's images, Official Guide, May 1948, pages 637 - 641; the KMZ in his folder; gmo_build): "The Alton Route", Chicago - Springfield - St. Louis and Kansas City; St. Louis - Kansas City over the Burlington's Mexico Cut-off (its track St. Louis - Old Monroe - Francis, in its colour); Roodhouse - Godfrey, Dwight - Washington; and the lines south, St. Louis - Jackson, Tenn. - Mobile, Montgomery and New Orleans (The Rebel, the Gulf Coast Rebel).
- The Chicago & Illinois Midland, Pekin - Springfield (Brendan's image; table of October 1947; track from the Illinois state map). Peoria - Pekin was freight only. Its Springfield station of 1937 at 15th Street and North Grand Avenue (chicagorailfan.com). Both colours by Claude.
- Buses are not drawn (nearly half the columns south of St. Louis, and Tables 13 - 21). Nos. 7 and 9 stop at Chenoa on Sundays and Mondays only: left out.
- Nos. 11 and 12 use the Eads Bridge and the Relay Depot; the others the Merchants Bridge, as the sign says. The Washington Avenue stop of those is put on the levee, where the Nickel Plate's is.
- Mobile: the Southern's trains end at the Gulf, Mobile & Ohio's Terminal Station (Wikipedia, chicagorailfan.com), not at the Louisville & Nashville's; the dashed link is gone and the L. & N. has its station to itself.
- Foxworth - Columbia, Miss., is in the G. M. & O.'s colour (Fernwood, Columbia & Gulf trains).
- The Monongahela Railway checked against Mississippi Rails' state maps (Brendan): the whole line, Brownsville - Fairmont, is within 25 m of theirs. The West Virginia half had come from OpenStreetMap while their site was down. No change.

## Version 577

30 December 2026.
- Stops made on some days of the week only are now shown, by a second version of the train for those days (Brendan). Gulf, Mobile & Ohio Nos. 7 and 9 at Chenoa: "Stops Sunday and Monday to discharge passengers", at 1.36 and 2.15 a.m., so the trains that leave Chicago on Saturday and Sunday night. Seaboard No. 5, The Cotton Blossom, at Sanie and Parsons, Ala., Saturday and Sunday.
- Correction: the G. M. & O.'s Nos. 505 and 524 run on Sundays only (the section sign); Version 576 had them Monday to Friday.
- Montreal & Southern Counties No. 431's four Sunday signal stops have no printed times: still left out.
- The journey planner and the page follow a train on to whichever of several later pieces runs that day (no change of trains shown at Hamlet).

## Version 578

30 December 2026.
- The Central of Georgia (Brendan's images, Official Guide, May 1948, pages 666 - 670; Mississippi Rails' two KMZs; cga_build, in place of cofg_build): Atlanta - Macon - Savannah (the Nancy Hanks II), Macon - Albany - Dothan - Hartford, Birmingham - Columbus - Albany and Macon, Smithville - Montgomery, Columbus - Andalusia, Griffin - Chattanooga, Columbus - Newnan - Atlanta (the Man O'War, over the Atlanta & West Point north of Newnan), Millen - Augusta, Gordon - Porterdale, Macon - Athens, Eufaula - Ozark, Opelika - Roanoke, Cuthbert - Fort Gaines.
- Its own short lines, in its colour: Sylvania Central, Louisville & Wadley, Wadley Southern, Wrightsville & Tennille (tables of January 1945 but the first).
- The Georgia & Florida, Augusta - Valdosta - Madison, Midville - Statesboro, Nashville - Moultrie (tables of May 4, 1947; Georgia and Florida state maps); the Columbus & Greenville (January 1, 1948). Augusta - Greenwood and Douglas - Relee were freight only.
- Through trains: the City of Miami and the Seminole, Chicago - Birmingham - Albany - Jacksonville (Illinois Central, Central of Georgia, Atlantic Coast Line); the Flamingo and Dixie Limited, the Dixie Flyer and the Southland, Atlanta - Albany - Florida. They change numbers at Macon or Americus, as the double column heads say. The Seminole's Savannah cars are a second train from Columbus. At Atlanta the trains from the north use Union Station and these the Terminal Station: not joined.
- Printed oddity: No. 1 at Marlow, 6.37 between 6.44 and 7.00, is taken as 6.57. State Sanitarium (16.5 miles) goes before Allen's Sanitarium (15.7), in the order of the times.
- The Central of Georgia is burnt orange (Claude): the purple was the Coast Line's, near enough. Georgia & Florida teal, Columbus & Greenville blue.
- Charleston, S.C. (Brendan): the Southern at Line Street Station, used after the fire of 1947 at Union Station; the Seaboard at Grove Street Station; the Coast Line's through trains stay at North Charleston. The dashed link to Union Station is gone.
- East St. Louis (Brendan's trace): the Baltimore & Ohio reaches the Relay Depot by its own connection.
- Merchants Bridge (Brendan, with his trace): the trains of the old Alton and of the Wabash use the Terminal Railroad from Union Station by the levee and the bridge to Hoyt and join their own lines near Granite City. The turn drawn at the east end of the bridge could not be made, and the Alton trains no longer run on the Burlington's track along the levee.

## Version 579

30 December 2026.
- The Florida trains run through Atlanta (Brendan): the Southland (Louisville & Nashville 33 / 32, Central of Georgia 32 - 33), the Dixie Flyer (Nashville, Chattanooga & St. Louis 95 / 94, Central of Georgia 94 - 95) and the Dixie Limited (93 / 92, 92 - 93); the Flamingo (Louisville & Nashville 17 / 18) is put on and taken off the Dixie Limited there. The Guide shows through sleepers and coaches on all four (page 666).
- They go from Union Station to Terminal Station and back over the Atlanta & West Point's track. The Guide prints only the arrival at one station and the departure from the other; the minutes of the move itself are Claude's and marked as estimates.

## Version 580 (30 December 2026)
- The St. Louis-San Francisco, the Frisco (Official Guide, May 1948, pages 690 - 696, tables of May 15; Brendan's images): 72 trains or pieces on 26 lines, about 4,500 miles, and its Quanah, Acme & Pacific, Quanah - Floydada (February 1948). New step slsf_build. Track: Mississippi Rails' KMZ, with the Arkansas, Oklahoma and Texas state maps for the Jonesboro - Blytheville and Wilson lines, the way into Ardmore, the cut-off by Lake Texoma (Mead - Lakeside) and the Q. A. & P. Stations shared: St. Louis and Kansas City Union Stations, Memphis Central (condrenrails.com), Birmingham Terminal, Tulsa, Oklahoma City, Wichita, Paris, Dallas, Fort Worth, Irving, Tupelo (msrailroads.com; the G. M. & O.'s station moved to the crossing). Buses, freight-only lines and stops without times left out.
- Columns with two or three numbers are joined trains: 3 - 403 St. Louis - Quanah, 107 - 223 - 207 Springfield - Pensacola; cars off and on: 111 / 103, 117 / 121, 6 / 112, 3 / 303, 5 / 705, 108 / 808, 106 / 806; 104 / 118, 124 / 118, 111 / 5, 304 / 4, 704 / 4, 805 / 105, 208 / 108.
- Nos. 1 and 2, the Texas Special, end at Vinita, where they go over to the Katy (page 686 not on hand): the Vinita times are Claude's, marked as estimates.
- The Illinois Central's Birmingham trains are in the Frisco's colour between Jasper and Birmingham (trackage rights).
- Tulsa Union Depot is at Boston Avenue on the Frisco; the Santa Fe is carried on to it, the last 700 m.
- The Southland: Nos. 200 and 201 now run between Fort Wayne and Richmond, Ind. (2.27 - 4.30 a.m., 12.30 - 2.53 a.m. Central), so the train is whole Chicago - Tampa; Nos. 537 and 506 begin and end at Fort Wayne; the Wabash's cars to and from Detroit join there (tools/prr_fix.py). Philadelphia - New York Nos. 200 and 201 have lost the name.
- real_ends: a train that only gives off or takes on cars keeps its own ends.

## Version 581 (30 December 2026)
- The Missouri-Kansas-Texas, the Katy (Official Guide, May 1948, pages 704 - 710, tables of May 16; Brendan's images): St. Louis and Kansas City - Parsons - Denison - Dallas / Fort Worth - Waco - San Antonio / Houston, the Oklahoma City line, the Neosho, Stamford, Wichita Falls and Forgan lines and the mixed trains. New step mkt_build. Track: Mississippi Rails' KMZ and the Texas state map (Austin - San Marcos over the International-Great Northern).
- The Kansas City Southern and its Louisiana & Arkansas (tables of June 22 and December 17, 1947): the Southern Belle (1, 2), the Flying Crow (15, 16 and 5, 6), the Shreveporter (3, 4), names confirmed by Brendan. One colour, two labels.
- The Nacogdoches & Southeastern, the Louisiana & North West (Gibsland - Chestnut), the Mississippi & Skuna Valley (its old line, before Grenada Lake) and the Kansas, Oklahoma & Gulf (Muskogee - Denison). Track from the state maps.
- The Texas Special runs through from St. Louis over the Frisco and the Katy. No time is printed at Vinita: Claude's, marked as estimates (No. 2 now 4.08 a.m.).
- Trains that run as one Parsons - Denison are drawn once there, under the number of the St. Louis - San Antonio train; the others are put on and taken off (SPLIT_OFF, PUT_ON): the condensed table on pages 704 and 705 shows them so.
- Stations: the Katy's own at Houston (Main Street), Waco, San Antonio, Denison and Oklahoma City; Texas & Pacific Station, Fort Worth; Bartlesville with the Santa Fe; Joplin Union Depot with the Kansas City Southern; Rampart Street Station, New Orleans (chicagorailfan.com, donsdepot.irm.org, nolahistoryguy.com, Wikipedia).
- Read or judged: No. 32 at Woodbine, 10.40 p.m. after Whitesboro at 10.25, a misprint, left out; Table 21's last times, printed beside Garvin, put at Parsons.
- Left out: buses, taxis, freight-only and irregular service (Beaver, Meade & Englewood).

## Version 582 (30 December 2026)
- The Missouri Pacific Lines (Official Guide, May 1948, pages 736 - 750; Brendan's images), with the International-Great Northern, the Gulf Coast Lines and the Houston North Shore: St. Louis - Kansas City - Omaha / Pueblo, St. Louis / Memphis - Little Rock - Texarkana / Lake Charles, Longview - San Antonio - Laredo, Houston - Brownsville and New Orleans, and the branches. 223 trains on 69 lines with the three railways below. New step mp_build. All lines carry the one name. Track: Mississippi Rails' KMZ, with the Colorado, Arkansas, Nebraska and Texas state maps.
- The Missouri-Illinois and the Doniphan, Kensett & Searcy, in the Missouri Pacific's colour; the Rio Grande Southern, as motor trains, in the Rio Grande's.
- The Galveston, Houston & Henderson's trains are the Missouri Pacific's Nos. 31 and 32, drawn once.
- The Kansas City-Florida Special runs through: Frisco 105 - 106, Southern 7 - 8, joined at Birmingham (Brendan).
- The Katy's station at Houston moved to Brendan's point.
- The Gulf Coast Lines trains that came with the Illinois Central (ic_t040gcl) are now in mp_build.
- Drawn as mixed trains: "Local freight" and "Mixed train" (the pages have a separate sign for "Freight service only", left out); Missouri-Illinois Nos. 92 and 93, which stop on signal for passengers.
- Estimated: the Houston North Shore's times (1 1/2 hours a run is printed), the Doniphan, Kensett & Searcy's arrivals (15 minutes).
- The trains over the Texas & Pacific (Texarkana - Longview, Alexandria - New Orleans) wait for its own pages.
- Left out: Table 24 ("consult agent") and Table 32 (no times).
- Holes of up to 450 m where one line leaves another's track are closed (160 before): track_tidy.join.

## Version 583 (30 December 2026)
- St. Louis: the Missouri Pacific's Texas trains turn south at Tower Grove, over the line from Iron Mountain Junction to Davis Junction (Brendan noticed them running back past Union Station to the river). 9.6 miles St. Louis - Broadway as printed, 14.5 before. The piece was on file (Missouri_Pacific.kmz, no. 765) and had been left out.

## Version 584 (30 December 2026)
- The electric line McCarty Avenue (Houston) - Baytown carries the name Beaumont, Sour Lake & Western (Brendan), as the Guide heads it, in the Missouri Pacific's colour; its trains' notes name it as a Missouri Pacific subsidiary, lessee of the Houston North Shore. Electric, as the timetable says (Brendan); the wires came down on 25 September 1948 (tundria.com).

## Version 585 (31 December 2026)
- The Texas & Pacific (Official Guide, May 1948, pages 759 - 765, tables of March 28, 1948; Brendan's images): Texarkana - Marshall - Dallas - Fort Worth - El Paso, New Orleans - Shreveport - Marshall, the Pleasant Hill line, Texarkana - Paris - Sherman - Fort Worth, Texarkana - Shreveport; 24 trains. In the Missouri Pacific's blue, which held most of its stock, under its own name. New step tp_build. Track: Mississippi Rails' KMZ.
- The Missouri Pacific's trains over it are whole: the Sunshine Special (21 - 201 - 21, 1, 2, 22 - 202 - 22), the Texan, the Southerner, Nos. 237 / 238 and 715 / 716; the Texas Limited and Louisiana Limited, New Orleans - Fort Worth and El Paso; through cars with the Southern Pacific at El Paso (Nos. 7 - 1, 11 - 43, 2 - 8, 44 - 2). Evidence: "Condensed schedules of thru sleeping car lines", page 759, and train names; no join rests on a double heading alone.
- New Orleans: by the Huey P. Long Bridge and the Public Belt to the Texas Pacific-Missouri Pacific Station (17.0 miles to Avondale, as printed). Shreveport: in to the station at 104 Market Street and back out; the Texarkana trains at Texas Avenue. Dallas: Union Terminal and round by the Southern Pacific on the east side. Sierra Blanca - El Paso over the Southern Pacific.
- Whitesboro - Fort Worth is the Texas & Pacific's track; the Katy runs over it.
- The Colorado Eagle runs through St. Louis - Denver, Missouri Pacific 11 - 12, Rio Grande 4 - 3 (Brendan). The Royal Gorge too, by its name: Missouri Pacific 15 / 16 with the Rio Grande's 1 / 2 at Pueblo, as through cars.
- Small railways (Brendan's images): the Angelina & Neches River (Keltys - Lufkin - Chireno), the Warren & Ouachita Valley, the Manitou & Pike's Peak cog railway, the Ferdinand, the Louisville, New Albany & Corydon. Track from the state maps.
- The Chicago & Eastern Illinois (pages 779 - 783, tables of April 25, 1948): Chicago - Evansville, - St. Louis, - Thebes, Fort Branch - Mt. Vernon, Cypress - Joppa; 24 trains. New step cei_build. The Dixie Flyer, Dixie Limited, Dixie Mail, Dixie Flagler and Chicago Express joined to the Louisville & Nashville at Evansville. The Dixie Flagler leaves Chicago July 5, 8 and 11 and reaches it July 7 and 10. The mixed trains don't run on Monday July 5: the table says so for a Fourth of July that falls on a Sunday.
- Left out, no times printed ("mixed, irregular schedule"): Weatherford, Mineral Wells & Northwestern, Abilene & Southern, Texas-New Mexico. Freight only: the Denison & Pacific Suburban, Texas Short Line, Texas South-Eastern, De Kalb & Western and the branches.

## Version 586 (31 December 2026)
- The Chicago Great Western (Official Guide, May 1948, pages 1006 - 1008, tables of January 18, 1948; Brendan's images): Chicago (Grand Central) - Oelwein - St. Paul - Minneapolis, Oelwein - Des Moines - Kansas City, Hayfield - Omaha (Burlington Station), Oelwein - Rochester - Dodge Center, Randolph - Red Wing - Rochester, Oelwein - Clarion; 26 trains. New step cgw_build. In the colour its track already had on the map.
- Chicago Great Western trains with two numbers are whole: the Minnesotan (1 - 23, 26 - 2: the name is printed over both), Minneapolis - Kansas City (24 - 15, 16 - 25: one column in Table 2 and in the condensed table), Minneapolis - Omaha (22 - 31, 28 - 33, 32 - 27, 34 - 21: one column in Table 3), and the motor train Chicago - Clarion (3 - 35: "Motor from Chicago"). Nos. 11, 12, 36 and 41 - 44 are connections and stay apart.
- Over other railways: Forest Park - Chicago on the Baltimore & Ohio's terminal line; Galena Junction - Dubuque on the Burlington and Illinois Central; Rochester - Dodge Center on the Chicago & North Western; St. Paul - Minneapolis on the Great Northern; St. Joseph - Bee Creek on the Santa Fe; the Leavenworth bridge, then the Missouri Pacific to Kansas City; Council Bluffs - Omaha on the Union Pacific bridge.
- The Minneapolis & St. Louis (pages 1012 - 1013, tables of December 28, 1947): Minneapolis - Des Moines, - Watertown - Leola, Albert Lea - Albia, Oskaloosa - Peoria, Estherville - Fort Dodge and four branches; 26 trains. New step mstl_build. Its trains end at Minneapolis, as its note says. Nos. 7 and 8 end at Albia: the sleepers and chair cars of Table A are the Wabash's own, Des Moines - St. Louis. Nos. 50 and 51 are local freights that carry passengers: mixed. The Corwith branch prints times only at the ends and Belmond. Freight only or irregular, left out: Winthrop - Estherville, Tracy - Des Moines, Laurel.
- Fifteen short lines (Brendan's images; slr_build), track from Mississippi Rails' state maps and MexList: Escanaba & Lake Superior; Montana Western; Rock Island Southern (freight trains with passengers in the caboose: mixed; Monmouth - Galesburg electric, Brendan); Wichita Falls & Southern; Roscoe, Snyder & Pacific; Dardanelle & Russellville; El Dorado & Wesson; Moscow, Camden & San Augustine; Apache; Paris & Mt. Pleasant; Texas, Oklahoma & Eastern and De Queen & Eastern; Nezperce; Waco, Beaumont, Trinity & Sabine; Western Railway of Mexico (Culiacan - Limoncito).
- Dashed, no track on file: the Montana Western and the Rock Island Southern, straight from town to town.
- No times printed: Milwaukee Electric, Salt Lake, Garfield & Western, Pacific Railway of Costa Rica, Pacific Railways of Nicaragua (TODO).

## Version 587 (31 December 2026)
- The Rock Island Southern on its own track (Brendan's KMZ, Mississippi Rails, the streetcars and interurbans table): Southern Junction - Matherville - Gilchrist - Aledo and Monmouth - Cameron - Galesburg, with its own stations at Aledo, Monmouth, Cameron and Galesburg. Electric only on the eastern division, Monmouth - Galesburg (Brendan).
- Rock Island - Milan is on the Rock Island's track, from its station. Milan - Reynolds - Southern Junction, taken as the Rock Island's branch (Claude), is on no file and stays dashed.

## Version 588 (31 December 2026)
- The Rock Island Southern beside the Burlington, Monmouth - Galesburg (Brendan: "rendered kind of funny"): one unbroken line, and only it electric; the Burlington next to it had been marked electric too, and 800 m near Galesburg was missing.
- The same slits (40 m gaps where a line hidden beside another was drawn again) are closed everywhere: parallel.py. A hidden stretch shorter than 800 m is drawn too where the line's own track is drawn at both its ends.

## Version 589 (31 December 2026)
- Headings are not through trains (Brendan, 30 and 31 Dec 2026). All 383 joins with a change of number were tested (tools/check_joins.py, new): a name printed on both pieces, or a number that ends just where the other begins and is in no other table. Most pass. Taken apart, 24 joins:
  - Frisco: 107 - 223 - 207, 208 - 108, 108 - 808 (Memphis, Amory); 3 - 403, 404 - 4 (Oklahoma City); 5 - 705, 704 - 4 (Monett); 117 - 121, 124 - 118, 111 - 103, 104 - 118 (Fort Scott); 805 - 105, 106 - 806 (Memphis). Kept: the Kansas City-Florida Special, the Will Rogers to and from Wichita (named on both), the Oklahoman at Afton (its name).
  - Rio Grande 115 - 215, 216 - 116 at Alamosa, where the gauge changes. National Railways of Mexico 301 - 6, 9 - 94, 93 - 10, 313 - 334 at Guadalajara and 46 - 48 at Cuernavaca. Canadian National M124 - M263 at New Glasgow.
  - Texas & Pacific 27 - 7 and 8 - 20 at Marshall.
- The Texas & Pacific's trains keep their own ends at El Paso (Brendan): only cars go on over the Southern Pacific, said in the trains' notes. Its Nos. 21 and 11 are one train, New Orleans - El Paso: No. 11 starts at Marshall, as No. 21's continuation (Guide pages 759, 762, 763).

## Version 590 (31 December 2026)
- The Northern Railway of Costa Rica (Brendan's image, 30 Dec 2026; his OpenStreetMap export of Nicaragua and Costa Rica, 31 Dec 2026): Limon - Siquirres - Cartago - San Jose - Alajuela daily, Limon - Guapiles on Sundays. nrcr_build.py, tools/nrcr_import.py, tools/nrcr_gen.py.
  The Guide's page is a note in words with the end times only: Bataan, Siquirres, Turrialba and Cartago are estimated by the distance, and so are the Alajuela train's arrivals (47 minutes for 13 miles). No Sunday train back from Guapiles is printed.
  The branches it names without times (Toro Amarillo beyond Guapiles, Penhurst, Estrada, Dorotea, Africa, Golden Grove, Pejivalle) are not drawn. Yellow as the International Railways of Central America (United Fruit; Claude's pick).
- Washington & Old Dominion Nos. 1, 2 and 3 are motor trains (Brendan, 31 Dec 2026).
- St. Louis: no train turns at Washington Avenue (Brendan, 31 Dec 2026). The levee line passes the Eads Bridge line there without a connection. The Burlington's line to Burlington, Iowa, the Gulf, Mobile & Ohio's to Chicago and to Kansas City, the Katy's and the Chicago & Eastern Illinois's
  now run Union Station - Gratiot Street - the levee, as the Nickel Plate and the Rock Island did (track_tidy.json, relay, "St. Louis levee").
- The list of railway colours has the Minneapolis & St. Louis again.

## Version 591 (31 December 2026)
- The Montana Western, Valier - Conrad, on Brendan's trace (31 Dec 2026) in place of a dashed line; the last 130 m to the Great Northern's station are Claude's. traces/slr/montana_western_brendan.geojson.
- The Great Northern north of Conrad on the line before the curve was eased (Brendan's trace, the same file; track_tidy.json, relay).
- The Escanaba & Lake Superior in violet: its brown was nearly the Milwaukee Road's, and it was no subsidiary of that road in 1948 (Brendan).

## Version 592 (31 December 2026)
- Houston: the Houston Belt & Terminal's curve at Belt Junction, west to south, on Brendan's trace (31 Dec 2026; traces/hbt/belt_junction_brendan.geojson; track_tidy.json, relay): the Rock Island and the Burlington-Rock Island run round it, the Missouri Pacific's Palestine line joins it.
  The Missouri Pacific's Beaumont trains come from the east and still turn on Claude's straight link.
- Houston Union Station on Brendan's traces (31 Dec 2026; traces/hbt/union_station_brendan.geojson): one station track in place of the fork, a curve to the south (Santa Fe, Missouri Pacific to Galveston and Brownsville) and one to the north, by which the trains from the north now come in; they had run past
  the station and in again from the south. Dashed: 1.5 km across Buffalo Bayou, from the north curve's end to the Houston Belt & Terminal's trace at 29.7715, -95.3448 (Claude). The station is the Houston Belt & Terminal's (Brendan). The Missouri Pacific's Galveston trains leave by his connector at 29.7465, -95.3450. track_tidy.json has its own 'ends' list, with 'segs' (owners by metres).
- Bellaire, Texas: the Southern Pacific's trains Houston - Kenedy round the wye on Brendan's trace (31 Dec 2026; traces/sp/bellaire_wye_brendan.geojson).

## Version 593 (31 December 2026)
- The Santa Fe between Rosenberg and Houston runs by the Texas & New Orleans to its crossing with the Houston Belt & Terminal (29.6948, -95.3277) and by that railway into Union Station, not by Grand Central Station and a dashed line (Brendan, 31 Dec 2026). The Guide: "Via T. & N. O. R. R. Rosenberg to Houston."
  Track: the old Galveston, Harrisburg & San Antonio, Stella - Harrisburg (Mississippi Rails). Richmond - Houston measures 33.2 miles against 36.4 printed; it was 35.3 by Grand Central. track_tidy.json: relay takes 'segs' too.
- Houston: the Houston Belt & Terminal from Belt Junction to Union Station on Brendan's trace from old maps (31 Dec 2026; traces/hbt/belt_junction_brendan.geojson), with the curve from the east (the Missouri Pacific's Beaumont trains) and the connection from its Palestine line. It takes the place of
  V592's curve, of the dashed mile across Buffalo Bayou and of the Mississippi Rails piece 29.7715 - 29.8126 on -95.345 to -95.350, which is the Missouri Pacific's and mislabelled in that file (Brendan); no passenger train on the map uses that one.

## Version 594 (31 December 2026)
- The Santa Fe between Rosenberg and Houston again by Bellaire and past Grand Central Station, now on real track: the connection built by the Galveston, Houston & Henderson from the T. & N. O. (29.7652, -95.3581) to Union Station's north curve (sent by Brendan, 31 Dec 2026; traces/hbt/ghh_connection.geojson).
  Rosenberg - Union Station measures 39.4 miles, 39.4 printed (Table 72; Richmond 36.2, 36.4 printed). V593's way by the Stella - Harrisburg line and 29.6948, -95.3277 was 33.1. No stop at Grand Central: the Guide prints none.

## Version 595 (31 December 2026)
- New Orleans: the Louisiana & Arkansas into Rampart Street Station on real track in place of a dashed straight line of 1.1 miles (Brendan, 31 Dec 2026: it is in the Louisiana & Arkansas folder of the Louisiana state map, Mississippi Rails; there from 1941 Illinois Central property maps). tools/mkt_hosts.py reads it from traces/mkt/Louisiana_State_Map.kmz.
  The station moves about 180 m, to the end of the platform track (29.9480, -90.0760); the building is at 29.9483, -90.0759 in the same file.
- tools/export_frequency_all.py: trains per day on every piece of track, as a KML.

## Version 596 (31 December 2026)
- Every dashed (straight-estimate) stretch outside Mexico was routed through the Mississippi Rails state maps, the railways' own files (Sidings folders too) and the track already on the map; the printed miles decided (Brendan, 29 Dec 2026). Now on real track, track_tidy.json 'relay', 'ends' and new 'lay' (a whole line):
  Rock Island Des Moines - Gowrie on the Minneapolis & St. Louis, Omaha - Albright on the Union Pacific, Camden on the Cotton Belt, Keokuk on the Burlington, Alexandria - Lamourie on the Texas & Pacific (12.6 miles, 12.9 printed); Santa Fe Geuda Springs - Anthony on the Kansas Southwestern, Fort Worth - Dallas on the Texas & Pacific, Enid on the Frisco, Fort Worth from Brownwood;
  Pere Marquette New Buffalo - Porter; Milwaukee Road Austin - Hayward by Ramsey and Bridge Junction - Maple Avenue, Terre Haute; Michigan Central Vassar - Saginaw; West Shore at Saugerties; Dayton; Southern over the Kentucky & Indiana bridge at Louisville; Chesapeake & Ohio at Louisville; Burlington at Quincy, Sioux City and the Crescent Bridge; Fort Worth & Denver City; Katy at Denison;
  Norfolk & Western at Lynchburg, both ways (Union Station - Lone Jack 7.2 miles, 7.4 printed; 12th Street at its printed 2.3); Louisville & Nashville at Attalla; Missouri Pacific at Herrin; Baltimore & Ohio over the Muskingum at Marietta; Northern Pacific at Lacey; South Shore & Atlantic at Superior; Great Northern at Sioux Falls and Sioux City; Rio Grande at Salt Lake City; Rutland at Burlington; Tremont; De Queen (16.0 miles to Eagletown, as printed); New Orleans; Bethlehem; C.N. at Iberville, St. Isidore and Jeannette's Creek.
- St. Joseph: every railway into Union Depot on one track; the Union Pacific over the bridge to it and one station with the others. Sioux City: one place for Union Depot.
- Junctions: 28 more pins of tools/junctions_v558.kml answered (tools/junctions_done.json): a smooth curve on file between the two arms, not missing a station where the trains stop, and the miles no worse.
- tools/dashed_us_kml.py: what is still dashed in the U.S. (25 pieces, 98 miles).

## Version 597 (31 December 2026)
- The check for thoroughness and consistency (Brendan, 31 Dec 2026). tools/coverage.py: since V542 it missed stations named for a terminal ("Union Station, Atlanta"); mended, it finds no American train of the timetable files missing. Left on its list: Alaska and Newfoundland (clocks it does not know), the simulated Key System, the Pacific Great Eastern's 1949 tables, buses, and columns kept out on purpose.
  tools/audit.py, find_doubles.py, find_shadows.py and check_joins.py run again, the railways added since 24 December looked at first: the hops that stand out are mixed and suburban trains as printed.
- Drawn twice, now once: the Northern Pacific's Tacoma section of Nos. 1 and 3; the Louisiana & Arkansas's No. 205, Minden - Shreveport (No. 6).
- One place under two ids: East Fort Madison, Ill.; Franklin Street, Madison; Brooten, Minn.; Nipper's Harbour.
- One name for one train on a railway whose tables print it with and without "The" (names.py TRAIN); the misprint "The Pennsylvania[n]"; the Lackawanna's mixed No. 47 had the railway's name as its own.

## Version 598 (1 January 2027)
- Southern Pacific, Tucson - Mescal - Fairbank (Brendan: the S.P. and E.P.&S.W. tracks near Tucson were mangled). Every train both ways had been on the E.P.&S.W., because Tucson had no point of its own and its town point went to that track.
  History: the E.P.&S.W. came to Tucson on 20 November 1912 and was leased to the S.P. in November 1924, its passenger trains going to the S.P. depot on Toole Avenue; a link from 36th Street to South Line Junction opened on 6 December 1925; from about then the E.P.&S.W. was the westbound track Mescal - Tucson and the S.P.'s line of 1880 the eastbound;
  the E.P.&S.W. from South Line Junction by its own station was given up on 25 January 1942; the line of 1880, 36th Street - Vail crossovers, was moved beside the other in 1952 for Davis-Monthan air base; Mescal - Fairbank - Douglas ran until December 1961. (branchline.uk, Rail Chronology, The El Paso & Southwestern Railroad; trainorders.com; the State of Arizona's railroad context study.)
  As drawn: sp_lines.py `_tucson`, graphs sk:spsysw (westbound, by way of the link, dashed: no trace) and sk:spsyse (eastbound); Tucson at the S.P. depot; Vail, Pantano and Mescal on the line of 1880; the Nogales line by its own track into Tucson; the Douglas trains by the E.P.&S.W. main west of Fairbank (they had gone over to the Tombstone branch and back).

## Version 599 (1 January 2027)
- Southern Pacific, Roseville - Colfax and over the Sierra (Brendan: the Harriman line and the old Central Pacific right of way; only the summit had been done). Both tracks were in his NTAD export of 2 December, but the import had marked every piece west of Norden for both ways, so each direction took the shortest mixture of the two.
  Now as paired track (tools/sp_ntad_import.py HARRIMAN_E, ORIGINAL_W, CROSSOVERS): westbound on the original line by Loomis, Penryn and the old Auburn depot; eastbound on the Harriman line (Rocklin - Colfax, opened 1912) by the easier grade west of Loomis, Nevada Street in Auburn, and the tunnels to Colfax. Told apart by the 1888 Central Pacific line of Mississippi Rails.
  Cape Horn: westbound through the tunnels (HAER CA-206: Tunnel 34 westbound only), eastbound by the ledge. Cisco and Lawton - Verdi: by right-hand running, an assumption. Summit as before (1925 tunnel eastbound, Summit Tunnel No. 1 westbound).
  Auburn: a station on each line, Lincoln Way westbound and Nevada Street eastbound (that the eastbound trains' stop of 1948 was at Nevada Street is inferred from the track). Colfax at its depot; Newcastle beside the double-track tunnel (approximate).
  Printed miles now met within about a mile: Colfax - Bowman - Auburn - Newcastle - Loomis - Roseville and back.
  Not drawn: the second track of 1948 where NTAD has one line today (Emigrant Gap - Cisco, taken up since); it lay beside the other.
- CHANGELOG: Version 598's commit had cut everything before it out of this file; put back.

## Version 600 (1 January 2027)
- Tucson: the link of 1925, 36th Street - South Line Junction, on Brendan's trace (2.5 miles; it meets the track on file within 4 m at both ends) in place of the straight dashed line. Nothing is dashed now on the paired track Tucson - Mescal.
- Trains and boats smaller at the middle zooms (Brendan): they were 48 px long at every zoom between about 30 km across and the dots. They now shorten steadily (sizeAt, FULL_K in page_template.html) to about 20 px, a little narrower, where the dots begin; a selected train keeps its full size.

## Version 601 (1 January 2027)
- Trains smaller again at the middle zooms (Brendan's phone screenshot of New York): the taper starts closer in (FULL_K 0.04) and ends at a locomotive and two cars; train numbers 9 to 11 px by zoom, and a number that would lie over one already drawn is left out (numFits in page_template.html; the selected train's is always drawn).

## Version 602 (1 January 2027)
- What was still dashed in the United States, on Brendan's traces (his returned file: traces/junctions/still_dashed_us_brendan_2027-01-01.kmz; entries in track_tidy.json, why "Brendan's trace (returned ...)"): from 25 pieces and 98 miles to 5 pieces and 5 miles.
  By his numbers: 1 Grimes - Abbeville (27.0 miles, 26.9 printed); 2 Rock Island Southern Milan - Matherville; 3 B. & O. Guyandotte - Kenova, with the Huntington station, and Kenova Union Station for the B. & O., C. & O. and N. & W.; 4 Cochran - Hawkinsville; 5 Napier - Rulo; 6 Trempealeau - Galesville; 7 B. & O. New Albany - Charlestown;
  8 the Southern from Jellico over the L. & N. by Lot to its tunnel line; 9 Cherry Point (the station at the end of the spur that meets the printed 2 miles); 11 Elberton over the Seaboard; 13 Foley with its wye (the junction moved to the wye); 14 Cloquet, one station for the N. P. and the G. N. (Scanlon - Cloquet 2.9 and 3.1 miles, 3 printed);
  15, 21, 25 El Paso Union Station, the Santa Fe's way in, and the old bridge to Juarez, from which trains back in; 16 the Pennsylvania into Louisville Union Station, backing in; 17 Brush Street, Detroit; 18 the New York Central through Anderson, Ind. on its main line, with the station; the Michigan trains go in and back out; 19 the Rio Grande (and Colorado & Southern) into Denver Union Station;
  20 International Falls; 22 Sault Ste. Marie (the dashed track is right: solid).
  Also from the file: the Southern's loop onto the K. & I. bridge and its New Albany station, the wyes at the Louisville end of the bridge and at Louisville Union Station, the Jeffersonville station, the L. & A. station at Alexandria.
- Still dashed: Campbell's Creek to Rensford, Wheelwright, the Burlington's last half mile into Denver (it had been drawn by the Rio Grande's line), and the Missouri Pacific's and the Texas & Pacific's ways into Alexandria Union Station.
- track_tidy.py: 'place' entries outside 'returns' (station moved on every line).

## Version 603 (2 January 2027)
- Across the mouth of the Chesapeake (Brendan: he missed them; the times had been copied from Guide page 311 with the Delmarva tables in December and never built), both in us_boats_build:
  the Pennsylvania's own steamer Cape Charles - Old Point Comfort - Norfolk, two round trips daily, meeting The Cavalier and the Del-Mar-Va Express; the Elisha Lee (the name from the P.R.R.T.&H.S. chronology, not the Guide);
  the Virginia Ferry Corporation, Cape Charles - Little Creek (Table 79), 14 sailings each way daily, one of them (3.30 a.m. from Little Creek) with its arrival estimated. The bus Little Creek - Norfolk is not drawn.
  Cape Charles is one place with the station, Little Creek at Brendan's point. Norfolk, Brooke Avenue, is taken as one landing for the C. & O. and the Pennsylvania (they had a joint station there), position approximate.
- Basemap: the inlet at Little Creek (water patch little_creek, by hand).
- Rule put right: road ferries are not barred; left out unless they add to the railway network.

## Version 604 (2 January 2027)
- Norfolk harbour: the ferries printed in the railways' own pages with times (Brendan: "the ones that have times").
  Norfolk - Pinners Point, the Southern's (Table 5): 7.00 p.m. for No. 3, 8.30 a.m. from No. 4. Norfolk - Portsmouth, with the Seaboard's four trains (Guide pages 605 and 606, condensed pages not read for boats before). In both the hour at Norfolk is printed and the hour across the water estimated. us_boats_build.
  The C. & O.'s boats to Portsmouth (Table 1): the 9.15 a.m. from Norfolk starts at Portsmouth 8.40, the 9.35 p.m. goes on to Portsmouth 10.00. co_ferry_build; drg_build run again after it.
  Landings approximate (Claude). The Coast Line had a bus Norfolk - Portsmouth: not drawn.
