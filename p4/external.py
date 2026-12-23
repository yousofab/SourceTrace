"""Audit printed counts. Randomization uncertainty conditional on fixed responses."""
from pathlib import Path
import numpy as np
from phase2 import save
from p3.ratings import read
ROOT=Path(__file__).parent

def counts():
    source=np.genfromtxt(ROOT/'external.csv',delimiter=',',dtype=str,skip_header=1)
    x=source[:,4:].astype(int)
    assert source.shape==(12,7) and list(source[:,3])==list('EUN')*4
    assert (x.sum(1)==32*source[:,2].astype(int)).all()
    return x.reshape(4,3,3)

def audit():
    x=counts()
    out=[['experiment','arm','targets','recognized','joint_success','false_alarm','conditional_correct',
          'all_correct_lower','all_correct_upper']]
    for j,(e,u,n) in enumerate(x):
        good=e[0]+u[1]
        total=e.sum()+u.sum()
        miss=e[2]+u[2]
        out.append([j//2+1,'CX'[j%2],total,total-miss,good/total,1-n[2]/n.sum(),
                    good/(total-miss),good/total,(good+miss)/total])
    save(ROOT/'external_results.csv',out)
    # The complete ratings table permits a design-based randomization benchmark.
    m,f,_=read()
    correct=m[:,3:].sum(1)+f[:,:3].sum(1)
    totals=(m+f).sum(1)
    rng=np.random.default_rng(90017)
    rows=[['min_rating','fraction','questions','target','mean','bias','rmse','exact_sd']]
    for gate in (4,5,6):
        old=7-gate
        n=totals[old:].sum()
        good=correct[old:].sum()
        t=correct.sum()/3840
        for frac in [0,.1,.25,.5,1.]:
            k=round(n*frac)
            if k:
                draws=rng.hypergeometric(good,n-good,k,10000)
                y=(correct[:old].sum()+n*draws/k)/3840
                sd=(n/3840)*np.sqrt((good/n)*(1-good/n)*(n-k)/(k*(n-1)))
            else:
                y=np.full(10000,correct[:old].sum()/(3840-n))
                sd=0.
            rows.append([gate,frac,3840-n+k,t,y.mean(),y.mean()-t,np.sqrt(np.mean((y-t)**2)),sd])
    save(ROOT/'audit.csv',rows)
if __name__=='__main__':
    audit()
