# Transcribing a numbered Santa Fe table (Official Guide, May 1948)
The page is upright in /tmp/sf/<name>.png and small: crop with Pillow, enlarge 3 - 5 times (LANCZOS), save the crops in your own new directory /tmp/sf/w_<name>/ and Read them. Narrow strips: 8 - 14 rows, every strip with the station names
and mile column beside the figures (paste them together). Follow each column by its position, not by guessing: dotted columns are empty. Look at every row in two different crops. Copy, don't interpret.
LIGHT type = a.m., HEAVY type = p.m. (columns say A M / P M at head and foot). Doubtful figure: enlarge more; still doubtful: write the likeliest and say so in a # line with the station, train and the other reading.

One text file per page, lines:
    # page heading, date, time zone, and at the end # lines: explanation of signs complete, notes, connections, everything doubtful
    @table t01w Chicago - Kansas City
    @up                      (only if the block's trains read UP the page; the rows are still written in the printed order, top to bottom)
    @cols 11 23 25           (train numbers; no number printed = X1, X2 ...; a MIXED train ("Mix.", "Mixed") = M before the number)
    @code D D S              (days, one a column: D daily, S except Sunday, X except Saturday, R except Monday, N Sunday only, U Monday - Friday, K Saturday only, A Mon Wed Fri, B Tue Thu Sat; else day names joined by commas: Tue,Thu)
    @ap a p p                (a.m. or p.m. of each train's FIRST time in its direction of running)
    @end p p p               (a.m. or p.m. of each train's LAST time, if you can read it at the head or foot)
    @motor 25 13             (columns with "Motor." printed)
    @name 23 The Grand Canyon
    @tz C                    (before the rows printed in that clock: C Central, M Mountain, P Pacific; needed again where the page changes it)
    0 | Chicago | 9.30 12.01 .
    12.7 | McCook | - - .
    130.1 | Chillicothe ar | 11.35 2.40 2.52
    130.1 | Chillicothe lv | 11.35 2.40 2.55
Cells: a time 9.30 (no a / p), with the printed letter or sign in front (f10.16 flag stop; other signs by a short letter, explained in a # line); '-' the train passes (a dash, or a sign alone WITHOUT a time: a stop on condition; say in a # line which
sign at which trains); '.' not in this column (dots, or a train that does not run there). Number of cells = number of columns, always.
Miles go up or down steadily through a block, never both. ONE BLOCK PER ROUTE AND DIRECTION: where a page has two routes between the same places ("Via Great Bend" / "Via St. John"), a branch, or groups of rows for different lines, write each through
route as a block of its own (keys t02e, t02e_b, ...), with all its stations in order, and put every train in exactly one block, the one whose way it takes (a train that turns off at a junction ends its block there and goes on in another block under the
same number). Miles by the way of the block: when the printed miles are by the other way, work them out from the printed ones and say so.
Leave out: buses and motor coaches ("Motor Coach", "Bus", "S. F. Trailways", a sign that says so), ferries, freight-only trains, other railways' connecting trains, and the condensed repeats of trains beyond the table's own line (e.g. "Chicago" after "Kansas City" at the foot): name them in a # line.
Station names as printed without signs, "+", telegraph marks or table numbers; "Jct." for Junction. Names of trains by @name.
Check: python3 /home/claude/digitalmodelrailway/pipeline/tools/atsf_gen/gen.py YOURFILE  (prints odd speeds, wrong a / p; look again at the scan for each line it prints, correct misreadings, keep what is really printed and note it.)
Nothing else in the repositories may be touched. No web. Final reply: under 120 words: the file, and only the doubtful readings.
Signs of the small tables: square / psi-like fork / triangle / circled dot / "Mix." beside a number mean Mixed or Motor: the page's own key says which (they differ from page to page). Mixed = M before the number; Motor = @motor. A mixed run printed in part of a passenger column is a separate train
without a number (X1 ...; MX1 if mixed). s blocks (t45s) = the columns left of the miles, read down; n blocks (t45n) = the columns right of the miles, read up, with @up. "Freight service only", "temporarily discontinued", bus tables: no block, a # line.
