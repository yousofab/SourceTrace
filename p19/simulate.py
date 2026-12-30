"""Synthetic separability, misspecification, and precision under two allocations."""
import csv
from pathlib import Path
from model import *
from scipy.stats import t
HERE=Path(__file__).resolve().parent

def write(name,rows):
    with open(HERE/(name+'.csv'),'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def recovery():
    rng=np.random.default_rng(1901)
    rows=[];conf=[];k=2000
    for case in ['reference','weak_context','noise_only','latency_shift','erp_shift','source_alias','label_alias']:
        for n in ([32,80,160] if case=='reference' else [80]):
            for idx,profile in enumerate(PROFILES):
                if case=='source_alias' and idx!=2:continue
                if case=='label_alias' and idx!=4:continue
                actual=NAMES[idx] if 'alias' not in case else 'outside'
                data=sample(rng,n,k,profile,.10,case)
                for method,z in zip(METHODS,decisions(data,n)):
                    good=(z==idx) if actual!='outside' else np.zeros(k,bool)
                    bad=(z>=0)&~good
                    row=dict(case=case,n=n,truth=actual,method=method,cohorts=k)
                    rows.append(dict(**row,correct=good.mean(),wrong=bad.mean(),abstain=(z<0).mean()))
                    conf.append(dict(**row,**{name:int((z==i).sum()) for i,name in enumerate(NAMES)},abstain=int((z<0).sum())))
    write('recovery',rows);write('confusion',conf)

def precision():
    # Raw person-level differences. Item generalization is not simulated.
    rng=np.random.default_rng(1902)
    rows=[]
    for n in [32,80,160,240,320,480]:
        for label,rep in [('balanced',[6]*9),('focused',[4,4,6,8,8,4,8,8,4])]:
            assert sum(rep)==54
            for effect in (0,.05,.10):
                out=[]
                for _ in range(20):
                    p=np.tile(BASE,3)+rng.uniform(-.08,.08,(100,n,1))
                    p[:,:,3:]-=np.array([.05,.02,.01,.05+effect,.02,.01])
                    p[:,:,6]-=rng.uniform(-.04,.04,(100,n))
                    draw=rng.binomial(rep,p)/rep
                    a=contrasts(draw.reshape(100,n,3,3))[:,:,3]
                    hw=t.ppf(.975,n-1)*a.std(1,ddof=1)/np.sqrt(n)
                    out.append(np.column_stack([a.mean(1),hw]))
                est,hw=np.concatenate(out).T
                rows.append(dict(allocation=label,n=n,effect=effect,runs=len(est),
                   mean=round(est.mean(),6),half_width=round(hw.mean(),6),
                   coverage=(abs(est-effect)<=hw).mean(),reject=(abs(est)>hw).mean()))
    write('precision',rows)

if __name__=='__main__':
    recovery()
    precision()
