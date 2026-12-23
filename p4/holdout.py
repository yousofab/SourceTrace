"""Fresh design comparison. No policy fitted on these draws."""
from .efficiency import estimate
from .panels import panel,ROOT,save,contrast
import numpy as np

def run(reps=500):
    rows=[['writers','families','targets','fraction','effect','panels','questions','delta',
        'null_or_effect_exclusion','mcse','halfwidth','AH_to_HH','HA_to_AA','phase3_delta']]
    for n,p,m,q in [(96,96,48,1.),(112,112,48,1.),(128,128,48,1.),(128,128,48,.75),(144,144,48,.75),
                     (160,160,48,.5),(192,192,48,.5),(240,240,24,.75)]:
        for eff in [0.,.20]:
            rec=[]
            for j in range(reps):
                d=panel(274000+j,n,p,m,eff)
                ask,_,b,h=estimate(d,q,.5)
                # Full-answer reference for directional and phase 3 contrasts only.
                pairs=d['e']*(1-d['i'])
                rec.append([ask*n*m,b,abs(b)>h,h,
                    *[contrast(4*pairs*(d['a']==k),d) for k in (2,1)],2*contrast(d['i'],d)])
            avg=np.mean(rec,axis=0)
            rows.append([n,p,m,q,eff,reps,*avg[:3],np.sqrt(avg[2]*(1-avg[2])/reps),*avg[3:]])
    save(ROOT/'holdout.csv',rows)
if __name__=='__main__':
    run()
