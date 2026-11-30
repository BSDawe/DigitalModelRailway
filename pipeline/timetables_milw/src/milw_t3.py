import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''1642 Missoula*
1651 Primrose
1657 Frenchtown
1668 Soudan
1673 Alberton
1680 Cyr
1688 Tarkio
1696 Cobden
1704 Superior*
1710 Ashmore
1717 St. Regis
1726 Drexel
1730 Henderson
1732 DeBorgia
1736 Haugan
1741 Saltese
1750 East Portal
1752 Roland
1757 Adair
1761 Falcon
1774 Avery*
1779 Ethelton
1786 Marble Creek
1796 Calder
1807 St. Joe
1819 St. Maries*
1825 Ramsdell
1831 Pedee
1838 Plummer Junction
1844 Worley
1851 Setters
1858 Manito
1879 Spokane*
1896 Cheney
1941 Marengo
1950 Ralston
1965 Lind
1977 Roxboro
1987 Warden
2000 Othello*
2009 Taunton
2015 Corfu
2025 Smyrna
2038 Beverly
2067 Kittitas
2074 Ellensburg*
2080 Thorp
2089 Horlick
2099 Cle Elum*
2110 Easton
2119 Whittier
2128 Hyak
2130 Rockdale
2136 Bandera
2141 Garcia
2150 Cedar Falls
2154 Barneston
2161 Landsburg
2163 Noble
2166 Maple Valley
2170 Cedar Mountain
2177 Renton
2179 Black River
2189 Seattle*
2198 Kent
2203 Auburn
2210 Sumner
2212 North Puyallup
2220 Tacoma*'''
ST = stations(S, lambda i: ('Mont.', 'MT') if i <= 16 else ('Idaho', 'ID') if i <= 30 else ('Wash.', 'WA'), lambda i: 'M' if i < 20 else 'M/P' if i == 20 else 'P')
SRC = 'Official Guide, May 1948, Table 3, February 22, 1948'
T = [
 train(ST, 'No15', '15', 'down', 'daily', 'p', 'The Olympian Hiawatha', {0:'8.19',20:'ar 11.30p / lv 10.35p',32:'ar 1.45 / lv 1.55',39:'ar 4.45 / lv 5.00',45:'6.57',48:'ar 7.31 / lv 7.31',61:'9.53',63:'ar 10.30 / lv 10.45',68:'11.45'}, SRC, extra=' Pacific time', links='same 15 at Missoula (Table 2)'),
 train(ST, 'No17', '17', 'down', 'daily', 'p', 'The Columbian', {0:'2.50',8:'4.19',14:'o5.18',20:'ar 6.53p / lv 6.03p',23:'f6.44',24:'f7.01',25:'7.25',28:'8.01',29:'8.11',32:'ar 9.15 / lv 9.40',33:'10.14',34:'11.13',35:'f11.27',36:'11.45',37:'f12.05',38:'f12.20',39:'12.55',41:'o1.14',42:'o1.25',43:'1.44',44:'2.58',45:'3.11',46:'o3.23',48:'ar 3.58 / lv 3.58',49:'o4.18',51:'o4.53',52:'o5.00',55:'5.53',59:'o6.30',61:'6.45',63:'ar 7.30 / lv 7.50',64:'y8.20',65:'y8.28',66:'8.40',67:'y8.44',68:'9.05'}, SRC, extra=' Pacific time', links='same 17 at Missoula (Table 2)'),
 train(ST, 'No16', '16', 'up', 'daily', 'p', 'The Olympian Hiawatha', {68:'1.30',63:'ar 2.30 / lv 2.45',61:'3.06',48:'ar 5.01 / lv 5.01',45:'5.33',39:'7.35',32:'ar 9.55 / lv 10.15',20:'ar 1.20a / lv 2.25a',0:'5.49'}, SRC, extra=' Mountain time', links='same 16 at Missoula (Table 2)'),
 train(ST, 'No18', '18', 'up', 'daily', 'p', 'The Columbian', {68:'8.45',67:'y8.58',66:'9.02',65:'y9.12',64:'y9.20',63:'ar 10.00 / lv 10.30',61:'10.54',59:'o11.12',55:'11.40',52:'o12.25',51:'o12.32',49:'o12.58',48:'ar 1.15 / lv 1.15',46:'o1.42',45:'1.54',44:'2.08',43:'3.15',42:'o3.35',41:'o3.50',39:'4.27',38:'f4.42',37:'f4.52',36:'5.13',35:'f5.33',34:'6.00',33:'6.56',32:'ar 7.30 / lv 8.00',29:'8.58',28:'9.10',25:'9.48',24:'f10.08',23:'f10.27',20:'ar 11.15a / lv 12.25p',14:'1.45',8:'2.40',0:'4.01'}, SRC, extra=' Mountain time', links='same 18 at Missoula (Table 2)'),
]
head = ['Milwaukee Road, Table 3, Chicago - Milwaukee - St. Paul - Minneapolis - Gallatin Gateway - Butte - Spokane - Seattle - Tacoma, continued from Table 2 (Official Guide, May 1948,',
 "page 985; table dated February 22, 1948; Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t002c.png, printed sideways). Missoula - Seattle - Tacoma.",
 'MOUNTAIN TIME to Avery, PACIFIC TIME from Avery (Avery tz M/P: both printed). Miles from Chicago; Seattle - Tacoma printed from Seattle (0 - 38) and entered as 2189 + that. NOT BUILT YET.',
 '"Electrically Operated" Missoula - Avery and Othello - Seattle (bracketed in the table).',
 'Arrive / leave rows (Alberton, Avery, Spokane, Cle Elum, Seattle) entered as one row; up trains read the lower row as the arrival. Black River is printed twice (Seattle line,',
 '2179, and Tacoma line, 9 from Seattle): no train stops at either; entered once.',
 'Signs kept as printed where a letter: f stops on signal; o (stops to take or leave revenue passengers for or from Spokane and beyond and to take or leave revenue passengers',
 'for or from Seattle or beyond); y (stops on signal to take or leave revenue passengers). Signs without a letter dropped from the time: colon (stops to take or leave revenue',
 'passengers for or from Spokane or beyond): Superior, Nos. 17 and 18; square-root sign (stops to take or leave revenue passengers for or from west of Spokane, or for or from',
 'Missoula and east): Plummer Junction and Worley, Nos. 17 and 18; square (from or for beyond Harlowton, or for or from Spokane or beyond): Haugan, No. 18; Psi on No. 15 Othello',
 '5.00 ("Arrives 4.45 a.m."): entered ar 4.45 / lv 5.00. Squares with no time (No. 17 Primrose - Falcon, No. 18 likewise): not entered.',
 '"Rail-Auto Service available at this point" (car sign) at Missoula, Spokane, Seattle, Tacoma.']
write('milw_t003.csv', head, ST, T)
