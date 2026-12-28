"""Re-use identical panels from missing.py. Follow-up probabilities are hypothetical."""
from model import *
from power import allocation,contrast

def main():
    rng=np.random.default_rng(889901)
    draw=np.random.default_rng(9127)
    n=256
    result=[]
    for _ in range(500):
        z=simulate(allocation(rng,n,'quartet'),rng)
        delayed=z['T']*z['old']
        full=contrast(z,z['y']).mean()
        refusal=(z['report']<0)|(z['report']==2)
        drop=rng.random((n,1))<(.18+1.4*(.54-z['traits'][:,:1]))
        select=(rng.random(delayed.shape)<.35)&(z['y']!=z['A'])&(z['F']==1)
        missing=refusal|drop|select
        u=draw.random(delayed.shape)
        callback=draw.random(delayed.shape)
        for p in [.25,.5,.75,1.]:
            ask=(u<p)&missing
            for name in ['ideal','selective_return']:
                # In the adverse world, response is .4 for errors and .9 otherwise.
                # Analyst assumes common .8 response rather than knowing hidden correctness.
                got=ask if name=='ideal' else ask&(callback<np.where(z['y']==z['A'],.9,.4))
                pi=p*(1 if name=='ideal' else .8)
                w=(~missing).astype(float)+got/pi
                est=contrast(z,.5+w*(z['y']-.5)).mean()
                result.append([p,name,(ask*delayed).sum(),(got*delayed).sum(),full,est,est-full,float(est>0)])
    out=[['sample_fraction','return','mean_requests','mean_recovered','full','estimate','bias','positive_fraction','rmse_vs_full']]
    for p in [.25,.5,.75,1.]:
        for name in ['ideal','selective_return']:
            a=np.array([r[2:] for r in result if r[:2]==[p,name]])
            out.append([p,name,*a.mean(0),np.sqrt(np.mean(a[:,4]**2))])
    save('followup.csv',out)
if __name__=='__main__':main()
