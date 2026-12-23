"""Post-response only. The simulated calibration shift is deliberately adverse."""
import numpy as np
from scipy.special import expit
from scipy.sparse import csr_matrix
from .panels import panel,ROOT,save
from .predict import split,fit

def features(d,kind):
    a=[np.ones(len(d['x'])),d['r'],d['l'],d['x']]
    if kind in ('time','combined'):
        a.append(np.log(d['rt']))
    if kind in ('confidence','combined'):
        a.append(d['conf']-.5)
    return csr_matrix(np.column_stack(a))

def run(reps=40):
    rows=[['scenario','feature','panels','brier','avg_pred_minus_actual']]
    records={}
    for seed in range(94000,94000+reps):
        d=panel(seed)
        train,_,_,test=split(d,seed+7)
        y=d['i']*d['e']
        changed=panel(seed,stress='fatigue')
        for kind in ('baseline','time','confidence','combined'):
            coef=fit(features(d,kind),y,train)
            for label,t in [('stable',d),('shifted',changed)]:
                pred=expit(features(t,kind)[test]@coef)
                err=pred-y[test]
                records.setdefault((label,kind),[]).append([np.mean(err**2),np.mean(err)])
    for key,v in records.items():
        rows.append([*key,reps,*np.mean(v,0)])
    save(ROOT/'auxiliary.csv',rows)
if __name__=='__main__':
    run()
