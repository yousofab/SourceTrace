"""Private diagnostics for synthetic walkthrough exports. No human classification."""
from robust import *
import json,sys
from pathlib import Path
def check(ok):
    if not ok:raise ValueError('Invalid review file')
def read(d):
    check(set(d)=={'lang','rows','events','version'} and d['version']=='17-review' and d['lang'] in ['fa','en'])
    r=d['rows']
    check(len(r)==len(set(x['id'] for x in r))==24)
    check(len(set((x['truth'],x['other'],x['arm']) for x in r))==24)
    ev=d['events']
    check(len(ev)==96 and all(type(t)==int and t>=0 for t,*_ in ev))
    check(all(a[0]<=b[0] for a,b in zip(ev,ev[1:])))
    arms={x['id']:x['arm'] for x in r}
    for start,label in [(0,'study'),(24,'cue')]:
        check(sorted((tag,key,arm) for _,tag,key,arm in ev[start:start+24])==sorted((label,k,v) for k,v in arms.items()))
    x=np.zeros((4,4),int)
    for k,row in enumerate(r):
        i,t,o,a,p,y,ms,h=[row[u] for u in ['id','truth','other','arm','pos','answer','ms','hidden']]
        check(all(type(z)==int for z in [i,t,o,a,p,y,ms]) and type(h)==bool)
        check(0<=i<64 and t in range(3) and o in range(3) and o!=t and a in range(4) and p in [0,1] and ms>=0)
        check(y in [t,o if a<2 else 3-t-o,3,4])
        first,last=ev[48+2*k:50+2*k]
        check(first[1:]==['options',i,a] and last[1:]==['response',i,a] and abs(last[0]-first[0]-ms)<=1)
        if not h and y<3 and 150<=ms<=10000:x[a,2*int(y!=t)+int(ms>850)]+=1
    return x
def review(data):
    out={}
    for lang in ['fa','en']:
        items=[read(d) for d in data if d['lang']==lang]
        if not items:continue
        x=np.sum(items,axis=0)
        a={'sessions':len(items),'counts':x.tolist(),'omitted_by_arm':(6*len(items)-x.sum(1)).tolist()}
        if len(items)>=20 and x.sum(1).min()>=60:
            for k,post in [('choice',fit(x[None],'choice')),('joint',fit(x[None],'joint')),('adjusted',adjusted(x[None]))]:
                a[k]=dict(zip(NAMES,post[0].round(5).tolist()))
            a['warning']='Conditional benchmark only. Generalized report mimicry remains unidentified.'
        out[lang]=a
    return out
if __name__=='__main__':
    files=list(Path(sys.argv[1]).glob('*.st17.json'))
    if not files:sys.exit('No review files')
    print(json.dumps(review([json.loads(f.read_text('utf8')) for f in files]),indent=2))
