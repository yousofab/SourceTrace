"""Paired counterexample and separate preplanned grid sensitivity."""
from analysis import *
from scipy.special import expit
import csv
def audit():
    rng=np.random.default_rng(16)
    n=160
    design_ids=np.array([list(design(v,0)) for v in range(64)])
    assert all(len(set(ids))==24 for ids in design_ids)
    with open('sensitivity.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['cohort','immediate','day1','day7_fresh','day7_repeated','fine_grid_shift','prior_shift','disagreeing_observations'])
        for r in range(300):
            j=np.arange(24)%3-1
            truth=np.arange(24)%12//6
            low=rng.random((n,24))<.4
            a=np.where(rng.random((n,24))<np.where(low,.55,.88),truth,1-truth)
            conflict=(j>=0)&(a!=j)
            p=rng.random((n,12))<.5
            sampled=np.c_[p,~p]
            u=rng.normal(0,.6,(n,1))
            social=rng.integers(2,size=(n,1))
            slope=.55+.65*low+.2*social
            y0=rng.random(a.shape)<expit(-3+u+conflict*slope)
            y1=rng.random(a.shape)<expit(-2.2+u+conflict*slope*.7+.4*y0)
            chance=expit(-1.9+u+.3*y0+.5*y1*sampled)
            noise=rng.random(a.shape)
            # A: additional flips encoded before observation. B: same extra flips only at report.
            increased=expit(-1.9+u+.3*y0+.5*y1*sampled+.45*conflict*slope)
            memory=np.logical_xor(a,noise<increased)
            unchanged=np.logical_xor(a,noise<chance)
            report=np.logical_xor(unchanged,(noise>=chance)&(noise<increased))
            assert np.array_equal(memory,report)
            def estimate(y,mask,size=160,ks=(2,5,12,30,100)):
                valid=np.stack([mask&(j<0),mask&conflict])
                mu,post=posterior((valid&y).sum(2),valid.sum(2),size,ks)
                return (post[1]-post[0])@mu
            y7=memory!=a
            x=estimate(y7,~sampled)
            out.writerow([r,*np.round([estimate(y0,np.ones_like(sampled)),estimate(y1,sampled),x,estimate(y7,sampled),estimate(y7,~sampled,320)-x,estimate(y7,~sampled,160,(5,20,80))-x],7),int(np.sum(memory!=report))])
if __name__=='__main__':audit()
