"""Fresh panels, 128 writers. Same potential responses for both inference engines."""
from recover import *
import math
EXT=LABELS+['Exp-M','Pow-M']
def evaluate(ts,seed,reps=240,n=128):
    rng=np.random.default_rng(seed)
    template=templates(ts,CELLS,EXT)
    out=[]
    I,E,J=CELLS.T
    for truth in EXT:
        curve,mechanism=truth.split('-')
        counts=[]
        for _ in range(reps):
            a,r,g,b=rng.uniform([.44,.24,.15,-.06],[.66,.66,.41,.06])
            tau=0 if curve=='Exp' else np.exp(rng.uniform(0,np.log(72)))
            aa=a+rng.uniform(-.07,.07,(n,1))
            rr=np.clip(r+rng.uniform(-.12,.12,(n,1)),.1,.85)
            bb=b+rng.uniform(-.04,.04,(n,1))
            gg=g+rng.uniform(-.05,.05,(n,1))
            R=retention(ts,rr,tau)
            z={'C':E,'R':J,'D':0,'M':(E+J)/2}[mechanism]
            mu=(aa*R)[...,None]*I+(gg*(1-R))[...,None]*z-bb[...,None]
            # Shared item variation and exact balance of 64 schedules within panel.
            effects=rng.uniform(-.05,.05,64)
            mu+=effects[slots]
            assert abs(mu).max()<1
            counts.append((rng.random(mu.shape)<(1+mu)/2).sum(0).ravel())
        y=np.array(counts)
        for size in (6,8):
            post=posterior(y,n,template[:size])
            mech=np.stack([post[:,[k for k,l in enumerate(EXT[:size]) if l.endswith(m)]].sum(1)
                           for m in 'DCRM'],1)
            pred=mech.argmax(1)
            correct=pred=='DCRM'.index(mechanism)
            high=mech.max(1)>=.90
            out.append([size,truth,reps,correct.mean(),high.mean(),(high&~correct).mean(),
                        (high&correct).mean(),(post[:,[k for k,l in enumerate(EXT[:size]) if l.startswith(curve)]].sum(1)>.5).mean()])
    return out

def slot(v,t,c):
    domain=c^(v%8)^[0,3,5,6][t]
    item=(t+v//8+domain)%8
    return domain*8+item
slots=np.array([[[slot(v,t,c) for c in range(8)] for t in range(4)] for v in range(128)])
if __name__=='__main__':
    rows=[]
    for i,(name,ts) in enumerate(schedules().items()):
        if name in ['practical','mean','robust']:
            rows.extend([[name,*r] for r in evaluate(ts,60300+i)])
    save('holdout.csv','schedule,models,truth,panels,mechanism_accuracy,decision_rate,confident_wrong,confident_correct,curve_accuracy'.split(','),rows)
