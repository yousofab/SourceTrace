"""Amortized ridge point estimates. Do not treat these as posterior draws."""
from model import *
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def features(z,aux):
    old=z['old'].astype(bool)
    mask=old&(z['report']>=0)&(z['report']<2)
    a=2*z['A']-1
    b=2*z['B']-1
    tgt=2*z['report']-1
    f=[(z['A']+z['B']).sum(1)/32, (z['rec']*old).sum(1)/32,mask.mean(1)]
    for time in (0,1):
        m=mask&(z['T']==time)
        avg=lambda x:(x*m).sum(1)/np.maximum(m.sum(1),1)
        for x in [a,b,tgt,tgt*a,tgt*b,tgt*(2*z['J']-1),tgt*(np.arange(40)%20-9.5),
                  tgt*a*(2*z['F']-1),a*b,(2*z['draft']-1)*b]:
            f.append(avg(x))
        if aux:
            for x in [z['conf'],z['conf']*a,z['conf']*a*b,np.log(z['rt']),np.log(z['rt'])*a]:
                f.append(avg(x))
    return np.column_stack(f)

def sample(seed,n,stress):
    rng=np.random.default_rng(seed)
    chunks=[simulate(rng.integers(256,size=256),rng,stress=stress) for _ in range(n//256)]
    return {k:np.concatenate([z[k] for z in chunks]) for k in chunks[0]}

def run():
    clean=sample(801,8192,False)
    stress=sample(802,8192,True)
    tests={'clean':sample(901,4096,False),'stress':sample(902,4096,True)}
    shift=sample(903,4096,False)
    shift['rt']=np.rint(1.6*shift['rt'])
    shift['conf']=3-shift['conf']
    tests['device_scale']=shift
    lines=[['model','test','trait','n','r','rmse','mean_baseline_rmse','skill','bias']]
    for name in ['responses','auxiliary','augmented']:
        aux=name!='responses'
        x=features(clean,aux)
        y=clean['traits']
        if name=='augmented':
            # Equal training budget. Mix independent simulated contaminants and device offsets.
            rng=np.random.default_rng(202)
            mix={k:np.concatenate([clean[k][:4096],stress[k][:4096]]) for k in clean}
            mix['rt']=mix['rt']*np.exp(rng.uniform(-.45,.55,(8192,1)))
            mix['conf']=np.where(rng.random((8192,1))<.3,3-mix['conf'],mix['conf'])
            x,y=features(mix,True),mix['traits']
        model=make_pipeline(StandardScaler(),Ridge(alpha=50)).fit(x,y)
        for scenario,z in tests.items():
            pred=model.predict(features(z,aux))
            for j,label in enumerate(TRAITS):
                error=pred[:,j]-z['traits'][:,j]
                base=np.mean((z['traits'][:,j]-y[:,j].mean())**2)
                mse=np.mean(error**2)
                lines.append([name,scenario,label,len(pred),np.corrcoef(pred[:,j],z['traits'][:,j])[0,1],
                              mse**.5,base**.5,1-mse/base,error.mean()])
    save('recovery.csv',lines)

if __name__=='__main__': run()
