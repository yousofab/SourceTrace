"""Fresh seed evaluation of random audit fractions on a weaker shift."""
from .panels import panel,contrast,interval,sample,save,ROOT
import numpy as np

def estimate(d,q,offset):
    agree=np.where(np.isin(d['a'],[0,3]),d['i'],1-d['i'])
    ask,complete,prob=sample(d,q)
    z=offset+np.where(complete,(agree-offset)/prob,0.)
    est=contrast(z,d)
    return ask.mean(),contrast(agree,d),est,interval(z,d)

def run(reps=500):
    rows=[['shift','fraction','offset','reps','asked','mean_full','mean_estimate',
           'bias','rmse_vs_full','mean_halfwidth','exclude_zero']]
    for shift in (0.,.2):
        data={}
        for seed in range(73000,73000+reps):
            d=panel(seed,effect=shift)
            for q in (.1,.25,.5,.75,1.):
                for offset in (0.,.5):
                    a,target,b,h=estimate(d,q,offset)
                    data.setdefault((q,offset),[]).append([a,target,b,b-target,(b-target)**2,h,abs(b)>h])
        for (q,offset),values in data.items():
            m=np.mean(values,0)
            m[4]=np.sqrt(m[4])
            rows.append([shift,q,offset,reps,*m])
    save(ROOT/'efficiency.csv',rows)
if __name__=='__main__':
    run()
