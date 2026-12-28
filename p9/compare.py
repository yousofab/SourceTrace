"""Paired participants. One JS policy for simulation and rehearsal."""
from pathlib import Path
import numpy as np
import sys,subprocess,csv,json
R=Path(__file__).parent
sys.path.insert(0,str(R.parent/'p8'))
from model import simulate,TRAITS
from power import allocation
MODES=['full','fixed','prior','adaptive','greedy','robust']
def save(name,lines):
    with (R/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(lines)
def run(seed,scenario):
    rng=np.random.default_rng(seed)
    v=allocation(rng,256,'quartet')
    z=simulate(v,rng,effect=0 if scenario=='zero' else -.12,stress=scenario=='stress')
    pick=np.where(z['old'])
    def arr(k):return z[k][pick].reshape(-1,32)
    rows=[]
    for i in range(len(v)):
        r=[]
        for j in np.flatnonzero(z['old'][i]):
            x={k:int(z[k][i,j]) for k in ['A','B','T','F','I','E','old','id']}
            x.update(y=int(z['report'][i,j]),u=rng.random())
            r.append(x)
        rows.append(r)
    res=json.loads(subprocess.check_output(['node',str(R/'batch.cjs')],input=json.dumps(rows).encode()))
    pars=np.array([[a[0] for a in b] for b in res])
    log=np.array([[a[1] for a in b] for b in res])
    chosen,pi=log[...,0],log[...,1]
    assert np.all(chosen[:,0].sum(1)==32) and np.all(chosen[:,1:].sum(2)==16)
    assert np.all((pi>0)&(pi<=1))
    # Original binary reports unknown after omissions. Target the observed yes/no contrast
    # with unsure and refusal scored midpoint for this sensitivity analysis only.
    report=arr('report')
    y=np.where((report==1)|(report==0),report-.5,0)
    score=(2*arr('I')-1)*(2*arr('F')-1)*arr('T')*y/4
    estimate=(score[:,None,:]*chosen/pi).sum(-1)
    raw=(score[:,None,:]*chosen).sum(-1)*np.array([1,2,2,2,2,2])
    return [pars[:,:,:,0],pars[:,:,:,1],z['traits'][:,:4],estimate,raw,
            (chosen!=chosen[:,2:3]).mean(2), (chosen/pi).max(2)]

def main():
    stats=[['scenario','mode','trait','n','rmse','r','mean_posterior_sd','bias','delta_mse_vs_fixed','paired_low','paired_high']]
    sampling=[['scenario','mode','mean_full','mean_unweighted','mean_ipw','ipw_rmse_individual','changed_vs_prior','max_weight']]
    for j,s in enumerate(['clean','stress','zero']):
        blocks=[run(93000+100*j+i,s) for i in range(16)]
        pred,sd,truth,ipw,raw,diff,wt=[np.concatenate(col) for col in zip(*blocks)]
        n=len(truth)
        err=pred-truth[:,None,:]
        for k,m in enumerate(MODES):
            for t in range(4):
                e=err[:,k,t]
                d=(e**2-err[:,1,t]**2).reshape(16,-1).mean(1)
                h=2.13145*d.std(ddof=1)/4
                stats.append([s,m,TRAITS[t],n,np.sqrt(np.mean(e**2)),np.corrcoef(pred[:,k,t],truth[:,t])[0,1],
                              sd[:,k,t].mean(),e.mean(),d.mean(),d.mean()-h,d.mean()+h])
            sampling.append([s,m,ipw[:,0].mean(),raw[:,k].mean(),ipw[:,k].mean(),
                             np.sqrt(np.mean((ipw[:,k]-ipw[:,0])**2)),diff[:,k].mean(),wt[:,k].max()])
    save('comparison.csv',stats)
    save('sampling.csv',sampling)
if __name__=='__main__':main()
