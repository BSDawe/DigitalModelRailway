"""Look for ferries and steamers on the scanned pages by word recognition (tesseract; about 25 minutes). Finds about half of what is printed: a hint, not a proof. 2 Jan 2027."""
import os,re,subprocess
from PIL import Image
R='/home/claude/digitalmodelrailwayprivate/pipeline/scans/'
D='acl southern cnj fec gmo ic ln mp tp cg rfp nw bo lirr erie dlw nysw nyow prsl rdg lv mec np kcs mkt slsf slr southeast_short shortlines short ssw nc atsf burlington milw gn wab dm spm mexico cuba nh prr'.split()
F=[f'og1948_{d}/{f}' for d in D for f in sorted(os.listdir(R+'og1948_'+d)) if f.lower().endswith(('.png','.jpg')) and not re.search('map|sign',f)]
print(len(F)); out=open('/tmp/wk/ocr2.txt','w')
from concurrent.futures import ThreadPoolExecutor
def go(a):
    i,f=a; n=0
    try:
        im=Image.open(R+f).convert('L')
        for r in((-90,0) if im.size[0]>im.size[1]*1.1 else (0,-90,90)):
            q=im.rotate(r,expand=True); z=min(1.5,2100/max(q.size)) if max(q.size)>1000 else 2; q=q.resize((int(q.size[0]*z),int(q.size[1]*z))); t=f'/tmp/wk/oc{i}.png'; q.save(t)
            x=subprocess.run(['tesseract',t,'-','--psm','11'],capture_output=True,text=True,timeout=90,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout; os.remove(t)
            for l in x.split('\n'):
                if re.search(r'(?i)[fp]err[yi]|steamer|steamship|\bboats?\b',l): out.write(f'{f}\t{l.strip()[:200]}\n')
            n=len(re.findall(r'[A-Za-z]{5,}',x))
            if n>60: break
        out.write(f'#done {f} {n}\n')
    except Exception as e: out.write(f'#err {f} {e}\n')
    out.flush()
with ThreadPoolExecutor(2) as ex: list(ex.map(go,enumerate(F)))
out.write('#ALLDONE\n'); out.flush()
