"""timetables_rfp/rfp_{rfp,acl,sal}.csv from timetables_rfp/richmond_1948.txt: the Richmond, Fredericksburg & Potomac's one table, a line for each railway whose trains it carries (Brendan's rule: a through train bears the onward railway's colour). python3 tools/rfp_gen.py"""
import csv, io, os, re
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'timetables_rfp')
ST = [('WA', 0, 'Washington (Union Station), D. C.', 1), ('PY', 6.9, 'Potomac Yard, Va.', 0), ('AX', 8.2, 'Alexandria, Va.', 1), ('AC', 17.8, 'Accotink, Va.', 0), ('LO', 21.1, 'Lorton, Va.', 0), ('OC', 24.1, 'Occoquan, Va.', 0), ('CH', 31.1, 'Cherry Hill, Va.', 0),
      ('QU', 34.7, 'Quantico, Va.', 1), ('WW', 39.1, 'Wide Water, Va.', 0), ('BR', 45.4, 'Brooke, Va.', 0), ('FR', 54.1, 'Fredericksburg, Va.', 1), ('SU', 62.0, 'Summit, Va.', 0), ('GU', 66.6, 'Guinea, Va.', 0), ('WO', 69.0, 'Woodford, Va.', 0), ('MI', 75.7, 'Milford, Va.', 0),
      ('PE', 80.5, 'Penola, Va.', 0), ('RU', 86.4, 'Rutherglen, Va.', 0), ('DO', 91.7, 'Doswell, Va.', 1), ('AS', 98.7, 'Ashland, Va.', 0), ('GA', 105.3, 'Glen Allen, Va.', 0), ('BS', 113.5, 'Richmond (Broad Street Station), Va.', 1), ('MS', 116.5, 'Richmond (Main Street Station), Va.', 1)]      # Potomac Yard: no miles printed, 6.9 by the track
WHO = dict(rfp='Richmond, Fredericksburg & Potomac', acl='Atlantic Coast Line, over the Richmond, Fredericksburg & Potomac', sal='Seaboard Air Line, over the Richmond, Fredericksburg & Potomac')
T, N = [], {}
for l in open(os.path.join(D, 'richmond_1948.txt')):
    if l.startswith('@note'): _, n, t = l.split(None, 2); N[n] = t.strip()
    elif l[0] != '#' and '|' in l:
        n, d, w, nm, c = [x.strip() for x in l.split('|')]; c = c.split(); T.append((n, d, w, nm, dict(zip(c[::2], c[1::2]))))
for w in WHO:
    t = [x for x in T if x[2] == w]; o = io.StringIO(); o.write(f'# {WHO[w]}: Washington - Richmond, Official Guide, May 1948, pages 596 - 597, table of April 25, 1948. Written by tools/rfp_gen.py from richmond_1948.txt. Eastern Standard Time.\n')
    for n, d, _, nm, c in t:
        note = f"{WHO[w]} No. {n}, {'daily except Sunday' if d == 'ex Sun' else 'daily'} (Official Guide, May 1948). {N.get(n, '')}".strip()
        o.write(f"#train col=No{n} num={n} dir={'down' if int(n) % 2 else 'up'} days=\"{d}\" kind=passenger name=\"{nm}\" note=\"{note}\"\n")
    W = csv.writer(o, lineterminator='\n'); W.writerow(['mile', 'station', 'principal', 'prov', 'tz'] + ['No' + x[0] for x in t]); used = {k for x in t for k in x[4]}
    for k, m, nm, p in ST:
        if k not in used: continue
        r = []
        for x in t:
            v = x[4].get(k, ''); s = list(x[4]); r.append(('lv ' if k == s[0] else 'ar ' if k == s[-1] else '') + v if v else '')
        W.writerow([m, nm, p, 'DC' if k == 'WA' else 'VA', 'E'] + r)
    open(os.path.join(D, f'rfp_{w}.csv'), 'w').write(o.getvalue()); print(w, len(t), 'trains', len(used), 'stations')
