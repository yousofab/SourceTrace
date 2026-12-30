from effects import *
def verify():
    a=load()
    assert a.id.nunique()==28 and len(a)==16800
    b=pd.read_csv(get('derivatives/analysis-manuscript/behavior.tsv'),sep='\t').set_index('participant_id')
    diffs=[];times=[]
    for s in subjects():
        events=pd.read_csv(get(subpath(s)+'events.tsv'),sep='\t')
        x=events[events.trial_type.str.startswith('test_')]
        key=events[events.trial_type=='response']
        assert len(key)==len(x)==360 and (key.response.to_numpy()==x.response.to_numpy()).all()
        times.extend(abs(key.onset.to_numpy()-x.onset.to_numpy()-x.response_time.to_numpy()-2))
        for kind in ['aloud','silent']:
            for y in ['remember','know']:
                diffs.append(abs(((x.condition==kind)&(x.response==y)).sum()-b.loc[s,'n_'+y+'_'+kind]))
    print('Archive count absolute errors',sum(diffs),'RT residual quantiles s',np.percentile(times,[50,95,100]))
    rows=[]
    for lim in [100,150,200]:
        d=a[a.swing<=lim]
        test=d[d.phase=='test']
        h=test[test.memory_outcome.isin(['hit_remember','hit_know'])]
        sizes=h.groupby(['id','condition','response']).size().unstack([1,2]).fillna(0)
        ok=sizes.min(axis=1)>=10
        sub=individual(d).loc[ok]
        for k in ['parietal','theta']:
            rows.append(dict(limit=lim,test_kept=len(test),study_kept=len(d)-len(test),old_hits=len(h),metric=k,**summarize(sub[k])))
    report=pd.DataFrame(rows)
    report.to_csv(root/'qc.csv',index=False,float_format='%.9g')
    print(report.round(5).to_string(index=False))
if __name__=='__main__':verify()
