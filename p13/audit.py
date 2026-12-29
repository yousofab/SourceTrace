"""Simulate paired judgments, no human records."""
import numpy as np,csv
from pathlib import Path
from itertools import product
def trial(rng,n,p,retest,skip,groups=1000):
    # Probability of adopting the cue after spontaneous reconsideration.
    shape=(groups,n,24)
    i,e,j=np.tile(list(product([0,1],[0,1],[-1,0,1])),(2,1)).T
    acc=rng.uniform(.52,.92,(groups,n,1))
    first=np.where(rng.random(shape)<acc,i,1-i)
    spontaneous=first^(rng.random(shape)<retest)
    w=rng.uniform(.5,1.5,(groups,n,1))*p
    final=np.where((j>=0)&(rng.random(shape)<w),j,spontaneous)
    miss=(j==1)&(final==1)&(rng.random(shape)<skip)
    sign=np.where(j==-1,0,2*j-1)
    def score(y):return ((y-first)*sign).sum(2)/8
    full=score(final)
    observed=score(np.where(miss,0,final))
    lo=observed-(miss&(j==0)).sum(2)/8
    hi=observed+(miss&(j==1)).sum(2)/8
    assert np.all((lo<=full)&(hi>=full))
    x=observed.mean(1)
    return [n,p,retest,skip,groups,full.mean(),x.mean(),np.abs(x-p).mean(),
            np.quantile(x,.025),np.quantile(x,.975),lo.mean(),hi.mean(),
            (first[:,:,j==-1]!=final[:,:,j==-1]).mean()]
if __name__=='__main__':
    rng=np.random.default_rng(130029)
    with (Path(__file__).parent/'audit.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('sessions adoption retest skip groups full observed mae q025 q975 lower upper neutral_change'.split())
        for n in (20,40,80):
            for args in [(0,.18,0),(.15,.18,0),(.15,.04,0),(.15,.18,.25),(0,.18,.25)]:
                out.writerow(trial(rng,n,*args))
