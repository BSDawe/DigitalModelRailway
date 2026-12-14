# CN Montreal District employee timetable No. 16 (20 June 1948) compared with the model

Source: CN Central Region, Montreal District Time Table No. 16, effective 12.01 a.m. Sunday 20 June 1948 (Brendan, 12 Nov 2026; scan, 39 pages).
Online: https://www.traingeek.ca/wp/rail-documentation/cn-docs/timetables/19480620-employee-timetable-16/ (TrainGeek page; Brendan, 13 Dec 2026); the PDF: https://www.traingeek.ca/files/19480620-ett-montreal-16.pdf.
Compared with the model's CN files, which come from the Official Guide of 25 April 1948. Passenger and mixed trains only (freight left out).
Lines in the United States (Lewiston, Norway and Berlin subdivisions; Island Pond - Norton; Massena - Helena) were not compared.

How to read the employee timetable: a time with **S** is a regular stop, **F** a flag stop, **L** leave, **A** arrive; a time with no letter is
the time the train passes (no stop). Stations below count as passenger stops only where some passenger or mixed train has S, F, L or A there.

The employee timetable is the summer timetable (20 June); the model is April. Train differences may be seasonal, not omissions.

## Done (Version 168, 13 Nov 2026)

All the stations below added with their stops (estimated times); the Montreal Nord locals, the Golden Lake - Pembroke numbers and the Oka
subdivision trains added or split as below. No. 84 was already in the model (on_cn_t077a.csv); 380 was the model's unnumbered Sunday train.

## Stations with stops that the model lacked

| Line (model file) | Station | Position | Stops |
|---|---|---|---|
| Sherbrooke sub. (on_cn_t059) | Morse | 5.8 mi east of Richmond (model mile ~80.1) | F: 601, 111, 11, 602, 12 |
| | Hillhurst | 5.3 mi west of Coaticook (~115.1) | F: 11, 111, 12, 112 |
| | Stanhope, Que. | last Canadian station, 3.9 mi beyond Dixville (~129.4, at the border) | F / S: 209, 17, 111, 11, 210, 16, 12, 112 |
| St. Hyacinthe sub. (on_cn_t059) | St. Hilaire East | 0.75 mi east of St. Hilaire | S / F: 39, 9, 11, 29, 37, 27; eastbound 10, 218, 22, 124, 24, 38, 12, 112, 30 |
| | Otterburn Park | 0.4 mi west of St. Hilaire | S: 23, 39, 11, 29, 37, 27 (F 9); eastbound 10, 218, 22, 124, 24, 38, 12, 112, 30 |
| | Montarville | between St. Basile le Grand and St. Bruno | F: 117, 39 (S), 9, 11, 111, 29, 37, 27; eastbound 10, 218, 22, 24, 38 (S), 30 |
| Hemmingford sub. (on_cn_t068h) | Cote Ste. Therese | 3.6 mi from St. Isidore Jct. | F: all four mixed |
| Massena sub. (on_cn_t068) | Ste. Philomene | 1.4 mi beyond St. Regis Pit, before Ste. Martine | F: 79, 80 |
| | Dewittville | between Ormstown and Huntingdon | F: 79, 80 |
| | Beaver Crossing | between Whites and Ste. Agnes | F: 79, 80 |
| Cornwall sub. (on_cn_t082 etc.) | none with stops (Turcot West, Willows, Munstor, Cornwall Jct., Alcem, Manitoba Yard: no passenger stops) | | |
| Alexandria sub. (on_cn_t060a) | (Soulanges is in the model) | | |
| Beachburg sub. (on_cn_t075b) | Bells Corners, Strathearn, Malwood | Ottawa (Federal) - Woodlawn | F: mixed 205 / 206 |
| | Clarendon | between Bristol and Portage du Fort | F: mixed 205 / 206 |
| | Forester's Falls | between Portage du Fort and Beachburg | F: 1, 2, mixed |
| | Hiam, Indian, Dahlia, Kathmore, Brawny, Acanthus | Pembroke Jct. - Brent | F: mixed 209 / 210 |
| | Radiant | between Lake Traverse and Brent | F: 1, 2, mixed |
| Renfrew sub. (on_cn_t076) | Bank Street (Ottawa) | 1.1 mi | 389, 89, 90, 390 pass through (timed) |
| | Graham Bay | 8.4 mi from Deep Cut | F: 389, 89, 90, 390 |
| | Goshen | between Glasgow and Renfrew | F: 389, 89, 90, 390 |
| | Renfrew Jct. | 1 mi beyond Renfrew | S: 389, 89; F: 90, 390 |
| | Ruby | between Golden Lake and Killaloe | F: 389, 89, 90, 390 |
| | Aylen Lake, L'Amable | Barrys Bay - Whitney | F: mixed 219 - 222 |
| Locksley sub. (on_cn_t076p) | Woito, Locksley, National Jct. | Golden Lake - Pembroke | F: 193, 194, mixed 155 / 156 (Dore Bay: flag, footnote) |
| Vankleek sub. (on_cn_t078a) | Green Lane | mile 18 | flag for 216 / 217 (footnote) |
| Grenville sub. (on_cn_t077a) | St. Placide, Carillon, Monalea, Watson, Argenteuil | St. Benoit - Stonefield | F: 82, 84 |
| Montfort sub. (on_cn_t070, t077) | Ste. Dorothee, Laval Links | Val Royal - St. Eustache | F: most suburban trains |
| | St. Augustin, Deux Montagnes | St. Eustache - St. Jerome | F: 91 (Deux Montagnes also 99) |
| | Filion, Lac Marois, Christieville, Lake Chevreuil | St. Jerome - Montfort | F: 91, 93, 95, 97, 99 |
| | Newaygo, Lake Chapleau | Montfort - Sixteen Island | F: 91, 93, 97, 99 (the model has Laurel, not in this timetable) |
| | Gray Valley, Rockway, Kasil | Intervale - Lac Remi | F: 91, 93, 95, 99 |
| L'Assomption sub. (on_cn_t064, t063) | Crabtree, Salome | Joliette - Paradis | S / F: 109, 113, 115, 215, 209, 110, 114, 116, 216 |
| | St. Paul l'Ermite | between Presqu'ile and Charlemagne | S: most trains |
| | Riviere des Prairies | between Pointe aux Trembles and Montreal Nord | F: most trains |
| | Montreal Nord, Ste. Gertrude, Pie IX, St. Vital, Sault au Recollet, Ahuntsic | Montreal Nord - Gohier | S / F (and the Montreal Nord locals below) |
| Rawdon sub. (on_cn_t063) | St. Georges | 4.1 mi from Paradis | F: all six |

## Trains in the employee timetable that the model lacks

| Train | Days | Run | Note |
|---|---|---|---|
| 132 | ex Sat | Montreal 11.?? p.m. - St. Hyacinthe 11.58 p.m. - Drummondville sub. | to Quebec? check the Official Guide |
| 84 | Sun | Hawkesbury 6.40 p.m. - Grenville sub. - Montreal | return of Sunday 83; the model has 83 but no return |
| 155 / 156 | ex Sun | mixed, Golden Lake - Pembroke (Locksley sub.) | |
| 193 / 194 | ex Sun | Golden Lake - Pembroke passenger | the model has the 89 / 90 connection columns; same service? |
| 162, 164, 170, 172 / 163, 165, 171, 173 | ex Sun (172, 173 ex Sat & Sun) | Montreal Nord - Gohier - Montreal (Central), locals | not in the model |
| 380 | Sun | Montfort sub. southward suburban | |

## Days that differ (probably the summer timetable)

- 30 (Montreal - St. Hyacinthe): daily (model Mon - Fri, with 230 on Saturday).
- 280 (Cornwall sub. suburban, eastward): daily (model Sunday).
- 621 (Valleyfield - Coteau): daily (model ex Sun); 622 daily (model ex Sun); the model's 623 / 624 (Sunday) are not in the employee timetable.
- 100 (Montfort sub.): reads "Sun. only" (model daily except Monday); small print, to check.

## Matches

Sherbrooke, St. Hyacinthe, St. Judes, Hemmingford, Granby, Lemoyne, Rouses Point, Massena, Cornwall, Alexandria, Beachburg, Renfrew,
Vankleek, Oka, Montfort, L'Assomption and Rawdon trains otherwise match the model's trains and days. The Oka subdivision numbers its
trains 381 - 399 / 382 - 398 between Oka Jct. and Calumet Beach; the model runs the Montfort subdivision's numbers through to Calumet Beach
(the same 13 northward and 12 southward trains).
