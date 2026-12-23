"""Estimate relative evidence scale using a common incentive shift as an anchor."""
import numpy as np
from scipy.special import ndtri
from phase2 import save
from .recovery import generate,estimate,ROOT,MODELS,R

def adjust(k,t):
    z=ndtri((k+.5)/(t+1))
    steps=((z[:,:,:,2]-z[:,:,:,0])/2).mean(2)
    ratio=steps[:,0]/np.where(steps[:,1]!=0,steps[:,1],np.nan)
    valid=(steps.min(1)>.15)&(ratio>.5)&(ratio<2)
    center=z[:,:,:,[0,2]].mean(-1)
    dif=center[:,1]*ratio[:,None]-center[:,0]
    return np.stack((dif[:,1]-dif[:,0],-dif.mean(1)),1),valid,ratio

def compare(n,m,label,stress):
    # Independent random stream from design screen, same panel for each estimator.
    rng=np.random.default_rng([624,n,m,list(MODELS).index(label)])
    raw,adjusted,keep,ratios=[],[],[],[]
    for _ in range(R//20):
        k,t=generate(rng,20,n,m,MODELS[label],stress)
        fit,valid,ratio=adjust(k,t)
        raw.append(estimate(k,t)[0])
        adjusted.append(fit)
        keep.extend(valid)
        ratios.extend(ratio)
    good=np.array(keep)
    def rmse(a):
        err=np.vstack(a)[good]-MODELS[label]
        return np.sqrt(np.mean(err**2,axis=0)) if len(err) else ('','')
    return [stress,n,12*m,label,R,int(good.sum()),np.median(np.array(ratios)[good]) if good.any() else '',
            *rmse(raw),*rmse(adjusted)]

if __name__=='__main__':
    save(ROOT/'scale.csv',[['scenario','writers','targets','generator','panels','usable','median_ratio',
        'raw_d_rmse','raw_c_rmse','adjusted_d_rmse','adjusted_c_rmse'],
        *(compare(96,4,label,stress) for stress in ['base','scale','incentive','weak','selection'] for label in MODELS)])
