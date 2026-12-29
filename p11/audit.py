"""Simulation only. Run with OPENBLAS_NUM_THREADS=1."""
import sys, csv
from pathlib import Path
import numpy as np
from scipy.special import logsumexp
from scipy.stats import norm
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'p10'))
from recover import CELLS, templates, posterior, LABELS, retention

T=[0,24,72,168]
I,E,J=np.tile(np.vstack([CELLS,np.c_[CELLS[::2,:2],np.zeros(4)]]),(4,1)).T
hours=np.repeat(T,12)
cue=J!=0
names=LABELS+['Exp-M','Pow-M']
old=templates(T,CELLS,names)

def marginal(post,labels):
    return np.stack([post[:,[i for i,l in enumerate(labels) if l.endswith(m)]].sum(1)
                     for m in 'DCRM'],1)
weights=np.linspace(0,1,51)
def simulate(rng,n,m,w,kind):
    # Balanced law over two curve types, continuous nuisance and participant offsets.
    a,r,g,b=rng.uniform([.44,.24,.15,-.06],[.66,.66,.41,.06],(m,1,4)).transpose(2,0,1)
    tau=np.exp(rng.uniform(0,np.log(72),(m,1)))
    h=np.where(rng.random((m,1))<.5,hours/168,np.log1p(hours/tau)/np.log1p(168/tau))
    def person(x,d):
        return x+rng.uniform(-d,d,(m,n))
    R=person(r,.1)[:,:,None]**h[:,None,:]
    mix=(rng.random((m,n,1))<w) if kind=='stable' else w
    mu=person(a,.07)[:,:,None]*R*I-person(b,.04)[:,:,None]
    mu+=person(g,.05)[:,:,None]*(1-R)*(mix*E+(1-mix)*J)
    if kind=='interaction': mu+=.24*(1-R)*E*J
    if kind=='control': mu+=.16*(~cue)*I
    assert np.abs(mu).max()<1
    return (rng.random(mu.shape)<(1+mu)/2).astype(np.int8)*2-1

def diagnostics(y):
    # Studentize participant-level orthogonal contrasts. Independent across people
    # conditional on panel parameters. Third contrast requires no-cue observations.
    x=y@np.stack([E*J,I*E*J,I*(1-1.5*cue)],axis=1)
    z=abs(x.mean(1))*np.sqrt(y.shape[1])/np.maximum(x.std(1,ddof=1),1e-10)
    # Off-diagonal covariance of late strategy contrasts. Remove trial means.
    v=y*((E-J)*(hours>0))
    v=v-v.mean(1,keepdims=True)
    score=v.sum(2)**2-(v**2).sum(2)
    stable=score.mean(1)*np.sqrt(y.shape[1])/np.maximum(score.std(1,ddof=1),1e-10)
    return np.column_stack((z,stable))

def batch(rng,n,reps,w,kind):
    for i in range(0,reps,32):
        yield simulate(rng,n,min(32,reps-i),w,kind)

def ceiling(z):
    return np.sort(z)[int(np.ceil(.95*(len(z)+1)))-1]

def bench(n,seed,reps=400):
    cal,test=[np.random.default_rng(s) for s in seed.spawn(2)]
    z=np.vstack([diagnostics(y) for w in [0,.5,1] for y in batch(cal,n,reps,w,'shared')])
    limits=[ceiling(z[:,:k].max(1)) for k in (2,3,4)]
    for kind,ws in [('shared',[0,.1,.25,.37,.5,.75,.9,1]),('stable',[.5]),('interaction',[.5]),('control',[.5])]:
        for w in ws:
            ys=list(batch(test,n,reps,w,kind))
            checks=np.vstack([diagnostics(y) for y in ys])
            counts=np.vstack([((y[:,:,cue]+1)//2).sum(1) for y in ys])
            post=marginal(posterior(counts,n,old),names)
            high=post.max(1)>=.90
            flags=[checks[:,:k].max(1)>c for k,c in zip((2,3,4),limits)]
            # Orthogonal simultaneous estimates of average draft and cue slopes.
            beta=2*counts/n-1
            keep=hours[cue]>0
            d=beta[:,keep]@E[cue][keep]/24
            j=beta[:,keep]@J[cue][keep]/24
            valid=(d+j)>.04
            est=np.clip(d[valid]/(d+j)[valid],0,1)
            yield [n,kind,w,reps,*limits,high.sum(),*(f.sum() for f in flags),
                   *((high&~f).sum() for f in flags),valid.sum(),np.abs(est-w).mean(),
                   *np.bincount(post.argmax(1),minlength=4)]

def log_models(y,p,q,grid):
    # Equal prior over grids. Integrate latent class once per person vs once per trial.
    a,b=np.log(p/q),np.log((1-p)/(1-q))
    lr=(y@((a-b)/2)+(a+b).sum()/2)
    stable=np.log((1-grid)+np.exp(lr[...,None])*grid).sum(1)
    u=grid[:,None]*p+(1-grid[:,None])*q
    l1,l0=np.log(u/q),np.log((1-u)/(1-q))
    shared=y.sum(1)@((l1-l0)/2).T+y.shape[1]*(l1+l0).sum(1)/2
    return shared,stable

def hierarchical(n,seed,reps=400):
    rng=np.random.default_rng(seed)
    for g in [.18,.36]:
        R=retention(hours,.45,6)
        p,q=[(1+.55*R*I+g*(1-R)*z)/2 for z in (E,J)]
        for kind in ['shared','stable']:
            for w in [.25,.5,.75]:
                out=[]
                for i in range(0,reps,20):
                    m=min(reps-i,20)
                    u=rng.random((m,n,1))<w if kind=='stable' else w
                    y=(rng.random((m,n,48))<u*p+(1-u)*q).astype(np.int8)*2-1
                    ll=np.stack(log_models(y,p,q,weights),1)
                    mass=np.exp(ll-logsumexp(ll,axis=(1,2),keepdims=True))
                    correct=mass[:,int(kind=='stable')].sum(1)
                    cdf=mass.sum(1).cumsum(1)
                    lo,hi=[weights[(cdf>=a).argmax(1)] for a in [.05,.95]]
                    out.extend(zip(correct,abs(mass.sum(1)@weights-w),(lo<=w)&(w<=hi)))
                c,err,cover=np.array(out).T
                k=(c>=.9).sum()
                yield [n,g,kind,w,reps,k,(c<=.1).sum(),err.mean(),cover.sum(),lower(k,reps)]

def lower(k,n):
    z=norm.ppf(.975)
    return (k+z*z/2-z*np.sqrt(k*(1-k/n)+z*z/4))/(n+z*z)

def write(name,header,rows):
    with (ROOT/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([header.split(),*rows])

if __name__=='__main__':
    sizes=[64,128,256,512]
    seeds=np.random.SeedSequence(29122026).spawn(8)
    write('stress.csv','N generator draft_weight reps limit32 limit48 limitPerson high10 flag32 flag48 flagPerson high_after32 high_after48 high_afterPerson estimable mae topD topC topR topM',
          (row for n,s in zip(sizes,seeds) for row in bench(n,s)))
    write('planning.csv','N gain generator draft_weight reps high_correct high_wrong weight_mae covered90 lower95',
          (row for n,s in zip(sizes,seeds[4:]) for row in hierarchical(n,s)))
