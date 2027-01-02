# Water patched into the tiles, 24 December 2026

The tiles' water is Brendan's own layer (24 November 2026, not kept in the repository). Two parts are laid over it by `basemap/patch_water.py`,
which reads the finished shapes in `basemap/sources/water_patches.json`:

- **northeast**: the coast from Barnegat to Portsmouth, N.H., with New York and Boston harbours. The shoreline is GSHHS full resolution
  (Wessel & Smith; from the PyPI package `basemap-data-hires` 1.3.2), which sits 100 to 300 metres out, a different amount in each place; it was moved to fit
  the shorelines of the New York City borough boundaries (NYC Department of City Planning, by way of github.com/dwillis/nyc-maps) and the Boston
  neighbourhoods (City of Boston, by way of github.com/codeforamerica/click_that_hood), and elsewhere the Census Bureau's 1:500,000 county boundaries
  (`registration.py`). Those two cities' own outlines are the shore where they exist. Rivers and lakes inland stay as in Brendan's layer; the Providence, Taunton and lowest Raritan
  rivers, coarse in it, are drawn by hand to about their width.
- **yukon, tanana, nenana**: the Yukon in Alaska, the Tanana from Nenana down to it, and the Nenana, from the World Data Bank II river lines
  (`rivers_f` in the same package), given widths of about 660, 380 and 190 metres. The other rivers of Alaska are left out (Brendan, 23 December 2026).
- **yukon_lower, yukon_delta** (Version 501): below Koyukuk the two river lines are the Yukon's banks, not two channels, so there the river is the GSHHS outline (1 to 4 km wide, with its islands).
  In the delta: Kwikpak, Apoon and Kwiguk Passes from World Data Bank II; Akulurak Pass, the head of Alakanuk Pass and the Andreafsky up to St. Mary's drawn by hand, approximately (`alaska_yukon_lower.py`).
- **havana** (Version 506): Havana harbour and the coast from Cabañas to Cárdenas: the edge of the municipalities of Cuba, which is the shore with its wharves (OpenStreetMap, by way of geoBoundaries, CUB ADM2, ODbL;
  `havana_harbour.py`, which reads the finished tiles for the old shore: run it only on tiles without the patch).
- **little_creek** (Version 603): the inlet at Little Creek, Virginia, drawn by hand, approximately, for the ferry to Cape Charles.

The scripts here are the ones that made the shapes, kept as a record; their paths are to a working folder that is not in the repository.
