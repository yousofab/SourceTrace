"""Two-state switching vs fixed, independent and smooth strategies.
All emission scales are illustrative. No fitted human parameters.
"""
import numpy as np
from scipy.special import expit,logsumexp
from itertools import product
T=np.arange(48)
CELLS=np.array(list(product([-1,1],[-1,1],[-1,1,0])))
H=np.repeat([0,24,72,168],12)
R=.45**(np.log1p(H/6)/np.log(29))
# Symmetric persistence, with separate transition probabilities at visits.
HAZARDS=[(.035,.22),(.12,.34),(.23,.44)]
def hazard(q,b):
    return np.where(T[1:]%12==0,b,q)

def smooth(ll,h):
    """Scaled forward-backward. Columns are log evidence ratios E vs J."""
    a=np.empty_like(ll,dtype=float)
    a[:,0]=ll[:,0]
    ev=np.logaddexp(0,a[:,0])-np.log(2)
    def step(x,p):
        return np.logaddexp(np.log1p(-p)+x,np.log(p))-np.logaddexp(np.log(p)+x,np.log1p(-p))
    for k,p in enumerate(h):
        r=step(a[:,k],p)
        a[:,k+1]=r+ll[:,k+1]
        ev+=np.logaddexp(0,a[:,k+1])-np.logaddexp(0,r)
    z=a.copy()
    changes=np.empty_like(ll[:,1:],dtype=float)
    b=0
    for k in reversed(range(len(h))):
        x=ll[:,k+1]+b
        odds=np.log(h[k]/(1-h[k]))+np.logaddexp(a[:,k],x)-np.logaddexp(0,a[:,k]+x)
        changes[:,k]=expit(odds)
        b=step(x,h[k])
        z[:,k]+=b
    return ev,expit(z),changes

def infer(ll):
    fixed=np.logaddexp(0,ll.sum(1))-np.log(2)
    independent=(np.logaddexp(0,ll)-np.log(2)).sum(1)
    w=np.stack([np.linspace(.05,.95,48),np.linspace(.95,.05,48)])
    gradual=logsumexp(np.logaddexp(ll[:,None]+np.log(w),np.log1p(-w)).sum(2),axis=1)-np.log(2)
    results=[smooth(ll,hazard(*q)) for q in HAZARDS]
    evidence=np.stack([x[0] for x in results],1)
    dyn=logsumexp(evidence,axis=1)-np.log(len(results))
    mass=np.exp(evidence-logsumexp(evidence,axis=1,keepdims=True))
    state,edge=[sum(mass[:,i,None]*v[j] for i,v in enumerate(results)) for j in (1,2)]
    rivals=np.stack([fixed,independent,gradual],1)
    score=dyn-logsumexp(rivals,axis=1)+np.log(3)
    return score,state,edge

def evidence(cells,y,ms,conf,mode,retention=R):
    i,e,j=cells.transpose(2,0,1)
    def prob(z):
        return (1+y*(.55*retention*i+.36*(1-retention)*z))/2
    ll=np.log(prob(e)/prob(j))
    if mode=='choice':return ll
    rt=np.log(np.maximum(ms,1)/1600)/.32
    # Positive confidence code is high. Zero denotes missing.
    extra=1.4*rt+conf*np.log(.68/.32)
    if mode in ('robust','visit'):
        # Winsorize extreme timing and remove person baseline and linear fatigue.
        rt=np.clip(rt,-3,3)
        axis=(T-23.5)/23.5
        use=np.isfinite(rt)
        X=np.stack([np.ones(48),axis],1)
        if mode=='visit':X=np.column_stack([np.eye(4)[T//12],axis])
        gram=np.einsum('nt,ti,tj->nij',use,X,X)
        coef=np.linalg.pinv(gram)@(np.nan_to_num(rt)@X)[...,None]
        resid=rt-coef[...,0]@X.T
        extra=1.4*np.clip(resid,-2.5,2.5)+conf*np.log(.68/.32)
    return ll+np.nan_to_num(extra,nan=0.)+np.where(np.isnan(rt),conf*np.log(.68/.32),0.)

def simulate(seed,n,kind):
    rng=np.random.default_rng(seed)
    shape=(n,48)
    c=CELLS[rng.random((n,4,12)).argsort(2).reshape(shape)]
    i,e,j=c.transpose(2,0,1)
    init=rng.choice([-1,1],(n,1))
    z=np.broadcast_to(init,shape).copy()
    if kind in ('switch','weak','missing','reversed','short','unlinked'):
        h=hazard(.32,.45) if kind=='short' else hazard(.08,.30)
        z[:,1:]*=np.cumprod(np.where(rng.random((n,47))<h,-1,1),axis=1)
    if kind=='iid':z=rng.choice([-1,1],shape)
    if kind=='drift':z=init*np.linspace(1,-1,48)
    if kind=='one':z*=np.where(T<rng.integers(10,39,(n,1)),1,-1)
    a=rng.uniform(.44,.66,(n,1))
    r=rng.uniform(.25,.65,(n,1))**(np.log1p(H/6)/np.log(29))
    g=rng.uniform(.25,.45,(n,1))
    mu=a*r*i+g*(1-r)*((1+z)*e+(1-z)*j)/2
    y=np.where(rng.random(shape)<(1+mu)/2,1, -1)
    factor={'weak':.25,'unlinked':0,'reversed':-1}.get(kind,1)
    rt=.7*z*factor+rng.normal(size=shape)+rng.normal(0,.55,(n,1))
    if kind=='fatigue':rt+=np.linspace(-1.6,1.6,48)
    if kind=='pause':rt[:,24:]+=2
    if kind=='newpause':rt+=1.8*(T>=rng.integers(10,39,(n,1)))
    ms=1600*np.exp(.32*rt)
    conf=np.where(rng.random(shape)<.5+.18*z*factor,1,-1)
    if kind=='missing':
        gone=rng.random(shape)<.25
        ms[gone]=np.nan
        y[gone]=conf[gone]=0
    return (c,y,ms,conf),z
