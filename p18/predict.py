"""Retrospective prediction conditional on an old-item hit. Never use row-wise splits."""
from effects import *
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
def task(data,limit=150):
    a=data[(data.phase=='test')&data.memory_outcome.isin(['hit_remember','hit_know'])&(data.swing<=limit)&(data.response_time>0)].copy()
    a['y']=(a.response=='remember').astype(int)
    a['logRT']=np.log(a.response_time)
    a['aloud']=(a.condition=='aloud').astype(int)
    a['order']=a.position/360
    return a.reset_index(drop=True)
def score(train,test,cols):
    model=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=500))
    model.fit(train[cols],train.y)
    return model.predict_proba(test[cols])[:,1].clip(1e-8,1-1e-8)
def assess(test,p):
    y=test.y.to_numpy()
    return np.array([roc_auc_score(y,p),np.mean((y-p)**2),-np.mean(y*np.log2(p)+(1-y)*np.log2(1-p))])
def cv(d,models,split='person'):
    out=[]
    for s,test in d.groupby('id'):
        train=d[d.id!=s] if split=='person' else d[d.batch!=test.batch.iloc[0]]
        assert not set(train.id)&set(test.id)
        out.append([assess(test,score(train,test,cols)) for cols in models.values()])
    return np.array(out)
def table(x,models,label,ref):
    rows=[]
    for i,model in enumerate(models):
        for j,metric in enumerate(['auc','brier','bits']):
            diff=(x[:,i,j]-x[:,ref,j])*(1 if j==0 else -1)
            if i==ref:
                info=dict(n=len(x),mean=0.,lo=0.,hi=0.,positive=0,p=np.nan)
            else:info=summarize(diff)
            rows.append(dict(split=label,model=model,metric=metric,score=x[:,i,j].mean(),**info))
    return rows
base=['aloud','length','order','logRT']
erp=['frontal','parietal']
def main():
    data=load()
    batch=pd.read_csv(cache/'participants.tsv',sep='\t').set_index('participant_id').eeg_recording_software
    data['batch']=data.id.map(batch)
    rows=[]
    for lim,split in [(150,'person'),(100,'person'),(200,'person'),(150,'batch')]:
        d=task(data,lim)
        print(lim,split,len(d),d.y.sum(),d.groupby('id').y.value_counts().min())
        models=dict(behavior=base,joint=base+erp+['theta'],erp=base+erp,theta=base+['theta'],pre=base+['preF','preP'],ocular=base+['eye'])
        x=cv(d,models,split)
        rows+=table(x,models,split+str(lim),0)
    out=pd.DataFrame(rows)
    out.to_csv(root/'prediction.csv',index=False,float_format='%.9g')
    print(out[(out.split=='person150') | ((out.model=='joint')&(out.metric=='bits'))].round(5).to_string(index=False))
if __name__=='__main__':main()
