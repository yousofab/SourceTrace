"""Aggregates only. Unit of inference: participant."""
from acquire import *
from scipy.stats import ttest_1samp,pearsonr
from scipy.stats import false_discovery_control
def summarize(x):
    x=np.asarray(x,float)
    assert np.isfinite(x).all()
    rng=np.random.default_rng(1801)
    lo,hi=np.percentile(rng.choice(x,(10000,len(x))).mean(1),[2.5,97.5])
    return dict(n=len(x),mean=x.mean(),lo=lo,hi=hi,positive=int((x>0).sum()),p=ttest_1samp(x,0).pvalue)
def source():
    tab=pd.read_csv(get('derivatives/analysis-manuscript/erp_mean_amplitudes.tsv'),sep='\t')
    assert set(tab.participant_id)==set(subjects())
    result={}
    for metric,phase,win,channels,first,second in [
        ('frontal','test','300-500','F3 Fz F4','know','correct_rejection'),
        ('parietal','test','500-900','P3 Pz P4','remember','know'),
        ('late','study','600-1000','P3 Pz P4','remember','forgotten')]:
        d=tab[(tab.phase==phase)&(tab.time_window_ms==win)&tab.channel.isin(channels.split())]
        means=d.groupby(['participant_id','memory']).mean_amplitude_uV.mean().unstack()
        result[metric]=means[first]-means[second]
    return pd.DataFrame(result)
def load():
    data=[]
    for s in subjects():
        d=pd.read_csv(cache/(s+'.csv'))
        assert len(d)==600 and (d.phase=='test').sum()==360
        d['id']=s;data.append(d)
    return pd.concat(data,ignore_index=True)
def individual(d):
    test=d[d.phase=='test']
    study=d[d.phase=='study']
    a=test.groupby(['id','memory_outcome','condition'])[['parietal','frontal','theta']].mean().groupby(level=[0,1]).mean().unstack()
    b=study.groupby(['id','subsequent_memory','condition'])[['late','p3']].mean().groupby(level=[0,1]).mean().unstack()
    return pd.DataFrame(dict(frontal=a.frontal.hit_know-a.frontal.correct_rejection,parietal=a.parietal.hit_remember-a.parietal.hit_know,
        late=b.late.remember-b.late.forgotten,p3=b.p3.remember-b.p3.forgotten,theta=a.theta.hit_remember-a.theta.hit_know))
def report():
    data=load()
    manuscript=source()
    rows=[]
    for method in ['archive',100,150,200]:
        vals=manuscript if method=='archive' else individual(data[data.swing<=method])
        for k in vals:
            r=vals[k].corr(manuscript[k]) if k in manuscript and method!='archive' else np.nan
            rows.append(dict(method=method,feature=k,**summarize(vals[k]),agreement_r=r))
    out=pd.DataFrame(rows)
    for m in out.method.unique():
        idx=out.method==m
        out.loc[idx,'q']=false_discovery_control(out.loc[idx,'p'])
    out.to_csv(root/'effects.csv',index=False,float_format='%.9g')
    print(out[out.method.isin(['archive',150])].round(5).to_string(index=False))
if __name__=='__main__':report()
