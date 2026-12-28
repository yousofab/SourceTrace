"""Fixed-bank day-seven offer discrimination contrast. No effect size inferred from people."""
import numpy as np
from scipy.stats import t
from model import simulate,save

def allocation(rng,n,policy):
    if policy=='serial':return np.arange(n)%256
    if policy=='random':return rng.integers(256,size=n)
    if policy!='quartet' or n%4:raise ValueError()
    base=rng.integers(256,size=(n//4,1))&~48
    return (base+16*rng.random((n//4,4)).argsort(axis=1)).ravel()

def contrast(z,y):
    return ((2*z['I']-1)*(2*z['F']-1)*y*z['old']*z['T']).sum(1)/4

def experiment(n,policy,effect,reps,seed):
    rng=np.random.default_rng(seed)
    scores=[]
    for _ in range(reps):
        z=simulate(allocation(rng,n,policy),rng,effect,full=False)
        x=contrast(z,z['y'])
        if policy=='quartet':x=x.reshape(-1,4).mean(1)
        half=t.ppf(.975,len(x)-1)*x.std(ddof=1)/np.sqrt(len(x))
        scores.append((x.mean(),half))
    x,h=np.array(scores).T
    target=.75*effect
    reject=(abs(x)>h).mean()
    return [policy,n,effect,reps,target,x.mean(),x.mean()-target,x.std(ddof=1),
            (abs(x-target)<=h).mean(),reject,np.sqrt(reject*(1-reject)/reps)]

if __name__=='__main__':
    rows=[['allocation','n','coefficient','panels','target','mean','bias','sd','coverage','reject','mcse']]
    for j,policy in enumerate(['serial','random','quartet']):
        for n in [32,64,128,256,384]:
            for k,e in enumerate([0,-.12]):
                rows.append(experiment(n,policy,e,500,802000+1000*j+n+k))
    for k,e in enumerate([0,-.06,-.12,-.18]):
        rows.append(experiment(256,'quartet',e,1000,910000+k))
    save('power.csv',rows)
