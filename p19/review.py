"""Local quality control for dummy exercise files. No personal classification."""
import sys,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from model import contrasts
def check(ok):
    if not ok:raise ValueError('Invalid phase 19 walkthrough')

def read(d):
    check(type(d)==dict and set(d)=={'lang','mode','version','rows','events'})
    check(d['version']=='19-review' and d['lang'] in ['fa','en'] and d['mode'] in ['words','balanced','focused'])
    word=d['mode']=='words'
    rows=d['rows'];ev=d['events']
    check(type(rows)==list and len(rows)==(48 if word else 60))
    check(type(ev)==list and len(ev)==(192 if word else 420))
    by={};lost=set();tests=[]
    keys=set('id block truth pos answer ms hidden'.split())
    if not word:keys.update('cue probe other loc filler'.split())
    for r in rows:
        check(type(r)==dict and set(r)==keys)
        check(all(type(v)==(bool if k in ['hidden','filler'] else int) for k,v in r.items()))
        i,t,b,y=r['id'],r['truth'],r['block'],r['answer']
        check(i in range(48 if word else 64) and i not in by and r['pos'] in (0,1) and r['ms']>=0)
        by[i]=r
        if word:
            check(t in [0,1] and b==0 and y in [0,1,3,4])
        else:
            c,p,o=r['cue'],r['probe'],r['other']
            check(b in [0,1] and r['loc'] in [0,1] and all(x in range(3) for x in (t,c,p,o)) and t!=o)
            check(not r['filler'] or (p==0 and c in [1,2]))
            check(y in ([0,1,3,4] if p==2 else [t,o if p==0 else 3-t-o,3,4]))
    if word:
        check(Counter((r['truth'],r['pos']) for r in rows)==Counter({(t,p):12 for t in range(2) for p in range(2)}))
    else:
        counts=[6]*9 if d['mode']=='balanced' else [4,4,6,8,8,4,8,8,4]
        for j,n in enumerate(counts):
            group=[r for r in rows if not r['filler'] and 3*r['cue']+r['probe']==j]
            check(len(group)==n and all(sum(r[k] for r in group)==n//2 for k in ['pos','loc','block']))
            check(len(set((r['truth'],r['other']) for r in group))==min(6,n))
            check(all(len({r[k] for r in group})==3 for k in ['truth','other']))
        fillers=[r for r in rows if r['filler']]
        check(Counter(r['block'] for r in fillers)=={0:3,1:3} and Counter((r['cue'],r['truth']) for r in fillers)=={(c,t):1 for c in [1,2] for t in range(3)})
    for a in ev:
        check(type(a)==list and len(a)==4 and all(type(v)==int for v in a[:3]) and type(a[3])==bool and a[0]>=0 and a[2] in by)
    check(all(a[0]<=b[0] for a,b in zip(ev,ev[1:])))
    cursor=0
    for b in range(1 if word else 2):
        for phase in ([0,2] if word else [0,1,2]):
            pending={i for i,r in by.items() if r['block']==b and (not word or phase==2 or r['truth']==1)}
            for _ in range(len(pending)):
                i=ev[cursor][2];check(i in pending);pending.remove(i);r=by[i]
                code=([60,0,61+r['truth']] if word else [10,20+r['cue'],30+r['probe']])[phase]
                codes=[code,code+100] if phase<2 else [code,40,50]
                a=ev[cursor:cursor+len(codes)];cursor+=len(codes)
                check([x[1] for x in a]==codes and all(x[2]==i for x in a))
                check(all(x[3]<=y[3] for x,y in zip(a,a[1:])))
                if a[-1][3]:lost.add(i)
                if phase==2:
                    tests.append(i)
                    check(abs(a[2][0]-a[1][0]-r['ms'])<=1 and a[2][3]==r['hidden'])
    check(cursor==len(ev) and tests==list(by))
    out=np.zeros((2 if word else 9,6),int)
    for i,r in by.items():
        if not word and r['filler']:continue
        row=out[r['truth'] if word else 3*r['cue']+r['probe']]
        target=r['loc'] if not word and r['probe']==2 else r['truth']
        y=r['answer']
        code=5 if i in lost else 3 if y==4 else 2 if y==3 else 4 if not 150<=r['ms']<=10000 else int(y!=target)
        row[code]+=1
    return out

def review(folder):
    groups=defaultdict(list);seen=set()
    for f in sorted(Path(folder).glob('*.st19.json')):
        check(f.stat().st_size<500000)
        d=json.loads(f.read_text('utf8'))
        x=read(d)
        key=hashlib.sha256(json.dumps(d,sort_keys=True).encode()).digest()
        check(key not in seen);seen.add(key)
        groups[d['lang'],d['mode']].append(x)
    check(groups)
    result={}
    for (lang,mode),v in groups.items():
        z=np.stack(v)
        rec={'files':len(v),'counts':z.sum(0).tolist()}
        if mode!='words':
            # Extreme allocations to all omitted trials. No complete-case conditioning.
            n=z.sum(2);lo=z[:,:,0]/n;hi=1-z[:,:,1]/n
            a=np.array([0,0,0,1,-1,0,-1,1,0])
            rec['label_bounds']=[round(float((np.where(a>0,x,y)@a).mean()),5) for x,y in [(lo,hi),(hi,lo)]]
            ok=(z[:,:,:2].sum(2)>0).all(1)
            rec['complete_cells']=int(ok.sum())
            if ok.sum()>=2:
                rate=z[ok,:,0]/z[ok,:,:2].sum(2)
                rec['descriptive_contrasts']=contrasts(rate.reshape(-1,3,3)).mean(0).round(5).tolist()
        result[lang+'-'+mode]=rec
    return result
if __name__=='__main__':print(json.dumps(review(sys.argv[1]),indent=2))
