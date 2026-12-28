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
    log=np.array(json.loads(subprocess.check_output(['node',str(R/'improve.cjs')],input=json.dumps(rows).encode())))
    report=arr('report')
    y=np.where((report==1)|(report==0),report-.5,0)[:,None,:]
    w=log[...,0]/log[...,1]
    pred=log[...,2]
    sign=((2*arr('I')-1)*(2*arr('F')-1)*arr('T')/4)[:,None,:]
    return np.stack([((w-1)*y*sign).sum(2),((w-1)*(y-pred)*sign).sum(2)],axis=2)

if __name__=='__main__':
    lines=[['scenario','mode','estimator','n','bias','rmse','delta_mse_vs_fixed_simple','low','high']]
    for j,s in enumerate(['clean','stress','zero']):
        errors=np.array([run(97000+100*j+i,s) for i in range(16)])
        for k,m in enumerate(['fixed','adaptive','guarded']):
            for e in range(2):
                a=errors[:,:,k,e]
                delta=(a**2-errors[:,:,0,0]**2).mean(1)
                h=2.13145*delta.std(ddof=1)/4
                lines.append([s,m,['simple','augmented'][e],a.size,a.mean(),np.sqrt(np.mean(a**2)),delta.mean(),delta.mean()-h,delta.mean()+h])
    save('holdout.csv',lines)
