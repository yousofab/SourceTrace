"""Finite Bayesian RT-MPT benchmark. Rows: standard control, standard wrong,
foil control, foil wrong. Joint columns: correct fast/slow, error fast/slow."""
import numpy as np
from scipy.special import expit,softmax,logsumexp
from functools import lru_cache

NAMES=['null','loss','report','mixed']
def kernel(v,b=.68,t0=.32,cut=.85):
    # dX = v dt + dW, start 0, absorbing bounds +/- b. Symmetry gives
    # independence of side and exit time conditional on the branch.
    t=cut-t0
    if t<=0:raise ValueError('cut must exceed nondecision time')
    k=np.arange(100)
    z=(k+.5)*np.pi/b
    survival=2*np.cosh(v*b)/b*np.sum((-1.)**k*z*np.exp(-.5*(v*v+z*z)*t)/(v*v+z*z))
    return np.outer([expit(2*v*b),expit(-2*v*b)],[1-survival,survival]).ravel()

@lru_cache(None)
def branches(t0):
    return kernel(1.7,t0=t0),kernel(0,t0=t0)
def predict(r,m,s,leak=0,delay=0,imitate=False):
    a=[]
    for foil in [False,True]:
        for cue in [False,True]:
            hit,guess=branches(.32+delay*cue)
            w=r*(1-m*cue)
            q=w*hit+(1-w)*guess
            # A report overwrite randomizes the side after a decision.
            p=s*cue*(leak if foil else 1)
            random=guess if imitate else np.tile(q.reshape(2,2).sum(0)*.5,2)
            a.append((1-p)*q+p*random)
    return np.array(a)

def params():
    for model in range(4):
        for r in [.45,.60,.75,.9]:
            for h in [.18,.36,.54]:
                m,s=[(0,0),(h,0),(0,h),(1-np.sqrt(1-h),)*2][model]
                yield model,r,m,s
GRID=list(params())
P=np.array([predict(*p[1:]) for p in GRID])
def fit(x,metric):
    a,b=x,P
    if metric=='choice':
        a=x.reshape(-1,4,2,2).sum(-1)
        b=P.reshape(-1,4,2,2).sum(-1)
    if metric=='time':
        a=x.reshape(-1,4,2,2).sum(-2)
        b=P.reshape(-1,4,2,2).sum(-2)
    raw=a.reshape(len(x),-1)@np.log(b.reshape(len(b),-1)).T
    return softmax(logsumexp(raw.reshape(len(x),4,-1),axis=2),axis=1)
def utility(post,truth):
    # Expected log score over the model prior. MI only for matched predictions.
    v=np.log2(4*post[np.arange(len(post)),truth].clip(1e-100))
    return v.mean(),v.std(ddof=1)/np.sqrt(len(v))
def draw(rng,probs,foil,n):
    ns=np.array([12-foil,12-foil,foil,foil])*n
    return np.stack([rng.multinomial(int(ns[i]),probs[:,i]) for i in range(4)],1)
