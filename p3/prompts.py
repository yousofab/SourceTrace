"""Balanced crossed writer × prompt design, marginal probability contrast."""
import numpy as np
from scipy.special import ndtr
from scipy.stats import t
from .recovery import ROOT
from phase2 import save

def design(p):
    # 96 writers, 48 responses each. Consecutive groups of four get rotated conditions.
    i,j=np.indices((96,48))
    prompt=(i//4*4+j)%p
    arm=(i+j)%4
    return prompt,arm//2,arm%2

def run(p,r=1000):
    prompt,x,y=design(p)
    rng=np.random.default_rng(692)
    sign=(2*x-1)*(2*y-1)
    results=[]
    for _ in range(r):
        w=rng.normal(0,.4,(96,1))
        slope=rng.normal(0,.45,p)
        # Symmetric display coding guarantees zero marginal interaction in expectation.
        eta=(y-.5)*(1.15+(x-.5)*slope[prompt])+.25-w
        obs=rng.random(x.shape)<ndtr(eta)
        value=4*obs*sign
        avg=value.mean()
        # Subtract cell means before constructing influence sums.
        residual=value.copy().astype(float)
        for mask in (2*x+y==i for i in range(4)):
            residual[mask]-=value[mask].mean()
        residual/=value.size
        def variance(keys):
            sums=np.bincount(keys.ravel(),weights=residual.ravel())
            n=len(np.unique(keys))
            return (sums@sums)*n/(n-1)
        vw=residual.sum(1).var(ddof=1)*96
        vp=variance(prompt)
        vi=variance(np.arange(96)[:,None]*p+prompt)
        results.append([avg,vw,vw+vp-vi])
    a,v,b=np.array(results).T
    for name,var,df in [('writer',v,95),('crossed',b,min(p,96)-1)]:
        width=t.ppf(.975,df)*np.sqrt(np.maximum(var,0))
        yield [p,name,r,a.mean(),a.std(ddof=1),int((var<=0).sum()),
               (abs(a)<=width).mean(),2*width.mean()]

if __name__=='__main__':
    save(ROOT/'allocation.csv',[['writer_slot','item_slot','family','display','truth_match'],
         *([i+1,j+1,int(f[i,j])+1,int(x[i,j]),int(y[i,j])] for f,x,y in [design(96)]
           for i in range(96) for j in range(48))])
    save(ROOT/'prompts.csv',[['families','interval','panels','bias','sampling_sd',
        'nonpositive_variances','coverage','mean_width'],*(r for p in (12,24,48,96) for r in run(p))])
