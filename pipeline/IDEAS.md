# Ideas

Things Brendan or Claude have thought of for the Digital Model Railway that are not planned work yet. TODO.md holds what is decided or waiting; this file holds what might be
done one day. When an idea is taken up, it moves to TODO.md (or straight into a version) and is struck from here with the version or date.
Started 27 November 2026 (Brendan: "an ideas md for things like this").

## Map and drawing
- **Interurban train icon**: Brendan is not satisfied with it; revisit (23 Oct 2026).
- **Label overlaps**: Montreal terminals, Toronto waterfront, Vancouver steamers (16 Nov 2026 review).
- **Light hill shading** behind the map (Brendan, 25 Dec 2026; not to be built yet). One faint picture layer in tiles under the water and track, faded out at town level, with an on / off button and its own
  strength in the dark view. Claude's estimates: about 500 m a pixel, 10 - 20 MB on the site; 250 m, 40 - 80 MB; a few hundred KB a view; next to no cost while trains run. Elevation: NOAA ETOPO or USGS (free), but
  the file must come from Brendan or the site be allowed in his settings. The risk is legibility: thin lines, the C. & O.'s yellow mine branches most. Start with a sample: West Virginia and the Fraser Canyon.
- **Two-colour liveries** (Brendan, 26 and 31 Dec 2026; test pictures of Los Angeles and Washington made, nothing on the map). The second colour fills the dashes of the track and runs as a band along the cars; on
  electric track an unbroken stripe down the middle. In the high-level views the lines keep the first colour only; the second shows on zooming in (already so past about 600 km across: DOT_K; perhaps sooner).
  First / second colour (light mode): S.P. #b5231f / #ff9a2e (Daylight); U.P. #f2b200 / #6f767c (Armour yellow, grey); Santa Fe #1c419c / #ffc72c (or warbonnet #d0142c / #d5dadf: too near the S.P. and Pacific Electric);
  B.&O. #1f3f9e / #a9b7c6; P.R.R. #74232c / #dcb458 (Tuscan red, buff gold); R.F.&P. #0f2350 / #dfe5ec; W.&O.D. #e8641b / #1c1a18; Southern #1c6b3c / #e6bd3c (Virginia green, gold).
  Dark mode: S.P. #e2503f / #ffab45; U.P. #ffc929 / #6b7278; Santa Fe #5b86ea / #ffd84d; B.&O. #5f86ec / #c3cfdb; P.R.R. #a83a46 / #f0cc74 (turns salmon from afar: to be mended); R.F.&P. #3557ae / #f4f7fb;
  W.&O.D. #ff7f35 / #1c1a18; Southern #36a866 / #ffd95a. Timed: no slower to draw. First tried on the Virginian (V531). Easiest next: the railways with a second colour on their cars (Spokane International, White Pass, Fort Dodge, Bamberger). Code: commit "Version 531", page_template.html renderBase, the line for owner 'vgn'.

- **2026 against 1948** (Brendan, 1 Jan 2027: "an idea to hold on to"). A switch on the page: the same view, day and clock with today's trains. The map writes GTFS and does not read it, so it wants an importer; a second data file, loaded only when asked for.
  Trains put on our track where the line survives, the feed's own shape elsewhere; stations of the two years matched (moved ones by hand); the week of 6 - 12 July 2026 (the same weekdays), from archived feeds. First intercity and commuter trains, then ferries; the lines of 1948 left as a faint grey ghost; trains per day then and now by station and line. Trial: Amtrak and VIA only.

## Panels and interaction (16 Nov 2026 review)
- Station boards in the station's own time, opening at the next departure.

## Building
- Ship schedule edits without the 6 1/2-minute lane rebuild.
