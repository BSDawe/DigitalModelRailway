"""New Haven, fourth part: the Massachusetts branches and Cape Cod (Official Guide, May 1948, Tables 24, 25, 27, 28, 35, 37, 38, 40, 41, 42 and 45; April 25, 1948; Brendan's images, private
repo scans/og1948_nh/), transcribed here (Claude). Same notation as nh_gen2.py. Each train merged from every table that prints it. Buses and the island steamers are not here.
Readings: Monday 5 July runs the holiday service; the summer trains (first trips in June) run. 'x change at Braintree': the train starts or ends there. Table 42's four stops without times (Atlantic,
Norfolk Downs, Wollaston, Quincy Adams) are estimated, their mileage Claude's. Its 'additional trains' that are other tables' trains are drawn once; the rest are 'Train', Quincy and the far end
estimated. No. 760 not Saturdays (Table 40; Table 41 has that sign at 762). Misprints entered as estimates: No. 721 Kingston 9.37, Cordage 9.42 (ten minutes later fits), No. 780 Monument Beach
10.35 (before Buzzards Bay 10.30). The evening Brockton train is 744 in Table 37, 774 in Table 41 (774 used).
Table 38: through trains New York - Taunton under the New York number, on to Hyannis under the next; the last number is the Woods Hole section from Buzzards Bay (Claude's reading of the triple numbers)."""
from nh_gen2 import write, stn, D, X, S, K, MS, TF, TS, MF, XK, KH, SS
from nh_gen3 import DAYS
for t in '''TAU 35.8 Taunton *|NBD 56.0 New Bedford *|NBW 56.8 New Bedford Wharf|FAL 52.7 Fall River *|EDD 10.9 East Dedham|STH 11.3 Stone Haven|DED 11.7 Dedham *|CTN 15.5 Canton|STG 18.9 Stoughton|NEA 22.7 North Easton *|RSL 6.4 Roslindale|BLV 7.2 Bellevue|HLD 7.7 Highland
WRX 8.1 West Roxbury|BHL 10.9 Bird's Hill|NDJ 12.0 Needham Junction *|NDM 12.7 Needham|NDH 13.6 Needham Heights *|CHR 13.8 Charles River|DOV 15.2 Dover|FRM 18.1 Farm Street|MFJ 19.3 Medfield Junction|CLQ 21.5 Clicquot|MLS 22.0 Millis|MDW 24.6 Medway|WMD 26.0 West Medway *
ATL 5.3 Atlantic|NFD 5.9 Norfolk Downs|WOL 6.6 Wollaston|QUI 8.0 Quincy *|QAD 8.9 Quincy Adams|BRT 10.1 Braintree *|EBR 11.3 East Braintree|WEY 11.9 Weymouth|WYH 13.3 Weymouth Heights|EWY 14.3 East Weymouth|HNG 17.2 Hingham|COH 21.7 Cohasset *|NSC 23.5 North Scituate|EGY 24.8 Egypt
SCI 26.6 Scituate|GBH 27.8 Greenbush *|SBR 11.4 South Braintree|SWY 14.9 South Weymouth|NAB 17.8 North Abington *|ABI 19.2 Abington|WHT 21.1 Whitman|SHN 24.6 South Hanson|MPT 27.1 Monponsett|KGN 33.3 Kingston|COR 35.4 Cordage|PLY 37.4 Plymouth *|RKL 19.3 Rockland|WHN 21.0 West Hanover *
BHI 12.9 Braintree Highlands|HBK 15.0 Holbrook|AVN 16.8 Avon|MTL 18.5 Montello|BRO 20.0 Brockton *|CMP 21.6 Campello|BDW 26.9 Bridgewater|SBW 30.5 South Bridgewater|MDB 34.6 Middleboro *|WAR 49.3 Wareham|ONS 51.3 Onset|BUZ 54.6 Buzzards Bay *|SDW 62.0 Sandwich
WBN 69.7 West Barnstable|BAR 73.3 Barnstable|YAR 75.8 Yarmouth|HYN 79.2 Hyannis *|MNB 56.4 Monument Beach|POC 58.2 Pocasset|CTM 60.1 Cataumet|NFA 61.3 North Falmouth|WFA 64.6 West Falmouth|FLM 68.4 Falmouth|WHO 72.0 Woods Hole *'''.replace('\n', '|').split('|'):
    c, m, n = t.split(' ', 2); p = n.endswith('*'); stn(c, float(m), n.rstrip('* ') + ', Mass.', int(p))
def col(stns, txt):
    """'num DAYS a|p time time ...' for a row of stations ('-' = no stop)"""
    o = []; st = stns.split()
    for l in txt.strip().split('\n'):
        l, _, nm = l.partition(' ='); n, d, m, *t = l.split(); assert len(t) == len(st), (n, d, len(t), len(st))
        o.append((n, DAYS.get(d, d), m, ' '.join(f'{s} {x}' for s, x in zip(st, t) if x != '-'), nm, 'GCT'))
    return o
O24 = 'SST BBY RDV CAN SHR EFO MAN TAU NBD NBW'
T24 = col(O24, '''803 X a 5.10 5.15 - 5.33/5.39 5.46 - 5.55/5.57 6.15/6.19 6.50 7.10
805 X a 7.45 7.50 p8.02 8.09 8.15 - 8.24/8.27 8.44/8.47 9.15 -
807 S a 8.30 8.34 - 8.52 8.58 - 9.07 9.23 9.50 -
809 X a 11.30 11.35 - 11.51 11.57 - 12.07/12.08 12.25/12.28 12.55 -
811 K p 1.40 1.45 - 2.03 2.08 - 2.18 2.35 3.03 -
813 TF p 4.08 4.13 - 4.32 - - y4.45 5.02/5.05 5.32 -
815 TS p 4.40 4.45 4.59@TF 5.06 5.14 5.22 5.27 5.43/5.45 6.12 -
821 MS p 5.15 5.20 - 5.37 5.43 - 5.52 6.08 6.35 -'''.replace('4.59@TF', '-'))
T24 = [(n, d, m, s.replace('BBY 4.45 ', 'BBY 4.45 RDV@TF 4.59 ') if n == '815' else s, a, b) for n, d, m, s, a, b in T24]
T24I = col('NBD TAU MAN SHR CAN BBY SST', '''804 TS a 5.50 6.20/6.23 6.40 6.51 6.57 7.15 7.20
806 D a 7.15 7.41 7.57 8.07 8.13 8.30 8.35
812 MF a 10.45 11.13 11.29 11.38 11.43 12.00 12.05
822 K a 11.05 11.33 11.49 11.58 12.03 12.20 12.25
814 X p 2.30 2.59/3.02 3.19/3.20 3.30 3.38 3.55 4.00
818 TS p 6.55 7.22/7.34 7.50/8.05 8.18 8.23/8.28 8.50 8.55
816 MS p 7.10 7.37 7.53 8.01 8.06 8.25 8.30
820 S p 9.00 9.27 9.44 9.53 9.58 10.15 10.20''')
TFR, TFRI = col('TAU FAL', '889 TS a 6.40 7.08\n897 K p 12.35 1.02\n895 TF p 5.13 5.40'), col('FAL TAU', '892 TS a 5.44 6.12\n894 TS p 6.43 7.13')
O25 = 'SST BBY MTH HYD RDV EDD STH DED'
T25 = col(O25, '''969 K p 12.40 12.44 - 12.56 1.00 1.03 1.05 1.08
973 TF p 2.35 2.39 - 2.51 2.55 2.58 3.00 3.03
977 TF p 4.21 4.26 4.35 4.39 4.43 4.46 4.48 4.51
995 TF p - - - - 5.05 5.08 5.11 5.14''')
T25I = col('DED STH EDD RDV HYD MTH BBY SST', '954 TS a 6.34 6.36 6.39 6.42 - - - -\n970 TS a 7.13 7.15 7.18 7.22 7.25 7.29 7.37 7.42')
T27 = col('CAN CTN STG NEA', '''851 X a 5.53 5.56 6.03 6.10
853 TS a 8.18 8.20 8.26 8.33
855 X a 10.55 10.57 11.03 11.10
857 X a 11.55 11.57 12.03 12.10
879 K p 12.55 12.57 1.03 1.10
859 X p 2.49 2.51 2.57 3.04
861 TF p 3.58 4.00 4.06 4.13
863 TF p 4.35 4.38 4.43 4.50
883 KH p 4.45 4.47 4.53 5.00
865 TS p 5.18 5.21 5.26 5.34
867 TF p 5.54 5.56 6.02 6.09''')
T27I = col('NEA STG CTN CAN', '''850 X a 5.30 5.37 5.43 5.45
852 TS a 6.15 6.23 6.30 6.33
854 TS a 7.04 7.12 7.19 7.22
870 TS a 7.55 8.02 8.08 8.10
856 X a 9.25 9.32 9.38 9.40
858 MF a 11.25 11.32 11.38 11.40
872 K a 11.35 11.42 11.48 11.50
860 X p 2.28 2.35 2.41 2.43
862 X p 3.20 3.27 3.33 3.35
866 TS p 5.02 5.09 - 5.16
868 TF p 5.37 5.44 5.50 5.52''')
O28 = 'SST BBY RSL BLV HLD WRX BHL NDJ NDM NDH'; WM = 'NDJ CHR DOV FRM MFJ CLQ MLS MDW WMD'
T28 = col(O28, '''929 TS a 7.39 7.43 7.52 7.55 7.57 7.59 8.05 8.09 8.12 8.15
949 TS a 11.20 11.24 11.35 11.37 11.39 11.41 11.47 11.50 11.53 11.56
957 K p 12.20 12.24 12.36 12.40 12.43 12.47 12.54 12.58 1.03 1.06
927 TF p 2.20 2.25 2.34 2.36 2.38 2.40 2.46 2.49 2.52 2.55
937 TF p 3.20 3.24 3.35 3.37 3.39 3.41 3.47 3.50 3.53 3.56
931 TF p 3.45 3.49 4.00 4.03 4.05 4.07 4.13 4.16 4.19 4.22
951 MF p 4.11 4.16 4.29 4.34 4.37 4.40 4.48 4.51 4.54 4.57
939 TF p 4.30 4.35 4.47 4.51 4.54 4.57 5.04 5.07 5.10 5.13
941 TS p 4.55 4.59 5.10 5.13 5.16 5.18 5.24 5.27 5.30 5.33
955 TF p 8.40 8.44 8.55 8.57 8.59 9.01 9.07 9.10 9.16 9.20
959 TS p 10.57 11.02 11.12 11.14 11.16 11.18 11.24 11.27 11.33 11.37''')
T28I = col('NDH NDM NDJ BHL WRX HLD BLV RSL BBY SST', '''926 TS a 5.56 5.59 6.02 6.05 6.11 6.13 6.15 6.17 6.30 6.35
914 MF a 6.33 6.36 6.39 6.42 6.48 6.50 6.52 6.56 7.08 7.13
928 TS a 6.54 6.57 7.00 7.03 7.09 7.11 7.13 7.15 7.28 7.33
938 TF a 7.10 7.13 7.16 7.19 7.25 7.27 7.29 7.32 7.45 7.50
940 TS a 8.20 8.23 8.30 8.33 8.38 8.40 8.42 8.44 8.55 9.00
930 TF a 9.21 9.24 9.27 9.30 9.36 9.38 9.40 9.42 9.55 10.00
944 TS p 12.05 12.08 12.15 12.18 12.24 12.26 12.28 12.30 12.45 12.50
932 TF p - - 5.30 5.33 5.39 5.41 5.43 5.46 6.00 6.05
960 TF p 9.26 9.29 9.36 9.39 9.45 9.47 9.49 9.51 10.03 10.08''')
TWM = col(WM, '''983 TS a 7.00 f7.04 f7.08 f7.14 f7.18 f7.23 f7.26 f7.31 7.34
987 K p 1.01 1.05 1.09 1.15 1.19 1.24 1.27 1.32 1.35
989 TF p 3.53 3.57 4.01 4.07 4.11 4.16 4.19 4.24 4.27
993 TF p 5.09 5.13 5.17 5.23 5.27 5.32 5.35 5.40 5.43''')
TWMI = col(' '.join(WM.split()[::-1]), '980 TS a 6.24 6.27 6.32 6.35 6.40 6.43 6.49 6.52 6.58\n982 TS a 7.53 7.56 8.01 8.04 8.09 8.13 8.19 8.23 8.27')
O35 = 'SST BRT EBR WEY WYH EWY HNG COH NSC EGY SCI GBH'
T35 = col(O35, '''645 MS a 8.15 8.37 - 8.42 - 8.48 8.55 9.03 9.05 9.08 9.12 9.15
665 TS a - 8.55 8.58 9.00 9.03 9.06 9.11 9.19 - - - -
667 TS a - 10.53 10.56 10.58 11.01 11.04 11.09 11.17 - - - -
681 K a 11.30 - 11.53 11.57 12.00 12.03 12.08 12.15 12.20 12.23 12.27 12.30
641 MS p 12.00 12.22 - 12.27 - 12.33 12.39 12.47 12.51 12.54 12.57 1.00
669 TF p - 12.48 12.50 12.53 12.56 12.59 1.04 1.12 - - - -
683 K p 12.28 - 12.48 12.51 12.54 12.57 1.02 1.10 1.15 1.18 1.22 1.25
671 TS p - 2.46 2.49 2.51 2.54 2.57 3.02 3.10 - - - -
673 TS p 3.32 - 3.54 3.57 4.00 4.05 4.11 4.19 4.23 4.27 4.31 4.34
675 TF p 4.13 - - - - - 4.46 4.55 4.59 5.02 5.07 5.10
691 TS p 4.20 4.41 4.45 4.48 4.52 4.57 5.02 5.14 5.18 5.21 5.26 5.29
677 X p 4.50 5.12 5.15 5.19 5.22 5.26 5.33 5.41 5.45 5.48 5.52 5.55
695 S p 5.00 5.20 - 5.26 - 5.33 5.41 5.47 5.50 5.53 5.57 6.00
697 TS p 6.15 6.46 6.49 6.53 6.57 7.00 7.06 7.15 7.19 7.23 7.27 7.30
663 X p 8.40 9.12 9.14 9.17 9.20 9.23 9.29 9.36 9.41 9.45 9.49 9.52
699 S p 9.00 9.22 - 9.26 - 9.33 9.41 9.47 9.50 9.53 9.57 10.00''')
T35I = col(' '.join(O35.split()[::-1]), '''660 TS a 5.30 5.33 5.37 5.40 5.46 5.54 5.59 6.02 6.05 6.08 6.11 6.35
682 TF a - - - - - 6.24 6.30 6.34 6.38 6.42 6.45 7.10
662 TF a 6.18 6.21 6.25 6.29 6.35 6.45 - - 6.57 - - 7.20
696 K a 6.20 6.23 6.27 6.30 6.35 6.43 6.48 6.51 6.54 6.58 7.02 7.20
678 X a 6.40 6.44 6.48 6.51 6.56 7.04 7.09 7.13 7.16 7.20 7.25 7.45
690 S a 6.45 6.48 6.52 6.55 6.59 7.06 7.11 - 7.19 - 7.23 7.45
664 TF a 7.00 7.03 7.07 7.10 7.15 7.23 - - 7.33 - - 7.55
626 K a 7.50 7.53 7.57 8.00 8.05 8.13 8.18 8.21 8.24 8.27 8.30 8.55
666 TF a 7.55 7.58 8.02 8.05 8.10 8.18 8.23 8.26 8.29 8.32 8.35 8.55
668 TS a - - - - 9.25 9.34 9.39 9.42 9.45 9.48 9.50 -
684 MS a 9.45 9.48 9.52 9.55 9.59 10.05 10.12 - 10.19 - 10.25 10.45
670 TS a - - - - 11.25 11.33 11.38 11.41 11.44 11.47 11.49 -
672 TF p - - - - 1.19 1.27 1.33 1.36 1.39 1.42 1.44 -
680 K p 1.30 1.33 1.37 1.40 1.45 1.53 1.58 2.01 2.04 2.07 2.10 2.30
686 MS p 2.45 2.48 2.52 2.55 2.59 3.06 3.12 - 3.19 - 3.23 3.45
674 TS p - - - - 3.17 3.25 3.30 3.33 3.36 3.39 3.41 -
688 MS p 6.45 6.48 6.52 6.55 6.59 7.06 7.12 - 7.19 - 7.25 7.45
698 TS p 8.00 8.03 8.07 8.10 8.14 8.37 8.42 8.45 8.48 8.51 8.55 9.20''')
O37 = 'SST BRT SBR SWY NAB ABI WHT SHN MPT KGN COR PLY'
T37 = col(O37, '''701 TS a 4.45 5.02 - 5.11 5.17 5.23 5.28 5.35 5.41 5.52 5.56 6.00
721 D a 8.30 8.53 8.58 9.05 9.11 9.16 9.22 9.28 9.33 ~9.47 ~9.52 9.59
705 TS a - 9.54 9.57 10.04 10.09 10.12 10.16 - - - - -
707 TF a - 11.52 11.55 12.02 12.07 12.10 12.14 - - - - -
733 K a 11.35 11.53 11.58 12.04 12.09 12.13 12.20 - - - - -
727 MS p 12.15 12.35 - 12.44 12.49 12.52 12.56 1.02 1.07 1.17 1.21 1.25
737 K p 12.22 - 12.43 12.50 12.55 12.58 1.02 1.10 1.16 1.26 1.30 1.34
709 TF p - 1.50 1.53 2.00 2.05 2.08 2.12 - - - - -
751 K p - 3.45 3.48 3.54 3.59 4.03 4.07 - - - - -
711 TF p - 3.46 3.49 3.56 4.00 - - - - - - -
713 TF p 3.35 - 3.57 4.05 4.10 4.14 4.20 4.28 4.34 4.44 4.49 4.54
715 TS p 4.17 - 4.41 4.51 4.58 5.03 5.11 5.18 5.24 5.36 5.41 5.46
715 Mon p 4.17 4.36 4.41 4.51 4.58 5.03 5.11 5.18 5.24 5.36 5.41 5.46
717 TS p 5.00 - 5.28 5.37 5.43 5.46 5.52 - - - - -
729 MS p 5.15 5.35 - 5.44 5.49 5.52 5.56 6.02 6.07 6.17 6.21 6.25
723 TS p - 6.50 6.54 7.01 7.06 7.10 7.15 - - - - -
753 TS p - 9.10 9.13 9.19 9.25 9.28 9.32 - - - - -''')
T37I = col('PLY COR KGN MPT SHN WHT ABI NAB SWY SBR BRT SST', '''702 TS a - - - - - 5.37 5.42 5.47 5.52 5.59 6.03 6.27
704 TS a 6.02 6.07 6.11 6.20 6.25 6.33 6.38 6.42 6.48 6.55 - 7.17
706 X a 6.35 6.40 6.44 6.53 6.58 7.06 7.10 7.14 7.20 7.26 - 7.48
730 S a 7.30 7.34 7.38 7.48 7.53 7.59 8.03 8.06 8.11 - 8.20 8.45
708 TS a - - - - - 8.25 8.28 8.32 8.37 8.44 8.47 -
710 TS a - - - - - 10.25 10.28 10.32 10.37 10.44 10.47 -
724 MS a 10.15 10.19 10.23 10.33 10.38 10.44 10.48 10.51 10.56 - 11.05 11.25
712 TF p - - - - - 12.19 12.22 12.26 12.31 12.38 12.41 -
734 K p - - - - - 2.10 2.14 2.17 2.22 2.29 2.32 2.50
714 TF p - - - - - 2.16 2.19 2.23 2.28 2.35 2.38 -
720 TS p 2.32 2.37 2.41 2.50 2.55 3.01 3.05 3.08 3.14 3.21 3.25 3.45
728 MS p 3.00 3.04 3.08 3.18 3.23 3.29 3.33 3.36 3.41 - 3.50 4.10
718 TS p 6.30 6.45 6.50 7.00 7.07 7.17 7.22 7.36 7.41 - 7.53 8.23
726 MS p 7.00 7.05 7.09 7.18 7.23 7.29 7.33 7.36 7.41 - 7.49 8.10
722 TS p - - - - - 8.10 8.15 8.19 8.24 8.31 8.35 -''')
THN = col('NAB RKL WHN', 'B3 TS a 6.03 6.08 6.13\nTrain K p 12.56 1.01 1.05\nTrain TF p 4.13 4.18 4.22\nTrain TS p 5.02 5.07 5.11\nTrain TS p 5.46 5.51 5.55')
THNI = col('WHN RKL NAB SWY SBR BRT', 'Train TS a 6.28 6.32 6.37 - - -\nTrain TS a 7.01 7.05 7.10 - - -\n716 TS p 5.57 6.01 6.06/6.10 6.17 6.21 6.24')
OCC = 'SST ATL NFD WOL QUI QAD BRT'; mi = lambda t: int(t.split('.')[0]) % 12 * 60 + int(t.split('.')[1]); hm = lambda v: f'{(int(v) // 60 - 1) % 12 + 1}.{int(v) % 60:02d}'
def local42(txt, inbound):
    o = []
    for l in txt.split('|'):
        n, d, m, *t = l.split(); e = [x.startswith('~') for x in t]; v = [mi(x.lstrip('~')) for x in t]
        for i in (1, 2): v[i] += 720 * (v[i] < v[i - 1])
        a = 8.0 if not inbound else 2.1; f = lambda x, lo, hi, x0, x1: '~' + hm(round(lo + (hi - lo) * (x - x0) / (x1 - x0)))
        q = lambda i: ('~' if e[i] else '') + hm(v[i])
        if not inbound: s = f"SST {q(0)} ATL {f(5.3, v[0], v[1], 0, 8)} NFD {f(5.9, v[0], v[1], 0, 8)} WOL {f(6.6, v[0], v[1], 0, 8)} QUI {q(1)} QAD {f(8.9, v[1], v[2], 8, 10.1)} BRT {q(2)}"
        else: s = f"BRT {q(0)} QAD {f(1.2, v[0], v[1], 0, 2.1)} QUI {q(1)} WOL {f(1.4, v[1], v[2], 0, 8)} NFD {f(2.1, v[1], v[2], 0, 8)} ATL {f(2.7, v[1], v[2], 0, 8)} SST {q(2)}"
        o.append((n, DAYS.get(d, d), m, s, '', 'GCT'))
    return o
T42 = local42('601 X a 4.25 4.44 4.50|603 TF a 5.05 5.20 5.26|651 X a 5.25 5.44 5.50|607 MF a 6.05 6.26 6.32|609 TS a 6.30 6.49 7.00|611 TS a 7.00 7.19 7.29|605 MF a 7.35 7.54 8.00|615 TS a 8.12 8.33 8.42|617 D a 9.15 9.34 9.40|619 TS a 10.15 10.33 10.45|621 D a 11.15 11.34 11.40|Train K a 11.50 ~12.09 ~12.15|625 TF p 12.15 12.33 12.45|627 X p 1.15 1.33 1.45|Train S p 1.15 ~1.34 ~1.40|629 TS p 2.15 2.33 2.43|631 D p 3.15 3.36 3.43|689 TF p 3.38 3.58 4.05|633 X p 3.56 4.19 4.26|Train TF p 4.26 ~4.45 ~4.51|Train S p 4.45 ~5.04 ~5.10|637 TF p 4.38 5.00 5.08|639 TF p 5.15 5.33 5.47|661 S p 6.15 6.33 6.46|643 TS p 7.20 7.39 7.45|Train MS p 8.00 ~8.19 ~8.25|Train S p 9.30 ~9.49 ~9.55|647 X p 9.42 10.00 10.15|649 D p 11.00 11.20 11.26', False)
T42 += col('SST QUI BRT', '693 K p 4.23 4.40 4.46') + col('SST BRT', '693 Tue,Wed,Thu,Fri p 4.23 4.46')
T42I = local42('602 X a 5.05 5.12 5.30|604 TF a 5.40 5.47 6.05|Train Mon a 6.10 ~6.17 ~6.35|606 TF a 6.35 6.43 7.05|750 K a 6.40 6.47 7.05|Train Mon a 6.55 ~7.02 ~7.20|608 TF a 7.07 7.13 7.32|636 K a 7.10 7.17 7.37|612 TF a 7.13 7.21 7.42|614 TS a 7.48 7.55 8.13|610 MF a 8.20 8.27 8.45|616 TS a 9.00 9.07 9.25|618 D a 10.00 10.07 10.25|620 TS a 11.00 11.07 11.25|692 S a 11.55 12.02 12.20|622 X p 12.00 12.07 12.25|624 TS p 12.55 1.02 1.20|628 D p 2.00 2.08 2.25|630 TS p 2.55 3.02 3.20|632 D p 4.00 4.11 4.32|634 X p 4.55 5.04 5.25|652 S p 5.25 5.32 5.50|638 TF p 5.55 6.02 6.20|642 XK p 7.00 7.12 7.30|644 TS p 8.05 8.12 8.30|654 MS p 8.40 8.47 9.05|656 S p 10.10 10.17 10.35|648 X p 10.30 10.37 10.55', True)
O41 = 'SST QUI BRT SBR BHI HBK AVN MTL BRO CMP BDW SBW MDB'; HY = 'WAR ONS BUZ SDW WBN BAR YAR HYN'; WH = 'MNB POC CTM NFA WFA FLM WHO'
C = lambda s: [(n, DAYS.get(d, d), m, t.partition(' =')[0], t.partition(' =')[2], 'GCT') for n, d, m, t in (l.split(' ', 3) for l in s.strip().split('\n'))]
T40 = col(O41, '''741 TS a 4.48 - 5.12 5.15 5.19 5.23 5.32 5.39 5.49 5.55 - - -
781 K p 12.30 12.50 12.57 1.00 1.05 1.09 1.13 1.16 1.21 1.25 - - -
743 TF p 4.33 - - 4.59 5.04 5.08 5.12 5.16 5.20 5.23 - - -
745 TS p - - 5.15 - 5.21 5.25 5.29 5.33 5.37 5.41 5.51 f5.57 6.06''') + C('''763 X a SST 7.25 BRT v7.43 BRO 7.57/7.59 BDW 8.10 SBW u8.17 MDB 8.25/8.30 WAR 8.50 ONS 8.55 BUZ 9.02/9.09 SDW 9.22 WBN 9.34 BAR 9.45 YAR 9.52 HYN 10.05
791 S a BUZ 9.08 SDW 9.22 WBN 9.34 BAR 9.41 YAR 9.48 HYN 10.05
773 X p SST 12.55 BRO 1.29 BDW 1.40 SBW 1.47 MDB 1.54/1.57 WAR 2.17 ONS 2.22 BUZ 2.27/2.32 SDW 2.45 WBN 2.57 BAR 3.03 YAR 3.09 HYN 3.17
769 TF p SST 2.48 BRO 3.23 BDW 3.33 MDB 3.44 WAR 4.03 ONS 4.08 BUZ 4.13/4.18 SDW 4.36 WBN 4.48 BAR 4.53 YAR 4.58 HYN 5.05
777 TS p SST 3.53 HBK 4.19 BRO 4.32 BDW 4.43 MDB 4.53/4.56 WAR 5.16 ONS 5.21 BUZ 5.27/5.33 SDW 5.48 WBN 5.59 BAR 6.05 YAR 6.10 HYN 6.20
779 MS p SST 6.30 BRO 7.03 BDW 7.15 MDB 7.25/7.30 WAR 7.50 ONS 7.55 BUZ 8.05/8.09 SDW 8.24 WBN 8.35 BAR 8.41 YAR 8.46 HYN 8.55''')
T40I = C('''740 TS a MDB 5.27 SBW f5.34 BDW 5.41 CMP 5.51 BRO 5.56 MTL 6.00 AVN 6.04 HBK 6.08 BHI 6.13 SBR 6.17 BRT 6.20 SST 6.45
742 TS a CMP 6.22 BRO 6.27 MTL 6.31 AVN 6.35 HBK 6.39 BHI 6.44 SBR 6.48 BRT 6.53 SST 7.14
760 TF a HYN 5.32 YAR 5.39 BAR 5.45 WBN 5.51 SDW 6.01 BUZ 6.14/6.17 ONS 6.22 WAR 6.27 MDB 6.46/6.48 SBW 6.54 BDW 7.00 CMP 7.09 BRO 7.15 MTL 7.19 HBK 7.25 SST 7.51
762 X a HYN 6.05 YAR 6.12 BAR 6.18 WBN 6.25 SDW 6.37 BUZ 6.51/7.00 ONS 7.05 WAR 7.10 MDB 7.28/7.31 BDW 7.41 BRO 7.52 SST 8.25
770 D a HYN 9.40 YAR 9.52 BAR 9.57 WBN 10.02 SDW 10.14 BUZ 10.27/10.35 ONS 10.41 WAR 10.46 MDB 11.05/11.08 BDW 11.19 BRO 11.30 SST 12.01
764 X a HYN 11.10 YAR 11.18 BAR 11.23 WBN 11.30 SDW 11.42 BUZ 11.55/12.00 ONS 12.06 WAR 12.11 MDB 12.30/12.32 BDW 12.42 BRO 12.53 SST 1.24
Train Mon p BUZ 4.25 ONS 4.32 WAR 4.38 MDB 4.57/5.01 BDW 5.12 BRO 5.23 SST 5.55
784 MS p HYN 4.00 YAR 4.08 BAR 4.13 WBN 4.18 SDW 4.29 BUZ 4.42/4.45 ONS 4.51 WAR 4.57 MDB 5.16/5.19 BDW 5.29 BRO 5.39 SST 6.12
774 TS p BRO 6.03 AVN 6.10 HBK 6.15 SBR 6.24 BRT 6.28 SST 6.58
766 TS p HYN 4.25 YAR 4.33 BAR 4.39 WBN 4.48 SDW 4.59 BUZ 5.16/5.27 ONS 5.32 WAR 5.45 MDB 6.04/6.08 BDW 6.19 BRO 6.31 BRT w6.46 SST 7.05
798 MS p HYN 7.10 YAR 7.18 BAR 7.23 WBN 7.30 SDW 7.40 BUZ 7.53/8.00 ONS 8.06 WAR 8.12 MDB 8.31/8.34 BDW 8.45 BRO 8.56 SST 9.28''')
T45 = C('765 S a SST 7.35 BRT v7.53 BRO 8.07 BDW 8.17 MDB 8.28/8.31 WAR 8.50 ONS 8.55 BUZ 9.02/9.11 MNB 9.14 POC 9.17 CTM 9.20 NFA 9.23 WFA 9.30 FLM 9.37 WHO 9.48') + col('BUZ ' + WH, '''793 X a 9.11 9.14 9.17 9.21 9.24 9.31 9.40 9.48
795 X p 2.35 2.38 2.41 2.44 2.47 2.54 3.02 3.10
799 TF p 4.21 4.24 4.28 4.32 4.35 4.42 4.51 5.00
797 TS p 5.36 5.41 5.46 5.50 5.53 6.00 6.07 6.15
789 MS p 8.12 8.16 8.19 8.21 8.24 8.31 8.39 8.47''')
T45I = C('782 MS p WHO 4.45 FLM 4.53 WFA 5.00 NFA 5.07 CTM 5.11 POC 5.14 MNB 5.17 BUZ 5.20/5.23 ONS 5.29 WAR 5.35 MDB 5.54/5.56 BDW 6.06 BRO 6.16 SST 6.45') + col(' '.join(('BUZ ' + WH).split()[::-1]), '''790 X a 6.20 6.28 6.35 6.42 6.45 6.48 6.52 6.55
780 D a 9.50 9.58 10.06 10.14 10.18 10.21 ~10.25 10.30
792 X a 11.15 11.23 11.30 11.37 11.41 11.44 11.48 11.52
794 TS p 4.40 4.51 4.58 5.05 5.09 5.12 5.15 5.19
786 MS p 7.12 7.20 7.28 7.35 7.39 7.43 7.46 7.50''')
DC, NP, NC = 'Day Cape Codder', 'Neptune', 'Night Cape Codder'; ExF = 'Mon,Tue,Wed,Thu,Sat,Sun'
TNY = [('110', 'Fri', 'p', 'NY 11.40 NEW e1.38 TAU 4.54', NC, 'GCT'), ('108', 'Fri', 'p', 'NY 3.35 NEW e5.12 PRO e7.16 TAU 7.50', NP, 'GCT'), ('104', X, 'a', 'NY 9.35 125 e9.45 STA e10.22 NEW e11.14 NLO e12.12 PRO e1.23 TAU 1.59', DC, 'GCT'),
       ('106', S, 'a', 'NY 8.20 125 e8.30 STA e9.07 NEW e10.00 NLO e10.56 PRO e12.09 TAU 12.46', DC, 'GCT')]
TNYI = [('113', 'Fri', 'a', 'TAU 9.47 PRO y10.26 NLO y11.37 NEW y12.33 STA y1.24 125 y2.02 NY 2.12', DC, 'GCT'), ('105', ExF, 'a', 'TAU 10.59 PRO y11.36 NLO y12.44 NEW y1.40 STA y2.30 125 y3.07 NY 3.17', DC, 'GCT'),
        ('107', S, 'p', 'TAU 5.54 PRO y6.29 NEW y8.35 STA y9.25 125 y10.05 NY 10.15', NP, 'GCT'), ('109', 'Mon,Fri', 'p', 'TAU 6.44 PRO y7.19 NEW y9.25 STA y10.18 125 y10.55 NY 11.05', NP, 'GCT'), ('111', MS, 'p', 'TAU 11.40 PRO y12.30 NEW y3.15 NY 5.20', NC, 'GCT')]
TCC = [('831', K, 'a', 'TAU 4.54 BUZ 5.50 YAR e6.38 HYN 6.45', NC, 'GCT'), ('843', 'Fri', 'p', 'TAU 7.50 BUZ 8.40 YAR 9.22 HYN 9.30', NP, 'GCT'), ('835', X, 'p', 'TAU 1.59 BUZ 2.48 YAR 3.30 HYN 3.40', DC, 'GCT'), ('839', S, 'p', 'TAU 12.46 BUZ 1.35 YAR 2.17 HYN 2.25', DC, 'GCT')]
TCCI = [('846', 'Fri', 'a', 'HYN 8.10 YAR 8.19 BUZ 9.00 TAU 9.47', DC, 'GCT'), ('832', ExF, 'a', 'HYN 9.20 YAR 9.28 BUZ 10.12 TAU 10.59', DC, 'GCT'), ('836', S, 'p', 'HYN 4.15 YAR 4.25 BUZ 5.08 TAU 5.54', NP, 'GCT'), ('840', 'Mon,Fri', 'p', 'HYN 5.05 YAR 5.13 BUZ 5.58 TAU 6.44', NP, 'GCT'),
        ('842', MS, 'p', 'HYN 9.30 YAR 9.39 BUZ 10.30 TAU 11.40', NC, 'GCT')]
TWH = [('833', K, 'a', 'BUZ 5.50 WHO 7.05', NC, 'GCT'), ('845', 'Fri', 'p', 'BUZ 8.40 WHO 9.20', NP, 'GCT'), ('837', X, 'p', 'BUZ 2.48 WHO 3.40', DC, 'GCT'), ('841', S, 'p', 'BUZ 1.35 WHO 2.25', DC, 'GCT')]
TWHI = [('848', 'Fri', 'a', 'WHO 8.15 BUZ 9.00', DC, 'GCT'), ('830', ExF, 'a', 'WHO 9.30 BUZ 10.12', DC, 'GCT'), ('834', S, 'p', 'WHO 4.30 BUZ 5.08', NP, 'GCT'), ('838', 'Mon,Fri', 'p', 'WHO 5.15 BUZ 5.58', NP, 'GCT'), ('844', MS, 'p', 'WHO 9.35 BUZ 10.30', NC, 'GCT')]
if __name__ == '__main__':
    R = lambda x: x[::-1]; B = dict(SST=0, BBY=1.1, MTH=6.3, HYD=8.4, RDV=9.6, CAN=14.9, SHR=18.1, EFO=22.6, MAN=24.9); N = dict(TAU=207.8, BUZ=237.9, YAR=259.1, HYN=262.5, WHO=255.3)
    def w(key, title, o, i, order, table, m=B):
        order = order.split(); write('nh_t' + key + 'o', title, o, order, table, miles=m); write('nh_t' + key + 'i', title + ' (return)', i, R(order), table, miles=m)
    w('024', 'Boston - Taunton - New Bedford', T24, T24I, O24, '23 and 24'); w('024f', 'Taunton - Fall River', TFR, TFRI, 'TAU FAL', '24'); w('025', 'Boston - Dedham', T25, T25I, O25, '25'); w('027', 'Canton Junction - North Easton', T27, T27I, 'CAN CTN STG NEA', '27')
    w('028', 'Boston - Needham Heights', T28, T28I, O28, '28'); w('028m', 'Needham Junction - West Medway', TWM, TWMI, WM, '28'); w('035', 'Boston - Braintree - Greenbush', T35, T35I, O35, '35 and 42'); w('037', 'Boston - Whitman - Plymouth', T37, T37I, O37, '37 and 42')
    w('037h', 'North Abington - West Hanover', THN, THNI, 'BRT SBR SWY NAB RKL WHN', '37'); w('042', 'Boston - Quincy - Braintree', T42, T42I, OCC, '42'); w('040', 'Boston - Middleboro - Hyannis', T40, T40I, O41 + ' ' + HY, '40, 41 and 42'); w('045', 'Boston - Buzzards Bay - Woods Hole', T45, T45I, O41 + ' WAR ONS BUZ ' + WH, '40, 41 and 45')
    w('038', 'New York - Providence - Taunton (Cape Codders)', TNY, TNYI, 'NY 125 STA NEW NLO PRO TAU', '38', N); w('038h', 'Taunton - Hyannis (Cape Codders)', TCC, TCCI, 'TAU BUZ YAR HYN', '38', N); w('038w', 'Buzzards Bay - Woods Hole (Cape Codders)', TWH, TWHI, 'BUZ WHO', '38', N)
