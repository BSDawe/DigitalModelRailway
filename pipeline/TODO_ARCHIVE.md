# The to-do list as it stood on 23 December 2026 (Version 496), kept whole for its detail. The list in use is TODO.md.

One list for the Digital Model Railway: questions for Brendan, material he is to supply, and work for Claude. It merges OPEN_QUESTIONS.md with the TO DO lists that were kept in STATE.md (the last of them: "TO DO (1 November 2026)"), as Brendan asked on 9 Nov 2026.
Ideas not yet planned are in IDEAS.md. Claude adds items as they come up. When one is answered or done, it moves to TODO_DONE.md ("Done and answered") with the date. Each open item says what the build does in the meantime. Version tags (V143) say when an item was raised.
Last updated 17 December 2026 (Version 414; interurban list added).

## Decisions for Brendan
- (none open)

## Waiting for Brendan
- [ ] Cuba (V350; Brendan, 5 Dec 2026: these are all the Cuban railways in the Official Guide listing passenger departures; a Puerto Rican company: deferred, no track geometry available (Brendan, 6 Dec 2026)). Built: United Railways of Havana (main line, Western, Southern to Union, Sagua - Santa Clara, Carreno - Cienfuegos, Cienfuegos - Santa Clara 29 / 30) and the Guantanamo & Western. Still to do (timetables_cuba/, notes in each file's head):
  - Consolidated Railroads of Cuba (built V362; one livery for the Cuba RR, Cuba Northern and G&W since V363, purple, Claude's pick; reviewed V365; Nuevitas, Bayamo Line and Bayamo - San Luis built V368). The Alto Cedro Line locals, the Holguin / Antilla connections and Cunagua built V461 (Cunagua traces 20.1 mi, 13.0 printed: is the OSM branch the 1948 one?); the Woodin row built as Woodin - Florida locals (V370; the two from Florida: Florida departures now estimated by No. 55's running time, 1.15 (Brendan, 8 Dec 2026); in cnr_t003, shows at the next cuba_build run). Answered 8 Dec 2026: no G&W number prefix (none used elsewhere); La Maya: separate G&W and Cuba RR stations, both correctly placed. Pastelillo point is Claude's (wharf tracks east of Nuevitas). Nos. 1 / 2 run through Havana - Santiago (joined at Santa Clara, V368).
  - URH (V354 built the Southern Line to Cardenas / Cienfuegos / Jaguey, the Eastern Division, Batabano and Alquizar; V369 miles as printed and the Alacranes sections; V371 the Guines trains on the direct line, the printed miles being by Rincon - San Felipe (no train that way in the table)): Union - Alacranes: Brendan's piece received 8 Dec 2026 (traces/cuba/brendan_links.geojson, "somewhat doubtful reading", 3.8 mi; the Alacranes terminal at its south-west end, -81.56548, 22.76686): use it at the next cuba_build run (HAND point for Alacranes; the Alacranes sections of Nos. 7 - 10, 21, 22 to become unnumbered connections then too); Aguada - Carreno 17 printed miles in 10 - 11 min (the printed column; Aguada and Palmira placed by printed mileage, their OSM stations not fitting); Rodas, Camajuani by mileage; the sleeper / through-car links of 1 / 2 / 3 / 4 with 23 - 28 (notes only).
  - Hershey (built V351): Central San Antonio at Brendan's point, Wednesday trains drawn (V369). Cojimar branch on Brendan's trace (V356).
  - Guantanamo Railroad (Caimanera built V351, arrivals estimated): the Isabel train built V369 (Isabel = Honduras, OSM stations), on track V370.
  - Points (stations from Brendan's Overpass export since V352): still by mileage Mazorra, San Juan, Mendoza, Esperanza (Sagua line), Cruces, Ranchuelo, La Maya, Almeida, Ermita, El Maquey; the "Guines Line" (31 mi traced against 45 printed by San Felipe: is the OSM route the 1948 one?). Brendan, 8 Dec 2026: leave the points for now; Havana - Guines locals: generally left out unless another source turns up.
- [ ] Maine Central (V378), to check: the Mountaineer's miles (estimated: the table prints none); its terminus renamed "Littleton and Bethlehem" (the station is in Littleton, the name from the closed Bethlehem branch: Brendan, 8 Dec 2026): in the files, shows at the next shortlines_build run; the Mountaineer's Dover - Boston printed 66 min (check_speeds flag, as printed); conflicts kept as printed: MEC Table 2 prints B&A No. 1 Presque Isle 10.30 / Caribou 11.04 (B&A's own table 10.41 / 11.15, used) and Houlton 8.50 in the Gull column (8.59 elsewhere); No. 214 Lewiston 8.32 / 8.37 (Table 4) against 8.30 (Tables 1 and 6); Mattawamkeag - Vanceboro CP trains printed in Table 2 not re-entered (CP Table 10). Colours: the Gull's MEC gold.
- [ ] U.S. railways of the Official Guide (May 1948), in the Guide's order (Brendan, 5 Dec 2026): done through the Arcade & Attica (V382). Next from Brendan: the railways after it.
- [ ] Bangor & Aroostook (V373): colour B&A blue #3A5FA0 (Claude's pick); station points: junctions and termini at Mississippi Rails piece ends, the rest by printed mileage (points welcome).
- [ ] Manistee & Northeastern (V348, V349): points wanted for Manistee (River St.) station, Kaleva (at the C&O crossing), Traverse City (the C&O station; at the trace ends) and Cedar City (all Claude's, approximate). Kaleva - Traverse City on the C&O since V349 (37.1 mi traced, 38 printed).
- [ ] Key System (built V344): stop positions to check (Brendan); the Yerba Buena Island stop (placed at the east portal) and Army Base (at the bridge junction).
- [ ] Ocean liners (V180): still without dated July 1948 sailings: Laurentia, Beaverford, Lady Nelson / Lady Rodney (Montreal Gazette and Halifax shipping columns, July 1 - 12, 1948).
- [ ] Quebec Central Nos. 1 / 6 (Beebe - Newport, to meet the Red Wing): not built (left from the North Troy / Newport item, V187).
- [ ] SP public timetable, 1948 (https://streamlinermemories.info/SP/SP48-1TT.pdf; Brendan, 3 Dec 2026): it includes the schedules of a number of small Mexican railways: for a future build.
- [ ] SP system (V308; all held tables built by V322, no straight estimates left since V310): station points mostly by Mississippi Rails piece ends or U.S. Cities points snapped to the track, or printed mileage; Fresno, Los Gatos, Lordsburg and San Francisco (Third Street) are Claude's approximate points.
- [ ] Liveries (Brendan, 3 Dec 2026): the Pacific Electric keeps its red (SP-owned, but famous for its colours). Since V412 the SP and its affiliates share that red (Brendan, 15 Dec 2026).
- [ ] SP Sunset Route, Salton Sea (Brendan, 3 Dec 2026, for a future build): the Mississippi Rails SP trace lacks the Salton Sea reroute; his NTAD export (UP Yuma subdivision,
  21 pieces, about -116.13 to -115.51) is in the private repo, traces/msrails/SP_Salton_Sea_NTAD.txt (tab-separated, WKT). Use it in place of the KMZ line there when the Sunset Route comes in.
- [ ] Western Pacific (V305, V306): Salt Lake City (Rio Grande depot) is Claude's approximate point; Winnemucca, Wells, Stockton and the rest by town points or printed mileage.
  No. 40's "b" flag stops (Hayward, Pleasanton, Livermore) and the Portola - Reno branch (freight only) not entered.
- [ ] Oakland (Brendan, 3 Dec 2026), for later builds: Oakland Pier becomes a joint rail - ferry station when the SP ferry to San Francisco comes in. SP Oakland station
  (First and Broadway? no service on the map yet): 37 47 42.59 N, 122 16 34.10 W. AT&SF Oakland station: 37 49 48.96 N, 122 16 48.94 W (may have been shared with the Key System).
- [ ] SP directional running (V303, V304): the eastbound stops at WP depots (Golconda, Battle Mountain, Beowawe, Palisade, Carlin, Elko, Halleck, Deeth) are the nearest point of
  the WP track to the SP station, not the depots themselves. Battle Mountain (WP) comes out 7.6 km NE of the SP station: is that where the WP station was? His WP depot points welcome.
- [ ] Harriman line in the Sierra (Brendan, 2 Dec 2026, future, unimportant now): the 1920s second-track relocations other than the Summit Tunnel No. 1 line are missing; eastbound
  trains still share the westbound line outside Donner summit (NTAD has the present line only).
- [ ] Central Pacific trace (Mississippi Rails) is poor in places, e.g. at Wells (Brendan, 2 Dec 2026: he will correct it).
- [ ] C&NW Chicago - Omaha (V295): the UP through trains cross Iowa without stops (only Chicago, Council Bluffs, Omaha printed in the UP tables). The C&NW's own Official Guide tables would add the stops; the Omaha - St. Paul - Minneapolis section (Nos. 21, 23, 1, 13, 111 / 22, 24, 28, 2, 106) waits for the C&NW / Omaha Road track there.
- [x] (DONE: FDDM&S Des Moines V400 / V401; Crandic Cedar Rapids and Iowa City V402, Brendan's traces and points, via Alexander Rapp) Brendan (2 Dec 2026): "I think you still have the Des Moines FDDM terminus and both CRANDIC termini wrong."
- [ ] UP stations for Brendan to check (V291; Salt Lake City, Butte and Wells answered in V297): St. Joseph, Mo.
  (no UP track across the river in the KMZ: a straight estimate from Elwood, Kan., to the town point). (Kansas City Union Station approach: on the Terminal Railway since V473.)
- [ ] UP Table 37 (Idaho Falls - St. Anthony locals): the Menan route is a straight estimate (29 mi, printed 21) and the reading is in doubt; check the image.
- [ ] UP Ogden link (traces/up/up_links.geojson, 1.6 km, drawn solid in V291): Brendan would have drawn it dashed and will fix it (2 Dec 2026). Los Angeles Union Station: his trace, V294.
- [ ] Santa Fe track used by the LA&SL (Daggett - San Bernardino - Riverside): drawn in UP colours for now. A Santa Fe colour is wanted (Brendan, 2 Dec 2026: "we can fix that later"); do it when the Santa Fe comes in or when he asks.
- [x] (BUILT V396 from the 1946 table, Easton - Norristown; open (V398: P&W to 69th St. built; V399: Easton - Allentown on Brendan's track): the colour, Center Square's point) Lehigh Valley Transit, Liberty Bell High Speed Line (Philadelphia (69th St.) - Norristown - Allentown) (Brendan, 30 Nov 2026: "just stashing this for later"): track KML
  by Mike Szilagyi (Google My Maps: https://www.google.com/maps/d/viewer?mid=1FMl_IdHTaDeurhUL6Ps0gBKaIoc; credit him), in the private repo, traces/lvt/. NOT BUILT: wants a
  1948 timetable (Official Guide page) and a go-ahead. Timetable received (Brendan, 30 Nov 2026: "don't build yet, but this might be the best we got"): LVT Philadelphia Division,
  issued December 15, 1946 (private repo scans/lvt_1946/; photographs from an eBay listing, https://www.ebay.com/itm/185746395804): 69th St. (Philadelphia) - Norristown - Allentown - Bethlehem - Easton, 62 trips each way (Local / Limited, daily, ex Sat.
  Sun. & Holidays, Sat. Sun. & Holidays; some bus-substituted runs "see note"; P&W connections 69th St. - Norristown, d = Sat. Sun. Hol. only). Needs track for the P&W
  (69th St. - Norristown, the Chestnut Hill branch?) and Allentown - Bethlehem - Easton, which the KML may lack.
  Also (Brendan, 30 Nov 2026: easier to read): LVT timetable effective July 14, 1950 (private repo scans/lvt_1950/; eBay listing https://www.ebay.com/itm/298538355540):
  Norristown (P&W Lines) - Lansdale - Allentown (8th & Hamilton) only, weekdays (Mon. - Fri. and Saturday marks) and Sundays & holidays; P&W connections to 69th St.
  "frequent" (not timed); no Bethlehem / Easton. Choice to make at build: the 1946 table (closer to 1948, through to 69th St. and Easton) or the 1950 (clearer, summer).
  Also received 8 Dec 2026 (Brendan: "don't build yet, saving this for later"): (1) a third timetable, LVT Philadelphia Division, Easton - Bethlehem - Allentown - Norristown - 69th St.,
  ISSUED DECEMBER 1, 1945 (form 33-A; "Liberty Bell Route", in connection with the P&W; private repo scans/lvt_1945/; photographs from an eBay listing, https://www.ebay.com/itm/274826439956): southbound trips 1 - 62 (Local / Limited;
  Daily, Daily ex Sat Sun & Holiday, Sat Sun & Holiday; Easton - Allentown street-car sections; some trips "Bus, see note"; P&W Norristown - 69th St. times with d = Sat., Sun. and holidays only,
  x daily except Saturdays, s Sundays and holidays); the northbound side is only partly in the photographs (a cover-side strip, trips 26 - 31 and 57 - 62). (2) A track KMZ,
  Liberty_Bell_High_Speed_Line.kmz (private repo traces/lvt/; source: Mike Szilagyi's Google My Map "Liberty Bell High Speed Line", the same map as the KML already on file, https://www.google.com/maps/d/viewer?mid=1FMl_IdHTaDeurhUL6Ps0gBKaIoc; credit him): the Liberty Bell High Speed Line, Allentown - Norristown (40.7 mi), the Allentown
  street trackage (0.9 mi), the Aineyville viaduct, and 50-odd point placemarks (stations: Summit Lawn, Quakertown, Perkasie, Sellersville, Telford, Hatfield, Lansdale ...; car barns, bridges).



- [ ] Cotton Belt (St. Louis Southwestern; built V412 from Official Guide pages 906 - 907; SP subsidiary, drawn as SP, labelled Cotton Belt). Brendan's answers of 15 Dec 2026,
  Done V413: Table 5 (Nos. 159 / 160 and the New Madrid mixed), Rivervale, Texarkana and Shreveport Union Stations, Memphis and Dallas access, the MacArthur Bridge.
  - Still to confirm: Lufkin, Corsicana, Athens (Cotton Belt stations kept apart from the SP / T&NO ones), Pine Bluff Shops, Hornersville. Missouri Pacific colour #3A78C2
    (Claude's pick). Rock Island red (#A31F34) now close to the SP's. Dallas Union Terminal access drawn as Cotton Belt track (own sp): or Union Terminal (joint)?
    Lewisville - Texarkana Union Station traces 27.8 mi against 30.0 printed. St. Louis: Union Station - MacArthur Bridge - Alton & Southern yard 4.3 mi of TRRA track,
    then 0.5 mi dashed to Valley Junction (no track on file between the A&S yard end and the Missouri Pacific): 4.8 mi in all, 4.3 printed.
- [ ] SP of Mexico and the Nacozari Railroad (built V413): the 1960 FC del Pacifico points place 32 of the 1948 stations, the MexList buildings 8; Morada by its printed mileage (the 1960 point,
  km 1372, sits 29 mi from Acaponeta and 12.4 from Ruiz against 31 and 11 printed); Mazatlan, Guaymas and Magdalena, Jal. as before (no 1960 point by those names); Corral, La Dura, Del Rio,
  Eldorado and Guadalajara by hand. Nacozari Railroad: the 1951 points (Kilometro 47 left out), miles scaled to the printed 78, intermediate times Claude's estimate; the motor
  buses left out. NdeM green #006847 (dark #5CC79A: Claude's pick). Nogales, Ariz. (SP) and Nogales, Son. (the 1960 point) are 30 m apart: two stations, as asked.
- [ ] Potomac Edison (Hagerstown & Frederick; built V414, Frederick - Thurmont): name and colour queued under Fixes queued; Frederick - Montevue traces 2.9 mi against 2.3 printed
  (the Frederick terminal point, or Montevue's); Frederick and Thurmont stand alone until the PRR / B&O and the Western Maryland come in. The Hagerstown lines are not in the Guide table.
- [ ] Illinois Central (built V415, 14 tables, pages 653 - 662): open: (1) Tables 4 / 10 print East St. Louis (R.D.) for the St. Louis - Carbondale trains, which run by the MacArthur
  Bridge (Brendan): the stop placed by its mileage on that route; was it a stop at all? (2) Page 661 not on file: Table 43a's Nos. 13 / 14 (Leland - Greenville) run on from another Y&MV
  table; Table 62 points to Table 56 (more Jackson - Gulfport trains); Table 40's Natchez service. (3) Dashed: Birmingham terminal (2.1 km between the Jasper line and the terminal
  tracks). (4) L&M colour #5D6B85 is Claude's pick. (5) Gulf Coast Lines Nos. 34 / 35 / 37 / 38 over the IC built V461 (ict040gcl): extend to Houston when the Gulf Coast Lines come in. (6) Readings to check:
  No. 26 Kinmundy 8.12 - Farina 8.35 and Watson 9.04 - Effingham 9.53 as printed; Table 28 mile 208.9 entered as Kentucky Dam.
- [ ] Prescott & Ogdensburg Ferry (built V410 from Brendan's summary of an Ogdensburg Journal column, 14 Aug 1948, on the company's centenary; the page itself not read here; daylight time since V411): the Ogdensburg departures
  (estimated on the :00 / :30, the boat turning round); Prescott half-hourly to 11.15 p.m. then 12.30 a.m. (is there an 11.45?).
- [ ] National Railroad of Honduras (built V409): station points wanted for La Laguna, Chameleconcito, Baracoa Empalme, Rio Blanquito, Rio Bijao, Choloma, Rio Blanco,
  Chamelecon, Buffalo, Villanueva, Pimienta Puente (Claude's approximate or evenly spaced); is "Pimienta Puente" one station?; the a / b trains' outbound times and the reading
  that they lie over at San Pedro and run on at 4.30 a.m. are Claude's. The Tela Railroad and Standard Fruit lines (Tela, La Ceiba) are in the same export, not built.
- [ ] Detroit & Mackinac (built V408): No. 42's days (no sign printed; entered daily except Sunday like No. 41); Rogers City station point (the Mississippi Rails trace ends 13.5 mi from
  Posen against 14.8 printed: a trace to the depot wanted); Alpena and the other intermediate stations by printed mileage (points welcome); colour #C0472B is Claude's pick.
- [ ] NYC Bay City (seen 14 Dec 2026 building the D&M): one station (NYC_BAY_CITY_MICH) drawn at two places: Tables 28 and the D&M at the Munger piece end (-83.8877, 43.6048, where
  Brendan's D&M connection ends), Table 42 (Detroit - Mackinaw City) about 3 km south-west on the Owosso - Gaylord line (-83.908, 43.580). Where was the 1948 station, and how did
  the Mackinaw City trains reach it?

- [ ] Atlanta & St. Andrews Bay and Central of Georgia (built V418): (1) Dothan: the C. of Ga. line passes about 0.8 km from the A&StAB station (Brendan's trace end); the
  link between is dashed: where did the C. of Ga. trains reach the A&StAB station (the table: "Dothan (A. & St. A. B. Sta.)"; printed "(Q.T.)", read as C.T.)? (2) Atlanta:
  East Point - Terminal Station dashed (8.5 km; a trace wanted) and Terminal Station at Claude's point (-84.3946, 33.7495). (3) Albany and Macon at the track nearest the
  town points (Union Station / Terminal Station points welcome). (4) Youngstown by printed mileage (town point 4 km off the line). (5) Colours: A&StAB #12586E, C. of Ga.
  #6B2FA0, Claude's picks. (6) Fla. and Ga. join Ky. / Ala. / Miss. in the state-tag item below. (7) C. of Ga. stops between Dothan and Atlanta: only the through-car table so far. (8) Macon - Atlanta trains (separate since V419) unnumbered: their C. of Ga. numbers wanted.

- [ ] Lake Superior & Ishpeming (built V439): (1) West Yard: No. 11 runs on to West Yard 9.08 a.m., No. 10 starts there 5.05 a.m., and the Big Bay No. 12 passes it 12.37 p.m.
  (Tue., Thu., Sat.): not drawn, no LS&I Marquette - West Yard track on file; does the Big Bay train run by West Yard? (2) Marquette (LS&I) station point: at the trace end where
  the Lawson and Big Bay lines meet (Claude, approximate), kept apart from the DSS&A's Marquette (the table: connection with the DSS&A): the LS&I depot? (3) Lawson at the wye
  (approximate); intermediate stations by printed mileage. (4) Colour #7A5C1E (iron-ore brown) is Claude's pick.

- [ ] Duluth, Missabe & Iron Range (built V440): (1) Hibbing: done (GN track from gn_mw.geojson into the 1948 station). (2) Station points by Mississippi Rails piece ends (Claude, approximate): Two Harbors, Tower, Tower Junction, Allen Junction,
  Alborn, Coleraine, Eveleth, Winton; Virginia on the DM&IR track nearest the DW&P station (kept apart from it: one station?). (3) Tower - Winton 26.0 mi traced against 22
  printed (forced). (4) Readings: No. 6 Winton 1.23 - Ely 2.00 p.m.; No. 14 Rainy Junction f1.09 - Largo 1.30 p.m. (6 mph). (5) Through cars: Coleraine (Nos. 3 / 4) and Virginia
  (Nos. 11 / 14) cars run with Nos. 1 / 2: drawn as separate trains, the links in the notes.
- [ ] New York short lines (built V441): N&StL No. 8 Norfolk 12.10 - Norwood 2.30 p.m. (4 mi in 2 h 20 min) as printed; station points at trace ends or by mileage (Gloversville,
  Broadalbin, Waddington, Conifer: Claude's); FJ&G time zone (Eastern) not printed. Colours (FJ&G teal, Grasse River green, N&StL plum) are Claude's picks.
- [ ] Through trains joined by number with a wait at the join station (Brendan, 20 Dec 2026, LS&I No. 11): the train vanishes between the first piece's arrival and the
  next piece's departure unless the second piece carries the arrival time at its first station (done for LS&I No. 11; V443 makes the page show such a wait). Others to
  check: DM&IR No. 12 / No. 11 at Iron Junction (10.21 / 10.46 a.m.), and joins elsewhere (real_ends) where the pieces' times leave a gap.
## New Haven (V454 - V456; the train tables are done)
- [ ] Massachusetts Steamship Lines (V457, msl_build): the eleven summer sailings printed in Table 38, on the days their trains run. Wanted: the line's summer 1948 timetable (other days and sailings, the New Bedford leg, which ship ran what) and better landing points.
- [ ] Missing suburban trains? (Brendan, 21 Dec 2026.) Checked: the Fairmount (Midland) line lost its passenger trains in 1944; the weekday trains in and out of each branch terminal nearly balance, so no large gap shows. Compare with, when Brendan has them: the New Haven's April 1949 folder (North Easton, Dedham, Fall River, New Bedford, Providence - Worcester) and the Boston & Albany 1948 timetable, both on Wikimedia Commons (category "Timetables uploaded by User:Pi.1415926535"; not reachable from here), and the New Haven's "Suburban Trains" folder of April 28, 1948.
- [ ] Oddities in the print, Brendan to confirm:
  - No. 72 (12.20 p.m.) is headed 721 and starred daily in Table 10, but Sundays only in Table 9: run on Sundays. Table 11's column 97 (Stamford 11.39 p.m.) has No. 389's times: entered as 389.
  - Table 16's first morning train from Waterbury: 6.07 at Beacon Falls, 6.09 at Seymour (3.5 miles): Beacon Falls entered as 6.02, estimated. Table 4's ':' sign has no explanation: plain times.
  - No. 721: Kingston 9.37 and Cordage 9.42 entered ten minutes later (estimated). No. 780: Monument Beach 10.35 entered as 10.25 (estimated).
  - The evening Brockton - Boston train is 744 in Table 37, 774 in Table 41: 774. The sign for "not Saturdays in summer" is at No. 760 in Table 40, No. 762 in Table 41: No. 760.
  - Table 38's triple numbers (as 110-831-833): taken as New York - Taunton, Taunton - Hyannis, Buzzards Bay - Woods Hole.
- [x] Broad Street Station, Philadelphia: on Brendan's Pennsylvania KMZ (V476).
- When the Pennsylvania comes in: hand its part of Table 4's trains over (handoffs.py), as with the Montrealer.
- Table numbers 3 and 8 do not exist (Brendan); 5 and 6 not seen.
- In the feed, the Montrealer / Washingtonian also run as the New Haven's Nos. 168 / 169 between New York and Springfield (one train on the page).


## New York, Ontario & Western (V465)
- The violet is Claude's pick (the O&W's own maroon is too near the C.P.'s and the L.V.'s reds). Small stations at the O&W Railway Historical Society's mileposts, scaled along the trace (points welcome).
- Nos. 11 and 37 (and 12, 6) also stopped on signal between Little Ferry and West Point for O&W passengers: no times printed, in the notes only. Rock Tavern, Meadow Brook etc. "z" stops (New York passengers only) are drawn as stops.

## The Pennsylvania (started 22 Dec 2026; "we is doing the big'un")
- Track: traces/prr/prr.geojson (tools/prr_import.py from Brendan's Mississippi Rails KMZ with his edits, private repo traces/prr/): 1,226 pieces, 11,680 miles, each with its company (folder) and owner; 88 lines gone before 1948 left out (run the importer with -v for the list). Brendan's own three traces are in it: Suburban Station, the Pittsburgh - New York Subway (Philadelphia), the Washington through tracks. traces/prr/prr_links.geojson: joins at Harrisburg, Arsenal Bridge, Dayton and Indianapolis Union Stations, Richmond, Adams, South Chicago, Olean, Loudonville, and into Chicago Union Station.
- Checked by routing: New York - Philadelphia - Harrisburg - Pittsburgh - Chicago; Pittsburgh - Columbus - Indianapolis - St. Louis; Columbus - Cincinnati; Columbus - Richmond - Logansport - Chicago; Indianapolis - Louisville; Pittsburgh - Cleveland, Erie, Buffalo; Harrisburg - Buffalo, Erie, Elmira, Baltimore, Hagerstown; Philadelphia - Washington; Delmarva to Norfolk (Cape Charles); Fort Wayne - Mackinaw City; Atlantic City; Montauk: all within a few miles of the known mileages.
- Known gaps: Elmira - Rochester (Canandaigua) breaks north of Elmira (Erie trackage rights); Toledo - Detroit 270 m at Toledo and 510 m at Delray; Columbus - Toledo reaches Toledo 570 m short; Camden terminal about 1 km from the trace; Louisville (Ohio River bridge to Union Station); the East St. Louis - St. Louis approach (Terminal Railroad).
- [x] BUILT: V477 (P.R.R., P.-R.S.L., Camden ferry), V478 (Long Island, Princeton shuttle, 585 / 586). V479 (the Maine trains, page 284). Corrected V480. Answered (Brendan, 23 Dec 2026): the Panhandle's way into Chicago is right; the Winslow Junction link is approximately accurate, keep; Buffalo Central Terminal: he has no better answer, so the join to the N.Y.C. where the two cross stays (Claude's estimate). Left: the steamer Cape Charles - Norfolk and the Virginia Ferry (landing points wanted); V482: the Huntingdon & Broad Top Mountain, East Liberty. Wanted: track Norwood - Winton Place (B.&O.), the last mile into Louisville; pages 289 - 291.
- [x] Official Guide pages 270 - 356 (350 without the Pennsylvania-Reading Seashore Lines; Brendan, 22 Dec 2026), arriving in order; equipment and through-train pages 278 - 282 skipped. Scans: private repo scans/og1948_prr/.
  - Transcribed in timetables_prr/src/ (one text file a page or two; format and checks: tools/prr_check.py): pages 270 - 277 (Tables 1 - 9, 11, 13, 14, 15; 2,214 times, 287 train-stations printed in two tables, none in conflict). Tables 1 - 9 are condensed: use them for the runs and names, and take the stops from the detailed tables. The section is COMPLETE to page 356 (22 Dec 2026). NEXT: build, New York - Pittsburgh first.
  - Page 284: The East Wind (192 / 193), Bar Harbor Express (184 / 185) and Down Easter (122 / 123), transcribed (p284_maine_trains.txt), all running in the target week. The Maine Central parts are on the map; to build: New York (Penna. Station) - Providence - Worcester (New Haven), Worcester - Lowell - Exeter - Dover - Portland (B.&M.), joined to the M.C. trains, and the Down Easter's Plymouth section; the Philadelphia / Washington ends with the New York - Washington tables.
  - Pages 286 - 288, 292: Tables 17, 17a, 18 (through trains by Hell Gate), 19 (New York - Washington, all stops), 20 (express service, New York - Richmond), 21 (New York - Philadelphia, no numbers), transcribed and checked; no conflicts between 19 and 20. The Hudson & Manhattan rows are left out (a railway of its own). 168 / 169 carry cars to and from Hyannis (17a).
  - Pages 293 - 296 (Table 22, New York - Philadelphia with numbers and all stops; written by tools/prr_t22.py), 297 (23 Philadelphia - Trenton locals, 24 Belvidere Branch), 298 - 299 (26 New York locals), 300 - 301 (32 Toms River / Barnegat Pier, 33 Camden - Burlington - Trenton, 34 Jamesburg; 37 freight only), 302 (38 Bay Head), 303 - 304 (39 Trenton - Long Branch; 46 - 48 are connections with the P.-R.S.L.), 305 (69 Chestnut Hill, 71 White Marsh, 72 Pope's Creek; 70 ended May 1, 72a freight), and the Princeton shuttle (p293_296_princeton.csv): transcribed, 8,913 times, no unexplained conflict.
    - For the build: South Amboy, Table 26 has the arrival and Table 38 the leaving time, 5 or 10 minutes apart (electric to steam engine). Trains in Table 22 and 23 take 23's stops; those in 22 and 13 are different times at Philadelphia by the reversal at Broad Street. Tables 32 and 39 are "effective to June 26" (no July schedule in this Guide). Trains to Market Street Wharf cross the Delaware by the P.R.R.'s ferry from Camden.
  - Pages 306 - 307 (Table 73, Philadelphia - Baltimore - Washington, every stop; 74 and 74a freight only): transcribed, every shared time the same as Table 19.
  - Pages 308 - 321 transcribed (22 Dec 2026): 75 Wilmington locals, 76 Baltimore - Washington, 77 West Chester, 78 - 85 Delmarva with its branches, 90 Baltimore - Harrisburg, 93 Philadelphia - Harrisburg, 94 Paoli locals, 95 Norristown, 100 Hagerstown and Winchester, 102 York and Frederick, 103 Harrisburg - Altoona, 107 Bedford, 108 Wilkes-Barre, 109 and 111 Bellefonte. Freight only, nothing to draw: 86, 92, 96a, 97, 98, 99, 101a, 105, 106, 110, 113, 114.
    - For the build: the P.R.R.'s own steamer Cape Charles - Old Point Comfort - Norfolk, and the Virginia Ferry Corporation Cape Charles - Little Creek (Table 79): times in the head of p311_312_delmarva.txt; landing points wanted. The Huntingdon & Broad Top Mountain carries the Bedford trains Huntingdon - Mt. Dallas. 645 / 638 go through to the Norfolk & Western at Hagerstown.
    - No. 550 York 6.22 a.m. - Hellam 6.26 (7 miles): printed so twice; 6.12 more likely (Claude).
  - Page 322 (115 Pittsburgh - Brownsville, 116 Pittsburgh - North Trafford; 117 - 122 freight only): transcribed.
    - [x] The Monongahela Railway: BUILT V496 (shortlines_build, mga); No. 806 through from Pittsburgh, 833 on as the Pennsylvania's 815. The Pennsylvania's Brownsville station moved over the river to the P. & L. E. / Monongahela one (its 1.5 miles from West Brownsville Junction fit only there).
    - [ ] The Monongahela, Ligonier Valley and Unity Railways (V496): most Monongahela flag stops have no printed time (estimated); McLaughlin and New Texas placed at thirds of the way; stations by printed miles, points welcome. Colours (copper, violet, rose) approved (Brendan, 23 Dec 2026).
  - Pages 323 - 328: 133 Altoona - Pittsburgh (357 times shared with Table 13 compared by tools/prr_cross.py: all agree but No. 71 at Harrisburg, 9.04 / 9.05), 135 Pittsburgh - Oil City, 141 Pittsburgh - Apollo, 151 Harrisburg - Williamsport - Erie, 155 Williamsport - Elmira - Canandaigua: transcribed. Emporium - Buffalo and Corry - Oil City: Tables 157 and 160, page 330.
  - Page 330 (157 Buffalo - Emporium, 160 Oil City - Corry - Buffalo): transcribed.
  - Pages 331 - 341 (Tables 170 - 208: Pittsburgh - Chicago, Columbus, St. Louis, Cincinnati, Cleveland, Akron, Detroit, Wheeling, Mackinaw City, Muskegon, Decatur, Louisville): transcribed. Freight only, nothing to draw: 171, 175 (Waynesburg), 175a, 180a, 197, 198 (Muskegon - Milwaukee car ferry), 202, 203, 204, 208.
    - For the build: 34 and 45 by Youngstown and Niles; 203 / 204 Richmond - Marion (route to check); The Northern Arrow's Harbor Springs and Traverse City sections; 213 leaves Columbus 6.40 (two tables) or 6.49 (Table 173): 6.40 used.
  - Pages 343 - 350, the Long Island Rail Road (342 is its map): every table, 243 - 254, in timetables_lirr/src/ (written by tools/prr_gen/li.py and l243 - l254.py; check with `python3 tools/prr_check.py timetables_lirr/src/*.txt`): 9,065 times. PRINTED IN DAYLIGHT TIME: take an hour off. Monday July 5 has the weekday service ("holidays" are only February 23 and May 31).
    - For the build: each column is in three parts (New York - Jamaica, Brooklyn - Jamaica, the line beyond); which of the two feeders is the through train is not printed, and the same New York or Brooklyn train feeds several branches, so the feeders must be drawn once each.
    - Leaving times only: Port Washington (247), West Hempstead (247a), Rockaway Park (249, "about 50 minutes"), and the "additional trains" of every table (listed in the file heads): running times to be estimated from the trains printed in full. [ ] A Long Island public timetable of summer 1948 would replace the estimates.
    - [x] No. 710 (Bay Head - Exchange Place): the New York & Long Branch's pages (V488) put it among the trains that do not run on holidays: off on Monday 5 July, with 707, 730, 731, 734, 735, 739 and 712.
    - [x] The Lower Montauk line and Long Island City (Brendan, 23 Dec 2026): BUILT in V486 from the public folder LI-8 (July 19, 1948; trainsarefun.com): 16 trains on weekdays, 3 of them by the Lower Montauk. No numbers are printed. [ ] They probably run through beyond Jamaica (steam trains of the Montauk, Oyster Bay and Port Jefferson branches); the folder does not say which: the branch folders of summer 1948 would.
    - [ ] Seen very close, a gap of about 60 m in the drawn line where the main line from Hunterspoint Avenue meets the Lower Montauk at Long Island City (the thinning of near-parallel track; trains run through it).
    - [x] The Far Rockaway Branch from the same folder in place of Tables 252 / 253 (January 12, 1948): every train numbered, Sundays too, with the part that runs through at Jamaica (tools/lirr_lines.py THRU). [ ] The other folders of summer 1948 (LI-9 Brooklyn - Jamaica, Rockaway Park, Port Washington, Long Beach, Hempstead, Babylon ...) would replace the estimates in the same way.
  - Page 351, Pennsylvania-Reading Seashore Lines (Philadelphia - Atlantic City): timetables_prsl/src/, 210 times. No train numbers on the page; the 1000s from the Pennsylvania's Tables 47 / 48.
    - Page 352 (Table 2, outward, every stop and the numbers): transcribed; all 97 times shared with page 351 the same. "In effect April 25 to June 26": no July schedule in this Guide.
    - Page 353 (Table 2 inward, to June 26 like 352; p353_table2_inward.txt). Page 351's inward trains now have their numbers. By Clementon: 602, 604, 606, 102, 108 (times between Hammonton and Broadway in Table 4). 304 and 314 come on at Haddonfield from other branches.
    - Page 354 (Table 3, Ocean City / Wildwood / Cape May, to June 26; trains divide at Tuckahoe and Wildwood Junction: Wildwood part = the train, the others parts), 355 (Tables 4 - 8), 356 (Tables 9, 10). All P.-R.S.L. files: 2,531 times, 0 flagged; the 29 differences are the parts leaving Tuckahoe / Wildwood Junction 3 - 5 minutes later. 602: Mon. - Fri. (Table 2) against except Sunday (Table 4). At the build: divide / join as next / prev, not as doubled trains; 304 and 242 are one train Ocean City - Tuckahoe.
    - COLOUR (Brendan, 22 Dec 2026): the Reading is to be a green railway (livery green and yellow); the P.-R.S.L. takes a colour between the Pennsylvania's red and the Reading's green.
    - Track: the Reading side (the former Atlantic City Railroad, 24 pieces) from Brendan's Reading KMZ: traces/prsl/prsl.geojson (tools/prsl_import.py); his Winslow Junction connection (estimated): traces/prsl/prsl_links.geojson; the Pennsylvania side is in traces/prr/prr.geojson, own prsl. Routed: Atlantic City, Ocean City, Wildwood, Cape May, Millville, Bridgeton, Salem.
    - Track for Tables 4 - 10 checked by routing (within about a mile of the printed miles on the branches). Two joins to make at the build: the Millville line and the Tuckahoe - Cape May line cross at Woodbine Junction (-74.7955, 39.2301; 16 m apart; 301 / 308 turn there: Woodbine - Cape May Court House 11.7 mi traced, 13.7 printed in Table 8, but Table 3's own miles give about 11.7); and the Clementon line at South Camden, by the piece "South Camden abandoned", which meets the Camden - Woodbury line at (-75.1174, 39.9170).
    - [ ] Wanted: Camden, the last mile from (-75.1128, 39.9415), where the Atlantic City line's trace ends, by Broadway to the Federal Street ferry terminal (also for the Toms River and Burlington trains). The Reading KMZ also has the whole Reading system (1,412 miles) for later.
  - Table 16 (page 283, Hell Gate Bridge Route) is the New Haven's Table 4, already on the map (nh_t004*): compared, the same at Philadelphia and Washington.
  - The South Wind (Nos. 308 / 309): dates in p275_table11.txt (southward July 7, 10; northward on the Pennsylvania July 6, 9). The Northern Arrow (519 / 520) runs from June 22 / 23: in the target week.
- RULE (Brendan, 22 Dec 2026): Northeast Corridor trains that go on to other railways carry that railway's colour (STATE).
- To do at the build: electrified stretches in electrified.py (New York - Washington, Philadelphia - Harrisburg, Broad Street and Suburban Station, Paoli, Chestnut Hill, West Chester, Norristown ...), suburban trains there as motor trains; hand over New Haven Table 4's trains, the Lehigh Valley's New York - Newark, DL&W 585 / 586, prr_t013.

## The Reading (V484, rdg_build)
- [x] Pages 357 - 371 (Tables 1 - 21), every train in timetables_rdg/src; track from Brendan's KMZ, with the Reading Terminal tracks from its sidings folder; the B. & O. into 24th and Chestnut Streets on Brendan's trace.
- [x] With the Central R.R. of New Jersey: built V488 (cnj_build), the New York - Harrisburg and Philadelphia - Scranton trains joined, the Liberty Street ferry (cnj_ferry_build).
- [ ] With the Baltimore & Ohio: Philadelphia (24th and Chestnut) - Washington; Brendan's trace goes on to Eastwick. 24th and Chestnut and most other station points are Claude's (points welcome).
- [x] 301 / 306 (the Philadelphia - Syracuse sleeper and Scranton coach) run Bethlehem - Allentown - Mauch Chunk - Scranton over the Jersey Central (its Table 1; V488).
- The Pottstown - Barto mixed trains (Table 20) run Mondays only and not on holidays: Monday July 5 is one, so they do not run in the week.
- Estimated (Claude): the trains of Tables 2, 3, 4 and 6 printed with leaving times only (one specimen train each way gives the running times); 5.40 p.m. from Norristown read as an express. 193's stop at Richland read as Sundays and holidays (sign unclear).
- 97 and 95 are one train from Port Clinton to Pottsville (the same times). 91 and 12 go through to Williamsport, their Pottsville cars apart.
- The Lykens trains reverse at Williams Valley Junction, the Trenton - Bound Brook trains at West Trenton (as the track lies).

## The Jersey Central and the New York & Long Branch (V488, cnj_build)
- [x] Pages 375 - 386: Tables 1 - 4, 6 - 8, 13, 14 in timetables_cnj/src (written by tools/cnj_gen/); the Long Branch's own pages compared: the Jersey Central's trains the same, the Pennsylvania's as its Table 38.
- [ ] Not on file: Tables 5, 9, 10 (Nesquehoning), 11, 12: do any of them print a passenger train?
- [ ] Points welcome: Newark (Broad, Ferry and East Ferry Streets, Airport), Kearny (3.3 miles from Broad Street, by the Western Electric works), Chrome, Allentown, Bethlehem, Wilkes-Barre, Scranton, the Liberty Street slip; other small stations by printed miles.
- [ ] Bethlehem: the Philadelphia - Scranton trains cross the Lehigh from the Reading's station to the Jersey Central on a short dashed estimate (330 m): where was the connection?
- The long way over the mountain, White Haven - Ashley, by the Back Track (30.0 miles, 30.2 printed), not the Ashley Planes.
- Estimated (Claude): the unnumbered Sunday trains New York 7.15 a.m. and 1.30 p.m. - Cranford, the holiday 5.31 a.m. from Raritan, and the Newark - Kearny shuttles, printed with end times only. The Reading's 633 also stops at Westfield 11.43 and Dunellen 11.57 p.m. (not entered).
- The Reading's Trenton locals 654, 656, 666, 655, 1659, 671 end at Bound Brook: their New York times are the Jersey Central's 418, 192, 434, 407, 251 and 417, a change of trains.
- The New York & Long Branch, Perth Amboy - Bay Head Junction, in the joint colour (Claude's pick; owned half and half).

## Wabash and Ann Arbor (V471)
- [x] The "Fht." / "Freight" columns: left out (Brendan, 22 Dec 2026): freight trains are drawn only where a sign or note shows at least minimal passenger carriage (in the caboose, say).
- [x] Fort Wayne - Chicago on the Pennsylvania's own track (V476).
- [ ] Wanted: ships' names and landing points for the Ann Arbor ferries (approximate). (Table 24, Sidney - Champaign, is freight only: left out; Brendan, 22 Dec 2026.)
- When the Burlington comes in: Birmingham - Hannibal Bridge is two parallel tracks, one the Wabash's (drawn) and one the Burlington's (traces/wab/brendan_hannibal_bridge.geojson); it shares the Winona Bridge line and Winona station with the GB&W; and its trains and others use the Kansas City Terminal (traces/kct/kct.geojson, three pieces; the south side line not used yet).
- [x] Kansas City, Kan. (U.P. Table 6): stays, two miles out on the Kansas City Terminal (Brendan, 22 Dec 2026).
- Table 13: the Pennsylvania part (Fort Wayne - Chicago Union Station) is line prr_t013 (V472), from wab_t013prr.csv: when the Pennsylvania is built, move it to that step and its track. The B&OCT trace (traces/wab/brendan_boct_eastern_approach.geojson) is not used by any 1948 passenger train on file.
- Delmar station in St. Louis is the Wabash's alone (Brendan). Separate stations assumed where other railways cross (Litchfield, Gibson City, Adrian, Ann Arbor, Owosso, Ashley ...); shared: Forrest, Milan, Durand.
- Parallel railways (parallel.py, V472): left hidden as too close to call from two traces: CP / CN near Battleford (-106.63, 53.37), Lakehead and Toronto, B&M / MEC near Whitefield, Milwaukee / BA&P at Butte; and the WP / SP paired track.

## REMINDED of 22 Dec 2026 (asked after V470, given with V471)
- [x] TP&W bridge Hamilton - Keokuk and the Keokuk station: from the Wabash KMZ (V471).
- [x] GB&W: track from the bridge into Winona and its station: Brendan's trace, joint with the C.B.&Q. (V473).
- [x] GB&W Green Bay station: Brendan's trace (V474).
- [ ] Were these shared stations (TP&W): Gilman (IC), Sheldon (NYC)? The GB&W had its own depots but for Winona (C.B.&Q.) and Merrillan (C.&N.W., at the crossing), as Brendan hears (22 Dec 2026).

## Toledo, Peoria & Western; Green Bay & Western (V470)
- Peoria Yard is placed by mileage.
- The TP&W table is dated September 1942 ("passenger service connections uncertain"): entered because the May 1948 Guide still prints it. The colours are Claude's picks.
- Separate stations assumed where other railways cross: Gilman (IC), Sheldon (NYC), Wisconsin Rapids, Black Creek, Amherst Junction. Shared: Peoria Union Station, Winona, Merrillan.

## Delaware, Lackawanna & Western (V466)
- Suburban tables (V467): additional trains estimated from the locals; two that leave Hoboken at the same minute run one on the other (4.15, 5.15 p.m.). Printed oddities are listed at the head of tools/dlw_sub_gen.py (No. 651 Brick Church 7.59 read 7.49; No. 685 Short Hills - Chatham estimated; No. 504 East Orange left out).
- Table 6 prints an unnumbered 6.07 a.m. from Netcong to Dover that Table 3 does not have: entered, Dover time estimated.
- Only the ferries printed with trains are drawn; The Sussex Branch joins the old Waterloo line at a sharp corner in the trace.
- Nos. 585 / 586 run only over the DL&W part (Delaware - East Stroudsburg) until the Pennsylvania's Philadelphia line is in.
- Entered other than printed: No. 15 at B. & O. Junction 10.59 read as 10.50 (between 10.35 and 10.55). Nos. 1301 / 1306: Scranton times estimated. The Table 12 bus is left out. The D&H and DL&W stations at Binghamton and Scranton are separate (Brendan, 22 Dec 2026).
- The colour is Claude's pick. Small stations are placed by printed miles (points welcome).

## Narragansett Pier and Suncook Valley (V458)
- Colours (sea blue, purple) are Claude's picks; the small stations stand by printed mileage, the ends at the trace ends (points welcome).
- [ ] Suncook Valley, Concord - Suncook: drawn as Boston & Maine track; Wikipedia has the Suncook Valley leasing it from 1936. Brendan to say if it should be the Suncook Valley's colour.

## New York, Susquehanna & Western (V450)
- The Erie's green (#2a7f62) and the Susquehanna's amber are Claude's picks. The Chambers Street slip's point is approximate (Claude). The Erie trace on file runs Rutherford Jct. - Pavonia (traces/erie/), ready for the Erie's own trains.
- [ ] No. 934 (Sundays; holidays): the additional table prints Paterson City 9.00 between Riverside 8.58 and Paterson (Broadway) 9.03, too quick for a run in and out. Read as No. 934 direct, with a separate car from Paterson City joining it at Broadway (unnumbered on Sunday; No. 844 on Monday 5 July, whose times from Broadway are the same as No. 934's). Brendan to confirm.
- Trains calling at Paterson City on their way (Nos. 829, 843, 851, 931, 957; 834, 914, 924) run in and out of the branch, by Broadway both ways.
- Stops with a sign but no time are left out. The Chambers Street ferries are only the sailings printed with these trains; the Erie's tables will add the rest.

## Speed check: 30 impossible hops (two more from the B. & O., as printed: Washington - Hyattsville 5.0 mi in 3 min, Holliday - Cowden 3.2 mi in 1; Brendan, 21 Dec 2026: on the list; not started)
From tools/check_speeds.py, V449 (straight-line miles between consecutive calls against the minutes between them; re-run for the current list). For each, check the time against the scan
and the two station points. Likely kinds: a misread digit; a misplaced station; a fast train with a rounded time (SP commute, NYC suburban). Start with the ones at 0 minutes or going backwards.
- [ ] Zero or negative minutes: 
  - gnmwt033a Rawson, N. Dak. - Alexander, N. Dak.: 5.0 mi apart (timetable 5.0) in [0] min; trains 287
  - sjlc Wolcott, Vt. - Hardwick, Vt.: 5.8 mi apart (timetable 6.3) in [0] min; trains 74
  - milwmw2 Bowman, N. Dak. - Reeder, N. Dak.: 22.6 mi apart (timetable 23.0) in [0] min; trains 18
  - upmw8a Lillis, Kan. - Sullivan, Kan.: 4.3 mi apart (timetable 5.0) in [0] min; trains M187
  - spsys074 Ledbetter, Tex. - Giddings, Tex.: 5.9 mi apart (timetable 6.0) in [0] min; trains 43
  - nycust009 Syracuse, N.Y. - Lyons, N.Y.: 42.7 mi apart (timetable 45.0) in [-33] min; trains 399
- [ ] The rest: 
  - oncp019 Wickham - Tourvilles: 5.9 mi apart (timetable 5.4) in [4] min; trains M253
  - onmc006 Kalamazoo, Mich. - Galesburg, Mich.: 8.6 mi apart (timetable 8.8) in [5] min; trains 346
  - onmc006 Ypsilanti, Mich. - Wayne, Mich.: 11.7 mi apart (timetable 11.9) in [5] min; trains 346
  - onmc006 Marshall, Mich. - Ceresco, Mich.: 4.9 mi apart (timetable 5.3) in [3] min; trains 341
  - oncn001 Luceville - Mont Joli: 8.2 mi apart (timetable 8.2) in [5] min; trains 32
  - onmc006b St. Thomas (NYC) - Aylmer (NYC): 10.7 mi apart (timetable 10.7) in [5] min; trains 364
  - cssb Dune Acres (Mineral Springs) - Wilson: 4.8 mi apart (timetable 5.0) in [3] min; trains 32, 44
  - urhm Aguada, Cuba - Carreno, Cuba: 15.7 mi apart (timetable 17.0) in [10, 11] min; trains 21, 22
  - milwmw16 Libertyville, Ill. - Rondout (CMSt.P&P): 3.1 mi apart (timetable 4.0) in [1] min; trains 156
  - milwmw27 Indian Springs, Ind. - Blankenship, Ind.: 3.6 mi apart (timetable 4.0) in [2] min; trains 1
  - spsys073 Diboll, Tex. - Burke, Tex.: 9.1 mi apart (timetable 10.0) in [5] min; trains 28
  - spsys073 Logansport, La. - Haslam, Tex.: 3.8 mi apart (timetable 4.0) in [2] min; trains 27
  - spsys074 Brenham, Tex. - Chapel Hill, Tex.: 9.9 mi apart (timetable 11.0) in [5] min; trains 42
  - spsys110a Bayshore, Calif. - Butler Road, Calif.: 3.2 mi apart (timetable 3.4) in [1] min; trains 144, 148
  - spsys110a California Avenue, Calif. - Castro, Calif.: 3.6 mi apart (timetable 3.0) in [2] min; trains 144, 148
  - spsys110b Sunnyvale, Calif. - Castro, Calif.: 3.6 mi apart (timetable 4.0) in [2] min; trains 119
  - spsys110b Castro, Calif. - California Avenue, Calif.: 3.6 mi apart (timetable 3.0) in [1] min; trains 121
  - spsys110b San Carlos, Calif. - Hillsdale, Calif.: 3.5 mi apart (timetable 2.9) in [2] min; trains 165
  - spsys119 Newman, Calif. - Gustine, Calif.: 7.8 mi apart (timetable 7.0) in [5] min; trains 57, 58
  - nycust005 La Porte - Rolling Prairie: 7.6 mi apart (timetable 7.0) in [5] min; trains 608
  - nycust085 Philipse Manor - Scarborough: 3.0 mi apart (timetable 3.0) in [2] min; trains 101
  - bm_t006e Millers Falls, Mass. - Orange, Mass.: 9.6 mi apart (timetable 11.0) in [6] min; trains 54

## Lehigh Valley (V444)
- Interlaken - Romulus - Geneva: 23.4 mi on track, 20.4 printed. Brendan checked Geneva (close); the print is shorter than the straight line Interlaken - Geneva (about 22 mi), so the printed miles look wrong there: keep as printed.
- Flemington Branch (V448): Junction times estimated (7 min); westward No. 29's 5.35 / 5.53 (ex Sun) and eastward No. 4's 5.33 / 5.50 (Tue. - Sat.) read as one run, 5.35 / 5.53 ex Sun; the westward 4.06 sign unclear (z used, Tue. - Sat.).
- Station points by Claude: Newark Penn (PRR_NEWARK_N_J), Flemington Jct., Easton, Mauch Chunk, Wilkes-Barre, Ithaca, East Ithaca, Rochester Jct., Van Etten; Lansing, Etna and Spencer by printed mileage (Brendan's points since: Allentown, Hillside, Slatington, Tunkhannock, Towanda, Rochester Court St.). Small stations without points by mileage (Ithaca - Geneva west shore stops, the Auburn branch, the Cortland branch).
- Forced traces longer than printed: Newark Penn - Hillside 3.9 mi on track by the Hunter connection (printed 2.7; Hillside at Brendan's point, so the print looks short), Romulus - Geneva 11.5 (9.5), Van Etten - Spencer, East Ithaca - Freeville.
- Maple Leaf times New York - Sayre and the Rochester section times: check against the table when Brendan has a moment.

## Baltimore & Ohio and Staten Island Rapid Transit (built V493)
- [x] Tables 1 - 58, all pages sent (timetables_bo/src); Table 52 (freight) and Table 11 (motor coach) not entered; Communipaw - Philadelphia stays rbo_001 (rdg_build).
- [ ] No track on file, drawn dashed: Youngstown - Cleveland by the Erie (Nos. 21, 22; replace when the Erie is built), Watson - New Albany - Louisville (K. & I. bridge), Guyandotte - Huntington - Kenova, West Marietta - Marietta.
- [ ] To ask: trains the tables head "Motor" are drawn as motor trains (23: listed in tools/bo_lines.py MOTOR); the double headings at Washington (109-11, 27-9, 10-510, 26-6 ...) are two trains there, not joined; terminals confirmed by Brendan 23 Dec 2026 (Buffalo DL&W, Columbus, St. Louis, Toledo, Cincinnati union stations, Louisville Central Station at 7th Street).
- [x] V494 (Brendan, 23 Dec 2026): P. & L. E. Station trains no longer back up to Hazelwood; trackage rights McKeesport - New Castle Junction; the Washington and Chicago wyes. [ ] The Washingtonian (21, 22) is drawn on the B. & O. from New Castle Junction nearly to Youngstown, where the table has the P. & L. E. Monroe, Mich. moved to the main line for the N.Y.C. too (the town point stood a mile up a spur): the depot's place wanted.
- [ ] Washington (Brendan, 23 Dec 2026): one joint line from the B. & O. / P.R.R. junction into Union Station (done V494, terminal_track.washington). SOUTH of the station the track is the PENNSYLVANIA's as far as Potomac Yard, and ELECTRIFIED (his ruling, in place of the joint tracks to Virginia Avenue Tower he first gave): draw it so (own prr; add the stretch to electrified.py) when the trains south of Washington come in (R.F.&P., Southern, C.&O.). Track on file: traces/prr/prr.geojson, "Washington Through Tracks" and "Long Bridge to Landover MD".
- [ ] Staten Island: running times (40, 14, 16 minutes) are Claude's estimates, South Beach and Arlington trains simulated; station points Claude's; daylight time.

## Fixes queued (Brendan: "don't fix yet"; ask before the next rebuild whether to include them)
- [ ] RIPE, can wait (Brendan, 23 Dec 2026): the Hudson & Manhattan runs on its own track beside the Pennsylvania as far as Journal Square, and on the Pennsylvania only west of there (V490 joins it at Waldo, too soon). In hm_build: piece C to go on along the NJDOT trace's fifth feature from (-74.0550, 40.7240) past Journal Square to where it meets the Pennsylvania at (-74.0636, 40.7321); P to start there; P0 (Journal Square - Waldo for the 33rd Street trains) on the same own track. Draw both side by side: Grove Street - Waldo the two traces lie within 0 - 3 m, so the H.&M. needs a sideways nudge there ('par', parallel.py), on the south-west side, where it lies (13 - 47 m) from Waldo to Journal Square. West of Journal Square no nudge.
- [ ] RIPE (Brendan, 23 Dec 2026: ready to do, nothing wanted from him): boat mileages. Most boat lines measure distance on the map projection (nrwn_graph.fwd), so their miles are about 10 - 32 % too long in the east (the New York ferries 22 %). Printed times are not affected. Fix: true ground distance, at assembly or in each boat step; check estimated times between ports.
- [ ] With it, interurban mileages (Brendan, 23 Dec 2026): these take their miles from the map, not a timetable: North Shore Line, CA&E, South Shore, Baltimore & Annapolis, Pacific Electric, Key System, Lehigh Valley Transit, N.St.C.&T. (001 and 003; 002 partly), Quebec Ry. L.&P., M.&S.C. suburban, Lulu Island and Marpole - New Westminster, H.&M. Checked: the measuring is right (within 0.5 % of the ground), unlike the boats. To do: go through their sources for printed miles and use those where there are any (rule: as printed).
- [ ] B&M build (Brendan, 18 Dec 2026, in progress). Order (Brendan): missing lines first, then missing trains; missing stations later (a future to-do).
  - Official Guide May 1948 pages 100 - 107 (private repo scans/og1948_bm/): transcribed in timetables_bm/ (tools/bm_gen.py): Tables 6, 7 (weekday and Sunday), 8, 11, 12,
    14, 16, 17, 19, 20, 22, 23, 26, 27, 28, 30, 36, 37, 38 (21 buses only, 25 repeats). 33 done V430: all the Guide's B&M tables are in.
  - First build in Version 420 (bm_build, 16 lines, all on track): the trains of those tables not already drawn by other builds (the SKIP lists in bm_build.py).
  - Track: Brendan's Mississippi Rails Boston__Maine.kmz (private repo traces/bm/), imported by tools/bm_import.py. Claude's joins in bm_build: Hoosick Falls (the two
    trace pieces) and the trace's Troy end to Troy Union Station (330 m); Troy - Albany over the NYC's route (owner none). Claude's station points: Salem, Peabody, Wakefield
    (Wakefield otherwise snapped to the Danvers branch). Check: Danversport by mileage (where was it?). Troy - Albany: the B&M trains end at Troy, the NYC trains
    connecting (V421, Brendan); only No. 59 runs through, over the NYC's route (east side, Maiden Lane bridge): the D&H west side if the B&M ran that way?
  - 1949 timetable: only to fill the Guide's gaps (Brendan, 18 Dec 2026), not imported whole.
    Watch for (Brendan, 18 Dec 2026): (1) suburban trains the Guide leaves out (its suburban folders' trains: compare each 1949 suburban table with the Guide's);
    (2) details for the Guide's "Additional trains" (printed with end times only, entered with estimated times: Table 7 Woburn / Winchester Highlands extras,
    Table 8 Reading Highlands extras, Table 11 Portsmouth extras, Table 6 Fitchburg extras): their 1949 counterparts' intermediate times, to replace the estimates where
    the train is plainly the same (same end times).
    Checked 19 Dec 2026 (V432): Lowell line (1949 Table 52 against Guide Table 7): the Guide carries every 1949 train; Nos. 3331, 3316, 3338 are the Guide's Woburn
    additional trains (V434). Eastern Route (1949 Table 32 against Guide Tables 11 / 12): the Guide's additional
    trains (Boston 12.00 noon Sat., 8.45 p.m. Sun.; Portsmouth 7.20 a.m., 2.10 p.m., 1.50 p.m. Sun.) have no 1949 train with the same end times (e.g. 1949 No. 217 Boston
    11.30 - Portsmouth 1.17): estimates kept. V433: Western Route Reading Highlands extras matched (1949 Nos. 1009, 1021, 1025, 1037, 163, 165); Lowell 4.30 / 5.00 extras = Stoneham trains. V435: comparison finished. Eastern extras after all matched by number on the Sunday / Portsmouth pages
    (Portsmouth 7.20 = No. 224, Boston 8.45 p.m. Sun. = No. 2025, Boston 8.45 a.m. Sun. to Salem = No. 2007); Reading Highlands 12.31 Sun. = No. 1020.
    Fitchburg (71), Gloucester (47), Danvers (37), Manchester - Lawrence (40) and Western Route (31): every 1949 train is in the Guide.
    Left out: 1949 Sunday No. 1011 (Boston 12.15 - Lawrence 12.50 p.m.), no 1948 counterpart (probably new in 1949). Eastern 2.10 / 1.50 Sun. / 12.00 Sat. extras: estimates kept.
  - B&M public timetable, April 24, 1949 (from Wikipedia / Wikimedia Commons: credit so; private repo scans/bm_1949_04/, 20-page PDF, no text layer): its own table numbers.
    For the lines the Guide does not print (the Guide's Tables 39 - 51 list): 1949 Tables 14 Amesbury, 15 Portsmouth - York Beach, 33 North Berwick - Sanford, 36 Portsmouth -
    Dover, 37 Boston - Danvers via Salem, 38 Boston - Danvers - Topsfield via Wakefield Jct., 39 Marblehead, 41 Saugus, 44 Wolfeboro, 46 Portsmouth - Dover - Concord, 47
    Medford, 49 Swampscott, 51 Lakeport, 54 Suncook Valley, 60 - 62, 65 Ayer - Nashua, 66 Lexington, 67 Stoneham, 76 Boston - Lancaster, 77 South Acton - Maynard, 78 Hoosac
    Tunnel - Wilmington, 83 Boston and Waltham (page sheet: /tmp only; render pages with pdftoppm -r 150).
  - Joint trains (V425, handoffs.py): MEC handed off at Portland, CV / CP at Concord. To do: (1) the Mountaineer: done V430 (B&M to Intervale, MEC beyond); (2) done V427 / V428 (Alouette at Woodsville, Red Wing at Wells River, Ambassador at White River Jct. and Springfield, Montrealer split); the B&M tables for Concord - White River Jct. -
    Wells River are in; (3) other joint trains elsewhere to bring to this approach as they come up (Brendan's general rule).
  - Readings: T6 No. 54 Millers Falls f10.23 - Orange 10.29 (11 mi in 6 min) as printed; T11 No. 21 North Berwick a7.57 - Wells n8.04; T14 No. 2420 Peabody 5.41 - Salem 6.29.
- [ ] B&M Tables 39 - 51 (Brendan, 18 Dec 2026: to do; V431: built from the 1949 timetable where still rail (Medford, Maynard, Bedford, Lancaster, Stoneham, Danvers -
  Topsfield, Marblehead, Saugus); buses by 1949: Nashua - Milford - Keene, Portsmouth - Dover, Amesbury, York Beach, Rochester - Laconia (left out)): the Guide's B&M pages list them by name and mileage only (schedules elsewhere: the B&M suburban folders?):
  39 Boston - Medford (5.1 mi); 40 Boston - Maynard (27.3); 41 Boston - Bedford (14.8); 42 Nashua - Milford (11.8), Peterboro (39.5) and Keene (56.8); 43 Boston - Gleasondale
  (25.4), Hudson (27.7), (Marlboro 31.1, freight only) to Lancaster (39.4); 44 Boston - Stoneham (12.1); 45 Boston - Danvers (18.5) and Topsfield (24.1); 46 Boston - Salem (16.3)
  and Marblehead (19.8); 47 Boston - Saugus (9.6) and Lynn (13.5); 48 Portsmouth - Dover (11.0); 49 Newburyport - Amesbury (5.9); 50 Portsmouth - York Harbor and York Beach
  (11.0); 51 Rochester - Laconia (37.7). Wanted: their timetables (private repo scans/og1948_bm/p107_t39_51_index.png).
- [x] East St. Louis Relay Depot (V474): at Brendan's point; Tables 4 / 10 by the MacArthur Bridge, reversing there, then the IC's own line to Belleville (94.9 mi traced, 95.4 printed); Table 18 by the Eads Bridge. The reversal takes no time of its own (one time printed).
- [x] Chicago fixes (V474): the Big Four and Michigan Central trains on the steam / diesel track Kensington - Central Station (terminal_track.py); 87th and 91st Street are in South Chicago; the IC electric trains read "Illinois Central Electric".
- [x] Geismar and Ethel, La. (V475): both on the main line (Brendan, 22 Dec 2026): the Geismar branch is a post-1948 industrial spur; Ethel at his point from period topographic maps.
- [x] State tags: done in V449, checked at every assembly.
- [ ] IC electric suburban, to confirm (V417): (1) Monday 5 July 1948: the folder runs Sunday schedules on the Fourth of July (a Sunday in 1948); the South Shore took Monday 5 July
  as the holiday (Brendan, 26 Nov 2026), the IC suburban runs its weekday schedule for now. (2) The electric line is drawn 50 m east of the steam line from just south of Central
  Station to Richton (Claude's drawing choice; the real right of way had the electric tracks beside the steam tracks, a few metres apart). (3) Times read as printed where odd: No. 590
  53rd St. (printed 5.07, taken as 5.02), No. 634 Racine Ave. - West Pullman 6 min, No. 658 Olympia Fields one minute from 211th St.; several A-sign trains stop at 23rd St.
- [x] Potomac Edison (V474): so named; colour now an electric blue #1C7ED6 (Claude's pick).
- [ ] Trains drawn twice (V463, doubles.py): two pairs left for Brendan to rule on: (1) No. 82 The Genesee (Buffalo - New York, Pullman only) and No. 12 Southwestern Limited: scans checked 22 Dec 2026: No. 12 arrives Buffalo 11.15 p.m. (Table 5) and prints no
  departure (Table 7), No. 82 leaves 11.15; Harmon 6.31 and New York 7.30 the same. Probably No. 82's cars run in No. 12; the Guide's Pullman lists, pages 168 - 176 (wanted), may settle it; (2) Detroit - Chicago Nos. 315 / 316 Motor City Special (daily) and 347 / 348 (Saturday only, all stops), the same times at both ends and between.
- [x] (V395: superseded, the NYC uses one St. Louis path and no other TRRA track) TRRA St. Louis (nyc_lines _graph): the "abandoned" folders are left out entirely, except the two Eads pieces (V394). Per Brendan's rule (12 Dec 2026, abandoned = before about 2017) feed them in at weight 1.1 like the NYC pieces. Small change, but it may move St. Louis routes: rebuild nyc_build and check the Eads route still holds. Ask first (Brendan is tidying St. Louis himself).
- [ ] Milwaukee Road in Indiana (Brendan, 12 Dec 2026, "no need to fix yet"): Table 27a, trains 101 / 104 Bridge Junction - Maple Avenue (Terre Haute), milwmw27a, is a dashed straight estimate (6.7 mi against 4.0 printed; Grover by mileage); it has been so since at least V383. Needs the track (and perhaps the Maple Avenue point).
- [ ] Seen while looking (12 Dec 2026, not asked): CP Table 108's Mountaineer (skjcp13, from the North Western Terminal) is drawn over the Milwaukee Road Brookfield - Portage - La Crosse - St. Paul in CP colour, so milwmw1 counts that stretch as shared. Right route for 1948?
- [x] Boat landings (V474): in a city with a railway station the landing shows only its pier at close zoom ("CPR Pier", "Colman Dock"), about 55 of them; names that would say nothing alone ("wharf", "dock", "C.N.R.", "Point Edward") keep the city. Brendan to check.
- [x] Howard Street Tunnel electrification (B&O, Baltimore; Brendan, 1 Dec 2026): done V493 (Camden Station - Waverly). (The B&A's Camden Station approach: done in V291.)
- [ ] Region loading: the track part is done (V460, detail by view). Loading trips and stations by region too only if start-up gets slow again (tripled data: 3.3 s, simulated phone 11 s). Still wanted: the list and station boards scoped to the view.
- [ ] Alcoa Steamship Co. (Brendan, 23 Nov 2026, Official Guide page): fortnightly sailings from Montreal and Halifax to Hamilton (Bermuda), St. Kitts, Antigua, St. Lucia,
  Barbados, St. Vincent, Grenada, Port of Spain, Georgetown; also calls Dominica, Montserrat, Martinique and Guadeloupe as cargo offers. No dates: like the other ocean sailings
  (draw to the edge of the water file), a dated July 1948 sailing is needed (Montreal Gazette / Halifax shipping columns, with the Lady boats).
- [ ] Seattle - Portland pool: the GN / NP / UP split of the trains is from the August 1952 Official Guide (V209); confirm for 1948 (Official Guide car-service lists).

## Interurbans (Brendan's scope list, 17 Dec 2026)
Brendan's list of the interurbans still running in 1948, with the year each closed. "To add" = in scope, to build when material is in hand; "Check" = whether it ran in
1948 or whether it is in scope is still open. Streetcar and city lines stay out unless Brendan rules a line in.
Drawn: B.C. Electric (Fraser Valley, Central Park, Steveston; Victoria - Saanich closed in the 1920s, out), Grand River, Lake Erie & Northern, London & Port Stanley,
Niagara, St. Catharines & Toronto (interurban routes only: Niagara Falls city lines ended 1947, St. Catharines city lines May 1948), Montreal & Southern Counties, Quebec Railway,
Light & Power (Montmorency), Hershey (Cuba), Lehigh Valley Transit, Hagerstown & Frederick (Frederick - Thurmont, to 20 Feb 1954; the Hagerstown lines ended 1947), Baltimore &
Annapolis, North Shore Line, CA&E, South Shore Line, Illinois Terminal, FDDM&S, WCF&N, Crandic, DM&CI, Charles City Western, Texas Electric, Bamberger, Portland Traction,
Pacific Electric, Key System (transbay).
### To add
- [ ] Philadelphia Suburban Transportation (Red Arrow): the Norristown line (still runs) and the West Chester line (to about 1954).
- [x] Lackawanna & Wyoming Valley (the Laurel Line): BUILT V495 (lwv_build) on Brendan's OpenStreetMap export with his pieces over the gaps. Hourly simulated Sundays and the laurel green approved (Brendan, 23 Dec 2026); Monday July 5 runs as a weekday. Open: station points (by miles and running time; Scranton and Wilkes-Barre at the ends of the trace).
- [ ] West Penn Railways (to about 1952).
- [ ] Pittsburgh Railways: the Washington and Charleroi lines (to about 1953; arguably suburban).
- [ ] Milwaukee Electric: the Hales Corners and Waukesha lines (to 1951; Brendan: "pain in the neck").
- [ ] Shaker Heights Rapid Transit (still runs; suburban / rapid transit: scope call).
- [ ] Sand Springs Railway, Oklahoma (to about 1955; suburban: scope call).
- [ ] Denver & Intermountain, the Golden line (to 1950).
- [x] Hudson & Manhattan: BUILT V490 (simulated). Open: a better point for Hudson Terminal and its loop; a 1948 H.&M. timetable would replace the guesses for rush hours, nights and Sundays.
- [ ] Salt Lake, Garfield & Western (Brendan, 28 Nov 2026): the interurban Salt Lake City - Saltair. Wanted: track (KMZ) and a 1948 timetable (Official Guide page, if it is there);
  its 1948 service was probably summer-only to the Saltair resort, so check the dates. Build like the Bamberger (interurban, own step).
  Source (Brendan, 7 Dec 2026): https://utahrails.net/utahrails/salt-lake-garfield-western.html (UtahRails.net). Claude's notes from it: Saltair closed 1942 for the war, reopened summer 1946,
  passenger service resumed June 1946; Salt Lake City depot at 10th West and North Temple after 1934; electric from August 4, 1919, the last electric passenger train August 16, 1951
  (the overview says 1952), later a gas-electric unit; summer excursions into the 1950s. No 1948 schedule or season dates on the page (the 1933 - 34 seasons ran Decoration Day to Labor Day):
  a timetable is still wanted.
### Check (did it run in 1948; in scope?)
- [ ] North Yonge Railways, Toronto - Richmond Hill (TTC; to 1948): still running at the end of 1948? (Wabash and Pere Marquette: no passenger service in Canada in 1948; Brendan.)
- [ ] Sudbury - Copper Cliff Suburban (to about 1950): suburban, scope call.
- [ ] Montreal Tramways suburban / radial routes with long private right of way (Brendan, 13 Dec 2026; from a Gemini summary, so every claim below is UNVERIFIED until a
  real source confirms it): four of five said still running in 1948 (Bout-de-l'Ile already buses): Cartierville (Route 17; Snowdon Loop - Cartierville - Belmont Park,
  cut back to Garland Terminus May 1949), Lachine (Route 91; private right of way to Broadway and 44th Avenue; western end cut 1954, line closed June 1957), Sault-au-Recollet
  and Montreal-Nord (Route 24; parts to August 1959), Mountain line (Route 11, summer only, over Mount Royal, with Route 93 Remembrance). Links Gemini gave (not checked):
  newdavesrailpix.com (91 Lachine west end), communitystories.ca (the 24 Millen - Sault line), a Reddit thread on the 1948 system, Pinterest and Facebook posts.
  Needed: track (Paul Delamere's Canadian Electric Railway Mapping Project may cover Montreal Tramways), a 1948 source for each route's service (timetable or headways),
  and a ruling on scope (streetcars are out of scope so far; these would come in as interurbans, like the Montreal & Southern Counties).
- [ ] Mexico City - Xochimilco (survives as light rail) and Mexico City - Tlalpan (to the 1970s - 80s; with Xochimilco the last lines left after 1979): the 1948 service.
- [ ] Mexico City - Tacuba, San Angel, Guadalupe (La Villa), Tacubaya: which still ran in 1948. Mexico is the least verified part of the list.
- [ ] Ferrocarril Electrico de Lerdo a Torreon (Durango / Coahuila): streetcars dropped about 1940; Torreon - Lerdo to 1953?
- [ ] Tampico - Playa Miramar (to 1974; long private right of way).
- [ ] Kingston, Jamaica: Constant Spring and Rockfort Gardens lines (closed between May and August 1948: running in the target week?).
- [ ] Port of Spain, Trinidad (1941 - 1950?).
- [ ] Piedmont & Northern, N.C. / S.C. (passenger end 1951 or 1954: check).
- [ ] Youngstown & Suburban, Ohio (about 1948 - 49: check the month).
- [ ] Arkansas Valley Interurban, Kansas (about 1948: check the month).
- [ ] Houston North Shore, Texas (discontinued 1948: check the month).
- [ ] San Francisco Municipal Railway: the San Mateo line (No. 40, to 1949) and the tunnel lines (still run): debatable.


## CP Maritimes (started 10 Nov 2026)
- [ ] DAR readings (V154): No. 33 (Windsor - Kentville, from No. 4) and No. 4 (Truro - Windsor) have no sign: entered daily except Sunday. No. 3 (34-3) entered Saturday only like No. 34. Boat days at Evangeline Wharf: No. 98 Tue., Thu., Sat. (the Boston boat in); No. 95 Tue., Thu. (the boat out; no No. 95 on Sundays); No. 99 leaving Halifax Mon., Wed., Fri. (Brendan: to the wharf on boat days only). Wharf times estimated.
- [ ] Not built yet from the DAR page: the Kentville - Kingsport bus. (V154) The Digby - Saint John steamer is in (V155).
- [ ] CP N.B. stations (V159): Saint John (Union Station), Westfield Beach and Norton entered as the CN stations (Norton: Claude's reading, TO CHECK). Kept apart from CN's: Woodstock, Chipman, Grand Falls, St. Leonard: joint or separate in 1948?
- [ ] CP N.B. readings (V159): Table 10: 39 from Saint John ex Sun, from Megantic daily (Monday train from Megantic entered as No39m); 42 east of Brownville Jct. ex Sun, No. 104 on Sundays; 41 ex Sun from Saint John, No. 103 on Sundays. M117 / M118 (Brownville Jct. - Greenville - Megantic) mixed: Greenville and Holeb arrivals estimated. The Gull 113 / 114 daily (June 20 - Sept. 5). Table 12A 105 waits at Fredericton Jct. 6.30 - 8.55 p.m. as printed. Table 15 Theriault, Sigas, L'Eglise printed "f" without times: left out.

## Questions: readings to check
- [ ] CA&E Sunday "frequent service" (Brendan, 26 Nov 2026: unsure how to proceed; for a future date). The Guide's note: first train from Chicago 7.00 a.m., last 2.35 a.m.;
  from Wheaton first 6.54 a.m., last 1.13 a.m. Claude's reading: a summary of the daily trains already in the table (the end times match the daily 2.35 a.m., the 1.13 a.m. from
  Wheaton and the additional Sunday 7.00 a.m.), not extra trains; the one misfit is the daily 5.30 a.m. from Wheaton (the note implies it does not run on Sundays). Built
  meanwhile: the daily trains as printed, the 5.30 a.m. daily; nothing extra for the frequent service.
- [ ] CN Montreal District employee timetable (20 June 1948), left open: No. 132 (St. Hyacinthe 11.58 p.m. ex Sat to the Drummondville
  subdivision: where to?); day differences 30 (daily), 280 (daily), 621 / 622 (daily), 100 (Sunday only) against the April Official Guide;
  Laurel (Official Guide) vs Lake Chapleau (employee timetable, 59.7 mi from Val Royal): the same station?; Dore Bay (flag for 155, 156, 193, 194,
  no mileage) and National Jct.; Montreal Nord, Ahuntsic and the stations between placed by mileage (points wanted).
### Maritimes: CN Official Guide pages 1113 - 1117
- [ ] No. 20, Folly Lake f3.35 - Londonderry 3.41 a.m. (7.6 mi in 6 min). Was it f3.25? Built as printed. (V144)
- [ ] The second No. 13 column, Sunday only, Moncton 4.30 p.m. Is this a real Sunday train? Entered as 13s. (V144)
- [ ] The "b" sign on 379 / 380. Read as daily except Sat and Sun, the complement of 383 / 384 (Sat only). (V144)
- [ ] 382: dagger or "k"? (V145)
- [ ] No. 26 at Campbellton has a dagger (ex Sun). The file keeps it daily. (V143)
- [ ] 253 / 260: the "-14" columns at Salisbury 1.35. What do they mean? (V145)
- [ ] No. 67 (Edmundston 4.00 p.m. - Quebec): the sign at Edmundston. Page 1116's legend makes the double dagger "daily except Saturday"; built Mon - Fri, as first read from the Quebec page. (V146)
- [ ] Table 24: the third westbound column is printed 305, the same as an eastbound one. Was it 306? Entered as 305. (V146)
- [ ] Table 25 M215 / M216: the sign read as the natural sign (Sun., Tue., Thu.). (V146)
- [ ] Table 31a: the second M62 has a double dagger. Read as the spring service and left out; the Tuesday M62 (first trip May 25) is in. (V146)
- [ ] Table 32 M57: printed a (Mon., Wed., Fri.) under a double-dagger heading; entered Mon., Wed., Fri. (V148)
- [ ] Table 37 M257: New Germany 4.15, then Caledonia Junction (1.1 mi) 4.46. Is that a wait at New Germany? Entered as printed. (V148)
- [ ] Ferrona Junction: Table 30 puts it 3.7 mi from Stellarton, Table 45 1.6 mi. Sunny Brae traces 16.4 mi from Stellarton against 14.1 printed (forced onto the track). (V148)
- [ ] Témiscouata No. 4: Baker Brook 8.15 - Edmundston 9.15 a.m., as read. (V143)

### Ontario and Quebec (carried from STATE.md)
- [ ] CN 122 / 126: hand points CN Allandale and CN Camp Borden (Camp Borden mile 78.0 estimated; Brendan to trace).
- [ ] L&PS: Colborne St., Philip St., Elm St. by estimated mileage; Stop 7 printed 9.0, read 7.8; No. 37 St. Thomas smudged, read 1.46.
- [ ] CP Table 73: No. 50 Elma printed 8.09 (impossible), estimated 8.26; Crest by mileage. CP Table 69: Bennington, Lind by mileage. CP Table 107: McAuley - Welwyn.
- [ ] CP Table 50 (on_cp_t049w): No. 20 The Canadian probably read one row off (London 5.35, Guelph Jct. 7.19 per Table 68): recheck against the scan.
- [ ] CN Port Dover routing (on_cn_t121d, Simcoe (South) - Port Dover: 8.1 mi traced, 7.5 printed).
- [ ] CN Table 72 Iberville: keep "lve. Iberville (C.P.Ry.) 25.3" only as the timing point after the reversal, or drop the row (Brendan doubts the trains ran into the CP station).
- [ ] NYC Tables 6 / 11: 364 St. Thomas 11.28 - Aylmer 11.33 (10.7 mi in 5 min); 366 Lythmore f4.23 - Cayuga 4.25; M362 Charing Cross 6.58 - Fargo 7.25. Table 44 Petrolia / Oil Springs miles (estimated); Otterville.
- [ ] GRR: the reconstructed hourly pattern and running times; Joseph Street as the Hespeler trains' Preston stop.
- [ ] Parkhead station point (APPROXIMATE, at the Wiarton line junction; Tables 138 and 143); St. George end of the stub.
- [ ] CN L'Epiphanie kept separate from CP L'Epiphanie: shared station?
- [ ] H&LB: should the two Portages be minor landings too?

## Mileage to review: traced vs printed (Brendan, 10 Nov 2026: flag big gaps for review)
Maritime tables where the traced line differs from the printed miles by 1 mi and 2 % or more, with the stretches that carry the gap. Build behaviour meanwhile: trains run on the traced line; stations off the track are placed by printed mileage. (V155)
- [ ] CN Table 5, Halifax - Sydney: +3.2 (V155), +2.0 with Brendan's Sydney station point (V165). North Sydney - Sydney 17.0 / 15.1 (the run into the North Sydney ferry spur and out again); Bayfield Road - Tracadie - Monastery offset each other (the Tracadie point).
- [ ] CN Table 45, Stellarton - Sunny Brae: 16.4 / 14.1 (forced onto the track; see Ferrona Junction above).
- [ ] CN Table 37, Bridgewater - Bridgetown: 67.4 / 69.4; Middleton - Bridgetown 13.3 / 14.4.
- [ ] CN Table 41, Bathurst - Tracadie: 89.1 / 91.1; Bathurst - East Bathurst and East Bathurst - Stonehaven offset (the East Bathurst point); Pokemouche Junction - Shippigan 5.8 / 6.9.
- [ ] CN Table 27, Charlottetown - Murray Harbor: 54.4 / 55.7.
- [ ] CN Table 11, Halifax - Dartmouth: Burnside - Dartmouth 3.8 / 2.5 (the Dartmouth point, or fid 40 above).
- [ ] DAR Windsor - Truro: 57.7 / 59.0.
- [ ] CP Woodstock: Peel - Woodstock 18.7 traced / 17.2 printed, Woodstock - Debec Jct. 11.8 / 10.7, Carr - Woodstock 15.9 / 14.1: the Woodstock station point (names-file point moved onto the track) wanted. (V162)
- [ ] CP McAdam - Vanceboro 6.9 traced / 5.9 printed; Megantic - Boundary stretches +-0.7 (station points by mileage). (V159)
- [ ] Smaller ones (about 1 mi in a stretch): Moncton - Pacific Jct. 11.3 / 12.2 (the Moncton point, above); Boiestown - Doaktown 17.2 / 16.0; Borden - Cape Tormentine ferry 8.4 / 9.5 (the straight course); New Richmond - Caplan 9.7 / 10.8; Saint John - Centreville 171.3 / 172.6 overall.

## Questions: points and track
### Maritimes: points and track
- [ ] Approximate station points to confirm or replace: Halifax, Newcastle, Bathurst, Oxford, the Mulgrave / Point Tupper ferry slips. (V145)
- [ ] Edmundston station point (the Témiscouata's): you marked it "I think". (V143) CN's own station: done (V147).
- [ ] Page 1116 approximate points: Charlottetown and Summerside (the town points moved onto the track). (V146) CN Table 34 Fredericton (Intercolonial station, V161) - South Devon: 0.7 mi traced, 1.7 printed.
- [ ] Is Dartmouth fid 40 the Narrows bridge line? For now, the part past fid 41 is pre-1948. (V145)
- [ ] Track bank pieces still marked "check": Wikipedia fids 8, 14, 17, 23. (V143) Now in use: fid 26 Harmony Jct. - Elmira (9.9 mi, as Table 31a prints) and fid 20, the Cape Traverse branch from Emerald Jct. through Kinkora and Albany to the Borden branch. Was the stub on to Cape Traverse still there? (V146)
- [ ] Moncton: the traced miles are Painsec Jct. 7.6 (6.9 printed) and Pacific Jct. 11.3 (12.2), which would put the station about 0.7 mi east. Kept your point as given. (V144)

## Material wanted from Brendan
### Traces
- [x] (V454: springfield_link; the trains reverse at Union Station) Springfield, Mass.: the wye track at the Connecticut River line / B&A junction is missing from the Mississippi Rails trace; needed before the New Haven trains (north - south through trains reverse at Union Station). (V189, Brendan 18 Nov 2026)
- [ ] Newfoundland Railway: trace end to Port-aux-Basques. (V145)
- [ ] Stellarton - Westville (Table 29): the Pictou trains run over the former Acadia Coal Co. and Nova Scotia Coal Co. lines (CN since V149). If CN's 1948 route went another way, a trace is wanted. (V146)
- [ ] Borden - Cape Tormentine car ferry: the course across the strait is a straight estimate between the pier ends. (V146)
- [ ] Pokemouche Junction: the Wikipedia Gulf Shore trace stops 0.2 km short of the Caraquet Railway; a short tie added (solid). (V148)
- [ ] Detroit River Tunnel portal and border point (APPROXIMATE).
- [ ] Camp Borden (CN 122 / 126).

### Timetables and points
- [ ] M&SC Suburban Division (BUILT V407 from the 1948 Guide line and the April 1951 folder, Rolly Martin Country / D. J. Gagnon): open: the 1948 Guide's "twenty and forty
  minute service to Greenfield Park and Mackayville" against the 1951 folder's 20 min to Mackayville all day (built as 1951); intermediate times estimated; a 1948 folder would firm it up.
- [ ] Quebec Railway, Light & Power; the Stratford table (No. 10); the remaining steamship points and waterways; the rest of the Official Guide pages.
- [ ] CN Peebles - Handsworth (sk_cn_t162, Saskatchewan): the intermediate stops (the table prints only the ends). (4 Nov)
- [ ] Brendan's list of "janky" junction uses in the Ontario / Quebec routings (known: at Montreal West the Windsor trains for Park Avenue run a few hundred metres south onto the wrong leg). (23 Oct)

## Housekeeping
- [ ] Licence of the Wikipedia Canadian Government Railways map data (for the credits). (V143)
- [ ] The raw GeoPackage, the CGN zips and the OSM exports belong in the private repo. Claude can push there (checked 18 Nov 2026: the earlier "read-only" note was wrong); they need sending to a session so they can be committed. (V143)
- [ ] ESL livery colour: the placeholder is #7a2430 (now also the Evangeline). (V145)

## Work for Claude
- [ ] Unnumbered connecting trains (Brendan, 8 Dec 2026: show them without a number, the connection in the note): about 40 "section of No. X" trips still carry the parent's number (on_cn_t009a, t126d, t137c done V462; the ONR Cochrane sections and Soo No. 5 have numbers of their own: kept; on_rut_t003 not built; still to do: sk_cn_t180; wa_np_t003b; milw_t004 - t021; np_t005; sp_t035d, t035q). HOLD for a future rebuild (Brendan, 8 Dec 2026): apply when those steps (on_build, sk_build, wa_build, cuba, milw, npmw, sp) are next rebuilt; it unjoins the sections from their parent trains.
- [ ] Printed train names (V375): the on_build and up_build ones now show (V378, V380); WCF&N street cars named "Street Car" (leave as printed: Brendan, 6 Dec 2026) appear when wcfn_build next runs. No rebuild for it alone.
- [ ] Station departure boards (Brendan, 4 Dec 2026, future fix): name each train's destination (and origin) by its city, not its station; "to Union Station" says nothing. Use the city part of the name (station_names.py already splits city and station for the zoom rule).
- [ ] S.S. Evangeline leaving Hamilton, Bermuda (Saturday, V338; Brendan, 4 Dec 2026): the track makes a strange figure 8. Cause (Claude): the outbound course retraces the hand-drawn way in (North Channel to the sea buoy off St. David's, north-east of the island) and then turns back south-west for Nassau, crossing its own path; wants a proper departure course toward Nassau (west or south of the island).
- [x] (V463: done, doubles.py; tools/find_doubles.py and tools/find_shadows.py list what is left, all interurbans, suburban lines and trains side by side) Duplicate-train audit (V296).
- [x] Victoria Bridge, Montreal: the interurban and the steam tracks side by side since V472 (parallel.py).
- [ ] Electrified main line (V261): Michigan Central Detroit River Tunnel electrification ends at Windsor Towers 2 and 3 (Brendan): their points wanted; marked to Windsor
  station meanwhile. CN Turcot yard limit at Claude's approximate point.
- [ ] CP Table 8 south of the border (Newport - Wells River - Boston / New York); Table 25 (Montreal - Maine coast; Table 26, the Barre & Chelsea, done in Version 189); the Quebec - Levis ferry (QC Nos. 2 / 5); the Beebe Jct. - Rock Island bus. (25 Oct; U.S. stage) CP Table 10 east of Boundary and the N.B. tables: built (V159).
- [ ] Check the Montreal suburban trains against the CN Montreal employee timetable of June 20, 1948 (https://www.traingeek.ca/files/19480620-ett-montreal-16.pdf; TrainGeek page https://www.traingeek.ca/wp/rail-documentation/cn-docs/timetables/19480620-employee-timetable-16/). (7 Nov)
- [ ] "Expansion joints" (25 Oct): trains pausing mid-run where nothing is printed, at joins between track pieces. Brendan, 13 Dec 2026: fixed in effect (the trains run through, sort of); what is left is to make it CONSISTENT, the way the UP - SP handoff at Ogden is done (real_ends: a train in two pieces joined as one through train, shown end to end). Audit wanted: every place a train is split across pieces or lines without a printed stop, and every same-number meeting that real_ends does not join (or joins only by a special rule), so they all work the same way.
- [ ] Pembroke Junction: CN Nos. 1 / 2 (not calling at Pembroke) should run straight through on the through tracks (on_cn_t075b). (23 Oct)
- [ ] CP Table 51 (Glen Tay - Havelock - Peterboro - Toronto), Table 56 (Toronto - Hamilton), Detroit - Chicago (U.S.): check what is still unbuilt. (25 Oct)
- Interurban train icon: moved to IDEAS.md (27 Nov 2026).

## Remaining 1948 services (list of 11 Nov 2026)
- [ ] Soo Line, built in Version 194 (19 Nov 2026). Open items below. 29 tables transcribed from the Official Guide (May 1948, pages 1047 - 1052; scans in the private repo,
  scans/og1948_soo/): on_soo_t001 ... t026a.csv, built by on_build as CP lines labelled Soo Line (tidpfx SOO; SOO_PLACES; Central time). Track: traces/maritimes/soo.geojson
  (tools/mar_import_soo.py from the Mississippi Rails KMZ). All on track. Menasha: Table 16 runs Hilbert Jct. - Menasha - Neenah over the Milwaukee Road by trackage rights (Brendan, 19 Nov
  2026; MILW pieces own milw, Menasha at Brendan's point, probably the MILW station, shared). Ridgeland and Rice Lake branches: Brendan's traces (19.0 / 18.7 and 7.2 / 6.7 mi traced / printed). Superior - Duluth: Brendan's Soo connection, NP Grassy Point bridge and Duluth final-approach
  traces; Superior and Duluth stations at his points (19 Nov 2026). Sault Ste. Marie: the Soo trains use the CP station on the Ontario side (Brendan, 19 Nov 2026;
  CP_SAULT_STE_MARIE), over the International Bridge on the CP Sault branch of the Ontario collection, a 0.6 km dashed gap from the Michigan trace end (V196). St. Paul: the Soo joins the Northern Pacific 'Line A' at 44 57 38.70 N, 93 05 09.44 W
  (Brendan, 19 Nov 2026; trackage rights) and runs over it to Minneapolis and the Milwaukee Road station; Union Depot at Brendan's point 44 56 48.89 N, 93 05 07.30 W (also for the
  Winnipeger, the Mountaineer and the GN in sk_lines.py: the next build re-runs the Saskatchewan steps). No. 1 to the Great Northern station by the Soo Connector (the GN row's 0.5 mi
  is Claude's).
  To check: Table 7 Nos. 8 / 7 daily (Table 9: ex Sat / ex Mon); Table 7 No. 7 Bruce printed 7.35 (left out); Table 6 St. Croix Falls section (built V461); Table 13 No. 160
  sign (# MWF or double dagger); Table 23 La Mars state; Chicago: Grand Central Station (B&O property) - Forest Park on Brendan's B&O Chicago Terminal trace (19 Nov 2026), own bo,
  B&O dark blue (#1D3461; dark theme #8AA6DC; Claude's pick of shade), 10.0 mi traced / 10.9 printed; Table 10 Nos. 3 / 4 and Table 26 Nos. 109 / 110 are the existing Mountaineer / Winnipeger (connections only).
- [ ] Arnold Transit (V200; boats unnamed since V201): August 1950 Official Guide times stand in for July 1948 (the May 1948 Guide's St. Ignace list looks off-season); crossing times
  35 / 40 minutes from the 1958 brochure. Mackinaw City State Ferry Dock point is Brendan's estimate. Les Cheneaux: the lane goes round the outside of the islands
  (Hessel channels closed at basemap resolution; a hand lane wanted?); Coryell Island (the 1948 terminus) not drawn.
- [ ] Delaware & Hudson (V205, Official Guide April 25, 1948). To check: (Troy Union Station on track since V206: Troy Union RR and Brendan's bridge;
  the bridge drawn as D&H: owner to confirm); No. 35 (The Laurentian, from June 6) D&H times estimated from No. 37's April times; Nos. 8 / 10 drawn together Troy - New York; station points placed at trace
  junctions (Fort Edward, Glens Falls, Plattsburg, Whitehall, Ticonderoga, Oneonta, Central Bridge, Sidney, Harpursville, Binghamton, Scranton, Carbondale) to confirm; Albany at
  Union Station (D&H trains used it; N.Y.C. trace); Scranton - Carbondale 17.1 mi traced, 16.0 printed. Rouses Point, N.Y.: the D&H station (also wanted for CN / Rutland 51, 52, 64, 65).
- [ ] Rutland Railroad (V207). Waiting: Brendan's B&M trace Boston - Fitchburg - Keene - Bellows Falls, then build Table 3 (on_rut_t003.csv, skipped in on_build until then).
  To check: No. 146's two Boston columns (Bellows Falls 4.20 / Boston 7.45 a.m. and 5.55 / 9.15 a.m.) have no day signs (the first entered daily); No. 88 and No. 8 both leave Rouses
  Point 12.40 p.m. (one train?); Burlington station: dashed 0.76 km between the two trace pieces (station track wanted); Larrabees Point: the end of the Addison branch placed at the
  lake shore (Claude); White Creek - North Bennington 2.9 mi traced, 1.9 printed; Rutland colours #234D20 / yellow #F2C230 are Claude's shades.
- [ ] White River Jct. - Boston, B&M 302 / 325 (the Red Wing's and the New Englander's Boston cars in one train): drawn as the CP's Red Wing for now; who owns the leg to be settled with the B&M timetables (Brendan, 17 Nov 2026).
- [ ] Boston & Maine's own trains (waiting for the B&M timetables): the Connecticut River trains of CV Table 5 (702, 72, 712, 78 / 79 the Red Wing's Springfield coach, 7060, 728, 703, 73, 7055, 717, 7059) and White River Jct. - Boston 320 / 313; the stations between White River Jct. / Plymouth and Concord.
- [ ] Central Vermont Table 1: St. Johns - St. Alexander (7.6 mi) is a straight estimate, drawn broken: the Quebec collection lacks that piece of the Montreal & Vermont Junction line (a trace wanted). East Northfield's point is approximate (at the Massachusetts line).
- [ ] Times to check against the scans (tools/check_speeds.py, V176): CP M253 Wickham 7.18 p.m. - Tourvilles f7.22 (5.9 mi; on_cp_t019.csv);
  MC 364 St. Thomas lv 11.28 p.m. - Aylmer f11.33 (10.7 mi; on_mc_t006.csv); CN 32 Luceville 3.20 p.m. - Mont Joli ar 3.25 (8.2 mi; on_cn_t001.csv).
- [ ] Saskatchewan's clock in the view menu: set to Mountain (CP changed at Broadview in 1948, Claude's reading); Brendan to confirm, also Lakehead (Central).
- Ideas from the 16 Nov 2026 review: moved to IDEAS.md (27 Nov 2026).
- [ ] TH&B pool trains (built V193, onthb056p; on to Buffalo Central Terminal since V217): look up the NYC numbers (Official Guide NYC Buffalo - Toronto table) and add them to the notes. (Old note:) The trains end at the
  international boundary; joining them to NYC trains into Buffalo waits for the NYC tables.
- [ ] NYC Montreal - Malone: Brendan says the Delamere file has the NYC stations as far as Athelstan (Glen Elm); only Athelstan uses its Delamere point. The others are placed by
  the collection or by printed mileage; check them against the Delamere placemarks if he wants (some are unnamed there).
- [ ] CN Cartierville (Montreal): the short trains BUILT V405 from Alexander Rapp's 1950 list (stand-in for 1948; days Mon. - Sat. and intermediate times estimated). The hunt
  for timetables goes on (Brendan, 13 Dec 2026): a 1948 (or late-1940s) CN Montreal suburban folder or Montreal Terminals employee timetable (the June 1948 Montreal District
  ETT starts the tunnel line at Val Royal). Rapp: the 1950 timetable was on Flickr (www.flickr.com/photos/10368...), since gone; wartime service reportedly 70+ trains each way.
  UNCONFIRMED, not built (Brendan: weird, original not seen): the 1950 list marks St. Eustache trains "via Cartierville" (out 9.30, 17.00, 17.35, 19.25, 21.00, 23.00; in
  5.25, 6.20, 11.10, 18.40, 19.15, 21.05, 22.35 at Mount Royal). The 1948 Official Guide times of the matching trains (357, 365, 367, 369, 371, 373) carry 3 - 5 spare
  minutes between Monklands and Val Royal (7 - 9 min against 4 for the other locals), where the spur leaves; a detour would mean reversing in the spur (a wye or loop at
  Cartierville?). Look for confirmation in the same sources.
- Rule (Brendan, 15 Nov 2026): ships go by SCHEDULED times where there is one. Only the Newfoundland Railway boats are the exception: no schedule, so drawn from the ACTUAL reported positions in the Daily News (nfld/steamship_movements.md), interpolated between reports; mark them as shown from reports, not a timetable.
- [ ] Investigate (Brendan, 16 Nov 2026), Quebec marine services in 1948:
  - Tadoussac - Baie-Sainte-Catherine ferry across the Saguenay mouth: N.M. Jacques-Cartier (1938 - 1958; 12 vehicles, 88 passengers). Need a 1948
    schedule or frequency (sources Brendan found: Societe des traversiers du Quebec post; https://www.tidesoftadoussac.com/ferries).
  - Clarke Steamship Company, North Shore coastal service (BUILT V218 as a simulated schedule; open: a real 1948 sailing list, the North Coaster / North Voyageur /
    North Pioneer, the North Shore's 1948 sailing day (Tuesday used; May 12, 1948 was a Wednesday), port points): Quebec, Montreal and South Shore ports to Baie-Comeau, Sept-Iles, Havre-Saint-Pierre,
    Blanc-Sablon (Route 138 not yet through); 1948 fleet incl. North Shore (II) (ex-corvette, 1946) and North Pioneer (1946). Sources:
    https://www.benjidog.co.uk/TheShipsList/ClarkeSSCo.php; https://semaphore.uqar.ca/id/eprint/2457/1/Les%20Clarke%20et%20la%20compagnie%20de%20transport%20du%20Bas%20St-Laurent%20%281921-1970%29.pdf;
    https://clarkesteamship.wordpress.com/tag/north-shore-power-railway-navigation-co/; https://www.boisestgilles.ca/content/historique-maritime.
    Need a 1948 sailing list (Clarke folder or newspaper). Also the Compagnie de transport du Bas-St-Laurent (Rimouski - North Shore) in the same thesis.
    FOUND (23 Nov 2026, from the full chapters of "St Lawrence Saga", clarkesteamship.wordpress.com, PDFs of chapters 9 - 11; Brendan pointed to the 1945 cruise advertisement):
    - 1948 season (notices May 1948): North Gaspé opened Tue May 11 from Victoria Pier, 7.30 p.m., alternating 5 1/2-day Gaspé cruises (every second Tuesday) and 7-day Magdalen
      Islands cruises (the following Monday); ports Quebec, Cap Chat, Ste-Anne-des-Monts, Mont-Louis, Rivière-Madeleine, Grande-Vallée, Cloridorme, Rivière-au-Renard, Gaspé
      (Magdalens: Havre-Aubert, Cap-aux-Meules). The 1945 advertisement gives the day-by-day pattern (Montreal Tue 7.30 p.m., Quebec Wed, Ste-Anne Thu, Gaspé Fri, back Ste-Anne Sat,
      Quebec Sun, Montreal Mon morning; Magdalens: Montreal Mon 7.30 p.m., Quebec Tue, Ste-Anne Wed, Gaspé Thu, Grindstone Fri, Gaspé and Ste-Anne Sat, Quebec Sun p.m., Montreal Mon p.m.).
      Counting the alternation from May 11 (estimate): Magdalens Mon June 28 - Mon July 5; Gaspé Tue July 6 - Mon July 12.
    - North Shore (express, 95 berths): weekly, 6- and 7-night voyages to Havre-St-Pierre and Natashquan; 1948 first sailing May 12 (a Wednesday; 1946 - 47 sailed Tuesdays
      7.30 p.m.; back at Quebec on Mondays). Ports (1946): Quebec, Baie-Comeau, Franquelin, Godbout, Baie-Trinité, Pentecôte, Clarke City, Sept-Îles, Rivière-au-Tonnerre, Mingan,
      Havre-St-Pierre; alternate weeks Baie-Johan-Beetz and Natashquan.
    - North Coaster: fortnightly Montreal - Havre-St-Pierre. North Voyageur: 12-day trips to Blanc-Sablon (1947 dates July 16, Aug. 13; left Market Basin 3 p.m.). North Pioneer:
      12-day North Coast cruises in 1947 (July 23, Aug. 6). 1948 dates for these three not found.
    - Magdalen (Magdalen Islands Transportation Co., Clarke): Pictou - Souris - the Magdalens, 5-day sailings Thursdays, 2-day sailings Tuesdays (to Cap-aux-Meules); connects
      with the North Gaspé's Friday arrival.
    - Competitor: CTMA (Havre-aux-Maisons, Havre-Aubert), Montreal - Quebec - North Shore - Gaspé - Magdalens from 1946: no schedule found.
    - Lower St Lawrence Transportation Co. (Clarke subsidiary, Rimouski; Brendan 23 Nov 2026 raised it): motorships Rimouski, Matane (1938), Jean Brillant (late 1930s), laid up
      at Quebec in winter. Brendan's note: Matane - Godbout - Franquelin - Baie-Comeau daily, timed to the trains; Rimouski and Jean Brillant several times a week to Forestville,
      Ragueneau, Baie-Comeau and on toward Sept-Îles. That note came from Gemini citing the UQAR thesis; the thesis has no such schedule (checked 23 Nov 2026: no
      days, times or train connections; Godbout only in 1962), so it is NOT a source. Thesis: Jean-Brillant, Matane (1938), Rimouski (1939), built at Sorel; the Jean-Brillant
      ran Miami - Nassau 1942 - 46 (back by Aug. 1947). Leads it cites: L'Echo du Bas Saint-Laurent 4 Nov 1950; Camu, Problèmes de transport... (1960), p. 57. St Lawrence Saga ch. 11 gives no 1948 schedule; nearest: the 1950 brochure (Rimouski 9 a.m.;
      Rimouski to Forestville Mon., Wed., Thu., Sat.; Jean Brillant two-day cruises on her Mon. and Thu. sailings, one-day Wed. to Baie-Comeau), 1954 (Sept-Îles arrivals: Jean
      Brillant Tue., Fri.; Matane Wed., Sat.) and 1958 (Matane 10 a.m. Mon., Sat. to Baie-Comeau, Franquelin, Godbout, Baie-Trinité; Tue., Thu. also Pentecôte, Shelter Bay, Sept-Îles).
  The map has only Canada Steamship Lines' Montreal - Quebec - Saguenay (cssg) in this area.
- [ ] Lake George Steamboat Company (vessels Ticonderoga and Mohican) and the Lake Champlain Transportation Company (Brendan, 14 Dec 2026: to add). Wanted: 1948 sailing
  schedules (season, days, landings and times; Official Guide pages, D&H connections, or newspaper notices), and landing points. Check (Claude): the Ticonderoga is usually
  given as a Lake Champlain Transportation Co. steamer; which fleet ran her in 1948?
- [ ] Water (Owen Sound Transportation Co. done in Version 183, estimated: a 1948 schedule would firm it up; Ontario Northland's Chief Commanda on Lake Nipissing done in Version 185, highly speculative: the regular 1948 days and hours wanted); Pelee Island and Wolfe Island ferries; Northumberland Ferries (Wood Islands - Caribou); Grand Manan ferry; Clarke Steamship (Gaspe, North Shore). Lake Winnipeg (Keenora) is in; the northern river boats were no longer scheduled common carriers after 1947 (Brendan).

## Cross-border trains cut at the border (stage 4; list of 11 Nov 2026)
Each runs to an International Boundary point (time estimated) or to the last Canadian station; the U.S. part waits for the U.S. railways.
- [ ] Niagara River, Black Rock (Buffalo): Michigan Central through trains Windsor - Fort Erie (8 Wolverine, 17, 33 New England Wolverine, 35, 39 / 40 North Shore Limited, 44, 50 / 51 Empire State Express, 364, motors 365 / 366); TH&B Hamilton - Buffalo 73, 76, 371, 372, 374, 375, 379, 380, 382, 383 (through from / to Toronto as CP 7xx / 8xx).
- [ ] The Maple Leaf (Brendan, 20 Nov 2026; Official Guide L.V. Washington - New York table, top rows in the private repo, scans/og1948_lv/maple_leaf_toronto_buffalo_geneva.png).
  Plan: a CN train Toronto - Buffalo, AND a connecting Lehigh Valley train Buffalo - New York (Pennsylvania Station).
  BUILT (V202, V203): the CN train to Buffalo (L.V. station), on_cn_t079n.csv; Suspension Bridge and Niagara Falls, N.Y. (downtown) at Brendan's N.Y.C. station points; the N.Y.C.
  Niagara Falls - Tonawanda - Niagara Jct. from his NYC_Canada_Export.kmz. Open: Depew times estimated; Depew - Buffalo 9.9 mi traced, 8.5 printed (forced); Lehigh Valley red #A3262A is
  Claude's pick. Still to build: the L.V. Buffalo - New York train (rest of the table and the L.V. track east of Batavia is in the KMZ).
  - Read so far (Eastern time). South: Toronto *6.30 p.m., Sunnyside 6.41, Hamilton 7.35, St. Catharines ar 8.18, Niagara Falls, Ont. ar 8.40, Suspension Bridge ar 8.50 (C.N.);
    Suspension Bridge lv *9.00, Niagara Falls, N.Y. ar 9.10, Buffalo ar 10.25 (L.V., 35.1 mi); Buffalo lv h9.40 p.m. (L.V.), Geneva ar 11.39 p.m. ... North: Buffalo ar 4.42 a.m.;
    Buffalo lv h3.50 a.m., Niagara Falls, N.Y. 5.11, Suspension Bridge ar 5.18 (L.V.); Suspension Bridge lv *5.30 (C.N.), Niagara Falls, Ont. 5.45, St. Catharines 6.09, Hamilton
    6.55, Sunnyside 7.44, Toronto ar 7.55 a.m. Note h: the trains connect at Depew, not Buffalo (Depew is not on the map yet).
  - Track (Brendan): the L.V. runs as far north as its own track goes, then N.Y.C. trackage rights to Niagara Falls; in 1948 Niagara Falls trains came over the bridge into the
    N.Y.C. Niagara Falls station, then backed out onto the line along the top of the gorge towards Buffalo. The connection from the station onto the gorge line is Brendan's trace
    (traces/lv/brendan_niagara_gorge_connection.json, own nyc; KML in the private repo; missing from the Mississippi Rails file). Wanted: the rest of the L.V. table (Geneva -
    New York), L.V. / N.Y.C. traces Niagara Falls - Buffalo - Depew - New York, a Depew point (Brendan: 42 54 35.36 N, 78 41 56.96 W; Buffalo L.V. station 42 52 38.87 N, 78 52 31.52 W; L.V. KMZ received 20 Nov 2026). Niagara Falls, N.Y. (N.Y.C. station, also for the L.V.): Brendan's point 43 06 37.09 N, 79 03 04.77 W (43.110303, -79.051325; 20 Nov 2026).
- [ ] The Gull (V213, V214): Lewiston times from MEC Table 4 since V378 (point from GULL_PLACES); wanted: a Lewiston station point check (Waterville, Bangor at Brendan's points; Portland on track); the B&M station miles (estimated). No. 8's
  dagger at Vanceboro (daily except Sunday) against the column heading (daily June 20 - Sept. 6): entered as the dagger. The rest of MEC Table 2 and B&M Table 8 not entered (Brendan).
- [ ] Michigan Central / N.Y.C. (built V210, V211). Approximate points: Terrace Station, Black Rock; the TH&B trains (DONE V217: on to Buffalo) still end at the Niagara River boundary: run them into
  Buffalo with the Table 6 / 11 times; the N.Y.C. Niagara Falls sections of Nos. 44 / 50 (Table 7) not drawn; the Batavia bypass and Rome / Herkimer alignments: check for 1948.
- [ ] Adirondack Division (V211): Lake Clear Junction, Saranac Lake, Lake Placid points approximate; Utica - Albany - New York for the Montreal trains (on_nycfull_t018.csv) waits for the
  main-line timetable rows.
- [ ] Michigan Central Table 6 (Chicago and Detroit to Niagara Falls and Buffalo, April 25, 1948; Brendan's scan 22 Nov 2026) transcribed, NOT BUILT: on_nycfull_t006.csv
  (Chicago - Detroit, all 16 trains incl. The Mercury, Twilight Ltd., Advance Wolverine, Motor City Special; Welland - Niagara Falls, N.Y.; Welland - Fort Erie - Buffalo incl. TH&B
  380 / 382 / 372 / 374). Needs Michigan Central track Chicago - Detroit and into Buffalo. Found: Nos. 48 The Detroiter and 40 run Detroit - Buffalo via Canada with no Ontario stop
  (48 not on the map yet); No. 358 runs on from Niagara Falls, N.Y. to Buffalo. Checks from the scan: 364 Aylmer p11.33, M362 Fargo 7.25, 366 Lythmore f4.23 are as printed
  (Aylmer probably a misprint). Its UNSURE list is in the file's head.
  Also transcribed, NOT BUILT (Brendan's scans of 22 Nov 2026): Table 11 (westbound, U.S. parts in full: on_nycfull_t011.csv; 20 columns incl. 341, 321, 323, 345 / 347, 315 Motor
  City Special, 31 Twilight Limited, 75 The Mercury, TH&B 371 / 375 / 379 / 383); and from NYC Tables 7 and 9 only the through-Canada trains (Brendan: "through-Canada trains only"):
  on_nycfull_t007x.csv (8, 40, 44, 48, 50 Buffalo - New York; SUPERSEDED 11 Dec 2026 by the full Table 7, on_nycfull_t007.csv: 55 trains, 83 rows, UNSURE list in its head) and on_nycfull_t009x.csv (17, 35 The Iroquois, 39, 47, 51 New York - Buffalo) (SUPERSEDED 11 Dec 2026 by the full Table 9, on_nycfull_t009.csv: 57 trains, 83 rows; reads dir=down like t007; issues for Brendan in NYC_CHECK.md). No. 47 / 48 The Detroiter print no
  Buffalo time (Detroit - New York via Ontario, Pullman only; neither is on the map yet).
  Chicago stations (Brendan, 22 Nov 2026): Central Station, Illinois Central property, MC trains by trackage rights over the IC: 41 52 05 N, 87 37 19 W (41.868056, -87.621944);
  IC colours brown and orange (a new railway colour; shades to pick). La Salle Street Station, joint NYC and Rock Island: 41 52 35.71 N, 87 37 56.06 W (41.876586, -87.632239).
- [ ] Niagara River, Suspension Bridge: CN Hamilton - Niagara Falls, N.Y. 86, 90 / 93 The Maple Leaf (see above), 91, 95, 102, 107, 186; MC 358 The Canadian - The Niagara.
- [ ] Detroit River: MC trains above at the tunnel (Windsor - Detroit); NEXT (Brendan, 20 Nov 2026): his NYC_Canada_Export.kmz (Mississippi Rails, private repo traces/lv/) has the
  Michigan Central tunnel and Detroit lines (not the Chicago terminal access): take the CP trains on to Detroit (Detroit times in on_cp_t049w.csv's notes); later string the NYC lines
  together by the Canada Southern. CP Toronto - Windsor 19, 20, 21, 22, 37, 38, 634, 635 (and the pool trains 6 / 22 from Detroit) stop at Windsor. CN's Detroit sections (Brush Street) are built to Detroit.
- [ ] Fort Frances / International Falls: CN 19 / 20 (Duluth, Winnipeg & Pacific to Duluth).
- [ ] Ending at a border station, connections only (to check): CP 27 / 28 Sault Ste. Marie, Ont. (Soo Line); CP 543 / 544 Coutts (Sweet Grass, Great Northern); CN 600 / 601, 605 / 606, 620 / 621 Sarnia; CN 77 and CP 29 / 30 Prescott (the Ogdensburg car ferry); CN M218 / M219 Fort Erie.

## Short lines (stage 3)
- [ ] Sydney & Louisburg at Sydney: Brendan's estimated station point on the S&L trace (V165). Sydney - Victoria Jct. 3.0 mi traced / 4.0 printed.

## Done and answered
- Moved to TODO_DONE.md (8 Dec 2026). Add each newly done or answered item at the top of that file's "Done and answered" list with its version and date.
- [ ] Idea (Brendan, 10 Dec 2026): Los Angeles harbour ship movements from the San Pedro News Pilot "Ship Arrivals, Departures" (Marine Exchange), 9 July 1948
  (https://cdnc.ucr.edu/?a=d&d=SPNP19480709.1.10; scan in private us_boats/). Arrivals Fri 9 / Sat 10 July, ships in port, sailing dates and next ports, like the ocean-liner
  work. Brendan added 1, 2, 3, 5, 6, 7 and 8 July (spnp_1948-07-*_ships.png). Next: work out which ships carried passengers. Not started.
- [ ] Vancouver Sun, 5 July 1948, p. 10 ads (Brendan, 10 Dec 2026; ProQuest docview 2240287572; scans private bc_boats/vansun_1948-07-05_*). Checked against the map, not built:
  Union Steamships day trips agree (Lady Alexandra Tue 9.00 / 6.15; Capilano Squamish 9.30, back 3.45 / ~7.00; Bowen Tue lv 5.00 p.m.). Differences: (1) Tue July 6 Sechelt:
  Lady Cynthia direct and Lady Cecilia via Gibsons, both 9.30 a.m.; Lady Cecilia leaves Sechelt 4.30 p.m., Gibsons 5.00, Vancouver 7.15. The map has Lady Cecilia going north to
  Stuart Island that Tuesday (bu6a) and no Lady Cynthia: a special that week, or Route 6 run by the Cynthia? (2) Wed July 7 special afternoon Bowen: Vancouver 2.00 p.m., back from
  Bowen 6 and 9 p.m. (not on the map). Harbour Navigation Wigwam Inn excursions Tue-Thu July 6-8: Gore Ave. Dock 10 a.m. and 2 p.m., leave the Inn 3 and 6 p.m. ("two hours each
  way"); the map's weekday pattern is one boat (Scenic) up 10.00 and 5.30, down 7.00 a.m. and 2.00 p.m. Specials for those three days, or the summer weekday pattern?
