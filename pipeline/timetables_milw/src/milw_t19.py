import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Janesville*
8 Hanover
12 Orfordville
19 Brodhead*
25 Juda
34 Monroe*
42 Browntown
47 South Wayne
56 Gratiot
66 Darlington*
72 Calamine
82 Mineral Point*'''
ST = stations(S, lambda i: ('Wis.', 'WI'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 19, February 22, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(s): L = s.split(','); return {len(L) - 1 - k: v for k, v in enumerate(L) if v != '-'}
T = [
 train(ST, 'No91', '91', 'down', 'ex Sun', 'a', '', full('7.30,7.45,8.00,8.15'), SRC),
 train(ST, 'No117', '117', 'down', 'daily', 'a', '', full('11.30,f11.50,12.02,12.17,12.29,12.55,1.15,1.25,1.53,2.25,2.40,3.00'), SRC,
   links='section of 117 (The Varsity, Chicago *9.20 a.m., Table 16) at Janesville; joined by 21 (Milwaukee *8.20 a.m., Table 13) at Janesville (column 117-21)'),
 train(ST, 'No193', '193', 'down', 'TTS', 'p', '', {5:'1.25',6:'2.00',7:'2.20',8:'3.25',9:'4.00',10:'4.30',11:'5.00'}, SRC, kind='mixed'),
 train(ST, 'No6', '6', 'up', 'ex Sun', 'p', '', rev('1.40,2.05,2.25,2.55,3.18,3.33,4.05,4.25,4.45,5.00,f5.10,5.35'), SRC, links='joins 118 (The Marquette) at Janesville (to Chicago 7.50 p.m., Table 16, and Milwaukee 8.15 p.m., Table 13; column 6-118)'),
 train(ST, 'No24', '24', 'up', 'Sun', 'p', '', rev('3.05,3.17,3.30,3.53,f4.13,f4.23,4.43,f4.58,5.10,f5.21,f5.30,5.45'), SRC, links='joins 118 at Janesville (column 24-6-118)'),
 train(ST, 'No194', '194', 'up', 'MWF', 'a', '', {11:'6.45',10:'7.05',9:'7.35',8:'10.30',7:'10.50',6:'11.10',5:'11.40'}, SRC, kind='mixed'),
]
head = ['Milwaukee Road, Table 19, Chicago - Janesville - Mineral Point (Official Guide, May 1948, page 990; table dated February 22, 1948; Brendan\'s image, 30 Nov 2026; scan in',
 'the private repo, scans/og1948_milw/milw_t019.png). CENTRAL TIME. Miles from Janesville. NOT BUILT YET.',
 'Not entered: Chicago - Janesville (No. 117 *9.20 - 11.25 a.m.; No. 118 Janesville 5.57 - Chicago 7.50 p.m.: Table 16) and Milwaukee - Janesville (No. 21 *8.20 - 10.30 a.m.;',
 'No. 118 Janesville 5.58 - Milwaukee 8.15 p.m.: Table 13). No. 91 (dagger) ends at Brodhead. Nos. 193 and 194 mixed (Mix.): x Tuesday, Thursday and Saturday (No. 193, from',
 'Monroe); y Monday, Wednesday and Friday (No. 194, to Monroe). No. 24 section sign (Sunday only), No. 6 dagger. f stops on signal.']
write('milw_t019.csv', head, ST, T)
