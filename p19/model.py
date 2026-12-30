"""Phase 19. Synthetic group signatures. No trial from a person is read."""
import numpy as np
from scipy.special import softmax, logsumexp

# Rows G-standard, G-replacement, G-context, AI-standard, AI-replacement, AI-context.
# Columns shared loss, source-only cost, available suggestion, differential AI label.
X=np.array([[1,1,1,0],[1,1,0,0],[1,0,0,0],
            [1,1,1,1],[1,1,0,0],[1,0,0,0]],float)
NAMES=['null','shared','source','available','label','mixed']
PROFILES=np.vstack([np.zeros(4),np.eye(4),[.25]*4])
BASE=np.array([.76,.74,.71])
I=np.eye(3)
PAIR=np.block([[2*I,I],[I,2*I]])/6
GRID=np.array([.04,.08,.12,.16])
METHODS=['choice','choice_rt','joint','guard']

def channels(beta):
    # Positive costs are lower accuracy, higher log latency and lower ERP.
    c=X@beta
    r=X@(beta*np.array([1.,1.5,-1.,-1.]))
    e=X@(beta*np.array([2.,0,0,0]))
    return np.array([c,r,e])

def sample(rng,n,k,profile,h,stress):
    beta=profile*h
    d=channels(beta)
    if stress=='weak_context':
        d[0,[2,5]]-=.8*beta[0]
        d[2]*=.2
    if stress=='noise_only':
        d[1:]=0
    if stress=='latency_shift':
        d[1,3]+=.20
    if stress=='erp_shift':
        d[2]+=.22
    if stress=='source_alias' and beta[1]>0:
        # A broad reporting change with the same observations as shared loss.
        d=channels(beta[[1,0,2,3]])
    if stress=='label_alias' and beta[3]>0:
        # Strategic response criterion has the label signature exactly.
        d=channels(beta)
    assert n%2==0
    counts=np.zeros((k,9))
    for sign in (-1,1):
        p=np.tile(BASE,3)+sign*.05
        p[3:]-=d[0]*(1+sign*.2)
        assert np.all((p>0)&(p<1))
        counts+=rng.binomial(3*n,p,size=(k,9))
    acc=counts.reshape(k,3,3)/(6*n)
    dif=(acc[:,0:1]-acc[:,1:]).reshape(k,6)
    aux=rng.normal(size=(k,2,3,3))/np.sqrt(6*n)
    obs=(aux[:,:,1:]-aux[:,:,:1]).reshape(k,2,6)+d[1:]
    return np.column_stack([dif,obs.reshape(k,12)])

TEMPLATES=np.array([channels(b*h).ravel() for b in PROFILES for h in GRID])
def fit(y,n,width):
    # Known working covariance for the six paired differences per channel.
    p=6*width
    w=np.kron(np.diag([1/.21,1,1][:width]),np.linalg.inv(PAIR))
    mu=TEMPLATES[:,:p]
    logp=n*(y[:,:p]@(mu@w).T-.5*((mu@w)*mu).sum(1))
    ll=logsumexp(logp.reshape(len(y),len(NAMES),-1),axis=2)
    return softmax(ll,axis=1)

def decisions(y,n):
    choices=[]
    for j in (1,2,3):
        q=fit(y,n,j)
        choices.append(np.where(q.max(1)>=.90,q.argmax(1),-1))
    v=np.stack(choices)
    # Neural and timing channels are allowed to veto, never to force a call.
    choices.append(np.where((v==v[0]).all(0),v[0],-1))
    return choices

def contrasts(cells):
    """Last dimensions 3 cues by 3 probes. Costs use control minus cued."""
    g,a=np.moveaxis(cells[...,0:1,:]-cells[...,1:,:],-2,0)
    m=(g[...,2]+a[...,2])/2
    b=(g[...,1]+a[...,1])/2-m
    s=g[...,0]-g[...,1]
    label=(a[...,0]-a[...,1])-s
    return np.stack([m,b,s,label,a[...,1]-g[...,1],a[...,2]-g[...,2]],axis=-1)
