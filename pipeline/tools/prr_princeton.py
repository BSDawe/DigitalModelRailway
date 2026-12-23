D={'d':'1111111','ts':'0111110','sj':'1000001','xs':'1111110','tf':'0111100','sat':'0000010','sun':'0000001','mon':'1000000'}
# days | Princeton Jct. lv, Princeton ar | Princeton lv, Princeton Jct. ar   (columns of Table 22)
T='''253,254 ts 6.14a 6.20 5.35a 5.41
254 ts 6.09a 6.15 5.35a 5.41
255,200 ts 7.06a 7.12 6.42a 6.48
201,256 ts 6.50a 6.55 6.42a 6.48
256 ts - - 6.27a 6.32
3818 ts 7.06a 7.12 6.56a 7.01
805 ts 7.36a 7.41 7.28a 7.33
182 d 7.56a 8.01 7.43a 7.49
257,3822 ts 8.11a 8.17 8.02a 8.07
285,832 sj 8.11a 8.17 8.02a 8.07
4202 sj 8.31a 8.36 8.19a 8.24
188 d 8.55a 9.01 8.44a 8.50
258 ts 9.12a 9.17 - -
3821 ts 9.42a 9.47 9.30a 9.35
3826 d 10.19a 10.24 10.07a 10.13
4203 sj 10.36a 10.41 10.29a 10.34
75 d 10.52a 10.58 10.42a 10.47
210 d 11.52a 11.57 11.38a 11.44
266 d 12.20p 12.25 12.08p 12.13
3827 ts 12.45p 12.50 12.32p 12.37
1075,822 sat 1.05p 1.10 12.55p 1.00
822 sat - - 12.32p 12.37
262 sat 1.54p 2.00 1.41p 1.47
3828 tf 1.54p 2.00 1.41p 1.47
214 sun 1.52p 1.57 1.38p 1.44
261,814 ts 2.15p 2.21 2.01p 2.06
4205 sj 3.08p 3.13 2.53p 2.58
1077 ts 3.01p 3.06 2.53p 2.58
263,272 ts - - 3.07p 3.13
272 ts 3.20p 3.26 - -
219,263 d 3.50p 3.56 3.40p 3.46
1072 ts 4.04p 4.09 - -
4204,3840 d 4.29p 4.34 4.14p 4.20
220 d 4.52p 4.57 4.39p 4.45
287,286 sj 5.14p 5.20 4.58p 5.04
271 ts 5.09p 5.15 4.58p 5.04
157 xs 5.37p 5.42 5.28p 5.33
223,222 d 6.00p 6.06 5.48p 5.53
225,224 d 6.54p 6.59 6.39p 6.45
815 ts 7.15p 7.20 7.05p 7.10
4206 sj 7.15p 7.20 7.02p 7.07
3844 d 7.56p 8.01 7.45p 7.50
275 ts 8.15p 8.21 - -
835 sj 8.15p 8.21 8.02p 8.07
229 d 9.10p 9.15 8.50p 8.56
276 sj 9.54p 9.59 9.44p 9.49
3845,274 d 10.11p 10.17 - -
3845,274 ts - - 9.56p 10.02
3845 sj - - 10.00p 10.06
189 sj 11.29p 11.34 11.18p 11.23
3847,252 mon 12.32a 12.38 12.08a 12.13'''
def m(t,ap=None):
    if t[-1] in 'ap': ap=t[-1];t=t[:-1]
    h,x=map(int,t.split('.'));return h%12*60+x+(720 if ap=='p' else 0),ap
R={}
for l in T.splitlines():
    a=l.split();dy=D[a[1]]
    for d,(x,y) in (('out',a[2:4]),('in',a[4:6])):
        if x=='-':continue
        s,ap=m(x);e=m(y,ap)[0]
        if e<s:e+=720
        assert 4<=e-s<=7,(l,x,y)
        k=(d,s,e);o=R.get(k,'0000000');R[k]=''.join('1' if '1' in p else '0' for p in zip(o,dy))
hm=lambda v:'%d.%02d%s'%((v//60-1)%12+1,v%60,'ap'[v//60%24>=12])
seq=sorted(R.items(),key=lambda r:r[0][1])
# one car: consecutive runs on each day must alternate and not overlap
for i in range(7):
    p=None
    for (d,s,e),w in seq:
        if w[i]=='1':
            if p and (p[0]==d or s<p[2]):print('day',i,p[0],hm(p[1]),hm(p[2]),'then',d,hm(s))
            p=(d,s,e)
o='''# Pennsylvania Railroad, Official Guide, May 1948, pages 293 - 296 (Brendan's images, 22 Dec 2026): the Princeton Branch, Princeton Junction - Princeton (2.7 miles), from its rows in Table 22. EASTERN STANDARD TIME. Unnumbered connecting trains, printed once under each main line train they meet: here once each.
# out = from Princeton Junction to Princeton, in = to Princeton Junction. days: Monday July 5 first; Sunday trains that run July 5 have both.
dir,days,leave,arrive
'''+''.join('%s,%s,%s,%s\n'%(d,w,hm(s),hm(e)) for (d,s,e),w in seq)
open('/home/claude/digitalmodelrailway/pipeline/timetables_prr/src/p293_296_princeton.csv','w').write(o);print(len(seq))
