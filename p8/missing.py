"""Partial identification of the complete-cohort report contrast."""
from power import allocation,contrast
from model import *

def study(seed,n=256,reps=500):
    rng=np.random.default_rng(seed)
    rows=[]
    for _ in range(reps):
        z=simulate(allocation(rng,n,'quartet'),rng)
        delayed=z['T']*z['old']
        sign=(2*z['I']-1)*(2*z['F']-1)
        full=contrast(z,z['y']).mean()
        refusal=(z['report']<0)|(z['report']==2)
        drop=rng.random((n,1))<(.18+1.4*(.54-z['traits'][:,:1]))
        select=(rng.random(sign.shape)<.35)&(z['y']!=z['A'])&(z['F']==1)
        for label,absent in [('ordinary',refusal),('attrition',refusal|drop),('selective',refusal|drop|select)]:
            observed=delayed*(~absent)
            low=((observed*z['y']*sign).sum()-(delayed*absent*(sign<0)).sum())/(4*n)
            high=((observed*z['y']*sign).sum()+(delayed*absent*(sign>0)).sum())/(4*n)
            assert low<=full<=high
            naive=0
            for i in [0,1]:
                for f in [0,1]:
                    mask=(observed>0)&(z['I']==i)&(z['F']==f)
                    naive+=(2*i-1)*(2*f-1)*z['y'][mask].mean()
            rows.append((label,1-observed.sum()/(16*n),full,naive,naive-full,low,high,float(low<=0<=high)))
    out=[['scenario','missing','complete','available','bias_vs_complete','lower','upper','fraction_including_zero']]
    for label in ('ordinary','attrition','selective'):
        out.append([label,*np.mean([r[1:] for r in rows if r[0]==label],axis=0)])
    save('missing.csv',out)
if __name__=='__main__':study(889901)
