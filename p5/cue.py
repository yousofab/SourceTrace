"""One randomized style sign per item, balanced over each three-item set up to one."""
import numpy as np
from scipy.stats import t
from recovery import T,I,E,W,mean,write


def run_case(residual,n,seed):
    rng = np.random.default_rng(seed)
    estimates = []
    decisions = []
    for _ in range(20):
        shape = (50,n,1)
        u = lambda s: rng.uniform(-s,s,shape)
        d = .44+u(.08)+T*(.09+u(.045))
        c = .08+u(.03)+T*u(.02)
        b = .02+u(.06)+T*u(.04)
        # One positive, one negative, one random per cell. Randomize item order in field.
        j = rng.choice([-1,1],(50,n,16,3))
        j[...,0],j[...,1] = -1,1
        mu = mean(d,c,b)[...,None]+T[:,None]*(.09*j+residual*E[:,None])
        assert np.max(abs(mu))<=1
        y = 2*(rng.random(mu.shape)<(1+mu)/2)-1
        a = y.mean(-1) @ W.T
        # Within-cell cue slope from the paired positive/negative items.
        slope = (y[...,1]-y[...,0]) @ T/16
        x = np.concatenate((a,slope[...,None]),axis=2)
        z = x.mean(1)
        se = x.std(1,ddof=1)/np.sqrt(n)
        test = abs(z)>t.ppf(1-.05/6,n-1)*se
        decisions.append(np.column_stack([(test[:,0] & (z[:,0]>0) & ~test[:,1] & ~test[:,2]),
                       (~test[:,0] & test[:,1] & ~test[:,2]),test[:,1],
                       z[:,3]>t.ppf(.975,n-1)*se[:,3]]))
        estimates.append(z)
    return [n,residual,1000,*np.vstack(estimates).mean(0),*np.vstack(decisions).mean(0)]


if __name__=='__main__':
    write('cue.csv','writers,residual,panels,D,C,B,cue,D_only_positive,C_only,any_C,cue_detected_positive'.split(','),
          [run_case(r,n,81000+k+10*n) for n in (128,192,256) for k,r in enumerate([0,.03,.06])])
