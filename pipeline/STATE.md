# The Digital Model Railway — project state

Read this first. It is meant to be enough to start a short, single-task chat without replaying the project's history.
Last updated 2 January 2027 (Version 604). This file is the current state and the standing rules; the version-by-version history is in CHANGELOG.md.

## What this is

Brendan Dawe's "digital model railroad": an animated map of passenger trains and steamers running to their summer-1948 timetables: Canada and Newfoundland, Alaska, the
United States as far as the Official Guide has been worked through (the Santa Fe, December 2026; not every railway before it), Mexico, Cuba, Puerto Rico, Central America and Panama, plus a GTFS feed of the same.
The target week is **Monday 5 to Sunday 11 July 1948**.

**Since 22 October 2026 the project lives in git** (Version 62 was the last zip bundle):
- Public: **https://github.com/BSDawe/DigitalModelRailway**. The pipeline is in `pipeline/` (this file is `pipeline/STATE.md`), the basemap in
  `basemap/`. GitHub Pages publishes the map at **https://bsdawe.github.io/DigitalModelRailway/** (gtfs.zip beside it).
- Private: **BSDawe/DigitalModelRailwayPrivate**, the raw third-party files (original KMZ collections, full place-names files, the U of T rails
  file, scans), with the same paths under `pipeline/`. The list is `pipeline/tools/private_paths.txt` (also in `.gitignore`). Brendan's rule
  (22 Oct): raw files private, only the traces actually used are public.
- The old artifact (https://claude.ai/artifact/6BMpHzdMps4m8iMxZGTzq6) is no longer updated.

To publish: commit and push to `main`. The workflow (`.github/workflows/pages.yml`) runs `build.py --assemble` from the committed parts and
deploys `pipeline/site/`. It does not run the routing steps: run those here and commit their `parts/*.json`.

## Starting a fresh chat

1. Attach both repos (`add_repo` BSDawe/DigitalModelRailway with push, and BSDawe/DigitalModelRailwayPrivate if a step that reads raw files
   will be re-run). Clone the public one; clone the sources beside it and run `python3 pipeline/tools/link_sources.py <sources clone>`
   (symlinks the private files into place).
2. `cd pipeline; python3 build.py --status` shows every step and whether it is out of date ("ok, inputs absent" = its raw files are not linked;
   its saved part is used). `python3 build.py --assemble` writes the page and the site from the saved parts without running anything.
3. Do the one task. Re-run only what it touches (`python3 build.py`), check (see "Checks"), update this file and CHANGELOG.md (see "After each version"; the step table if a
   step was added, the version line at the top), commit with a message saying what changed, and push. New raw source files go to the sources
   repo and into `tools/private_paths.txt`; traces Brendan draws himself go in the public repo.

Needs Python with shapely, pyproj, numpy, networkx, scipy, scikit-image, Pillow, pyshp and playwright (Chromium at /opt/pw-browsers/chromium).
A full `build.py --all` now takes about 70-80 minutes (on_build alone about 60): run it in the background and do not write traces/ or timetable CSVs while it runs.

## The hosted site and the basemap (22 October 2026)

- `make_site.py` (run by `build.py` after `make_page.py`) writes `site/`: `index.html` (the template with `site_loader.js` in place of the
  map's script), `app.<hash>.js` (the template's script), `data/manifest.json`, `data/core.<hash>.json` (B.C. Electric base data) and one
  `data/<step>.<hash>.json` per build step (the lines that step last changed). Routes are packed as integer differences (1e-6 degree,
  0.1 m) and unpacked by the loader to the same numbers; checked identical to the single-file page in Chromium (stations, routes, trips,
  pixels). Hashed names: after an update a visitor downloads only the files that changed.
- `fraser_valley_1949.html` (single file, inline data and water) is still written for the checking tools (`tools/shots.py`, `tools/perf.py`).
- Basemap: `basemap/build_tiles.py` (about 5 minutes) merges the page's water layers (`water_*.json`, the same list as `make_page.py`) and adds
  Natural Earth borders (provinces/states of Canada, the U.S. and Mexico, Nunavut and the N.W.T. as one; the international land boundaries of North and Central America to Panama; cut copies in `basemap/sources/`; `build_tiles.py --borders-only` re-cuts them into the existing tiles without the water file), and cuts them into tiles
  at levels 0-7 (finest 40 km, source detail; coarser levels simplified to about a pixel), in the page's projection. **Re-run it after any
  change to the water files or to the projection (`PROJ` in build_tiles.py must match `P` in the template)**, and commit `basemap/tiles/`.
  **The published tiles' water is Brendan's own layer (24 Nov 2026), which is not in the repo, with `basemap/patch_water.py` laid over it (V497: the coast from Barnegat to
  Portsmouth with New York and Boston harbours, and the Yukon, Tanana and Nenana; V501: the lower Yukon and its delta; V506: Havana and the Cuban coast from Cabanas to Cardenas). Do not rebuild the water from `water_*.json`: patch it (sources/water_patches/README.md).**
  The page (`TILES`, `tilesFor`, `loadTile` in the template) draws the tiles the view needs, a loaded parent standing in until a tile
  arrives. Borders: dashed, ink-soft at 45 %. The single-file page draws its inline water and no borders.
- Track detail by view (V460; coarse.py): the step files carry a simplified route for each main line and lane (never more than 120 m out at the same mileage; the points either
  side of each station kept, so stations are exact); the full route is site/data/route/<line>.<hash>.json, fetched by needDetail when the line is in view and k >= DETAIL_K. Trips,
  stations and boards are all loaded at the start. Anything new in the page that reads ROUTES must work with either route, and must be redone in setRoute if it caches points.
  Loading trips and stations by region is the next stage if it is ever needed: with the data tripled (V460) the page is ready in 3.3 s, 11 s on a simulated phone.
- Before a step is rebuilt, search TODO.md for work filed for that step's next run and do it (the Cuban connections ruled on 8 Dec 2026 were missed until V461). A printed section with no bus sign is a train: enter it.
- Start-up work must not compare every train or station with every other (V459): index by station or name first.

## The journey planner (Version 513)

`site/planner.html` (source: `planner/`): the best journeys between any two places, by every train and steamer on the map. It has no data of its own: the page fetches the map's data/manifest.json and the step
files each time, so whatever is on the map is in the planner. make_site.py (planner()) copies in what it shares with the map's page from page_template.html: the colour tokens, SERVICES, shortName, KIND_COLOR,
BOAT_COLOR and the projection; it stops the build if one of those is renamed.
- The line weights on the planner's map stay as they are (Brendan likes them: even up close, a density map zoomed out). After adding a railway run `node tools/check_planner.js 100`: 0 problems.
- `planner/router.js`: the search (no page code); `planner/page.js`: form, journeys, map; `planner/page.html`. Check: `node tools/check_planner.js 300` (every journey rideable, none later than an independent search finds).
- Changes: 10 minutes at a station by default; between stations on foot (to 1 km) or across town in the same city (to 6 km), times estimated (links()). Pieces joined by `next` are one train.
- Border crossings between two railways' stations too far apart to count as one place: CROSS in router.js (Brendan, 28 Dec 2026), with the minutes to allow.
- How far (Brendan, 28 Dec 2026): a start without a destination colours the track by the earliest arrival (reach() in router.js; howFar(), bands(), drawReach() in page.js). The slider's stops grow with the time (SPANS) and the five shades always span the time chosen. Shades: --r1 to --r5 in page.html, light and dark. Cities named first: BIG in page.js.
- States and provinces (Brendan, 24 Dec 2026): shown on every place in the planner, though not on the map. planner/states.py works them out from the station's position at assembly (data/states.<hash>.json, not fetched
  by the map), not from the tags in the names, some of which are wrong past a border. A station on the wrong bank of a river goes in planner/states_by_hand.json by gid.
- Times: light and heavy type as in the Guide, with a small am / pm under the line after each; no 24-hour switch (Brendan, 24 Dec 2026). The map's boards keep the type alone.
- A large city chosen by name (Brendan, 27 Dec 2026) means its downtown terminals and landings, not every station named for it: downtown() in planner/router.js, for the cities in CITIES (add a city there when its suburban stations come in). The other stations can still be chosen by their own names. Stops that count although no train ends there: ALSO (the Loop 'L' stations; Brendan, 28 Dec 2026).
- Dated sailings (d0) run on their dates only; everything else repeats weekly. Local time: ZONE_LINES in router.js, the 1948 zone boundaries drawn by hand (Claude, approximate).

## Build

`build.py` runs steps listed in `steps.json`. Each step is one script that adds one or a few lines to the map. A step's result is kept in
`parts/<step>.json` (its lines for the page and its rows for the GTFS feed; a part over 8 MB is a folder parts/<step>/ of railway groups, read and written only through build.load_part / save_part). Assembly merges the parts into `viz_data.json`, `gtfs/`, the GTFS
zip and the page. A step is re-run only if its script or an input file changed, or a step it reads was re-run.

    python3 build.py              # re-run what is out of date, assemble
    python3 build.py gn_build     # force a step (and whatever reads it)
    python3 build.py --all        # everything, about 35 s
    python3 build.py --assemble   # merge parts only
    python3 build.py --status

Output is quiet: one line per step run. Logs are in `build_logs/<step>.log`; read the log only when a step fails or a number needs checking.

| step | lines it makes or changes | reads (steps) | inputs |
|---|---|---|---|
| `base_viz` | Chilliwack line base data (frozen) | – | base_viz.json |
| `build_gtfs` | Chilliwack line GTFS | base_viz | geometry.json, transcription_eastbound/westbound.csv |
| `cp_build` | Central Park line | build_gtfs | BCER system KML, geometry.json, model.json |
| `bl_build` | Burnaby Lake line | cp_build | BCER system KML, bl_geometry.json |
| `marpole_build` | lulu, nwm | bl_build | BCER system KML, marpole_geometry.json |
| `gn_build` | gn (Vancouver–Seattle) | – | gn_geometry.json, gn_table90.csv, traces/gn_washington.kml |
| `mainline_build` | cn (Vancouver–Edmonton–Chauvin), cno, cp (Vancouver–Calgary–Walsh), cpm, cpw | – | cn_1949_*.csv, cn_1948_alberta.csv, cp_1948_table7.csv, ab_cn_t075.csv, ab_cp_t006.csv, ab_lines.py, nrwn_routes.pkl, nrwn/alberta.json, nrwn/alberta_all.json, places/cgn_ab_places.csv |
| `island_pge_build` | en, ena, pge | – | en_1949_table164.csv, pge_1948_04.csv, island_pge_routes.pkl |
| `cn_north_build` | cnn | – | cn_1949_tables225_226.csv, nrwn/north.json |
| `kv_build` | kv, x_gf | – | cp_1948_table151_kv.csv, kv_route.pkl, bc_railway_bits.kml |
| `cp_south_build` | cr (Nelson–Crowsnest–Lethbridge–Medicine Hat), tr, tl, x_col | – | tables written by the script itself, ab_cp_t151.csv, ab_lines.py, nrwn/south.json, cpmain.json, alberta.json, alberta_all.json |
| `si_build` | si (Yahk–Spokane) | cp_south_build | si_1947_10.csv, nrwn/south.json, traces/spokane_international.kml |
| `kv_through` | changes cp, kv, cr (through trains 11/12 etc.) | mainline, kv, cp_south | – |
| `cps_build` | cps | mainline_build | sicamous_armstrong.tsv (table inside the script) |
| `interim_build` | mer, slo, nak, kim, arr, x_mer; changes cno, kv | mainline, kv, cp_south, kv_through, cps | bc_railway_bits.kml, kvr_trails.kml, nakusp_end.kml, ntad_interim.tsv |
| `boats_build` | 41 steamer lines (b…) | all the rail steps a boat meets | sea.py, sea_legs.json (lane cache), water_union.pkl |
| `wpy_build` | wpy (Skagway–Whitehorse) | – | nrwn/wpy.json, nrwn/wpy_yt.json, traces/wpy_alaska_ntad.tsv |
| `nar_build` | nar (Edmonton–Dawson Creek) | mainline_build | nar_1948_04.csv, nrwn/alberta.json, nrwn/dawson.json, traces/nar_watino.kml, nar_dawson_creek_gap.kml, edmonton_terminal.kml |
| `ab_cn_build` | 18 CN lines in Alberta (cn_171 … cn_213f) | mainline_build, nar_build | ab_cn_t*.csv, ab_lines.py, nrwn/alberta_all.json, the two backup sets, places/cgn_ab_places.csv |
| `ab_cp_build` | 18 CP lines in Alberta (cp_138 … cp_120) | mainline_build, cp_south_build, kv_through | ab_cp_t*.csv, ab_lines.py, nrwn/alberta_all.json, places/cgn_ab_places.csv |
| `ab_nar_build` | nar_bh (Barrhead), nar_ww (Waterways), nar_hc (Hines Creek) | nar_build, ab_cn_build | ab_nar_t179*.csv, ab_lines.py, traces/nar_barrhead_branch.tsv |
| `nn_build` | nn (S.S. Noronic, Windsor - Duluth) | on_build (the Detroit ferry slip) | traces/lakes/northern_navigation_co.kmz, water_east.json, nn_legs.json (lane cache) |
| `cp_lakes_build` | cpgl (CP steamers Keewatin and Assiniboia, Port McNicoll - Fort William) | nn_build (the Sault dock), on_build (Port McNicoll) | traces/lakes/cp_great_lakes.kml, traces/lakes/northern_navigation_co.kmz, water_east.json, cpgl_legs.json (lane cache) |
| `atc_build` | atc_w, atc_e, atc_mc, atc_cm, atc_lc, atc_cl (Arnold Transit: St. Ignace, Mackinaw City, Les Cheneaux) | gtwf_build, dcn_build (the Arnold Dock) | water_east.json, basemap tiles, atc_legs.json (lane cache) |
| (on_build) `on_mc_t006*` | Michigan Central / N.Y.C. Chicago - New York (V210) | | traces/maritimes/mc.geojson (tools/mar_import_mc.py) |
| `gnmw_build` | gnmw* (Great Northern east of Spokane, 50 lines; Burlington Chicago - St. Paul) | sk_build, wa_build, on_build | gn_lines.py, timetables_gn/*.csv, traces/gnmw/gn_mw.geojson (tools/gn_import.py) |
| `npmw_build` | npmw* (Northern Pacific east of Spokane, 31 lines), cpmw* (Camas Prairie in Idaho) | gnmw_build, wa_build, sk_build | np_lines.py, timetables_np/*.csv, timetables_cprr/*.csv, traces/npmw/np_mw.geojson (tools/np_import.py), traces/npmw/np_links.geojson |
| `nrcr_build` | nrcr, nrcr_gu (Northern Railway of Costa Rica; V590) | – | timetables_nrcr/*.csv (tools/nrcr_gen.py), traces/nrcr/nrcr.geojson (tools/nrcr_import.py) |
| `irca_build` | irca* (International Railways of Central America, 11 lines) | – | irca_lines.py, timetables_irca/*.csv, traces/irca/*.geojson (tools/irca_import.py) |
| `fddm_build` | fddm (Fort Dodge, Des Moines & Southern) | – | fddm_build.py, timetables_fddm/fddm_t001.csv, traces/fddm/fddm.geojson |
| `it_build` | it, itsd (Illinois Terminal; the Alton & Eastern steam division) | – | it_build.py, it_lines.py, timetables_it/*.csv, traces/it/it_kml.geojson (tools/it_import.py), traces/it/it_brendan.geojson |
| `crandic_build` | crandic (Cedar Rapids and Iowa City) | – | crandic_build.py, timetables_crandic/cr_t001.csv, traces/crandic/crandic.geojson |
| `dmci_build` | dmci (Des Moines & Central Iowa) | – | dmci_build.py, timetables_dmci/dmci_t001.csv, traces/dmci/dmci.geojson |
| `wcfn_build` | wcfn_cr, wcfn_wv, wcfn_cf (Waterloo, Cedar Falls & Northern) | – | wcfn_build.py, timetables_wcfn/*.csv, traces/wcfn/wcfn.geojson |
| `ccw_build` | ccw (Charles City Western) | – | ccw_build.py, timetables_ccw/ccw_t001.csv, traces/ccw/ccw.geojson |
| `milw_build` | milwmw* (Milwaukee Road east of Washington, 82 lines) | gnmw_build, npmw_build, wa_build, sk_build, on_build (the shared stations) | milw_build.py, milw_lines.py, timetables_milw/*.csv, traces/milw/*.geojson, places/us/us_cities.csv |
| `ssw_build` | sswt001 ... sswt012 (Cotton Belt, SP subsidiary) | nyc_build, sp_build (shared stations) | ssw_build.py, timetables_ssw/*.csv, traces/ssw/*.geojson (tools/ssw_import.py) |
| `hf_build` | hf (Hagerstown & Frederick / Potomac Edison, Frederick - Thurmont) | – | hf_build.py, timetables_hf/hf_t001.csv, traces/hf/hf.geojson |
| `ic_build` | ict001 ... ict062 (Illinois Central, 14 tables) | nyc_build, sp_build, ssw_build (shared stations, St. Louis approach) | ic_build.py, timetables_ic/*.csv, traces/ic/ (tools/ic_import.py), traces/ssw/stlouis_approach.geojson, traces/nyc/trra_stlouis.geojson |
| `icsub_build` | icsub01main, icsub02sc, icsub03bi (IC electric suburban) | ic_build, cssb_build | icsub_build.py, timetables_ic/ic_s*.csv (tools/icsub_gen.py from timetables_icsub/), traces/ic/ic_electric.geojson (tools/icsub_track.py), traces/ic/icsub_points.json |
| `asab_build` | asab (Atlanta & St. Andrews Bay, Panama City - Dothan) | – | asab_build.py, timetables_asab/asab_t001.csv, traces/asab/asab.geojson (tools/asab_import.py) |
| `bm_build` | bm (Boston & Maine: Guide Tables 6, 7, 8, 11, 12, 14, 17) | on_build (shared stations, Troy - Albany track) | bm_build.py, timetables_bm/bm_t*.csv (tools/bm_gen.py from timetables_bm/t*.py), traces/bm/bm.geojson (tools/bm_import.py) |
| `lv_build` | lv_t001w/e, lv_t001wm/em (the Maple Leaf, New York - Buffalo; change at Depew for the CN), lv_t001r/re, lv_t001f/fe (Flemington Branch, CSVs written directly), lv_t002/e, lv_t003/e, lv_t005/e (Lehigh Valley: Guide Tables 1, 2, 3, 5, April 25, 1948) | on_build (shared stations, the CN Maple Leaf route Suspension Bridge - Buffalo) | lv_build.py, timetables_lv/lv_t*.csv (tools/lv_gen.py from timetables_lv/t*.py), traces/maritimes/lv.geojson, nec.geojson (PRR into Penn Station), traces/lv/brendan_hunter_connection.json (own prr), traces/lv/brendan_rochester_court_st.json |
| `nh_build` | nh_t* : the New Haven by Guide table number: t009 (Springfield), t011 (Stamford locals), t001 / t019 (Shore Line), t004 (Washington, Philadelphia), t007 (State of Maine), t012 - t016 (Connecticut branches), t024 - t028, t031, t032, t035, t037, t040 - t045 (Boston side), t038 (Cape Codders) | nyc_build, bm_build (shared stations, joins) | nh_build.py, timetables_nh/*.csv (tools/nh_gen.py, nh_gen2.py - nh_gen4.py), traces/maritimes/nec.geojson, traces/nh/nh.geojson (tools/nh_import.py from the KMZ), springfield_link, traces/prr/prr.geojson (Broad Street), providence_union_station_brendan |
| `nyow_build` | nyow_m (Weehawken - Middletown - Walton), nyow_d (Walton - Delhi): New York, Ontario & Western | nyc_build (the West Shore, Weehawken and Cornwall) | nyow_build.py, timetables_nyow/*.csv and traces/nyow/points.json (tools/nyow_gen.py), traces/nyow/nyow.geojson (tools/nyow_import.py) |
| `dlw_build` | dlw_t001* (Hoboken - Buffalo by Morristown / Boonton, old road, Interstate Express), dlw_t008*, dlw_t010*, dlw_t011*, suburban dlw_t003*, t004*, t006*, t017*: Delaware, Lackawanna & Western | nyc_build (Utica) | dlw_build.py, timetables_dlw/*.csv (tools/dlw_gen.py, tools/dlw_sub_gen.py), traces/dlw/dlw.geojson (tools/dlw_import.py) |
| `dlw_ferry_build` | dlwf_b0/b1, dlwf_c0/c1 (DL&W ferries Barclay Street and Christopher Street - Hoboken) | dlw_build | dlw_ferry_build.py (times in the script) |
| `tpw_build` | tpw_e, tpw_w, tpw_x (Toledo, Peoria & Western) | nyc_build (Peoria Union Station) | tpw_build.py, timetables_tpw/*.csv (tools/tpw_gbw_gen.py), traces/tpw/tpw.geojson |
| `gbw_build` | gbw_e, gbw_w (Green Bay & Western) | – | gbw_build.py, timetables_gbw/*.csv (tools/tpw_gbw_gen.py), traces/gbw/gbw.geojson, brendan_winona.geojson, brendan_green_bay.geojson |
| `wab_build` | wab_t011 ... wab_t022 (Wabash by Guide table), prr_t013 (its Chicago - Detroit trains over the Pennsylvania), ann_main (Ann Arbor) | nyc_build, milw_build, up_build, on_build, tpw_build (shared stations) | wab_build.py, timetables_wab/ (tools/wab_gen.py), timetables_aa/ (tools/aa_gen.py), traces/wab/ (tools/wab_import.py; brendan_chicago_approach, cwi_main, brendan_*), traces/kct/kct.geojson, traces/prr/ (tools/prr_import.py) |
| `ann_ferry_build` | annf_* (Ann Arbor car ferries, Frankfort - Kewaunee, Manitowoc, Manistique, Menominee) | wab_build | ann_ferry_build.py, tools/aa_gen.py (BOATS), annf_legs.json (lane cache) |
| `nysw_build` | nysw_w1/w2/w3, nysw_e1/e2/e3 (New York, Susquehanna & Western: direct, by Paterson City, Paterson City - Susquehanna Transfer) | nyc_build (Ridgefield Park) | nysw_build.py, timetables_nysw/*.csv (tools/nysw_gen.py), traces/nysw/nysw.geojson (tools/nysw_import.py), traces/erie/erie_jersey_city.geojson (own erie) |
| `msl_build` | msl_n, msl_v (Massachusetts Steamship Lines: Woods Hole - Oak Bluffs - Nantucket, Woods Hole - Vineyard Haven) | – | msl_build.py (sailings in the script, from New Haven Table 38), msl_legs.json (lane cache) |
| `nysw_ferry_build` | erief_0, erief_1 (Erie ferry Chambers Street - Jersey City, the NYS&W connections) | nysw_build | nysw_ferry_build.py (times in the script), timetables_erie/ferry.json (V503: tools/erie_lines.py) |
| `pofc_build` | pofc_s, pofc_n (Prescott & Ogdensburg Ferry) | – | pofc_build.py (times in the script) |
| `prr_build` | prr_001 - (the Pennsylvania), prsl_001 - (the Seashore Lines): a line's number is kept in timetables_prr/keys.json; its tables are in the line's src and timetables_prr/specs.json | nh_build, wab_build, lv_build, dlw_build | timetables_prr/prr_*.csv, prsl_*.csv, specs.json, written by `python3 -W ignore tools/prr_places.py` (stations along the track; bases and points in timetables_prr/lines.json) and then `python3 -W ignore tools/prr_lines.py` (trains put together, lines) from timetables_prr/src and timetables_prsl/src; track: prr_track.py |
| `prr_ferry_build` | prrf_0, prrf_1: the Camden ferry | prr_build | timetables_prr/ferry.json |
| `lirr_build.py` | The Long Island Rail Road (V478): CSVs and specs_lirr.json from tools/lirr_lines.py (timetables_lirr/src); DAYLIGHT time printed, shift -14400; links the Rockaway loop trains. After prr_build |
| `rdg_build` | rdg_001 - (the Reading), rbo_001 (the B. & O.'s trains Philadelphia, 24th and Chestnut - Communipaw) | lv_build, prr_build | timetables_rdg/r*.csv, specs.json, written by `python3 -W ignore tools/rdg_lines.py` from timetables_rdg/src (stations: timetables_rdg/lines.json); it runs tools/prr_places.py and prr_lines.py with RAIL_SYS=rdg: the way to do another railway with many divisions; track: rdg_track.py, traces/rdg/ (tools/rdg_import.py) |
| `cnj_build` | cnj_001 - (the Central Railroad of New Jersey) | rdg_build, prr_build, lv_build | timetables_cnj/cnj_*.csv, specs.json, written by `python3 -W ignore tools/cnj_lines.py` from timetables_cnj/src (tools/cnj_gen/; stations: timetables_cnj/lines.json); track: cnj_track.py, traces/cnj/ (tools/cnj_import.py) |
| `cnj_ferry_build` | cnjf_0, cnjf_1: the Liberty Street ferry | cnj_build | timetables_cnj/ferry.json |
| `erie_build` | erie_001 - erie_012 (the Erie; erie_006 the New Jersey & New York) | bo_build, nyc_build, prr_build, lv_build, wab_build, nysw_build | timetables_erie/erie_*.csv, specs.json, written by `python3 -W ignore tools/erie_lines.py` from timetables_erie/src, itself written by `python3 tools/erie_gen/gen.py` from tools/erie_gen/p*.txt (the tables as printed); track erie_track.py, traces/erie/ |
| `nw_build` | nw_001 - nw_025 (the Norfolk & Western) | erie_build, bo_build, nyc_build, prr_build | timetables_nw/nw_*.csv, specs.json, written by `python3 -W ignore tools/nw_lines.py` from timetables_nw/src, itself written by `python3 tools/nw_gen/gen.py` from tools/nw_gen/p*.txt; stations, shared ids, names and states in timetables_nw/lines.json (_pt, _gid, _names, _st): the shortest way to do another railway; track nw_track.py, traces/nw/ (tools/nw_import.py, tools/nw_hosts.py) |
| `nkp_build` | nkp_001 - nkp_004 (the Nickel Plate) | nw_build, erie_build, dlw_build, nyc_build | the same with nkp in place of nw (tools/nkp_gen/p474_475.txt has '@tz C' / '@tz E' rows); traces/nkp/ (tools/nkp_import.py, tools/nkp_hosts.py) |
| `atsf_build` | atsf_001 - (the Santa Fe, G.C.&S.F., P.&S.F., and the Ferrocarril Kansas City, México y Oriente) | nkp_build, up_build, sp_build, milw_build, ssw_build, on_build | timetables_atsf/atsf_*.csv, specs.json. In order: tables as printed tools/atsf_gen/t*.txt (form: FORMAT.md; `python3 tools/atsf_gen/gen.py FILE` checks one), gen.py, make_lines.py (points, shared ids, names: points.json), `python3 -W ignore tools/atsf_lines.py`; track atsf_track.py, traces/atsf/ (tools/atsf_import.py, atsf_hosts.py), traces/kcmo/ (tools/kcmo_import.py). Needs `pip install geonamescache` to lay the lines, not to build |
| `co_build` | co_001 - co_064 (the Chesapeake & Ohio and its Pere Marquette District) | atsf_build, bo_build, nw_build, prr_build, wab_build, nyc_build, ic_build, on_build | timetables_co/co_*.csv, specs.json. In order: tools/co_import.py (KMZs, by hand), tools/co_hosts.py (links and other railways' track), tools/co_gen/gen.py (tables t*.txt), tools/co_gen/make_lines.py (points.json), tools/co_lines.py; then this step |
| `ri_build` | ri_001 - ri_059 (the Rock Island and the Burlington-Rock Island) | atsf_build, bo_build, tpw_build, ic_build, ssw_build, milw_build, up_build, sp_build, nyc_build, on_build | timetables_ri/ri_*.csv, specs.json. In order: tools/ri_import.py (KMZ), ri_hosts.py (other railways' track, links), ri_gen/gen.py (tables by train), ri_gen/make_lines.py (points.json), ri_lines.py; track ri_track.py |
| `drg_build` | drg_ds, dn, rg, mof, crg, mon, ala, ng, sil, mar (Denver & Rio Grande Western); changes atsf_029, adds atsf_029s | atsf_build, ri_build, up_build, sp_build, co_build, nw_build, prr_build | timetables_drg/*.csv (tools/drg_gen.py: the tables are in the script), traces/drg/drg.geojson (tools/drg_import.py KMZ) |
| `cbq_build` | cbq_001 ... cbq_095 (Burlington, Colorado & Southern, Fort Worth & Denver City, Wichita Valley) | atsf_build, ri_build, drg_build, sou_build, up_build, milw_build, npmw_build, gnmw_build, wab_build, ic_build, tpw_build, it_build | tools/cbq_gen/tables*.txt > gen.py > pts.py > make_lines.py > tools/cbq_lines.py > timetables_cbq/; traces/cbq/ (tools/cbq_import.py KMZ, tools/cbq_hosts.py links). Rebuild drg_build after ri_build |
| `ndm_build` | ndm_001 ... ndm_074 (National Railways of Mexico, Tehuantepec National, Veracruz to Alvarado, Mexican Railway, Mexico North-Western, Mexican Northern, Camargo & Western, Coahuila & Zacatecas, Minatitlan al Carmen) | sp_build, atsf_build, cbq_build | tools/ndm_import.py (MexList KMZs, private traces/ndm/mexlist) > tools/ndm_osm.py (lifted lines from Overpass exports, traces/ndm/*_osm_export.geojson, private; boxes in the script) > tools/ndm_gen/pts.py > tools/ndm_links.py > ndm_gen/gen.py (tables1 - 4.txt) > ndm_gen/make_lines.py > tools/ndm_lines.py > timetables_ndm/; track ndm_track.py; hand points and aliases tools/ndm_gen/hand.py, dashed links links.json |
| `cwi_build` | cwi (Chicago & Western Indiana suburban trains, Dearborn Station - Dolton, 9 trains) | shortlines_build, wab_build | timetables_cwi/suburban_1947.txt; track from the Monon's line to 81st Street, the Dolton Branch on traces/cwi/dolton_brendan.geojson |
| `rfp_build` | rfp, rfp_acl, rfp_sal (Richmond, Fredericksburg & Potomac: its own, the Coast Line's and the Seaboard's trains, 31) | prr_build, co_build, sou_build | timetables_rfp/richmond_1948.txt (tools/rfp_gen.py); traces/rfp/rfp.geojson (tools/rfp_import.py, also Washington - Alexandria in the C. & O.'s and Southern's links). After co_build, drg_build must run again |
| `ln_build` | ln_001 ... ln_039 (Louisville & Nashville) | co_build, sou_build, prr_build, nyc_build, ic_build, ssw_build, bo_build, cbq_build, drg_build | tools/ln_gen/tables*.txt > gen.py > pts.py > make_lines.py > tools/ln_lines.py > timetables_ln/; traces/ln/ (tools/ln_import.py KMZ, tools/ln_hosts.py links). tools/ki_import.py (Kentucky & Indiana Terminal, traces/kit/) runs after ln_import, wm_monon_import, bo_hosts, sou_hosts and co_hosts: it puts the bridge, and the L. & N.'s own track, into their links |
| `nc_build` | nc_001 ... nc_010 (Nashville, Chattanooga & St. Louis) | ln_build, sou_build, ic_build, ssw_build | tools/nc_gen/tables1.txt > gen.py > pts.py > make_lines.py > tools/nc_lines.py > timetables_nc/; traces/nc/ (tools/nc_import.py, tools/nc_hosts.py) |
| `wpr_build` | wpr_001 ... wpr_006 (West Point Route: Atlanta & West Point and Western Railway of Alabama; Georgia Railroad) | cofg_build, sou_build, ln_build | tools/wpr_gen/tables1.txt > gen.py > pts.py > make_lines.py > tools/wpr_lines.py > timetables_wpr/; traces/wpr/ (tools/wpr_import.py, tools/wpr_hosts.py, which also gives cofg_build its way East Point - Atlanta) |
| `acl_build` | acl_001 ... (Atlantic Coast Line; Charleston & Western Carolina, Columbia, Newberry & Laurens, Clinchfield, Georgia Northern, Georgia, Ashburn, Sylvester & Camilla, Albany & Northern, Atlantic & East Carolina, Apalachicola Northern, St. Marys, Mississippi & Alabama, Tennessee, Alabama & Georgia, Nelson & Albemarle, Atlantic & Western, Florida East Coast) | rfp_build, wpr_build, nw_build, co_build, cofg_build, sou_build | tools/acl_gen/tables1 - 3.txt > gen.py > pts.py > make_lines.py > tools/acl_lines.py (ROAD: which table is whose) > timetables_acl/; traces/acl/ (tools/acl_import.py: KMZs and state maps, tools/acl_hosts.py). Trip ids ACLR-n: rfp_build has ACL-n |
| `cga_build` | cga_002 ... cga_032 (Central of Georgia; Sylvania Central, Louisville & Wadley, Wadley Southern, Wrightsville & Tennille; Georgia & Florida; Columbus & Greenville) | asab_build, sou_build, ln_build, wpr_build, acl_build, sal_build, gmo_build, ic_build | tools/cga_gen/tables1 - 2.txt > gen.py > pts.py (hand.json) > make_lines.py > tools/cga_lines.py > timetables_cga/; traces/cga/ (tools/cga_import.py KMZs, tools/cga_hosts.py) |
| `slsf_build` | slsf_001 ... slsf_027 (St. Louis-San Francisco, the Frisco; Quanah, Acme & Pacific) | atsf_build, ri_build, ssw_build, cbq_build, gmo_build, sal_build, ln_build, sou_build, ic_build, cga_build | tools/slsf_gen/tables1 - 2.txt > gen.py > pts.py (hand.json) > make_lines.py > tools/slsf_lines.py > timetables_slsf/; traces/slsf/ (tools/slsf_import.py, tools/slsf_hosts.py) |
| `mkt_build` | mkt_001 ... mkt_031 (Katy; Kansas City Southern, Louisiana & Arkansas; Nacogdoches & Southeastern, Louisiana & North West, Mississippi & Skuna Valley, Kansas, Oklahoma & Gulf) | slsf_build and its needs, shortlines_build | tools/mkt_gen/tables1 - 3.txt > gen.py > pts.py (hand.json) > make_lines.py > tools/mkt_lines.py > timetables_mkt/; traces/mkt/ (tools/mkt_import.py, tools/mkt_hosts.py). A place two of its railways serve at two stations gets a suffix in the table, as Muskogee (KOG) |
| `mp_build` | mp_001 ... mp_069 (Missouri Pacific Lines; Missouri-Illinois; Doniphan, Kensett & Searcy; Rio Grande Southern); takes the place of ic_t040gcl (held in ic_build) | mkt_build and its needs, drg_build | tools/mp_gen/tables1 - 3.txt > gen.py > pts.py (hand.json) > make_lines.py > tools/mp_lines.py; track tools/mp_import.py, tools/mp_hosts.py |
| `tp_build` | tp_001 ... tp_011 (Texas & Pacific; Angelina & Neches River, Warren & Ouachita Valley, Manitou & Pike's Peak, Ferdinand, Louisville, New Albany & Corydon) | mp_build and its needs | tools/tp_gen/tables1 - 2.txt > gen.py > pts.py (shared.json, shared_gid.json) > make_lines.py > tools/tp_lines.py; track tools/tp_import.py, tools/tp_hosts.py |
| `cei_build` | cei_001 ... cei_006 (Chicago & Eastern Illinois) | tp_build, ln_build, cwi_build, nyc_build ... (steps.json) | tools/cei_gen/tables1.txt > the same chain, tools/cei_lines.py; the shortest railway to copy |
| `slr_build` | slr_001 ... slr_017 (fifteen short lines, one kind and label each, tools/slr_lines.py ROAD) | tp_build, mkt_build, cbq_build, gnmw_build, sp_build | tools/slr_gen/tables1.txt > the same chain, tools/slr_lines.py |
| `cgw_build` | cgw_001 ... cgw_007 (Chicago Great Western) | mp_build, cbq_build, cnw_build, atsf_build ... | tools/cgw_gen/tables1.txt > the same chain, tools/cgw_lines.py; cgw_track.py also holds the M. & St. L.'s track |
| `mstl_build` | mstl_001 ... mstl_010 (Minneapolis & St. Louis) | cgw_build, ri_build | tools/mstl_gen/tables1.txt > the same chain, tools/mstl_lines.py; owner key mstl (msl is Moore-McCormack) |
| `gmo_build` | gmo_001 ... gmo_013 (Gulf, Mobile & Ohio; gmo_013 Chicago & Illinois Midland) | sal_build, cbq_build, wab_build, nc_build, prr_build, atsf_build, sou_build, ln_build ... (steps.json) | tools/gmo_gen/tables1 - 2.txt > gen.py > pts.py (points.json, principal.txt; hand.json) > make_lines.py > tools/gmo_lines.py > timetables_gmo/; traces/gmo/ (tools/gmo_import.py KMZs, tools/gmo_hosts.py) |
| `sal_build` | sal_001 ... sal_031 (Seaboard Air Line; Macon, Dublin & Savannah, Savannah & Atlanta, Aberdeen & Rockfish, Cadiz, Smoky Mountain, Fernwood, Columbia & Gulf, Rockdale, Sandow & Southern, Alabama, Tennessee & Northern, Tennessee Railroad) | rfp_build, wpr_build, nw_build, co_build, cofg_build, sou_build, acl_build, ln_build | tools/sal_gen/tables1 - 3.txt > gen.py > pts.py (points.json, principal.txt; hand.json) > make_lines.py > tools/sal_lines.py > timetables_sal/; traces/sal/ (tools/sal_import.py KMZs, tools/sal_hosts.py) |
| `cnw_build` | cnw_001 ... cnw_101 (Chicago & North Western; Chicago, St. Paul, Minneapolis & Omaha), kind x | up_build, sk_build, cbq_build, milw_build, ri_build, gnmw_build, wab_build | tools/cnw_gen/tables1 - 8.txt > gen.py > pts.py (points.json, principal.txt; hand.json: points by hand, 'base|station' for one table) > make_lines.py > tools/cnw_lines.py > timetables_cnw/; traces/cnw/system/ (tools/cnw_sys_import.py KMZ, tools/cnw_hosts.py) |
| `sou_build` | sou_002 ... sou_050 (Southern, Danville & Western, Blue Ridge) | co_build, nw_build, prr_build, bo_build, ic_build, ssw_build, ri_build, cofg_build, drg_build | tools/sou_gen/tables*.txt > gen.py > make_lines.py > tools/sou_lines.py > timetables_sou/; traces/sou/ (tools/sou_import.py KMZ, tools/sou_hosts.py links) |
| `co_ferry_build` | cof_manitowoc, cof_milwaukee, cof_jones, cof_norfolk | co_build | the times in the script (Tables 55 and 1); lanes kept in co_legs.json |
| `arpr_build` | arpr_1 - arpr_3 (American Railroad of Porto Rico), png_1 (Ponce & Guayama) | – | timetables_arpr/*.csv, traces/arpr/arpr.geojson, both written by `python3 tools/arpr_gen.py` (tables and station points in the script) from traces/arpr/porto_rico_railways_1940s.geojson |
| `bo_build` | bo_001 - (the Baltimore & Ohio, Philadelphia west) | cnj_build, prr_build, rdg_build, nyc_build, ic_build, dlw_build | timetables_bo/bo_*.csv, specs.json, written by `python3 -W ignore tools/bo_lines.py` from timetables_bo/src (tools/bo_gen/bo.py; stations: timetables_bo/lines.json); track: bo_track.py, traces/bo/ (tools/bo_import.py, tools/bo_hosts.py, bo_links.geojson). Never run it while a build is reading the CSVs |
| `sirt_build` | sirt_t, sirt_b, sirt_a (0 out, 1 in): the Staten Island Rapid Transit | bo_build | timetables_sirt/schedule.txt, traces/bo/bo.geojson; interurban style, B. & O. colour |
| `lwv_build` | lwv_s, lwv_n (the Laurel Line, Scranton - Wilkes-Barre) | – | timetables_lwv/laurel_line.txt, traces/lwv/laurel_line.geojson (tools/lwv_import.py) |
| `hm_build` | hm_nw, hm_ne, hm_hw, hm_he, hm_ue, hm_uw, hm_je, hm_jw (Hudson & Manhattan, one line a direction; simulated) | prr_build, dlw_build | hm_build.py, timetables_hm/newark_connections.txt, traces/hm/njdot_path_rail_line.geojson |
| `fnh_build` | fnh (National Railroad of Honduras, Puerto Cortes - Potrerillos) | – | fnh_build.py (times in the script), traces/honduras/fnh_route.geojson |
| `pan_build` | panrr001 (Panama Railroad, Colon - Panama) | – | pan_build.py, pan_lines.py, timetables_panrr/panrr_t001.csv, traces/panama/panrr.geojson |
| `up_build` | upmw* (Union Pacific east of Washington, 70 lines; SE&V, LNP&W), spmw15a / b (Southern Pacific Table 15, Ogden - Oakland Pier; westbound rail spmw on graph sk:spw, eastbound rail spme on sk:spe: directional running, WP depots eastbound), wpmwe / wpmww / wpmwloy (Western Pacific; rails wpme / wpmw on sk:wpe / sk:wpw) | milw_build, wa_build, npmw_build | up_lines.py, timetables_up/*.csv, timetables_sp/*.csv, traces/up/up_mw.geojson (tools/up_import.py), traces/up/up_links.geojson, traces/up/la_union_access.geojson, traces/up/slc_approach.geojson, traces/sp/sp_overland.geojson (tools/sp_import.py), traces/sp/benicia_bridge.geojson, traces/cnw/cnw_overland.geojson (tools/cnw_import.py), traces/cnw/council_bluffs_connector.geojson, places/us/us_cities.csv |
| `sp_build` | spsys* (Southern Pacific system beyond the Overland Route, 58 lines; T&NO, NWP, SD&AE labels) | up_build, wa_build | sp_build.py, sp_lines.py, timetables_sp/*.csv, traces/sp/sp_system.geojson (tools/sp_system_import.py), Brendan's pieces in traces/sp/, places/us/us_cities.csv |
| `pe_build` | pe* (Pacific Electric, 15 lines, simulated) | – | pe_build.py, pe_lines.py, timetables_pe/pe_gen.py and pe_*.csv (generated), traces/pe/pe_wiki.geojson, pe_msr.geojson, pe_oak_knoll_brendan.geojson |
| `sf_ferry_build` | spf_w, spf_e (SP ferry San Francisco - Oakland Pier) | sp_build (Oakland Pier) | sf_ferry_build.py (sailings in the script, from the train tables' notes) |
| `cks_build` | cks (Condon, Kinzua & Southern) | – | cks_build.py, timetables_cks/cks_t001.csv, traces/cks/cks.geojson |
| `key_build` | key_a_in ... key_f_out (Key System transbay, two lines a route) | – | key_build.py, key_lines.py, timetables_key/key_gen.py (writes the CSVs and key_places.json), traces/key/*.geojson |
| `us_boats_build` | nwsb, hrdl, cisl, matson, iop, esle, obl, pno, ufc, mml (Norfolk & Washington, Hudson River Day Line, Catalina, Matson, Isle of Pines steamers; the Evangeline cruises) | – | us_boats_build.py (timetables in the script), usb_legs.json (lane cache), basemap tiles |
| `ak_river_build` | arrv (Alaska Railroad steamer Nenana, Nenana - Marshall), ncc (Northern Commercial Co. Agulleit, Marshall - St. Michael): a model week | ak_build (the agency) | ak_river_build.py (times in the script; nenana_1948_estimated.txt), ak_river_legs.json (lane cache), basemap tiles |
| `shortlines_build` | wod (V547; Washington & Old Dominion; tools/wod_gen.py), tg, hbr, snd, talb (V546; Tremont & Gulf, Hampton & Branchville, Sandersville, Talbotton; tools/tg_hb_gen.py), lop, lop_my, bhse, mpa, sct, tfc (V545; Live Oak, Perry & Gulf, Birmingham & Southeastern, Maryland & Pennsylvania, Sumter & Choctaw, Trans Florida Central; tools/sct_tfc_mpa_gen.py; `bse` is the Barkley Sound boat), wm, wm_el, wm_du (Western Maryland), monon, monon_lv, monon_fl (V505; tools/wm_monon_import.py, wm_monon_gen.py), lsr, nlg (V533; Louisiana Southern, North Louisiana & Gulf; tools/la_short_gen.py), ebt, pn, pn_sc (V529; East Broad Top, Piedmont & Northern; tools/ebt_pn_gen.py), tc, vgn, vgn_w (V530; Tennessee Central, Virginian; tools/tc_gen.py, vgn_gen.py), ble, dti (Bessemer & Lake Erie; Detroit, Toledo & Ironton, V502), mga, lgv, unity (Monongahela, Ligonier Valley, Unity Railways, V496; tools/pa_short_gen.py, tools/mga_import.py), hbt (Huntingdon & Broad Top Mountain, V482; its Bedford trains joined to the Pennsylvania's at Mt. Dallas), vs, yw, vt, cwr, qrr, tsr (Valley & Siletz, Yreka Western, Virginia & Truckee, California Western, Quincy, Tidewater Southern), tcgb, mne, mne_np, mne_cc, mo, ssr (Tucson, Cornelia & Gila Bend; Manistee & Northeastern; Manchester & Oneida; Stewartstown), bar, bar_fk, bar_li, bar_as, bar_sp, bar_gv, bar_ff, bar_em (Bangor & Aroostook), npr, sv (Narragansett Pier, Suncook Valley), sjlc, bml, aa, mec, mec_bv, mec_ca, mec_lw, mec_fa, mec_ru, mec_lr, mec_ro, mec_md, mec_mt (StJ&LC, B&ML, Arcade & Attica, Maine Central), dm, dm_rc (Detroit & Mackinac) | – | shortlines_build.py, timetables_shortlines/ (tz column: P, M, C, E), traces/shortlines/ (tools/shortlines_import.py) |
| `cuba_build` | urhn, urhw, urhs, urhm, urhj, urhk, urhe, urhp, urhb, urha, urhsc, urhcr, urhcs (United Railways of Havana), gw, gwb (Guantanamo & Western), hcr, hcrj, hcrb, hcrs, hcrc (Hershey Cuban Railway), gtr (Guantanamo Railroad) | – | cuba_build.py, timetables_cuba/ (also transcribed, unbuilt tables), traces/cuba/ (OSM, private) |
| `bam_build` | bam (Bamberger Railroad) | – | bam_build.py, timetables_bam/bam_t001.csv, traces/bam/bamberger.geojson |
| `cp_manitoba_build` | cpmb (CP S.S. Manitoba cruise, Port McNicoll - Owen Sound - Sault - Fort William) | cp_lakes_build (the Sault and Fort William stops), on_build (the two CP stations) | traces/lakes/cp_great_lakes.kml, traces/lakes/northern_navigation_co.kmz, water_east.json, cpmb_legs.json (lane cache) |

Assembly passes that change routes: track_fixes.py (trims), terminal_track.py (Version 423: hand-traced terminal approaches shared by every line using the
terminal; TERMINALS / TERM name the trace and the station end; Boston North Station, Chicago Central Station; EXTEND carries a line's route on to a union station a few hundred metres
away: NYC Table 91 into North Adams). terminal_track must not import networkx, nor track_fixes shapely (the deploy has neither; V440 failed on it). track_fixes.OWN_FIX recolours a stretch of a line (Duluth Union Depot approach as NP).

track_tidy.py (V508, after track_fixes): puts lines on other points from a list, track_tidy.json (written by tools/track_tidy_gen.py from the review in tools/track_review/run.sh; by-hand entries in tools/track_tidy_extra.json); after a line is
rebuilt an entry that no longer fits is left alone and named in the build log: take it out or redo it. join(), after parallel, closes junctions up. Rule for a run in and back (Brendan: "sometimes it's a real junction and sometimes it's not"): the
printed miles decide; doubtful ones go on the junction list (tools/junction_list.py), not away.
Brendan's returned junction files (traces/junctions/): tools/junction_traces.py --write turns them into track_tidy.json: plain curves by themselves ('relay'), the rest written out in the script and kept under 'returns' (V558): 'ends' (a line's end on other track, its station moved), 'place' (a station at his point), 'split' (trains that skip a spur on a line of their own), 'restop' (a line's station made a station of its own). Run it on a viz_data.json assembled with the 'jt' entries and 'returns' taken out of track_tidy.json.
philadelphia.py (V507, called by track_fixes): the one lower-level track Zoo - 30th Street - Arsenal for every railway's trains, and which line draws each piece there (DRAW); a new line through Philadelphia goes in its key lists.

Rules that keep this working:

- **A new line is a new step**: a new script that adds its line to `viz_data.json` and appends its rows to `gtfs/`, plus an entry in `steps.json`
  (with `needs` only if it reads another step's lines). Copy `wpy_build.py` (stand-alone line) or `si_build.py` (shares a station and track with another line).
- Never `import` a build script from another script or a one-off check: importing runs it. Shared helpers live in `nrwn_graph.py`, `sea.py`, `bc_bits.py`.
- Scripts must not write the zip or the page; `build.py` does.
- `base_viz.json` is frozen: the script that first made the Chilliwack line's page data was not kept.
- Timetable transcriptions are CSV files, transcribed once. Fix a time by editing the CSV (or the table inside the script, for `cp_south_build`,
  `cps_build`, `boats_build`), not by re-reading the scan.
- User traces go in `traces/`. The national network extracts are `nrwn/*.json`; the 157 MB source `nrwn/doc.kml` is not in the bundle and is
  only needed by `nrwn/extract*.py` to cut a new extract.

## Track sources on hand

- `nrwn/*.json`: extracts of the national network (present-day track): B.C., the Yukon part of the White Pass, four Alberta corridors
  (`alberta.json`, used by the first Alberta extensions and left as it is) and all of Alberta without yards (`alberta_all.json`, cut by
  `nrwn/extract_alberta_all.py` from the Alberta file, 2017 vintage; used by `ab_lines.py`).
- `places/cgn_ab_places.csv`: the populated places (towns, hamlets, localities, railway points) of the federal Canadian Geographical Names
  file for Alberta, which Brendan supplied on 4 October: where the Alberta stations are. `alberta_water.gpkg`: his simplified Alberta lakes
  and rivers (see `water_alberta.py`).
- `places/cgn_bc/cgn_bc_csv_eng.csv`: the same federal names file for British Columbia (Brendan, 7 October, "for the record"; not used by
  any step yet). `places/cgn_bc_places.csv` holds its 2,344 populated places plus railway points, landings, harbours, ports and wharves:
  the source for B.C. stations and steamer landings that have no position yet (Chelohsin's ports, later sub-weekly sailings).
- `traces/`: Brendan's own traces (GN Washington, Spokane International, Watino, the Dawson Creek gap, the Edmonton downtown loop, the Barrhead branch, the White
  Pass in Alaska), plus `bc_railway_bits.kml`, `kvr_trails.kml` and the BCER system KML in the project folder.
- `traces/hr_rails/HR_rails_NEW.*` (filed 4 October, NOT USED YET; Brendan calls it a crude trace): "Historical Canadian Railroads", Cartography
  office, Geography Department, University of Toronto, 2020, https://doi.org/10.5683/SP2/UCCFVQ, Borealis, V2 (GEORIA). Licence CC BY-NC-SA 4.0
  (non-commercial, share-alike: say so to Brendan before it goes into anything published). A shapefile of every Canadian line with the years
  built and abandoned (`CNSTRCTD`, `ABNDND`), in a NAD27 Lambert projection (read the .prj). In Alberta: 422 pieces, 14,800 km, points about
  1.9 km apart, a median 180 m off today's track where track survives. It has a line past every dashed stretch on the map, a median 200 to
  900 m from the stations there (the stations, from the names file, are the better positions). Read with `pyshp` (`pip install pyshp`).
- **National network routings are preferred** (Brendan, 4 October). Wherever the national network has the track, route over it. The two sets
  below are backups for routes the network no longer contains: use them only for that track, joined on to the network at each end.
- Backup sets, loaded with `backup_track.py` (`lines('cnor' | 'gtp', text=..., box=...)`, or `features(...)` to route over with
  `nrwn_graph.Net`; `python3 backup_track.py` lists the western lines). Used by `ab_lines.py` for the CN and Northern Alberta lines in Alberta. Where they follow track that still exists
  they are exact (a median 2-3 m from the map's CN lines).
  - `traces/cnor_all.geojson`: the **Canadian Northern Railway** system, 144 lines and about 15,900 km coast to coast, each named by
    constituent company and sometimes branch. In the west: the Vancouver terminal and the Lulu Island line (Steveston), the two Vancouver
    Island lines (Victoria-Patricia Bay and Victoria towards Cowichan Lake), the Kamloops branch, and in Alberta the Canadian Northern Alberta
    line west of Edmonton (the original route, which differs in places from the line the CN used by 1948), Edmonton terminals, the Edmonton
    and Slave Lake (to Athabasca), the Alberta Midland (Edmonton-Calgary by Drumheller and Camrose), and the Whitecourt, St. Paul, Alliance,
    Brazeau and Steveville branches.
  - `traces/gtp_all.geojson`: the **Grand Trunk Pacific**, 13 lines and about 4,700 km: the main line Winnipeg-Edmonton-Jasper-Prince Rupert
    and its branches, in the west the Calgary branch (Tofield-Calgary), the Mountain Park branch and the Lovett branch (the Coal Branch,
    south of Edson). Like the Canadian Northern, its original line between Edmonton and the Yellowhead differs in places from the 1948 route.

## Alberta (Version 37, 4 October 2026)

Everything in Alberta to the Saskatchewan boundary, from the May 1948 Official Guide (CN and Northern Alberta, tables of April 25, 1948) and
the CP 1948 timetable. Brendan's rules: one Pacific clock (Mountain time shown an hour earlier); a train that goes on into Saskatchewan ends
at its last timed Alberta station; national network track first, then the backup sets and his traces; where there is no track at all a
straight line from station to station, **drawn dashed** (only those: NTAD track and his traces stay solid).

- **Transcriptions**: `ab_cn_t*.csv`, `ab_cp_t*.csv`, `ab_nar_t179*.csv`, one per table (or part of a table), Alberta stations only, times as
  printed (Mountain). The format, a reader and a checker are in `ab_table.py` (`python3 ab_table.py file.csv` flags times that go backwards
  and impossible speeds). Each file's comments say what was hard to read and what the signs mean. The scans are in `scans/` (not in the bundle);
  `scans/TRANSCRIBE.md` is the method used. Fix a time by editing the CSV.
- **`ab_lines.py`** (a helper, imported by the steps): a line is a list of legs (slices of tables joined end to end, so a train that runs over
  two tables is one trip). Each station gets a point: a station already on the map, a point given by hand (`HAND`, city stations), or the place
  of that name in the names file (`ALIAS` for changed spellings). Between located stations it looks for track in a graph of the Alberta
  network (the other big railway's track left out; for CN and N.A.R. the backup sets and traces are tied in wherever they run beside the
  network) and accepts it when its length agrees with the printed miles; otherwise a straight line, marked `est` in the line's `segments`.
  Stations without a point are put at their printed mileage. Track already drawn by an earlier line gets `owner: 'none'`. The step's log
  (`build_logs/ab_*.log`) lists traced against printed miles and every straight stretch. `AB_DRY=1 python3 ab_cp_build.py` traces without
  writing; `AB_DRY=cp_142` one line. Options in a line's spec: `cols` (which trains), `force` (accept the track between two stations whatever
  its length), `via` (a junction that is not a station), `places` (a point for one station).
- **Main lines** are part of the existing lines, so through trains run through: CN Edmonton–Chauvin and CP Calgary–Walsh in
  `mainline_build.py`, CP Lethbridge–Medicine Hat in `cp_south_build.py` (all three use `ab_lines.trace` for the track and the stations).
  CP No. 2 lies overnight at Calgary, so east of Calgary it is a second trip (`CP-2E`, shown as No. 2).
- **Days**: Alberta trips use service ids `W_` + seven digits, Monday first (`W_1010100` = Mon., Wed., Fri.); the page and the GTFS calendar
  read them directly. A train timed just after midnight Mountain time starts the evening before on the Pacific clock, and its days are moved back one.
- **Page**: dashed estimates; views "Edmonton, Red Deer and Lloydminster", "Calgary, Lethbridge and Medicine Hat", "Peace River, Athabasca and
  Waterways"; the sources note is capped in height; Alberta water from `water_alberta.json` (made by `water_alberta.py`, merged in `make_page.py`).
- **Straight estimates now on the map** (a trace from Brendan would replace any of them; put it in `traces/` and add it to the graph in
  `ab_lines.graph`): CN St. Paul–Heinsburg, Abilene–Bonnyville–Beaver River, New Brigden–Hemaruka, Hanna–Scapa–Warden, Rosedale–East Coulee–Trefoil, Cadomin–
  Mountain Park; N.A.R. Carbondale–Bon Accord–Egremont, Grimshaw–Hines Creek, and the last 8.6 mi into Waterways; CP Edmonton–South Edmonton
  (the High Level Bridge), High River–Macleod, Botha–Coronation–Compeer, Sunnybrook–Breton–Rimbey, Red Deer–Rocky Mountain House,
  Shepard–Irricana–Kneehill and Cosway–Wimborne, Empress–Bassano–Irricana, Bassano–Rosemary–Drumheller–Kneehill, Grantham–Lomond–Mossleigh,
  Star–Willingdon–Lloydminster, Vegreville–Willingdon, Piyami–Turin, Raymond–Cardston–Glenwood, Foremost–Manyberries–Jaydot.
- **Waiting on Brendan**: (1) **Jaydot** (CP Table 120, the last station before Saskatchewan, 8.3 mi east of Cressday) is in neither the names
  file nor on any track. It is drawn at an estimate, 8.3 miles on from Cressday along the line of Bain–Cressday (49.211, -110.080; `HAND` in
  `ab_lines.py`). The point he sent on 4 October (49.346067, -110.570411) lies between Manyberries and Bain, 22 miles west of Cressday, so it
  was not used; he may have another. Hemaruka (CN Table 211) came from him on 4 October: a point at the wye, in `HAND` in
  `ab_lines.py`; it is 19.5 mi in a straight line from Sedalia against 17.8 printed, noted in `ab_cn_t211.csv`. (2) Days not confirmed, the key being cut off on the scans: the Waterways trains
  (No. 7 out of Edmonton Mon., Wed., Fri.; Nos. 23, 24 and 8 worked out from one train set going round: see `ab_nar_t179c.csv`) and the Drumheller–Trefoil mixed (entered to East Coulee on
  Mon., Thu., Fri., Sat. and through to Trefoil on Tue.). (3) Figures marked `?` in the files: Table 6, No. 1 Tilley 6.34 p.m., No. 2 Cassils
  10.04 a.m. and Cluny 8.54 a.m. (the last digit could be 1); Table 139, M618 Throne 7.55 a.m.; Table 141, M615 Aspen Beach 8.25 a.m.
- **Northern Alberta train numbers** (Brendan, 4 October): the Guide's headings "7-23", "24-8", "7-25", "8-26" are pairs of trains. Nos. 7 and 8
  run Edmonton–Lac La Biche, 23 and 24 Lac La Biche–Waterways, 25 and 26 Carbondale–Busby–Barrhead (connecting with 7 and 8), 5 and 6
  McLennan–Hines Creek, 1 and 2 Edmonton–Dawson Creek. A heading of two numbers is never one train.
- **Left out, and why**: CP Table 133 (Fox Valley–Schuler–Empress: it crosses the boundary four times and only Schuler, Hilda and Empress are
  in Alberta; transcribed in `ab_cp_t133.csv`); CN Table 230 (Bodo is its only Alberta station; `ab_cn_t230.csv`); the mixed trains between
  Camrose and Mirror in a footnote to CN Table 208 (only the leaving time is printed); Suffield–Grantham on CP Table 137 ("temporarily
  discontinued"); the Strathmore line, by which CP Nos. 1 to 4 ran between Gleichen and Shepard (they are shown over the Carseland line; their
  Strathmore-line stops are in the comments of `ab_cp_t143a.csv`); the Hudson's Bay Company river boats (no schedule found).
- Station positions from the names file are the settlement, not the station building; in the cities the station is a hand point and
  approximate (CP Edmonton, South Edmonton, CN Calgary, CN Camrose, Medicine Hat, Waterways).

## Credits

The credits are kept in two places, both to be updated when a source is added: `sources.html` (the page's Sources, railway by railway) and `../CREDITS.md`. Licences that ask for
attribution: NRWN, Statistics Canada, C.G.N. (Open Government Licence - Canada), OpenStreetMap (ODbL), Wikipedia maps (CC BY-SA), GeoNames (CC BY 4.0), GSHHG (LGPL).

## The page data, briefly

`viz_data.json` → `lines[]`, each: `key, kind, label, mainline, owner, livery?, src?, water?, route [[lon,lat,chain_m]], stations [{name, chain, lon,
lat, mile, lmile?, principal, gid, note, xy?, slow?}], dirLabels, segments [{owner, a, b}], trips [{id, num, name, svc, dir, stops
[[stationIndex, arr, dep, timepoint]], note, vessel?}]`.

- An interurban kind needs adding to INTER_KIND, INTER_OWN (its owner) AND the `inter` test in the train drawing (page_template.html; V353).
- `kind`: c Central Park, b Burnaby Lake, l Lulu Island, n Marpole–New Westminster, g Great Northern, q CN, p CP (and S.I.), i interim, r PGE,
  y White Pass, a Northern Alberta, v steamers. A new railway needs: a colour token, `.badge.<kind>`, a legend swatch, and entries in
  `KIND_LABEL`, `KIND_BADGE`, `KIND_COLOR`, the colour list in `readColors`, the kind list in `renderList`, a panel line in `renderTrain`,
  and its service days in `SERVICES` and the `days` labels (search the template for `nar` to see every place). Kind picks the badge and default colour; `livery` overrides the colour (`si`, `cpss`, `bb`, `cnss`, `uss`, `wpy`).
- `owner` colours the track; a `segments` entry overrides it for part of the route. `owner: 'none'` means another line already draws that
  track (through trains), so it is drawn once.
- Stations with the same `gid` on different lines are one station. The same gid may appear twice on one line (out-and-back spurs).
- `svc` must be one of the day lists in `SERVICES` in `page_template.html`; add new ones there and to `calendar.txt` in the step.
- Times are seconds after midnight; past-midnight runs keep counting (the page carries trips over: up to six days, dated sailings up to eight).
- Stop timepoint 0 = estimated time, shown "est.".
- Views (the menu bottom right) are boxes in `VIEWS` in `page_template.html`.

## Conventions Brendan has set

- **Station marks** (Brendan, 28 Dec 2026): hollow circles for every railway station, in the owner's colour, jointly owned ones in the joint colour; steam railways' a little larger than interurbans'; landings diamonds. No squares, no ticks. A "union station" is not necessarily jointly owned: go by the owner, not the name (OWNER_FIX, OWNER_DESC in station_names.py).
- **Railway ferries** (Brendan, 21 Dec 2026): a ferry run by a railway company with no ship's name is called "<Railway> Ferry" (NYC Ferry, SP Ferry, Erie Ferry, GTW Ferry), never "Steamer": set the trip's num and name to it, and a livery in the railway's colour. Still no label on the map until clicked. "Steamer" stays the heading for unnamed boats of other companies, and for a railway's long-distance boats that are more than ferries; a ship's name on file (the trip's vessel) is always the heading.
- **Station and landing names** (Brendan, 22 Nov and 27 Dec 2026; station_names.py, then station_style.py, last): zoomed out the city; zoomed in a proper 1948 name alone (Union Station), a street alone, spelled out (Park Avenue), "Town (RR)" for a station with no name of its own where a place has several, the town where it has one. Never a station's name in brackets after the town. Panels, boards and search: "Union Station, Toronto". Landings the same: the pier alone at close zoom where the place has other stations or landings.
- **Jersey terminals** (Brendan, 27 Dec 2026, replacing 21 Dec): station names, like union stations: Pavonia Terminal, Exchange Place, Communipaw in Jersey City, Hoboken Terminal in Hoboken; trains go to Jersey City.
- **Railway abbreviations** (Brendan, 27 Dec 2026): "&" where the railway's name has "and" (CRI&P), unless the usual abbreviation has none (CRANDIC); no full stops, except CMSt.P&P. CPR, but CN. Not the later reporting marks (Brendan): CMSt.P&P, not MILW; Reading, not RDG; NYNH&H, not NH; likewise Nickel Plate, Rutland, Virginian, Maine Central. The same form on train badges and in station names.
- Subsidiaries (Brendan, 17 Dec 2026): treat a railway as a subsidiary (own label) only where the timetable names it; otherwise the parent's name (the IC's Y&MV, G&SI, A&V, VS&P lines are all Illinois Central).
- **Pennsylvania affiliates** (Brendan, 22 Dec 2026): the Wabash, controlled by the PRR like the Lehigh Valley, and its subsidiary the Ann Arbor are drawn in the Lehigh Valley's red (--lv, #a3262a), which echoes the PRR but keeps so large a railway distinct. The Long Island, a core PRR property in 1948, is in the PRR's own red (Brendan, 26 Dec 2026), under its own name.
- Virginian (Brendan, 26 Dec 2026): gloss black with a bright yellow stripe along the cars (--vgn, --vgn-gold); no coloured stripes on track, for any railway, until he reconsiders at the end.
- C. & O. colour (Brendan, 25 Dec 2026): the Chesapeake & Ohio, the Pere Marquette and their boats are yellow (--co), train numbers and badges in dark blue (--co-ink); blue was too close to the B. & O.
- SP colour (Brendan, 15 Dec 2026): the Southern Pacific and its affiliates (T&NO, NWP, SD&AE, SP of Mexico, Inter-California, the Cotton Belt) are drawn in the Pacific Electric red (#B22234), the same as the PE.
- Washington (Brendan, 23 Dec 2026): junction (C Tower) - Union Station is one joint line for every railway; south of the station the track is the Pennsylvania's to Potomac Yard, electrified (nothing drawn there yet).
- Cleveland (Brendan, 13 Dec 2026): NYC trains through Cleveland without a scheduled stop bypass the Union Terminal and run straight through on the Lake Shore lakefront (not electrified); trains stopping there use the terminal (electrified Linndale - Collinwood). nyc_build splits such tables into two lines (key ...x, graph sk:nycus_lf). The Union Terminal tracks are drawn in joint livery.
- Upstate New York: passenger trains keep off the West Shore except the 1936 Syracuse line (the main line on the West Shore alignment) and to serve West Shore stations; nyc_lines weights the West Shore x3 outside Syracuse (Brendan, 12 Dec 2026). Most West Shore running is Syracuse or south of Albany.
- Period alignments missing from Mississippi Rails go in tools/period_fixes.py (spliced into nyc_mw.geojson and mc.geojson, and by both importers): Oneida's 1948 line (the KMZ has the 1966 bypass). Herkimer: the 1943 southern line is the 1948 main line.
- Mississippi Rails "abandoned" (piece names, the TRRA "abandoned" folders) means abandoned at some point before about 2017, not before 1948: keep such pieces, with a small weight penalty (nyc_import ab=1, weight 1.1), unless a year before 1948 is given (Brendan, 12 Dec 2026).
- **Origins and destinations** (Brendan, 12 Dec 2026): a train's from / to (station boards, train rows, search) is always the city ("Chicago", "New York"), never the station ("Union Station", "Grand Central Terminal"), zoomed in or out; ends beyond the map lose their bracketed station too (cityOf in the page). Station panels and the map labels keep the station names. Boats: the place ("Nanaimo to Vancouver"), but a harbour ferry (a line under 15 km: West Shore, SF ferry, Arnold Transit ...) names the landing ("Weehawken to New York (Cortlandt Street ferry)"; Brendan, 12 Dec 2026).

- **Unnumbered connecting trains** (Brendan, 8 Dec 2026): a connecting train with no number of its own is shown without a number, the connection named in its note (not the parent train's number).
- **Northeast Corridor through trains** (Brendan, 22 Dec 2026): a train that goes on from the Pennsylvania's Corridor to another railway carries the onward railway's colour over the Pennsylvania too: the Southern 'owns' the Crescent, the Seaboard and the Atlantic Coast Line their Florida trains, and so on. The track keeps its owner's colour.
- **Trackage rights** (Brendan, 7 Dec 2026): a railway with trackage rights runs over the owner's track (drawn in the owner's colour), not a tie of its own.
- **Joint trains** (Brendan, 18 Dec 2026; the general approach): handed off like UP - SP at Ogden: each railway's piece over its own track in its own colour, joined at
  the handoff station so the train shows its whole timetable and route. handoffs.py (assembly) cuts the foreign piece and joins it (HANDOFF table).
- **Boston & Maine, 1948** (Brendan, 18 Dec 2026): the B&M's April 1949 public timetable only fills gaps the May 1948 Guide leaves (not imported whole); no trains on the Eastern Route north of North Berwick (Eastern Route trains join the Western Route there).
- **Through trains and coaches** (Brendan, 7 Dec 2026; not a hard rule): where through coaches go to several destinations, the through train goes to the largest city; trains printed at the same time over a stretch are one train there (drawn once). B&M and MEC trains run through (shared management).
- **St. Johnsbury and Lake Champlain** (Brendan, 7 Dec 2026): a Boston & Maine subsidiary in 1948: B&M colour; trains and stations name the St. J. & L.C.
- **Rock Island** (Brendan, 26 Dec 2026): sky blue (--rock; --rock-ink for train numbers), the late "Route Rock" livery, "CRI&P" where an abbreviation is needed (station boards), because its red could not be told from the S.P.'s. The Burlington-Rock Island in the same colour under its own label (owned half and half with the Burlington).
- **Spokane International** (Brendan, 6 Dec 2026): independent in 1948, not a CP subsidiary (own livery and heading; its station panels read "SI Mile").
- **Train names** (Brendan, 6 Dec 2026): catch train names wherever a timetable lists them (#train name="..."), and note them in the trip note as the other timetables do; a name from an outside source is noted as such. A name belongs to the train it is printed for, not to every connection or mixed piece joined to it.
- **Mixed trains in a passenger train's column** (Brendan, 6 Dec 2026): a mixed run printed in a numbered train's column (e.g. B&A Van Buren - Fort Kent under No. 8) is a separate mixed train without a number, not part of the numbered train.
- **Mixed-train numbers** (Brendan, 6 Dec 2026): a numbered mixed train always shows as "M" + its number (No. M9).
- **Times printed in another train's column** (Brendan, 6 Dec 2026): judge each case in context, not by a fixed rule. B&A Fort Fairfield: read as two unnumbered trains (Brendan); a mixed run in a passenger train's column: a separate unnumbered mixed train (below). When unclear, ask.
- **As printed** (Brendan, 6 Dec 2026): timetables, station placement (miles) and speeds as printed, not as measured; do not adjust printed miles to the ground. Where printed miles contradict a station point or give an impossible speed, keep the print and report it.
- **Light and bold type** (Brendan, 6 Dec 2026): where a timetable prints no A.M. / P.M., light face is A.M. and bold P.M. (the Official Guide convention; the map's own boards use it too). Read the scan for it: raw transcriptions do not record the type.
- **Footnote trains** (Brendan, 3 Dec 2026): "Additional trains" printed with end times only are generally entered, their stops estimated from the table's other trains.
- **Named stations** (Brendan, 3 Dec 2026): a station printed "City (... Station / Terminal / Depot)" shows that name at close zoom and the city zoomed out (station_names.STN_NAME).
- **Holidays are ignored** (Brendan, 25 Nov 2026), except where a table names the week's holiday itself (the South Shore Line: "Sunday schedules operated on ... July 5"; Brendan, 26 Nov 2026): "except holidays" / "will not run holidays" signs do not take trains off any day of the target week (Monday 5 July 1948 included).
- **Colour guide** (Brendan, 23 Nov 2026): tools/legend.py rewrites it (a list that opens and closes, one swatch per railway, by trains per week, subsidiaries under parents);
  run it by hand after adding a railway (its NAME table needs the new railway's name).
- **Sources** (Brendan, 30 Nov 2026): the full list is pipeline/sources.html (hand-maintained; site/sources.html), linked from the one-line panel footer; add a new source there when a railway comes in.
- **Station panels** (Brendan, 26 Nov 2026): "<railway short name> Mile <n>" and "<owner> station, also served by <railways, once each>"; placement and source remarks stay out
  of the panel (station_names.panel_note) and in the feed's stop descriptions.
- **Electrified main line** (Brendan, 29 Nov 2026): electrified stretches of steam railways and the BA&P drawn solid at main-line width in the owner's colour; interurbans keep their style; shared track drawn as main line where it is main line (the BCER over the New Westminster bridge). The stretches are the table in electrified.py (applied at assembly).
- **Rapid transit** (Brendan, 25 Nov 2026): 'L' (CTA) track is its own owner class (RAPID_OWN in the page), drawn like interurban track, dark blue; no on / off control. Lines whose
  two directions use different track (the Loop) are two lines, one per direction, the shared track drawn once (owner none on the second).
- Track hand correction (24 Nov 2026): tools/export_track_kml.py OUT.kml KEY... writes the drawn lines as a KML (pieces "<key>-NN | A - B", station pins "<gid> | name");
  Brendan redraws pieces, drags pins and returns it; tools/import_track_kml.py SENT.kml RETURNED.kml [--write PREFIX] lists what changed and writes traces/PREFIX_pieces.json
  and _points.json for the line's step. Keep both KMLs (sent and returned). His pins and street positions are anchors for mile placing; stations between are respaced by printed miles.
- Standardise on the May 1948 Official Guide wherever its schedule is the same as what is in the map (Brendan, 3 October). Done for the CN
  main line: all 118 times the Guide prints between Jasper and Hope equal the 1949 folder's, so the source is given as April 25, 1948, with
  the 1949 folder supplying the stations the condensed Guide table leaves out. Not yet checked against the Guide: Hope–Vancouver, the CN
  Okanagan (Table 306), the CN northern line (Tables 225, 226), and the PGE 1949 table.
- Timetable year: non-BCER railways standardised on 1948 (CP 1948 timetable; April/May 1948 Official Guide for PGE, Black Ball, CN Steamships,
  WP&Y); CN tables 1949; GN Table 90 summer 1947; Spokane International's own timetable, October 1947; Union Steamships Sailing Guide No. 138
  (31 May 1948).
- Alberta (3 October): for now only the through trains to Calgary, Lethbridge and Edmonton; Brendan may widen this later. The tables print
  Mountain time east of Field, Crowsnest and Jasper; everything is entered in Pacific time, an hour earlier, so the map has one clock.
  Alberta track is `nrwn/alberta.json`, cut from the Alberta file of the national network by `nrwn/extract_alberta.py` (three corridors;
  widen `BOX` there for more).
- Standard time throughout, like the railways. The Union Steamships guide is printed in Daylight Saving Time: it is entered as printed in
  `boats_build.py` and shifted an hour earlier when the trips are made (`DST`).
- Passenger services only. Steamers go in if they run at least weekly, including peak-season-only sailings. Road ferries: left out unless they add to the railway network (Brendan, 2 Jan 2027: a bias, not a strict rule); one a railway's tables give as its connection goes in (Cape Charles - Little Creek). CP Tables 172 and
  173 are out (less than weekly). Okanagan Lake boats were replaced by the Greyhound bus by 1948. Black Ball: only routes touching Canada.
- Wyes are drawn if a passenger train would use them.
- A station that only mixed trains call at is drawn as a minor station (done on the page, from the trips; a steamer or passenger train calling
  keeps it principal).
- Where a steamer's name is known from elsewhere it is used as the ship's name (Minto, Moyie, the tug Rosebery); otherwise the badge reads
  "Steamer". Long names wrap to two lines in the station box.
- A sailing's heading names the place, not the pier ("Nanaimo to Vancouver"); the landing itself carries the pier in its name:
  Vancouver (CP Pier), Vancouver (Union Pier), Vancouver (C.N. dock), Victoria (CPR Steamship Terminal), Victoria (Black Ball Terminal).
- Landings Brendan has located are in `PLACED` in `boats_build.py` (marker at his coordinates, no "position approximate"). A camp he could not
  locate gets no landing: the boat just sails through the area, and the call is named in the sailing's note.
- Ownership: CP owns Sicamous–Vernon; CN owns Vernon–Kelowna and Campbell Creek Jct to the wye near Armstrong. Yahk–Kingsgate is CP track.
- Liveries: Spokane International black, a darker red, golden yellow. Chilliwack interurbans drawn as two smaller cars in train. Central Park
  stations round like the other interurban lines. Boat and WP&Y liveries are Claude's picks, not confirmed.
- Boat panels read "Nanaimo to Vancouver · Daily · CP Steamship" (the company's service, not a per-sailing description).
- Steamer lanes keep off Sturgeon, Roberts and Spanish Banks (`SHOALS` in `sea.py`); elsewhere the routed lanes are fine.
- CP's Vancouver pier was where Canada Place stands; Union Steamships at the foot of Carrall Street.
- Brendan's to-do list of tracings is his own list, not work for Claude; when he asks about it he wants to know what is outstanding.
- He prefers his own traces to stand-ins (NRWN/NTAD) wherever he has supplied one.

### Rules added in November 2026 (details in CHANGELOG.md under the version named)

- **The target week is Monday 5 - Sunday 11 July 1948.** Services that run less than weekly are shown by their real dated sailings in that week
  (`d0` on a trip: the day of the week it starts, which may be before Monday; single-day service codes). (V169)
- **Ships**: a ship is a passenger service if it was advertised for passengers, including passenger-carrying freighters (12 passengers);
  freighters not advertised that way are left out. No need to search for more of them. (V169 - V170)
- **Kansas City** (Brendan, 22 Dec 2026): every railway uses Union Station by the Kansas City Terminal (traces/kct/kct.geojson, own union); the U.P. and the Wabash both enter from the west.
- **"Motor" in a timetable** (Brendan, 24 Dec 2026): a train printed "Motor" (or with the page's motor sign) is drawn as a motor train. "Rail-Bus" too (Brendan, 30 Dec 2026, Aberdeen & Rockfish), unless it is plainly a bus connection.
- **Stops on some days of the week only** (Brendan, 30 Dec 2026): show them, by a second version of the train for those days. The day is the day at the stop (a train after midnight left the day before).
- **Through train, through cars, connection** (Brendan, 31 Dec 2026): a train that only hands cars to another railway keeps its own ends and the cars go in its note; a heading alone is a connection. No through-car layer yet: he may supply the Guide's lists.
- **Several numbers over one column** (Brendan, 24 Dec 2026): generally several trains, each under its own number, cut where the number changes and joined; sometimes one train over two railways. Never one train headed "13-14-113". But a branch train's heading very often only names its connection: join pieces into a through train only on good evidence (equipment list, train name, through cars), not on the heading alone (Brendan, 30 Dec 2026).
- **Motor trains by wires** (Brendan, 23 Dec 2026): NOT a general rule. His rulings are for the Lackawanna's suburban trains and the Susquehanna's 800 numbers only. Being wholly under the wires does not make a train a motor train: ask, railway by railway. The motor trains already on the map stay as they are for now (Brendan, the same day).
- **Transcribing by agents** (24 Dec 2026, the Santa Fe): one agent a page or group of small tables, all writing one checked text form (tools/atsf_gen/FORMAT.md), took about five minutes for 38 pages; condensed tables read apart are the check. Only when he asks for agents.
- **Freight trains** in a passenger table ("Fht.", "Freight" columns) are left out unless a sign or note shows at least minimal passenger carriage, as in the caboose (Brendan, 22 Dec 2026).
- **Sidings folders** in the Mississippi Rails files can hold the tracks into a downtown station (Reading Terminal; Brendan, 23 Dec 2026): look there when a line stops short of its terminal.
- **Railways side by side** are both drawn (Brendan, 22 Dec 2026): `parallel.py`, an assembly pass, draws again what the builders hid as shared track, and the page moves the line and its trains up to 3 px aside (`par`).
- **The Newfoundland Railway** runs on the CN summer folder of May 1949 with the days and trains of the July 1948 notices; trains known only from
  the notices are estimated from the timetables (tools/nfr_1949.py). (V179)
- **Ships go by their schedules.** Only the Newfoundland Railway coastal boats, which had none, are drawn from reported positions (The Daily
  News, St. John's; `nfld/steamship_movements.md`), with the other calls put in between by distance. (V172)
- **Ocean liners** run from their Canadian port to the edge of the water file and then disappear; arrivals appear there (also the Denali and the
  Fort Amherst). They are in their own step, ocean_build.py, and list heading; North American coastal ships stay with the steamers (Bermuda counts as local). (V180)
- **A run is drawn whole**: ports along the same run that are not reached in the week are still part of the route (the Burgeo from Argentia). (V174)
- **Newfoundland outports** are minor stops; major stops are the railway connections, the ends of the runs and the larger towns (`NF_MAJOR`). (V173)
- **Record train links when transcribing** (Brendan, 21 Nov 2026): every new timetable file notes on its #train lines which trains continue under another number,
  split off as sections, join another train or carry through cars (`links="..."`, TIMETABLE_READING.md rule 8; ab_table.py). Not built into the page yet: Brendan
  decided against section links for now, but the information is to be kept.
  The Official Guide's through-train and car-service lists (with most railways' entries) are the authoritative source for through trains vs through cars vs
  connections (Brendan, 21 Nov 2026): transcribe them when supplied (CARS lines, TIMETABLE_READING.md rule 8); links read from timetable columns are provisional.
- **Number changes at Hamilton** (CN Table 79, printed in one column) are through trains: NUM_JOINS in real_ends.py (Brendan, 20 Nov 2026). (V204)
- **Through trains joined across pieces** need only overlap in their days; several partners on one side are allowed when their days are disjoint.
  Out-and-back joins are left alone. (V167)
- **Employee timetables**: S = stop, F = flag, L / A = leave / arrive; a plain time is a passing time, not a stop. (V168)
- **One spelling for one place** on the page and in the feed (`names.py`); the timetable files keep the name as printed. (V176)
- **Views set the clock**: choosing a view sets its time zone (`VIEW_TZ` in the page); local time is not the default otherwise. (V176)
- **Segregated travel** (Brendan, 26 Dec 2026): the planner marks, in red, journeys by rail through the states whose law required segregation on railways in 1948 (JIM_CROW, planner/page.js). Works by the stations' states, so a new Southern railway needs nothing.
- States in the search box (Brendan, 26 Dec 2026): shown there and in the planner, still not on the map, boards or panels. A wrong tag in a table is put right at assembly by state_tags.py; a wrong state by position goes in planner/states_by_hand.json.
- **State and province tags** (", Vt.", ", Mich." ...) stay in the data and the feed but are not shown on the page (shortName in the template and TAG in station_names.py, two copies of one list: add a new state to both; Brendan, 18 Nov 2026). Since V449 every assembly prints "state tags: N not hidden" and "!!" with any tag missing from the list or a difference between the two copies: add a new railway's states the moment it is built (Brendan, 21 Dec 2026). Michigan station ids carry _MICH (on_lines.register).
- **Springfield, Mass.**: every railway's trains call at Springfield Union Station (42.106238, -72.593270), on the New York Central (Boston & Albany) line: NYC (B&A), B&M (and the Central Vermont trains it hosts) and the New Haven. North - south through trains reverse there (Brendan, 18 Nov 2026).
- **The Soo Line** and the **Duluth, South Shore & Atlantic** (CP subsidiaries) are drawn as CP with their own labels, Soo Line (like the Central Vermont and the GTW under CN; Brendan, 19 Nov 2026); its trains use the CP station at Sault Ste. Marie, Ont. The **B&O** is dark blue (#1D3461; Grand Central Station, Chicago, is B&O property). Short union / terminal railways (union depots, the C&WI) share one union-station colour, own 'union' (warm grey #8C8279; Brendan, 19 Nov 2026); a railway running through (the Milwaukee Road at St. Paul) keeps its own. Other railways' columns in a table (through-ticket arrangements) are not entered.
- Brendan's own copies of the Mississippi Rails files are in his folder "Mississippi Rails webpage" (Cached Railway Geometry: 1 Not yet built, about 90 railways; 2 Already built; 3 State maps), open to Claude while his desktop app is on: copy out, never write there (29 Dec 2026).
- **Finding track in his folder** (Brendan, 29 Dec 2026): for a small railway he sends only the timetable page; take its lines from the state map (3 State maps). State maps are sometimes more detailed than a major railway's own file, above all in cities: for every large terminal compare the two, and look in the Sidings folders of both, before dashing a link or placing a station.
- **U.S. traces are from Mississippi Rails** (Tony Howe and David Price) unless Brendan says otherwise (17 Nov 2026); credit them so.
- **Train panels show the source and note for every railway** (Brendan, 23 Nov 2026: he likes the sources being available); a new kind needs no entry for it.
- **Test the page in a browser before every push** (V202 broke the page: a colour edit landed in the boat colour map).
- **Transcriptions** by another model follow `TIMETABLE_READING.md` (copy, don't interpret; check mode against an existing file).
- Scratch files and logs go in the session scratchpad, never in the repository.

### Working with Brendan (added 4 October)

- Before launching parallel workers (agents) say what will be launched and roughly what it will cost, so he can redirect first. He is not
  against them; the 14 transcription workers used about 2.2 million tokens unannounced, and a batch of web look-ups for station positions ran
  for five minutes against his instruction before he could stop it.
- When he says "give me a list", give the list: he looks places up himself or supplies a file (the names file came that way).
- Shell network access is only package registries and GitHub; web pages are reachable only through search results.

## How the page draws (keep it smooth)

Everything that does not move (water, track, steamer lanes, stations and their names) is drawn once into an offscreen "base" canvas and redrawn
only when the view settles, moves past its spare margin, or the theme, size or selected station changes (`renderBase`, `drawBase` in
`page_template.html`). Each frame copies that picture and draws only the trains and boats. Long lines are cut into pieces with bounding boxes
and have coarser copies for zoomed-out views (`pieces`, `LOD`). So a frame costs the same however many lines there are; new lines add only to
the occasional base redraw.

- Anything new that is drawn every frame must be cheap and belong to a moving thing. Static things go in `renderBase`.
- Per frame (V224): off-screen trains are skipped, the day's trips are cached (`activeTrips`), and the "On the line" list is rebuilt at most once a second. Keep it so.
- V497 (Brendan, 23 Dec 2026: the list cost too much): `liveTrips(day, T)` gives the trips of the ten-minute slot, so a frame looks at about 1,500 trips and not 15,000. The list shows only what is
  on the part of the map in view: up to 40 trains are listed; more, and the railways are listed with their counts, each opening to its trains (at most 60). A rebuild fell from 90 ms to
  2 - 8 ms. Hiding or showing the boxes, turning a phone or resizing the window never moves the map (Brendan, same day). No "summer time" zone in the clock menu.
- V499: below DOT_K the trains are dots (drawDots) and renderBase draws thin track and city names; guideInView() sets the colour guide when the base picture is drawn (a new railway needs a swatch with data-k: run
  tools/legend.py, or add it to the parents' table there); linkHash / openLink write and read the link: anything new a link should keep goes in both.
- `python3 tools/perf.py` prints frame times by view for a desktop and a phone-sized screen (headless, no GPU, so pessimistic). At Version 33:
  about 4 ms a frame still or panning (it was about 90 ms at Version 32), and 45–80 ms for a base redraw. Re-run it after adding lines.

## Checks

    python3 tools/ab.py            # positions of every train at 24 moments vs tools/.baseline_viz.json: only the lines you meant to change should move
    python3 tools/check_gtfs.py    # ids unique, references resolve, times run forward
    python3 tools/perf.py          # frame times by view; see "How the page draws"
    python3 tools/shots.py '[{"name":"x","T":37800,"view":"sound","sel":"359"}]'    # screenshot to tools/out/x.png; look at one or two, not all

    python3 tools/twin_stations.py   # one railway's station at two places 1 - 25 km apart (its through trains then do not join); should list only the Key System streets and Kingston, Ont.
    python3 tools/audit.py [viz.json] [place hops slow wait turns miles words]   # the wide look of 24 Dec 2026: stations off their line or at two places, times that do not fit the other trains', sharp corners ...

After an accepted build: `cp viz_data.json tools/.baseline_viz.json`.
    python3 -W ignore tools/check_joins.py [-v]   # trains joined under a change of number on weak evidence; run after building a railway
    python3 tools/check_speeds.py  # impossible speeds between consecutive calls (runs at every assembly)

- One train printed in two tables is drawn once (doubles.py, V463; Brendan, 22 Dec 2026). A shared number is no evidence: the C.N. and the N.Y.C. used the same number for unrelated trains in different parts of their
  systems. Two columns are one train only when their printed times match at the stations they share. After building or rebuilding a railway run tools/find_doubles.py and tools/find_shadows.py and add rules for new pairs.
- Assembly passes added in V497, in this order: boats.py (boats off the land by boat_fixes.json, true distances), then after real_ends: station_moves.py (small U.S. stations to their towns by
  station_moves.json; one place for one station), spikes.py (out-and-back track no train needs). After a boat step or the water changes run `python3 tools/boats_afloat.py [KEY ...]` (about 15 min for
  all); after a U.S. railway is built or rebuilt run `python3 tools/town_moves.py` (needs `pip install geonamescache`) and read its list. Assembly says when either file is out of date.
- A misread table shows up as: a hop out of line with the other trains (audit hops), an impossible hop (check_speeds), a station away from its town (town_moves), the same number leaving a
  junction 12 hours after it came in (light and heavy type mixed up: Milwaukee No. 11, B.&M. 5551 and 2559 were). Sideways scans are the risky ones: read them turned, row by row.
- Printed times are used as printed, also where they look impossible, with a note at the head of the file and a word to Brendan (his general rule, 26 Dec 2026). The few entered as '~' estimates before that are listed in TODO.md, "Confirm".
- A line that is cut or dropped may be the one that draws track other lines share: doubles.py hands it on; tools/check_undrawn.py must print 0.0 km.
- Holidays named in a table (July 5) go in the column's days, not only in its note.

- A train that runs through a place without stopping gets no time there on the page (Brendan, 22 Dec 2026). Where two pieces meet at such a place (the N.Y.C. limiteds at Buffalo) our estimated time is a passing point:
  timepoint 2, set by passing.py; add the station to AT there. The page skips such stops (passes()).

- Official Guide tables with an old date over them (Mexico, 1935 - 1948) are what the May 1948 Guide printed: use them as they stand (Brendan, 28 Dec 2026).
- Mexican railways have a colour each, though the government owned most of them by 1948 (Brendan, 28 Dec 2026: one livery for all would be boring). The Mexican Railway is Tyrian purple, for its first name, the Imperial Mexican Railway.

## Recent versions (one line each; the detail is in CHANGELOG.md)

- 604: the Norfolk harbour ferries printed with trains: Pinners Point (Southern), Portsmouth (Seaboard, C. & O.).
- 603: the Pennsylvania's steamer Cape Charles - Norfolk and the Virginia Ferry Corporation Cape Charles - Little Creek (us_boats_build).
- 602: what was dashed in the United States on Brendan's traces: 98 miles down to 5 (track_tidy.json); stations at Anderson, Cloquet, Kenova, El Paso, New Albany.
- 601: trains smaller still at the middle zooms; train numbers never one over another (numFits).
- 600: the Southern Pacific's 1925 link at Tucson on Brendan's trace; trains and boats shorter at the middle zooms (sizeAt in page_template.html).
- 599: the Southern Pacific in the Sierra as paired track: westbound on the original Central Pacific line, eastbound on the Harriman line; Auburn has a station on each.
- 598: the Southern Pacific at Tucson: the right depot, and Tucson - Mescal as paired track (westbound on the E.P.&S.W., eastbound on the line of 1880).
- 597: small things from the consistency check (two trains drawn twice, four places under two ids, train names with and without "The"); tools/coverage.py reads the renamed union stations.
- 596: dashed links and junction pins against the state maps: 50 dashed stretches and 28 junction pins put on real track; 25 dashed pieces (98 miles) left in the U.S. (tools/dashed_us_kml.py lists them).
- 595: the Louisiana & Arkansas into Rampart Street Station, New Orleans, on real track; tools/export_frequency_all.py (trains per day, whole map, KML).
- 594: the Santa Fe into Houston Union Station past Grand Central, by the G.H.&H.'s connection (the printed miles agree).
- 593: the Santa Fe into Houston by the T. & N. O.'s Harrisburg line and the Houston Belt & Terminal; that railway from Belt Junction to Union Station on Brendan's trace.
- 592: Houston, Belt Junction and Union Station (the Houston Belt & Terminal's), and the wye at Bellaire, on Brendan's traces.
- 591: the Montana Western and the Great Northern north of Conrad on Brendan's traces; the Escanaba & Lake Superior in violet.
- 590: the Northern Railway of Costa Rica; the Washington & Old Dominion's motor trains; St. Louis, no turn at Washington Avenue.
- 589: 24 joins that rested on a heading taken apart (tools/check_joins.py); the Texas & Pacific ends at El Paso, its 21 - 11 one train.
- 588: slits in side-by-side track closed (parallel.py); the Burlington no longer marked electric beside the Rock Island Southern.
- 587: the Rock Island Southern on its own track (Brendan's file), electric Monmouth - Galesburg.
- 586: the Chicago Great Western (cgw_build), the Minneapolis & St. Louis (mstl_build), fifteen short lines (slr_build).
- 585: the Texas & Pacific with five small railways (tp_build), the Chicago & Eastern Illinois (cei_build); the Sunshine Special, the Texan and the Colorado Eagle whole.
- 584: the Houston - Baytown electric line under the name Beaumont, Sour Lake & Western.
- 583: the Missouri Pacific's Texas trains by Tower Grove and Davis Junction, St. Louis.
- 582: the Missouri Pacific, the Missouri-Illinois, the Doniphan, Kensett & Searcy and the Rio Grande Southern (mp_build); the Kansas City-Florida Special whole.
- 581: the Katy, the Kansas City Southern with the Louisiana & Arkansas, and four small railways (mkt_build); the Texas Special whole.
- 580: the Frisco and the Quanah, Acme & Pacific (slsf_build); the Southland whole between Chicago, Fort Wayne and Cincinnati.
- 579: the Florida trains joined at Atlanta, Union Station - Terminal Station.
- 578: the Central of Georgia with its short lines, the Georgia & Florida, the Columbus & Greenville (cga_build, in place of cofg_build); Charleston stations; the B. & O. into the Relay Depot.
- 577: stops made on some days only, as a second version of the train (G. M. & O. 7 and 9, Seaboard 5); Nos. 505 and 524 Sundays only.
- 576: the Gulf, Mobile & Ohio with the Alton, and the Chicago & Illinois Midland (gmo_build); the Southern into the Terminal Station at Mobile.
- 575: the planner lists slower through trains too (the Sunbeam).
- 574: the Seaboard Air Line (sal_build, 29 lines, 84 trains) with the Macon, Dublin & Savannah and eight short lines, joined to New York and New Orleans.
- 573: Duluth: the C. & N. W.'s own depot on Brendan's trace, the D. W. & P. (C. N.) trains into it instead of Union Depot.
- 572: the Chicago & North Western System with the Omaha Road (cnw_build, 97 lines, 404 trains), the Union Pacific's trains Chicago - Omaha and the Mountaineer among them; the S.S. Brazil (Moore-McCormack Lines).
- 571: the steamers: the Old Bay Line no longer into the creeks below Baltimore, the U.S. steamer courses rounded, the S.S. Corsair to Alaska (Pacific Cruise Lines).
- 570: Sebastian, Chattanooga Union Station, Selma, McGregor Bay, C. N. Table 180's numbers, the Evangeline's course.
- 569: the Florida East Coast (acl_build), Jacksonville - Miami, with the Champion, the Miamian and the three Chicago streamliners whole.
- 568: Broad Street Station's loop run counterclockwise by every train; the Tennessee, Alabama & Georgia, Nelson & Albemarle, Atlantic & Western (acl_build); the United Fruit steamers (us_boats_build).
- 567: Broad Street Station, Richmond: Brendan's loop, and his wye toward the James River bridge; through trains run on without backing.
- 566: the Atlantic Coast Line (acl_build, 31 lines, 128 trains) with the Charleston & Western Carolina and the Columbia, Newberry & Laurens; the Clinchfield; the Georgia Northern group, Atlantic & East Carolina, Apalachicola Northern, St. Marys, Mississippi & Alabama; "Arrive by" in the planner stays chosen.
- 565: the Nashville, Chattanooga & St. Louis (nc_build, 10 lines, 34 trains), the West Point Route and the Georgia Railroad (wpr_build, 6 lines, 26 trains); the Crescent and the Piedmont Limited whole, New York / Washington - New Orleans.
- 564: the L. & N. backs into Memphis Union Station.
- 563: the L. & N. into Memphis Union Station and the Southern's curve at Atlanta on Brendan's traces; the South Wind's and the Dixie Flagler's days confirmed by Guide page 543.
- 562: the Louisville & Nashville (ln_build, 36 lines, 128 trains), the Frankfort & Cincinnati and the Oneida & Western; the Kentucky & Indiana bridge at Louisville on a real trace for the Monon, the Southern and the B. & O.; the C. & O. on the L. & N.'s track Lexington - Louisville.
- 561: the Richmond, Fredericksburg & Potomac with the Coast Line's and Seaboard's trains Washington - Richmond (rfp_build), joined to New York; the Old Bay Line and the S.S. Florida; Washington - Alexandria on a real trace; the C. & W. I. ends at Dolton.
- 560: the C. & W. I.'s Dolton Branch on Brendan's trace; the National of Mexico's old main line, Rio Verde, Guanajuato and Torreon - Gregorio Garcia on his OpenStreetMap exports; San Luis Potosi station on its stub; Table 37 through to Veracruz; the I.C. at the Southern's Jasper station.
- 559: Peoria Union Station and the railways into it by the Peoria & Pekin Union (Brendan's file); the Chicago & Western Indiana's suburban trains (cwi_build) in the joint colour.
- 558: 28 junctions on Brendan's traces and 15 more settled from his second junction file; Syracuse on the 1947 alignment; Williamsport, Franklin, Hagerstown, Burlington, Guelph Junction and Winton Place stations.
- 557: in the planner, the border crossing Suchiate - Ayutla (CROSS in planner/router.js): by rail from Canada to El Salvador.
- 556: the railways of Mexico (ndm_build, 74 lines, 281 trains): the National Railways, the Mexican Railway, the Mexico North-Western and six small ones, each in its own colour; El Paso Union Station moved to the depot.
- 555: the Loop 'L' stations count as Chicago in the planner.
- 554: how far can one get: isochrones in the planner, with a slider (reach() in planner/router.js).
- 553: stations as circles in the owner's colour, joint stations in the joint colour (station_names.token, `oc`).
- 552: the Burlington's suburban trains Chicago - Aurora (116), from the folder of July 2, 1949 (tools/cbq_gen/suburban.py).
- 551: the Black Hawk's whole journey (SPLIT_OFF, PUT_ON in real_ends.py).
- 550: the Burlington Lines (cbq_build, 91 lines, 284 trains) with the Colorado & Southern, the Fort Worth & Denver City and the Wichita Valley; the Rock Island at the D.&R.G.W. station, Colorado Springs.
- 549: the Maryland & Pennsylvania's Baltimore terminal on Brendan's trace.
- 548: in the planner a large city means its downtown terminals.
- 547: the Washington & Old Dominion, Rosslyn - Purcellville.
- 546: four more: Tremont & Gulf, Hampton & Branchville, Sandersville, Talbotton (Brendan's trace).
- 545: five short lines (shortlines_build): Maryland & Pennsylvania, Sumter & Choctaw, Trans Florida Central, Live Oak, Perry & Gulf, Birmingham & Southeastern.
- 544: the Southern on the Coast Line Boone - Pinners Point; Birmingham Terminal Station at its place, with the Illinois Central; the Southern round Louisville to Central Station.
- 543: railway abbreviations without reporting marks (CMSt.P&P, Reading, NYNH&H), the same on badges and stations.
- 542: one style for station and landing names (station_style.py), Jersey terminals in Jersey City; the Royal Palm, Ponce de Leon and Carolina Special through at Cincinnati.
- 541: the Southern Railway System (sou_build, 45 lines, 157 trains) with the Danville & Western and the Blue Ridge; through trains with the Pennsylvania and the Norfolk & Western; the C. & O. on the Southern's trace Alexandria - Orange.
- 540: the Denver & Rio Grande Western (drg_build, 28 trains) in green; Denver - Pueblo paired track with the Santa Fe; the Exposition Flyer through to the Western Pacific; Denver and Salt Lake City stations at their buildings.
- 539: Richmond, Va.: Main Street Station on the C. & O. trace, no dashed line; the James River trains back in.
- 538: Rendcomb Junction, Cincinnati, on Brendan's trace (grade-separated; the N. & W. trains join the Pennsylvania by Clare).
- 537: the Pennsylvania and the N. & W. over the B. & O. from East Norwood into Cincinnati, on Brendan's traces; Norwood station at his point.
- 536: the C. & O. bridge at Cincinnati on Brendan's trace.
- 535: the C. & O. through Covington, Ky., and into Cincinnati Union Terminal, both sides, on Brendan's traces, and the B. & O. and N.Y.C. out to the southwest, with the station at his point.
- 534: the Burlington-Rock Island on Brendan's trace; the Rock Island's ways into St. Louis, Kansas City, Houston and Memphis Central Station; beside the N.Y.C. into La Salle Street and smooth through Englewood; Rock Island No. 18 at its printed time.
- 533: the Rock Island system (ri_build) in sky blue, with the Burlington-Rock Island; the Louisiana Southern and the North Louisiana & Gulf.
- 532: no stripe on the Virginian's track; Norfolk Terminal Station at Brendan's point, the Virginian into it over the Norfolk Southern.
- 531: the Virginian in black with a yellow stripe.
- 530: the Tennessee Central (Nashville - Harriman) and the Virginian (Norfolk - Roanoke - Charleston, electric Roanoke - Mullens), shortlines_build.
- 529: the East Broad Top and the Piedmont & Northern (shortlines_build).
- 528: the Long Island in the Pennsylvania's red.
- 527: the segregation mark for every train through Maryland.
- 526: states in the search box; wrong state tags put right (state_tags.py); "Segregated rail travel" in the planner.
- 525: Red Deer on Brendan's traces, with both reversals; Summit Street (Toledo) a through station; Brodie; the Santa Fe into Los Angeles and joint track there.
- 524: 24 junction curves, the T.R.R.A. connection and four stations from Brendan's edited junction file; pins keep their numbers.
- 523: the C. & W. I. from State Line to 95th Street solid (Brendan).
- 522: Hammond, Ind.: the Monon's, the Erie and C. & O.'s, and the Nickel Plate's stations at Brendan's points; the C. & O. at Union Station, Lynchburg.
- 521: the C. & W. I. 81st Street - Pullman Junction on Brendan's trace.
- 520: the Nickel Plate into Grand Crossing and the Monon Dyer - State Line on Brendan's traces.
- 519: Puerto Rico (arpr_build): the American Railroad of Porto Rico and the Ponce & Guayama.
- 518: the C. & O., Pere Marquette and their boats in yellow with dark blue lettering (was too close to the B. & O.).
- 517: the Chesapeake & Ohio with the Pere Marquette District (co_build), its Lake Michigan car ferries and Norfolk steamer (co_ferry_build), the Buffalo Creek & Gauley and Campbell's Creek; boxcars back on every mixed train (known by the "M" number).
- 516: state, province or country after every place name in the planner, worked out from the stations' positions (planner/states.py).
- 515: the planner's times carry a small "am" / "pm" as well as light and heavy type (a reader's request).
- 514: San Diego one station (Santa Fe's); trains headed by several numbers cut where the number changes; S.P. motor trains; Bonaventure, Que.; a followed train carries on over the change of day; days of trains leaving after 11 p.m. Central.
- 513: the journey planner (planner.html), routing over the map's own data files; "Plan a journey" on the map's controls.
- 512: the Santa Fe system (atsf_build, 269 trains; G.C.&S.F. and P.&S.F. labels) and the Ferrocarril Kansas City, México y Oriente (12 trains); the U.P. over the Santa Fe in Santa Fe blue.
- 511: one Washington Avenue station, St. Louis, at the Eads Bridge (N.Y.C. and Nickel Plate).
- 510: the Norfolk & Western's electric division (Bluefield - Iaeger and branches); the Nickel Plate electric at Cleveland only on the Union Terminal's track.
- 509: the Norfolk & Western (nw_build, 104 trains) and the Nickel Plate (nkp_build, 10 trains); Pennsylvania and B. & O. mixed trains no longer "MM".
- 508: whole-map track scan (tools/track_scan.py): misleading spurs, unused wye curves, jogs, doubled track and open junctions put right from track_tidy.json (track_tidy.py); Suburban Station splits off at the river bridge.
- 507: track that ran to and fro taken out at Don, Brosseau, Trenton Junction, Bedell and Villeroy, by the printed miles (track_fixes.REROUTE); one Pennsylvania track through 30th Street, Philadelphia (philadelphia.py).
- 506: Havana harbour and the coast Cabanas - Cardenas (water patch "havana"); Port McNicoll's track straightened (track_fixes.REROUTE).
- 505: the Western Maryland (Baltimore - Cumberland - Elkins - Durbin, 15 trains) and the Monon (Chicago - Indianapolis, - Louisville, French Lick, 10 trains), shortlines_build; the Erie off its yard tracks.
- 504: the Erie between Griffith, Hammond and the Illinois line on its own track (Brendan's trace); the Erie into the Lehigh Valley Terminal, Buffalo, on his traces; the Arcade & Attica in orange.
- 503: the Erie Railroad and the New Jersey & New York (erie_build, 309 trains); Youngstown Commerce Street and New York Central stations; through trains Cleveland - Pittsburgh and Buffalo - Pittsburgh.
- 502: the Bessemer & Lake Erie (over the Nickel Plate into Erie) and the Detroit, Toledo & Ironton, Springfield - Jackson, Ohio (shortlines_build).
- 501: the Alaska Railroad's steamer Nenana (Nenana - Marshall) and the connecting Agulleit to St. Michael (ak_river_build, a model schedule); the lower Yukon at its true width, the delta's passes.
- 500: every S.P., N.W.P. and S.P. of Mexico table read a second time against the scans: some 30 corrected (Eagle Pass, Bremond - Waco, The Owl, Nos. 243 / 244 Sundays); North Battle Mountain.
- 499: dots at the widest zooms, "Copy link", the colour guide by view, the Hudson & Manhattan on its own track to Journal Square.
- 498: stations one railway had at two places: G.N. 200 / 209 by Casselton, The Akronite by Youngstown, N.P. into Superior, La Crosse, Austin, The Sioux a through train, U.P. Table 37.
- 497: boxes keep the view, the list by view; New York and Boston harbours, Yukon and Nenana; boats off the land; 390 stations to their towns; misreadings (Milwaukee 11, S.P. Texas tables); TODO rewritten.
- 496: the Monongahela Railway, the Ligonier Valley and the Unity Railways (shortlines_build); the Pennsylvania's Brownsville station across the river.
- 495: the Laurel Line (lwv_build): Scranton - Wilkes-Barre, 73 weekday trains; Sundays simulated.
- 494: B. & O. corrections: no backing to Hazelwood, P. & L. E. rights McKeesport - New Castle Junction, the Washington and Chicago wyes, the way into Cleveland Union Terminal; one joint line into Washington Union Station; Clarksburg, Millwood and Monroe stations on the main line.
- 493: the Baltimore & Ohio (bo_build, 34 lines, 184 trains), the Howard Street Tunnel wires, the Staten Island Rapid Transit (sirt_build, partly simulated), Louisville Central Station at 7th Street.
- 492: the Pennsylvania's electrification by its 1947 map: Jamesburg, Columbia, Harrisburg - Wago Junction, the Delair bridge and Pavonia.
- 491: Birdsboro's two Reading stations at Brendan's points, and the wye's east leg on his trace (pointed out by Charles Fulton).
- 490: the Hudson & Manhattan (hm_build, 8 lines, simulated from headways, Newark trains fitted to the printed connections), on New Jersey's PATH trace.
- 489: the Jersey Central's ferries in its blue; ferry labels need a .badge.v.<livery> rule.
- 488: the Central Railroad of New Jersey (cnj_build, 14 lines, 287 trains), its Liberty Street ferry (cnj_ferry_build), the New York & Long Branch as joint track.
- 487: the B. & O.'s trains round the curve at the Falls of Schuylkill, Philadelphia (Brendan's trace).
- 486: the Long Island's Long Island City and Lower Montauk trains, and the Far Rockaway Branch from the folder of July 19, 1948 (timetables_lirr/src/li8_*.txt, tools/prr_gen/li8.py; THRU and WHOLE in tools/lirr_lines.py). New York Connecting only Sunnyside - Port Morris (tools/mar_import_nec.py own()); East River tunnels one alignment (prr_track._east_river), no joins to Long Island City.
- 485: the Reading's and B. & O.'s New York trains on the Jersey Central's track (traces/cnj/).
- 484: the Reading (rdg_build, 20 lines, 544 trains) and the B. & O.'s trains into Philadelphia.
- 483: Englewood Union Station, Chicago, at Brendan's point.
- 482: the Huntingdon & Broad Top Mountain; the Brilliant Cut-off's west leg, Oil City and Apollo trains by East Liberty.
- 481: junction stations moved off the branches (Frankford Junction and eight others); expresses no longer dip to 30th Street.
- 480: the Pennsylvania corrected: expresses from New York, 30th Street's two levels, main-line routing, Buffalo Central Terminal, Millville electric.
- 479: the Maine trains of page 284 (nh_t284e / w, bm_t284e / w / p / pe): The East Wind, Bar Harbor Express, Down Easter.
- 478: the Long Island Rail Road (22 lines, 1,351 trains; lirr_build), the Princeton shuttle, 585 / 586 joined to the Lackawanna.
- 477: the Pennsylvania (84 lines) and the Pennsylvania-Reading Seashore Lines (13), the Camden ferry; prr_build, prr_ferry_build.
- 476: the Pennsylvania's track imported (tools/prr_import.py); Fort Wayne - Chicago and Broad Street Station on it.
- 475: Geismar and Ethel, La. on the I.C. main line.
- 474: queued fixes: Relay Depot, Chicago Central Station track, South Chicago, Illinois Central Electric, Potomac Edison, boat landing names; GB&W Green Bay station and its own depots.
- 473: Kansas City by the Terminal Railway (Wabash over the Hannibal Bridge, U.P. by Armstrong); Toledo Union Station and Cherry Street Station; Winona station, joint GB&W / CB&Q.
- 472: railways side by side both drawn (parallel.py); Fort Street Union Depot, Detroit; the Chicago - Detroit trains over the Pennsylvania (prr_t013, dashed); Wabash train names; freight columns left out.
- 471: the Wabash and the Ann Arbor (wab_build) with the Ann Arbor's Lake Michigan ferries (ann_ferry_build); the City of St. Louis through at Kansas City; TP&W Keokuk bridge on track.
- 470: the Toledo, Peoria & Western (tpw_build) and the Green Bay & Western (gbw_build), mixed trains.
- 469: Lackawanna points: Northumberland (PRR station), Washington, N.J., the Barclay and Christopher Street slips.
- 468: NYS&W Paterson City - Susquehanna Transfer trains (800 numbers) drawn as motor trains. DL&W into Sunbury on Pennsylvania track (Brendan's trace).
- 467: the Lackawanna suburban service (Boonton line, Sussex Branch, Montclair, Morristown, Gladstone; 367 electric motor trains) and the Hoboken ferries; Hoboken Terminal at Brendan's point.
- 466: the Delaware, Lackawanna & Western main line and branches (dlw_build): Hoboken - Buffalo, Binghamton - Oswego and Utica, Scranton - Sunbury. Suburban tables next.
- 465: the New York, Ontario & Western (nyow_build): Weehawken - Walton, Walton - Delhi.
- 464: estimated Buffalo times removed from the N.Y.C. trains that ran through without stopping (passing.py).
- 463: trains drawn twice taken out (doubles.py): 74 removed, 92 cut back; July 5 days in the N.Y.C. tables.
- 462: CN Lunenburg, Midland and Camp Borden connecting trains unnumbered (Brendan's 8 Dec ruling).
- 461: Soo St. Croix Falls branch, UP National Parks Special, Cuba Holguin / Antilla / Cunagua connections and Alto Cedro locals, Gulf Coast Lines over the IC; UP, Milwaukee and NYC scans rechecked for skipped branches.
- 460: track detail by view: a simplified track at the start, a line's full track fetched when zoomed in on it (coarse.py).
- 459: start-up about four times faster (meets and cities looked up instead of compared all with all).
- 458: the Narragansett Pier Railroad and the Suncook Valley Railroad (shortlines_build).
- 457: the Martha's Vineyard and Nantucket steamers (msl_build), from the summer sailings in the New Haven's Table 38.
- 456: the New Haven, third part (Tables 24, 25, 27, 28, 35, 37, 38, 40 - 42, 45): the Massachusetts branches and Cape Cod; Providence's old Union Station line on Brendan's trace.
- 455: the New Haven, second part (Tables 1, 4, 7, 12, 14 - 16, 19, 23, 31, 32): New York - Boston, through trains to Philadelphia and Washington, the State of Maine joined to the B&M, and the Connecticut branches, on Brendan's KMZ.
- 454: the New York, New Haven & Hartford, first part (nh_build, Tables 9, 10, 11): New York - New Haven - Springfield and the Stamford locals; the Ambassador, Montrealer and Washingtonian joined through it.
- 453: boats headed by the ship's name wherever it is on file; "Steamer" stays for the unnamed ones.
- 452: railway-run ferries named for the railway: NYC Ferry, SP Ferry, Erie Ferry, GTW Ferry (no longer "Steamer"); the NYC's in its own colour.
- 451: the Erie into Pavonia Terminal on Brendan's traces (NYS&W trains, own colour); Pavonia by its customary name; the Chambers Street boats as Erie ferries.
- 450: the New York, Susquehanna & Western (nysw_build, 6 lines) and its Chambers Street ferries (nysw_ferry_build); holiday service on Monday 5 July.
- 449: state tags hidden for N.J., Miss., Ky., Ala., Fla., Ga., W.Va., NY, ON (and the other states / provinces ahead of need); assembly checks for unhidden tags.
- 448: LV Flemington Branch (Table 1's Flemington rows as unnumbered trains; no bus sign, Brendan).
- 447: LV station points (Slatington, Tunkhannock, Towanda, Rochester Court St.), Spencer by mileage, Wilkes-Barre - Pittston on the main line (Brendan).
- 446: LV Maple Leaf ends at Buffalo, Depew a change of trains to the CN (no handoff); Hillside at Brendan's point; the Clark spur out of the LV track.
- 445: Allentown L.V. station at Brendan's point.
- 444: the Lehigh Valley (lv_build: main line New York Penn - Newark - Hunter connection - Bethlehem - Wilkes-Barre - Ithaca - Buffalo, the Maple Leaf to Suspension Bridge handed to the CN, Rochester, Hazleton, Auburn & Ithaca, Cortland branches).
- 443: LS&I No. 11 split by days (Big Bay Tue., Thu., Sat.); trains start at their first arrival; cars at a terminal drawn at the line's end (V442's change undone).
- 442: trains standing at a terminal drawn on the line (were invisible at the end of their line).
- 441: FJ&G Gloversville - Broadalbin steam train, the Grasse River, the Norwood & St. Lawrence.
- 440: the Duluth, Missabe & Iron Range (Hibbing, Ely - Winton, Coleraine, Eveleth - Virginia); Duluth Union Depot approach drawn as NP.
- 439: the Lake Superior & Ishpeming (Munising - Princeton, Lawson - Marquette, Big Bay Branch; shortlines_build).
- 438: Waltham flyover (Central Mass over the Fitchburg; Brendan): Fitchburg trains on their own line, Waltham at Brendan's point; bm_build FLYOVER for crossings that are not junctions.
- 437: the Lowell & Lawrence out of the B&M track (gone by 1944, Brendan); the State of Maine by Lowell Jct.
- 436: the B&M's 1848-abandoned Andover alignment out of the track (Brendan); Table 33 on the 1848 main line.
- 435: B&M additional trains 1020/224/2025/2007 from the 1949 timetable; 1949 comparison finished.
- 434: B&M local stations minor (bm_gen works out the principal stations); the Woburn extras from the 1949 timetable.
- 433: the Guide's B&M additional trains filled in from the 1949 timetable where it has the same train (Reading Highlands, Stoneham).
- 432: B&M Gloucester / Swampscott / Stoneham trains no longer drawn twice (joined to Table 12 / 7 by number).
- 431: B&M branches the Guide prints no schedule for, from the April 1949 public timetable (Danvers - Topsfield, Saugus, Medford, Swampscott, Lexington, Stoneham, Lancaster, Maynard).
- 430: B&M Guide Table 33 (Conway Branch); the Mountaineer handed off at Intervale. All the Guide's B&M tables are in.
- 429: B&M Guide Tables 20, 23, 26, 27, 28, 30; the Rutland's New York trains handed off at Troy and North Bennington.
- 428: B&M Guide Tables 22 and 16; Ambassador, Red Wing, Montrealer handed off (handoffs.MID for a middle stretch).
- 427: B&M Guide Table 19 (Concord - Woodsville - Whitefield - Berlin / Fabyan); the Alouette handed off at Woodsville.
- 426: B&M Guide Tables 36 (Gloucester), 37 (Manchester - Lawrence), 38 (Portsmouth Branch).
- 425: joint trains handed off (handoffs.py): B&M with the MEC at Portland, with the CV / CP at Concord (Brendan's general approach).
- 424: North Adams Union Station (B&M, NYC tenant; Brendan).
- 423: Boston North Station approaches on Brendan's trace for all railways (terminal_track.py at assembly).
- 422: no B&M trains on the Eastern Route north of North Berwick (Brendan).
- 421: B&M Troy - Albany legs are the NYC's connecting trains (Brendan); only No. 59 runs through to Albany.
- 420: the Boston & Maine, first build (bm_build, 16 lines from Guide Tables 6, 7, 8, 11, 12, 14, 17; Brendan's KMZ track).
- 419: Macon - Atlanta a separate (unnumbered) Central of Georgia train.
- 418: the Atlanta & St. Andrews Bay (Panama City - Dothan) and its through Pullman to Atlanta over the Central of Georgia (asab_build, cofg_build).
- 417: the Illinois Central electric suburban service (icsub_build, three lines, 550 trains, its own track beside the steam line); Central Station cleaned up.
- 416: Henderson, Ky.: Union Station and Brendan's track piece (shared with the L&N).
- 415: the Illinois Central (ic_build, 14 tables); Cotton Belt St. Louis approach by the TRRA East Approach to Valley Jct.
- 414: the Hagerstown & Frederick (Potomac Edison) interurban, Frederick - Thurmont (hf_build).
- 413: the queued fixes: Cotton Belt Memphis, Dallas, MacArthur Bridge, Table 5, Rivervale, Texarkana and Shreveport Union Stations; SP of Mexico to Guadalajara over the NdeM (green), Quila - Eldorado, 1960 station points; the Nacozari Railroad; El Paso through trains; Ark. / Tenn. tags.

## After each version

1. Add a "## Version N" section at the END of CHANGELOG.md (what changed, why, whose instruction, what is estimated).
2. In this file: the "Last updated" line, a line under "Recent versions" (drop the oldest when there are more than about eight), and any new
   standing rule under "Conventions Brendan has set". Update HANDOFF.md line 8 (version and counts) and TODO.md (open items; done items go to TODO_DONE.md, "### Done in Version N" at the top of its "Done and answered").
3. Commit, push the branch and main, watch the deploy, mirror STATE.md, HANDOFF.md and TODO.md to the claude.ai project (CHANGELOG.md is not
   mirrored: it is long and only searched).

## Export: trains per week (12 November 2026)
- tools/export_frequency.py (Brendan): a GeoJSON line file of trains per week on Canadian track, in total and by railway (CP with E&N / QC /
  DAR as "On the line"). Interurbans, boats and US track are left out, except CN through northern Minnesota (skcn155) and CP across Maine
  (oncp010, Vanceboro). tools/border.py: Canada / US side from Natural Earth 1:10m, with named exceptions near the rivers.
- Same track in two files: a piece between two stations takes another file's track when that file runs between the same stations at about the
  same length in the same place (gid paths); the rest are snapped to common nodes (60 m; 120 m for the same owner). Stubs: doubling back is
  taken out; a stub that leaves and rejoins by a different way is replaced by the shorter way already in the network. Each train counts once
  per edge per day it runs. Fields: trains_wk, trains_day, railways, files, one column per railway.
- `tools/export_frequency_all.py OUT.kml` (31 Dec 2026): the same for the whole map, as a KML - a folder for railways and one for interurbans and rapid transit, each by class of trains per day, each line with trains per day, per week and by railway. Short dead ends dropped, crossings shared out, pieces joined. Boats out.
