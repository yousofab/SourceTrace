"""Group-level revision models. Axes: replicate, high/low confidence, control/conflict."""
import numpy as np
from scipy.special import expit,logit
from scipy.stats import t
from pathlib import Path
import csv
root=Path(__file__).parent
names=['repeat','conflict','gated']
def design(v):
    k=np.arange(24)
    return 8*((v+k)%8)+((v//8)+(k//8))%8,k//6%2,k//3%2,k%3-1

def fit(n,y):
    # Jeffreys half counts in each cell stabilize sparse outcomes.
    w=n+1
    z=y+.5
    p=z/w
    a=z.sum(2)/w.sum(2)
    null=np.repeat(a[:,:,None],2,axis=2)
    # Under a shared log odds ratio, row and column expectations match margins.
    row=z.sum(2)
    col=z[:,:,1].sum(1)
    lo=np.maximum.reduce([col*0,row[:,0]-w[:,0,0],col-w[:,1,1],col-row[:,1]])
    hi=np.minimum.reduce([col,row[:,0],w[:,0,1],col-row[:,1]+w[:,1,0]])
    for _ in range(32):
        m=(lo+hi)/2
        q=np.stack([m,col-m],1)
        mid=np.stack([row-q,q],2)/w
        diff=logit(mid[:,:,1])-logit(mid[:,:,0])
        left=diff[:,0]<diff[:,1]
        lo,hi=np.where(left,m,lo),np.where(left,hi,m)
    def score(b,k):
        return k*np.log(n.sum((1,2)).clip(1))-2*(y*np.log(b)+(n-y)*np.log1p(-b)).sum((1,2))
    scores=np.stack([score(b,j+2) for j,b in enumerate([null,mid,p])],1)
    best=scores.argmin(1)
    gap=np.diff(np.sort(scores),axis=1)[:,0]
    ok=(n.min((1,2))>=8)&(y.sum((1,2))>=10)&((n-y).sum((1,2))>=10)
    effects=logit(p[:,:,1])-logit(p[:,:,0])
    return best,np.where(ok&(gap>=2),best,3),effects,scores

def simulate(rng,R,N,mode,stress=False):
    v=rng.integers(64,size=(R,N,1))
    ids,i,e,j=design(v)
    def person(sd):return rng.normal(0,sd,(R,N,1))
    item=rng.normal(0,.35,(R,64))[np.arange(R)[:,None,None],ids]
    def trial():return rng.random(ids.shape)
    a=(trial()<expit((2*i-1)*1.1+(2*e-1)*.35+item+person(.45))).astype(int)
    a[trial()<.06]=2
    a[trial()<.02]=3
    low=(trial()<expit(.5-1.1*(a==i)+person(.5))).astype(int)
    opp=((j>=0)&(a!=j)&(a<2)).astype(int)
    beta=np.array([[0,0],[1,1],[.1,1.9],[.5,.5],[.55,1.45],[0,0]])[mode]
    eta=-3+.7*low+opp*beta[low]
    if mode==5:eta=eta-2*((a==j)&(a<2))
    if stress:eta=eta+person(.85)+.5*item+opp*person(.6)*(mode in (1,2,3,4))
    flip=trial()<expit(eta)
    b=np.where((a<2)&flip,1-a,a)
    b[trial()<.025]=2
    b[trial()<.015]=3
    valid=(a<2)&(b<2)&(trial()>.06)
    if stress:valid &= ~(flip&(low==1)&(trial()<.35))
    def cells(mask,group=opp):
        code=4*np.arange(R)[:,None,None]+2*low+group
        return np.bincount(code[mask],minlength=4*R).reshape(R,2,2)
    # Separate agreement and no-guess trials as a specification check.
    neutral=valid&((j<0)|(opp==1))
    n,y=cells(valid),cells(valid&flip)
    alt=(cells(neutral),cells(neutral&flip))
    agree=valid&(opp==0)
    agree_cells=(cells(agree,j>=0),cells(agree&flip,j>=0))
    delta=(((b==1)*1-(a==1))*np.where(j<0,0,2*j-1)).sum(2)/8
    return n,y,delta,beta,alt,agree_cells

def bench(R=1000):
    rng=np.random.default_rng(15029)
    control=np.random.default_rng(15030)
    with (root/'recovery.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['stress','generator','sessions','replicates','forced_repeat','forced_conflict','forced_gated','repeat','conflict','gated','undecided','bias_high','bias_low','rmse_high','rmse_low','mean_delta','reject','mcse','neutral_repeat','neutral_conflict','neutral_gated','neutral_undecided','decision_change','agree_repeat','agree_common','agree_gated','agree_undecided','agreement_only_pattern'])
        for stress in [False,True]:
            for mode,name in enumerate(names+['weak_conflict','weak_gate','agreement_only']):
                for N in [20,40,80,160,320]:
                    parts=[simulate(control if mode==5 else rng,100,N,mode,stress) for _ in range(R//100)]
                    n,y,d=[np.concatenate(x) for x in list(zip(*parts))[:3]]
                    forced,choice,eff,_=fit(n,y)
                    alt=fit(*(np.concatenate([p[4][k] for p in parts]) for k in range(2)))[1]
                    _,ac,ae,_=fit(*(np.concatenate([p[5][k] for p in parts]) for k in range(2)))
                    pattern=(alt==0)&((ac==1)|(ac==2))&(ae.max(1)<0)
                    err=eff-parts[0][3]
                    reject=(abs(d.mean(1))>t.ppf(.975,N-1)*d.std(1,ddof=1)/np.sqrt(N)).mean()
                    out.writerow([int(stress),name,N,R,*np.bincount(forced,minlength=3),*np.bincount(choice,minlength=4),
                        *np.round([*err.mean(0),*np.sqrt((err**2).mean(0)),d.mean(),reject,np.sqrt(reject*(1-reject)/R)],5),*np.bincount(alt,minlength=4),np.mean(choice!=alt),*np.bincount(ac,minlength=4),pattern.sum()])
if __name__=='__main__':bench()
