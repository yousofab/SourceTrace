"""Exploratory marginal hierarchical beta-binomial fits. No individual labels."""
from pathlib import Path
import numpy as np
from scipy.special import betaln,softmax
import json,sys
from functools import lru_cache

@lru_cache(None)
def kernel(size,ks):
    mu=(np.arange(size)+.5)/size
    a=mu[:,None]*ks
    b=(1-mu[:,None])*ks
    ll=np.array([betaln(a+y,b+n-y)-betaln(a,b) for n in range(17) for y in range(n+1)])
    return mu,ll.reshape(len(ll),-1)

def posterior(y,n,size=160,ks=(2,5,12,30,100)):
    # Shapes: cohort x participant. Compress repeated binomial outcomes.
    if not ((y>=0)&(y<=n)&(n<=16)).all():raise ValueError('invalid counts')
    mu,ll=kernel(size,ks)
    bins=n*(n+1)//2+y+153*np.arange(len(y))[:,None]
    counts=np.bincount(bins.ravel(),minlength=len(y)*153).reshape(-1,153)
    weights=softmax(counts@ll,axis=1).reshape(len(y),size,-1)
    return mu,weights.sum(2)

def superiority(p,q):
    return (p*(q.cumsum(1)-.5*q)).sum(1)

def design(v,mask):
    return {8*((v+k)%8)+(v//8+k//8)%8:(k%3-1,(k//12)==((mask>>(k%12))&1),k%12//6) for k in range(24)}

def cells(d,wave):
    mapping=design(d['v'],d['mask'])
    before={r[0]:r[1] for r in d['visits']['0']['rows']}
    rows=d['visits'][wave[0]]['rows']
    # order no cue, opposition, agreement. y, valid, eligible including missing.
    out=np.zeros((3,3),int)
    for r in rows:
        key=r[0]
        j,retest,truth=mapping[key]
        if wave.startswith('7') and retest!=(wave=='7R'):continue
        a=before[key]
        b=r[3] if wave=='0' else r[1]
        if a>=2:continue
        arm=0 if j<0 else 1 if j!=a else 2
        out[arm]+=[int(b<2 and a!=b),int(b<2),1]
    return out

def summary(group,w):
    visits=[d for d in group if w[0] in d['visits']]
    if not visits:return {'returned':0}
    c=np.array([cells(d,w) for d in visits])
    out={'returned':len(c),'counts':c.sum(0).tolist()}
    if w!='0' and all('at' in d['visits'][w[0]] for d in visits):
        hours=[(d['visits'][w[0]]['at']-d['visits']['0']['at'])/3600000 for d in visits]
        out['elapsed_hours_min_median_max']=np.percentile(hours,[0,50,100]).tolist()
    ratings=[]
    for d in visits:
        mapping=design(d['v'],d['mask'])
        ratings.extend(r[2] for r in d['visits'][w[0]]['rows'] if r[1]<2 and (w[0]!='7' or mapping[r[0]][1]==(w=='7R')))
    out['confidence_missing_then_1_4']=np.bincount(ratings,minlength=5).tolist()
    all_n=np.array([cells(d,'0')[:,2] for d in group]).sum(0)
    if w.startswith('7'):
        all_n=sum(cells(dict(d,visits={**d['visits'],'7':d['visits']['0']}),w)[:,2] for d in group)
    if w=='1':
        all_n=sum(cells(dict(d,visits={**d['visits'],'7':d['visits']['0']}),'7R')[:,2] for d in group)
    if min(all_n)>0:
        lo=c[:,:,0].sum(0)/all_n
        hi=lo+1-c[:,:,1].sum(0)/all_n
        out['worst_case_raw_RD']=[[lo[i]-hi[0],hi[i]-lo[0]] for i in [1,2]]
    if len(c)<10 or min(c[:,:,1].sum(0))<15:return out
    mu,p=posterior(c[:,:,0].T,c[:,:,1].T)
    out['means']=(p@mu).tolist()
    out['intervals']=[[float(mu[min(len(mu)-1,np.searchsorted(row.cumsum(),q))]) for q in [.025,.975]] for row in p]
    out['P_opp_gt_none']=float(superiority(p[1:2],p[:1])[0])
    out['P_agree_lt_none']=float(superiority(p[:1],p[2:])[0])
    return out

def source_check(group):
    # Row truth: no AI guess, AI guess, no guess. Columns include unsure and skip.
    matrix=np.zeros((3,5),int)
    acc=np.zeros((2,4),int)
    for d in group:
        if '7' not in d['visits']:continue
        mapping=design(d['v'],d['mask'])
        for key,b,c,guess in d['visits']['7']['rows']:
            j,retest,truth=mapping[key]
            matrix[j%3,guess]+=1
            acc[int(retest)]+=[int(b==truth),int(b<2),int(b==2),int(b==3)]
    return dict(guess_matrix=matrix.tolist(),idea_correct_valid_unsure_skip=acc.tolist())

def analyze(records):
    out={}
    for lang in ['fa','en']:
        g=[d for d in records if d['lang']==lang]
        if not g:continue
        out[lang]={}
        for frame in [None,0,1]:
            sub=[d for d in g if frame is None or d['frame']==frame]
            if not sub:continue
            s={w:summary(sub,w) for w in ['0','1','7F','7R']}
            s['source_check']=source_check(sub)
            both=[d for d in sub if '1' in d['visits'] and '7' in d['visits']]
            pairs=[]
            for d in both:
                r,f=[cells(d,w) for w in ['7R','7F']]
                if min(*r[:2,1],*f[:2,1])>0:
                    pairs.append((r[1,0]/r[1,1]-r[0,0]/r[0,1])-(f[1,0]/f[1,1]-f[0,0]/f[0,1]))
            s['retest']={'both':len(both),'usable':len(pairs),'mean_DID':float(np.mean(pairs)) if pairs else None}
            out[lang][str(frame)]=s
        arms=[out[lang].get(str(i),{}).get('7F',{}).get('means') for i in [0,1]]
        if all(arms):
            out[lang]['frame_DID']=(arms[1][1]-arms[1][0])-(arms[0][1]-arms[0][0])
    return out
if __name__=='__main__':
    data=[json.loads(p.read_text()) for p in Path(sys.argv[1]).glob('*.st16.json')]
    data=[d for d in data if '0' in d['visits']]
    if not data:sys.exit('No deposited sessions')
    print(json.dumps(analyze(data),indent=2,allow_nan=False))
