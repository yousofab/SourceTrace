"""Synthetic retrieval experiment. No link to individual CHI records."""
import numpy as np
from scipy.special import expit
from scipy.stats import t as student
from .external import ROOT,save

def panel(seed,n=96,p=96,items=48,effect=.55,stress='base',dependence=.9):
    if n%8 or p%8 or items%8 or items>p:
        raise ValueError('Require balanced blocks and no repeated family within writer')
    rng=np.random.default_rng(seed)
    w,j=np.indices((n,items))
    # Each group of eight sees the same families in independently shuffled order.
    fam=(w//8*8+j)%p
    arm=(j+w)%8
    order=rng.permuted(np.broadcast_to(np.arange(items),(n,items)),axis=1)
    w,fam,arm,pos=[x.ravel() for x in (w,fam,arm,order)]
    # Randomly permute the eight assignments independently in each block.
    codes=np.array([rng.permutation(8) for _ in range(n//8)])
    arm=codes[w//8,arm]
    x=arm//4
    idea=arm//2%2
    text=arm%2
    late=pos/(items-1)-.5
    def re(sd,size,ix):
        return rng.normal(0,sd,size)[ix]
    ability=re(.65,n,w)
    difficulty=re(.62,p,fam)
    common=ability-difficulty-.8*late
    r=(rng.random(len(x))<expit(1.05+common-.25*idea-.15*text)).astype(int)
    # Display can alter reported idea toward actual final assistance.
    signal=(2*(idea==text).astype(int)-1)
    eta=-.45+1.6*r+.58*common+.23*signal
    eta+=(x-.5)*(effect*signal+re(.38,p,fam)+re(.32,n,w))
    i=(rng.random(len(x))<expit(eta)).astype(int)
    e=(rng.random(len(x))<expit(-.38+1.62*r+.53*common+dependence*(i-.5))).astype(int)
    # Simulated auxiliary measures downstream of the responses.
    rt=np.exp(.9+.15*late+.3*(1-r)-.13*(i+e)+rng.normal(0,.35,len(r)))
    conf=expit(-.65+.95*r+.68*(i+e)+rng.normal(0,.75,len(r)))
    if stress=='fatigue':
        conf=expit(1.4+late-.3*(i+e)+rng.normal(0,.8,len(r)))
        rt*=np.exp(.55*late)
    u=rng.random(len(r))
    # A refusal is distinct from a decision not to prompt.
    refuse=(rng.random(len(r))<expit(-2.2+late+1.1*(1-i*e)+.75*x)) & (r==0)
    return dict(w=w,p=fam,x=x,a=arm%4,l=late,r=r,i=i,e=e,rt=rt,conf=conf,u=u,refuse=refuse)

def contrast(y,d):
    x=d['x']
    return np.mean(2*(2*x-1)*y)

def influence(y,d):
    idx=4*d['x']+d['a']
    mu=np.bincount(idx,weights=y)/np.bincount(idx)
    return (2*d['x']-1)*2*(y-mu[idx])/len(idx)

def interval(y,d):
    s=influence(y,d)
    w,p=d['w'],d['p']
    def v(idx):
        g=np.bincount(idx,weights=s)
        size=np.count_nonzero(np.bincount(idx))
        return g@g*size/(size-1)
    variance=v(w)+v(p)-(s@s)*len(s)/(len(s)-1)
    return student.ppf(.975,min(w.max(),p.max()))*np.sqrt(max(0.,variance))

def sample(d,q,refusal=False):
    if not 0<q<=1:
        raise ValueError('Every miss needs positive sampling probability')
    r=d['r']
    ask=(r==1)|(d['u']<q)
    complete=ask&~(d['refuse']&refusal)
    return ask,complete,np.where(r,1.,q)

def estimates(d,q,refusal=False,y=None):
    ask,complete,prob=sample(d,q,refusal)
    if y is None:
        y=d['i']*d['e']
    # Unasked outcomes make zero contribution to the weighted estimate.
    ht=np.where(complete,y/prob,0.)
    # Unresolved refusals are bounded within the weighted sample, not population CIs.
    unknown=(ask&~complete)/prob
    x=d['x']
    lower=contrast(ht,d)-2*np.mean(unknown*(1-x))
    upper=contrast(ht,d)+2*np.mean(unknown*x)
    return ask.mean(),contrast(ht,d),lower,upper,interval(ht,d)

def run(reps=400):
    rows=[['endpoint','writers','families','items','effect','fraction','refusal','panels','asked',
           'full_delta','observed_delta','bias_vs_full','rmse_vs_full','lower','upper',
           'mean_halfwidth','null_coverage_or_nonzero_rate']]
    for n,p,m in [(96,48,48),(96,96,48),(192,96,24)]:
        for eff in [0.,.55]:
            records={}
            for seed in range(11000,11000+reps):
                d=panel(seed,n,p,m,eff)
                agreement=np.where(np.isin(d['a'],[0,3]),d['i'],1-d['i'])
                for endpoint,y,mult in [('joint',d['i']*d['e'],1),('discrimination',d['i'],2),
                                         ('agreement',agreement,1)]:
                    full=mult*contrast(y,d)
                    for q,refuse in [(.10,False),(.25,False),(.5,False),(1.,False),(.25,True)]:
                        a,est,lo,hi,h=estimates(d,q,refuse,y)
                        est,lo,hi,h=mult*est,mult*lo,mult*hi,mult*h
                        records.setdefault((endpoint,q,refuse),[]).append([a,full,est,est-full,(est-full)**2,
                             lo,hi,h,abs(est)<=h if eff==0 else abs(est)>h])
            for (endpoint,q,refuse),out in records.items():
                avg=np.mean(out,0)
                avg[4]=np.sqrt(avg[4])
                rows.append([endpoint,n,p,m,eff,q,refuse,reps,*avg])
    save(ROOT/'design.csv',rows)

if __name__=='__main__':
    run()
