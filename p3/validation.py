"""Fixed-truth interval coverage. Does not sample from the prior."""
from .hierarchy import fit,panel,WIDTH,ROOT
from phase2 import save
import numpy as np

def run(reps=100):
    rows=[['scenario','fit','term','panels','bias','rmse','coverage95','mean_width']]
    for scenario in ['base','both','scale','incentive','writer','prompt']:
        truth=np.array([-.5,-.25,0.] if scenario=='both' else
                       [0.,0.,np.log(1.45) if scenario=='scale' else 0.])
        for method,width in [('fixed',WIDTH),('flex',np.r_[WIDTH,.4]),('standard',np.r_[WIDTH,.4])]:
            results=[fit(*panel(scenario,801+j),nodes=31,width=width,standard=method=="standard") for j in range(reps)]
            values,sd=np.array(results).transpose(1,0,2)[:,:,[2,3,5]]
            target=truth.copy()
            if method=='standard':
                if scenario=='scale':
                    target=np.array([1.15*(1/1.45-1),-.25*(1/1.45-1),-np.log(1.45)])
                if scenario=='writer':
                    target[2]=np.log(.55)
            err=values-target
            for i,term in enumerate(('delta_d','delta_c','log_scale')):
                rows.append([scenario,method,'log_writer_ratio' if method=='standard' and i==2 else term,reps,err[:,i].mean(),np.sqrt(np.mean(err[:,i]**2)),
                             (abs(err[:,i])<=1.96*sd[:,i]).mean(),3.92*sd[:,i].mean()])
    save(ROOT/'validation.csv',rows)
if __name__=='__main__':
    run()
