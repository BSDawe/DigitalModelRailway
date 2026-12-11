# Reading a printed railway timetable: instructions for the transcriber

You will be given a scan or photo of one table from a 1940s railway timetable (an Official Guide page or a railway's public timetable). Copy it
exactly into the text format at the end. Someone else will check your work and turn it into data. Copy what is printed; do not interpret, correct
or complete it.

## The rules

1. **Copy, don't interpret.** Write every time, mileage, mark and station name as printed. Never work out a missing time, never "fix" a time that
   looks wrong, never move a value to the row where you think it belongs. If something looks wrong, copy it as printed and mention it in UNSURE.
2. **One printed row, one output row.** Read across each row with a ruler-like eye: the station name, its mileage and every train's cell on that
   same printed line. The most common mistake is a cell slipping up or down one row. Be most careful where:
   - a station name wraps onto two lines (e.g. "Corner of the Beach (Coin / du Banc)"): the times sit on one of the two lines. Give the station
     one row, with the times from whichever line they are printed on, and check the next station's row starts on the next time.
   - there is a run of rows with no times ("..", "–" or blank): count them. After a run, check the next time lands on the right station.
3. **Every cell gets a value**, from this list:

   | Printed | Write |
   |---|---|
   | a time, e.g. 10.05 | the time with a or p: `10.05a` |
   | a time with a flag mark (f, or a small italic f that can look like / or a slash): f10.05, 10f05, /10.05 | `f10.05a` |
   | a flag mark with no time | `f` |
   | any other small sign or reference letter by a time (v, s, x, ‡, †, a box, a dot) | the time, then the sign in brackets: `10.05a[v]`; a sign with no time: `[v]` |
   | ".." , "...", "–", "—" or a vertical line (the train does not stop) | `-` |
   | nothing at all (blank: the train does not run on that part of the table) | leave the cell empty |
   | "Ar." or "Dp." beside a time | `ar 8.55a` / `lv 9.30a` |

4. **A.M. and P.M.** Tables mark them at the top and bottom of each column, and often switch type (light face A.M., **bold** P.M.) or print
   "A.M."/"P.M."/"Noon"/"Night" inside the column where it changes. Track the change down each column and put `a` or `p` on every time.
   12.xx after 11.xx a.m. is `p`; 12.xx after 11.xx p.m. is `a`. If you cannot tell, write your best guess and add `?`.
5. **Stations with two rows (arrive and depart).** Some stations print two lines, e.g. "12.8 Ar } MATAPEDIA, QUE. {Dp" and ".0 Dp } { Ar". Give
   that station ONE row with both times in each cell: `ar 8.55a / lv 9.30a`. Reading up (right-hand columns), the labels are on the right and run
   the other way: the lower time is the arrival, the upper the departure. Always write the earlier time as `ar` and the later as `lv`.
   The mileage often restarts at .0 on the second line (a new section): put the restarted mileage in `mile2`.
6. **Doubt.** If a figure or mark is hard to read, write your best reading followed by `?` (e.g. `11.02p?`, `f?`) and list it under UNSURE with
   the row and train. Flag marks are small and easily missed: if a time looks like it might have a mark before it or inside it (10f25), say so.
7. **Headers and footnotes.** Copy each train's column heading (number, name, days line, e.g. "Sun. only", "Ex. Sun.", "Daily", signs) into its
   TRAIN line, and every footnote and sign explanation printed with the table into SIGNS / NOTES, word for word.
8. **Links between trains (record them, don't act on them).** Wherever the table shows that a train continues, splits or merges, put it on its TRAIN line
   as `links="..."`, one or more entries separated by `;`, each `<kind> <other train number> at <station as printed>`:
   - `same 102 at Hamilton`: the same train goes on under another number (one column with the number changing part way, as CN Table 79 at Hamilton).
   - `section of 83 at Hamilton`: this train is a section that splits off No. 83 there (it starts where it leaves the other train).
   - `has section 86 at Hamilton`: the other side of the same split, on the main train's line.
   - `joins 6 at Hamilton` / `joined by 95 at Hamilton`: this train is added to another, or another is added to it.
   - `cars 77 at Springfield`: through cars (a sleeper, a coach) go from or to the other train there.
   Add days in brackets when the link holds only on some days (`section of 101 at Coteau (Sun.)`). Copy the wording that tells you so into NOTES
   ("Sections from Allandale ...", a column heading "75-83", "through sleeper Montreal - Halifax"). If the other train is in another table, give its
   number and the table if printed. If you are unsure whether two columns are one train, write the link with `?` and say so in UNSURE.
   The tables themselves are often unclear about through trains, through cars and plain connections. The authoritative source is the list of
   through trains and car services (sleeping, parlor, dining and coach cars by train) that accompanies most railways' Official Guide entries: when it
   is supplied, transcribe it in full as its own table (below) and treat the links you read from the timetable columns as provisional.

   **Car-service lists.** Copy each entry as one line: `CARS <train number(s) and name as printed> | <car type> | <from> - <to> | <via / with trains
   as printed> | <days if printed>`, word for word, plus any footnotes. Don't merge or interpret entries.
9a. **Signs belong to their page** (Brendan, 11 Dec 2026). The same sign can mean different things on different pages, and Brendan always sends each
   page's "Explanation of Signs". Read every sign only from the key printed for that page (or the key that names the page, e.g. "Pages 188-189"); copy that
   key into the file's header, one key per page if the table spans pages with different keys. A sign missing from its page's key may be filled in from another page's key, but only as a
   gap-filler: say which page the meaning came from, and list it in the doubts list. (Brendan sends tables in one-page chunks with their keys to avoid this.)
9. **Do not leave anything out.** Every station row, including rows where no train stops, and every train column, including ones that only run on
   part of the table. Connections printed in the table (e.g. "Quebec (via ferry)") are rows too.

## The output format

Plain text, exactly this shape. Use commas between cells; put a station name in double quotes if it contains a comma.

```
TABLE: <railway> <table number> | <title as printed> | <time zone as printed> | <source, page, date>
READ: <which train columns read down and which read up, as printed>
TRAIN <column number as printed> | dir=down or up | heading="<number, days line and signs as printed>" | name="<train name if printed>" | links="<rule 8, if any>"
TRAIN ... (one line per train column, left to right)
SIGNS: <each sign and its meaning, as printed in the table's legend>
NOTES: <footnotes, word for word>
UNSURE: <row / train: what is unclear>; <...>   (write UNSURE: none if nothing)
mile,mile2,station,<train>,<train>,...
<rows, top to bottom>
```

- `mile`: the mileage as printed (keep `.0` as `0.0`). `mile2`: only when a station's second line restarts the count; otherwise empty.
- `station`: the name as printed, with any second name in brackets as printed: `Cross Point (Pte à la Croix)`. Keep accents. Keep the
  province or state if printed (`Campbellton, N.B.`). Leave out the dot leaders and any table-reference number after the name, but put it in
  NOTES (e.g. "Matapedia: see Table 30").
- Train columns in the same left-to-right order as the TRAIN lines, headed by the train number (`72`, `36`, ...). Two columns with the same
  number: add a letter (`36`, `36b`).

## Example (the top of CN Table 40, April 1948)

```
TABLE: CN 40 | Campbellton – Matapedia – New Carlisle – Gaspe | Eastern Time – Heure de l'Est | CN Public Timetable, April 1948, p. <n>
READ: 72 and 36 read down; 35 and 71 read up
TRAIN 72 | dir=down | heading="72 Sun. only A.M." | name=""
TRAIN 36 | dir=down | heading="36 Ex. Sun. A.M." | name=""
TRAIN 35 | dir=up | heading="35 Ex. Sun. P.M." | name=""
TRAIN 71 | dir=up | heading="71 Sun. only P.M." | name=""
SIGNS: f stops on signal; ▲ (key not printed with the table)
NOTES: Matapedia: Table 30.
UNSURE: Chandler / 71: 11.02 or 11.00; Janin / 36: f or ..
mile,mile2,station,72,36,35,71
0.0,,"Campbellton, N.B.",lv 8.25a,lv 8.25a,ar 5.20p,ar 6.05p
12.8,0.0,"Matapedia, Que.",ar 8.55a / lv 9.30a,ar 8.55a / lv 9.40a,ar 4.25p / lv 4.40p,ar 5.10p / lv 5.25p
4.7,,Sellars,-,f,f,-
12.8,,Cross Point (Pte à la Croix),f9.54a,10.05a,3.55p,f4.40p
22.1,,Pointe à la Garde,-,f10.25a,f,-
26.7,,Escuminac,f10.23a,f10.35a,f3.25p,f4.14p
...
173.3,,Corner of the Beach (Coin du Banc),-,f,f,-
177.4,,Barachois,4.49p,6.35p,7.55a,f9.30a
202.3,,"Gaspé, Que.",ar 5.50p,ar 7.45p,lv 6.45a,lv 8.30a
```

## Before you hand it in

- Count the station rows in your output and on the page: the same?
- For each train, read its column top to bottom on the page and in your output: the same values in the same order, every flag mark kept?
- Times in each column should run steadily one way (down columns get later going down; up columns get later going up). A time that breaks the
  order usually means a slipped row or a missed A.M./P.M. change: look again, and if it really is printed that way, copy it and say so in UNSURE.

## Check mode: comparing a scan with a table already transcribed

When you are also given an existing transcription of the same table (a CSV, from another timetable such as the Official Guide), do not copy the
whole table. Read the scan and report only what differs, in this shape:

```
TABLE: <as above>
MATCHES: <stations and trains that agree, in a few words, e.g. "all 36 / 35 times Matapedia - Gaspe">
NEW TRAIN <number> | dir= | heading="..."         (a column not in the existing file: give its full column as rows below)
NEW STATION <mile>,<station>,<one cell per train, in the scan's column order>   (a row not in the existing file, between its neighbours)
DIFF <station> / <train>: scan <value> | file <value>
UNSURE: <as above>
```

Use the same cell values as the full format (`f10.05a`, `f`, `-`, `ar .. / lv ..`). The existing file uses the same notation; its `~` before a
time marks a time that was estimated, not printed: if the scan prints a time there, report it as a DIFF.
