# Digital Model Railway: handover for a new chat (8 November 2026)

Read this first, then STATE.md (about 350 lines: the current state and the standing rules; read "Starting a fresh chat", "Build", "Conventions Brendan has set",
"Checks", "Recent versions" and "After each version") and TODO.md (the one list of open work); IDEAS.md holds ideas not yet planned. The version-by-version history and the old plans are in CHANGELOG.md:
search it, don't read it through.

## Where things stand
- Version 484 is published (https://bsdawe.github.io/DigitalModelRailway/): the Reading is built (tools/rdg_lines.py runs the Pennsylvania's tools with RAIL_SYS=rdg). NEXT: the railway after it in the Guide (the Central R.R. of New Jersey completes Bound Brook - Communipaw and the New York - Harrisburg trains). Version 483: Englewood Union Station is set in nyc_lines HAND, on_build MC_PLACES, wab_build PP and tools/prr_places.py: change all four together. Version 482: the Huntingdon & Broad Top Mountain is in shortlines_build (hbt); prr_lines leaves Huntingdon out of Table 107, NUM_JOINS joins at Mt. Dallas. Version 481: run tools/find_reversals.py after building a railway: a junction's station must stand where the lines divide. Version 480: the Pennsylvania's corrections of 22 Dec 2026 are in; run tools/prr_audit.py after any change to its tables, and check that doubles.py prints no NO SUCH TRIP (the line numbers in trip ids can change). NEXT: the Reading from page 361. Version 479: the Maine trains built in nh_build and bm_build, joined by NUM_JOINS in real_ends.py; NEXT: the Reading when its pages come (361 on; pages 357 - 360 saved in scans/og1948_rdg), in green. Version 478: the Long Island built (tools/lirr_lines.py, lirr_build.py; printed in daylight time, so 4 hours to Pacific); NEXT: the Maine trains (p284), then the Reading (its Table 96 trains are in scans/og1948_rdg). Version 477: the Pennsylvania's and the Seashore Lines' trains built whole from timetables_prr/src and timetables_prsl/src (tools/prr_places.py then tools/prr_lines.py write the CSVs; prr_build.py draws them); NEXT: the Long Island (transcribed), the Maine trains, then the Reading. Version 476: the Pennsylvania's track imported and checked (traces/prr/; plan in TODO, "The Pennsylvania"); its timetables are NEXT, from Brendan's Guide pages. Version 475: Geismar and Ethel, La. moved to the I.C. main line. Version 474: the queued fixes (East St. Louis Relay Depot, Chicago, Potomac Edison, boat landings) and the GB&W's Green Bay station. Version 473: Kansas City Union Station by the Terminal Railway for the Wabash and the U.P., Toledo Union Station, Winona: all on Brendan's traces. Version 472: railways running side by side are both drawn (parallel.py); Fort Street Union Depot and the Chicago - Detroit trains whole (the Pennsylvania part dashed, track wanted). Version 471: the Wabash and the Ann Arbor, with the Lake Michigan car ferries; freight columns wait for Brendan's ruling. Version 470: the Toledo, Peoria & Western and the Green Bay & Western (mixed trains). Version 469: Brendan's points for Northumberland, Washington, N.J. and the DL&W ferry slips. Version 468: the NYS&W's 800-number trains (Paterson City - Susquehanna Transfer) are motor trains. The DL&W reaches Sunbury over the Pennsylvania (Brendan's trace). Version 467: the Lackawanna's suburban tables and Hoboken ferries (tools/dlw_sub_gen.py, dlw_ferry_build). The DL&W is complete. Version 466: the Delaware, Lackawanna & Western main line and branches; NEXT its suburban tables (3, 4, 6, 16, 17; tools/dlw_sub_gen.py not written; electric-district trains kind=motor). Version 465: the New York, Ontario & Western (nyow_build). Next: the Delaware, Lackawanna & Western (Brendan's images and KMZ received 22 Dec 2026). Version 464: the N.Y.C. limiteds that ran through Buffalo show no stop or time there (passing.py). Version 463: trains that the Guide prints in two tables are drawn once (doubles.py: 74 out, 92 cut back, matched by printed times, not number); N.Y.C. July 5 days corrected. Version 462: the CN connecting trains (Lunenburg, Midland, Camp Borden) unnumbered. Version 461: skipped trains added: St. Croix Falls, the National Parks Special, the Cuban connections, the Gulf Coast Lines over the IC. Version 460: track detail by view (coarse.py, make_site.py, needDetail in page_template.html): the page starts with a simplified track and fetches each line's full track when it is zoomed in on. Version 459: start-up about four times faster (page_template.html: meets and cities looked up by station / name). Step 2, track detail by region, follows. Version 458: the Narragansett Pier Railroad and the Suncook Valley Railroad (shortlines_build). Version 457: the Martha's Vineyard and Nantucket steamers (msl_build), the summer sailings of the New Haven's Table 38. Version 456: the New Haven, third part: the Massachusetts branches and Cape Cod, and Providence's old Union Station line. The Guide's train tables are done; open points in TODO, New Haven. Version 455: the New Haven, second part: New York - Boston, the Pennsylvania's through trains to Philadelphia and Washington, the State of Maine, and the Connecticut branches. Left: the Massachusetts branches (TODO, New Haven). Version 454: the New Haven, first part (Tables 9, 10, 11; nh_build): New York - Springfield and the Stamford locals. Pages 118 - 127 are in the private repo (scans/og1948_nh/); the rest waits for track (TODO, \"New Haven\"). Version 453: boats are headed by the ship's name wherever it is on file, otherwise \"Steamer\" (Brendan, 21 Dec 2026). Version 452: railway-run ferries are named for the railway (NYC, SP, Erie, GTW Ferry; Brendan, 21 Dec 2026). Version 451: the Erie's track into Pavonia Terminal (Brendan's traces, traces/erie/), used by the NYS&W; customary names for the Jersey terminals; the Chambers Street boats are Erie ferries. Version 450: the New York, Susquehanna & Western (Brendan, 21 Dec 2026): Butler, North Hawthorne and Paterson City trains to Susquehanna Transfer and Jersey City (Pavonia Terminal), Eastern Daylight time, holiday service on Monday 5 July; Chambers Street ferries. Version 449: state tags hidden for every state and province (N.J., Miss., Ky., Ala., Fla., Ga., W.Va., NY, ON were showing); build.py checks at each assembly that no tag shows (Brendan, 21 Dec 2026). Version 448: the L.V. Flemington Branch, Table 1's Flemington rows as ten unnumbered out-and-back trains a day pattern (no sign marks them as buses; Brendan, 21 Dec 2026). Version 447: Brendan's L.V. fixes (21 Dec 2026): Slatington, Tunkhannock, Towanda (main line, North Towanda) and Rochester Court Street (with his approach trace) at his points, Spencer by mileage, four importer-made ties out so Wilkes-Barre trains run to Pittston on the main line; main line 451.6 mi traced against 447.6 printed. Version 446: the L.V. Maple Leaf Nos. 7 / 8 run New York - Depew - Buffalo, Depew a change of trains for the CN Maple Leaf (Brendan, 21 Dec 2026; no handoff; the CN line runs to Buffalo L.V. again); Hillside at Brendan's point; the unnamed spur at Clark out of the L.V. track. Version 445: Allentown L.V. station at Brendan's point (21 Dec 2026). Version 444: the Lehigh Valley (lv_build, Guide Tables 1, 2, 3, 5): New York Penn - Newark Penn on the PRR, Brendan's Hunter connection (PRR) to the L.V., the main line to Buffalo via Ithaca, the Maple Leaf Nos. 7 / 8 (not via Ithaca) to Suspension Bridge joined to CN Nos. 90 / 93, Rochester sections, Hazleton, Auburn & Ithaca, Cortland (mixed) branches. All 12 lines on track; open points in TODO.
- check_gtfs reports no problems (the Minneapolis one was fixed in V178 from the 1948 C&NW timetable).
- A leftover branch, `wip-cdgb`, is on GitHub (the proxy refused to delete it). It is merged; Brendan can delete it.

## Working with Brendan
- Unnamed ships carry no visible label on the map until clicked; never a stand-in such as "Steamer" (Brendan, 9 Nov 2026).
- A straight link that bridges a gap in the track is drawn DASHED, unless it is trivially short or Brendan asked for it; traces stay solid (Brendan, 9 Nov 2026). Give such a link "est": true in its geojson properties.
- When Brendan says "don't fix yet", queue it under "Fixes queued" in TODO.md, and ASK whether to include the queue before the next rebuild.
- Track sources (Brendan, 10 Nov 2026): the Wikipedia traces come first. Do not use an OSM trace to take trains off a Wikipedia trace without a compelling reason (an obvious missing wye or connection, a known station location, a known track consolidation). OSM fills gaps and lines the Wikipedia data lacks.
- Through trains (Brendan, 11 Nov 2026): pieces with the same number meeting at a non-major station are joined (real_ends._auto_chain); at Montreal (numbers repeat: CN 1 / 2, CN 16) only by his ruling (HUB_JOINS). A section under a new number is a new train from the split.
- CP subsidiaries (E&N, Quebec Central, Dominion Atlantic): drawn and coloured as CP and listed under the CP heading in "On the line", but a clicked unnamed train shows the subsidiary's name (on_build OVER label=...). The Spokane International has its own heading (Brendan, 10 Nov 2026).
- TODO.md is the one list of open questions, material wanted from Brendan, and work for Claude (OPEN_QUESTIONS.md and the TO DO lists in STATE.md were merged into it, 9 Nov 2026). Add each new item there; when it is answered or done, move it to TODO_DONE.md (the archive, "Done and answered", newest first) with the version and date. Mirror it to the project with STATE and HANDOFF (and IDEAS.md when it changes). Do not start new TO DO lists in STATE.md.
- Ask before building when something is unclear. Don't build ahead of him on items marked "waiting" or "do not build ahead".
- He dislikes slow work: batch changes into one rebuild, and run only the steps a change touches.
- Connections and buses are not trains, so they are not drawn.
- Times are shown on the Pacific clock. Notes say what time zone was printed (e.g. "Eastern Standard Time as printed").
- Most timetables come from the Official Guide, May 1948 (Brendan, 26 Nov 2026: the May Guide, not April; tables inside it may carry an April date). Name the source in the trip notes and the line `src`.
- He sends places as DMS coordinates, KML or traces. Use his points as given. Shared stops use the gid already on file (e.g. CP_BALA, PORT_DULUTH_...).
- He doesn't need running commentary. Report what changed, what is uncertain, and anything he needs to check.

## Routine
- Test any page change in a browser (Playwright, `pipeline/site/` served on a local port) before pushing.
- Commit messages end with the Co-Authored-By / Claude-Session lines the session gives you.
- Pushing to `main` republishes the site (GitHub Actions runs `build.py --assemble` from the committed parts). So:
  - while a build is running, commit only source edits, never half-written `parts/`;
  - don't write files into traces/ or the timetable CSVs during a build;
  - unfinished work that must be pushed goes on a side branch.
- After each version: follow "After each version" in STATE.md (a "## Version N" section at the end of CHANGELOG.md; STATE.md's top line and "Recent versions").
  Then mirror to the claude.ai project: `Projects project_write(path='claude/STATE.md', local_path=<repo>/pipeline/STATE.md)` (and this file as
  `claude/HANDOFF.md`, TODO.md as `claude/TODO.md`; CHANGELOG.md is not mirrored).
- After a push to main, check that a run started for THAT commit (`gh run list -b main -L 1`, compare headSha). On 2 Dec 2026 two pushes started no run; start one by hand: `gh workflow run "Build and deploy the map" --ref main`. Push runs may appear a minute late: wait for them before dispatching, or the two cancel each other (concurrency group "pages").
- Before committing a rebuilt part, check the step did not fail (`build_logs/<step>.log`; the line count in the assembly line): on 2 Dec 2026 a syntax error in up_lines.py left the UP / SP lines out of a pushed commit (the deploy was cancelled in time).
- If a stop hook says there are "unpushed commits" after a push, refresh the remote ref: `git fetch origin '+refs/heads/main:refs/remotes/origin/main'`.
- Run one step only:
  `python3 -c "import build; build.stale_reason=lambda s,p,r: 'asked' if s['name']=='lo_build' else None; build.main([])"`
- Full build: `timeout 7100 python3 -u build.py > log` in the background, about 70-80 minutes (on_build about 60).
- Ontario dry run: `ON_DRY='key*' python3 on_build.py`. Ontario connectors are in `traces/ontario/brendan/ontario_quebec_links.geojson`.

## Boats (recent work)
- `lo_build.py` holds the lake and river boats in Ontario and Quebec:
  - Pointe au Baril, the Muskoka Lakes, Huntsville & Lake of Bays, the Niagara and Cobourg boats, Canada Steamship Lines.
  - Helpers: port(), dms(), water_route(), mkline(), ctrip().
  - Water comes from basemap tiles plus `water_east.json`. A canal is added as a buffered line (see the Port Carling corridor).
- `cdgb_build.py` (new in Version 142) holds the North American and South American:
  - Lanes are cached in `cdgb_legs.json`.
  - The Keweenaw Waterway is hand-traced off the basemap water.
  - Printed passing points are page-only timing points (gids PASS_CDGB_*), not GTFS stops.
  - The livery is a placeholder teal.
- Fleet (Brendan):
  - The C.S.L. rapids boat is the Rapids Prince.
  - Cayuga (Niagara run) and Kingston (lake steamer) are named from a 1949-season account.
  - The four Saguenay boats are the Bateaux Blancs (the white fleet): the daily service (cssg) is named in a rotation of St. Lawrence, Tadoussac and Quebec (Claude's assignment, V384); the Richelieu runs the weekly cruise (csrc).
- A new livery needs: CSS vars in 3 places, `.badge.v.X`, a BOAT_COLOR entry, and an entry in the colors list.

## Maritimes (Version 143)
- Order (Brendan): 1 CN Maritimes, 2 CP Maritimes, 3 short lines (incl. Maritime Coal, Railway & Power; Sydney & Louisburg), 4 U.S. connections.
- Track: pipeline/traces/maritimes/ (README there), read by mar_tracks.py (`python3 mar_tracks.py` after adding a file). U.S. railways get their own folders.
- The Maritime timetables are built in on_build (on_cn_*, on_tem_*), so trains from Quebec run through as one trip. New files go in on_build's LAST set.
- Trip chaining across files: do it when all the CN Maritime files are in (plan: pipeline/staged/maritimes/STAGED.md).
- on_build now takes about 100 s (not 60 min); a full `build.py` after an on_build change takes about 8 min (lo_build 3 min).

## Open items
- Brendan is checking the Montreal suburban trains against the CN Montreal employee timetable of 20 June 1948 himself. Wait for his corrections.
- Brendan will send another page of C.S.L. routes.
- Still to do:
  - the Prescott - Ogdensburg car ferry (CP Car & Passenger Transfer Co.);
  - the CN Peebles - Handsworth intermediate stops;
  - the company colours for C.D.&G.B.;
  - the "TO CHECK" items, the joint-station review and the expansion-joint pauses (older to-dos, now in CHANGELOG.md).
- `claude/incoming-sk-nrwn.md` in the project is an old (10 October) note and is superseded by STATE.md.
