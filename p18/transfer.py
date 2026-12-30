"""Fixed ERP-only decoder. No target fitting, threshold selection or adaptation."""
from predict import *

def run():
    train=task(load())
    objects=pd.read_csv(cache/'objects.csv')
    assert len(objects)==9000 and objects.subj.nunique()==30
    assert not objects.duplicated(['subj','task_num','trial_num']).any()
    d=objects.dropna(subset=erp).copy()
    assert len(d)==8357
    d['y']=(d.rk_judg=='Remember').astype(int)
    d['prob']=score(train,d,erp)
    rows=[]
    def add(sample,metric,count,values):
        # AUC reported as difference from the chance level.
        rows.append(dict(sample=sample,metric=metric,trials=count,**summarize(values)))
    add('words_LOSO','auc_minus_half',len(train),cv(train,{'erp':erp})[:,0,0]-.5)
    for name,types,minimum in [('targets',['Target'],1),('targets_min10',['Target'],10),('all_old',['Target','Distractor'],1)]:
        h=d[d.obj_type.isin(types)&d.rk_judg.isin(['Remember','Know'])]
        sizes=h.groupby(['subj','y']).size().unstack(fill_value=0)
        h=h[h.subj.isin(sizes.index[sizes.min(axis=1)>=minimum])]
        print(name,len(h),h.y.sum(),h.subj.nunique())
        groups=h.groupby('subj')
        add(name,'auc_minus_half',len(h),[roc_auc_score(a.y,a.prob)-.5 for _,a in groups])
        means=h.groupby(['subj','y']).parietal.mean().unstack()
        add(name,'parietal_RK',len(h),means[1]-means[0])
        if name=='targets':
            # Avoid comparing trials from different task blocks.
            auc=[];n=0
            for _,a in groups:
                block=[]
                for _,b in a.groupby('task_num'):
                    if b.y.nunique()==2:
                        block.append(roc_auc_score(b.y,b.prob)-.5)
                        n+=len(b)
                if block:auc.append(np.mean(block))
            add('within_block','auc_minus_half',n,auc)
    k=d[(d.obj_type=='Target')&(d.rk_judg=='Know')]
    cr=d[(d.obj_type=='New (Lure)')&(d.rk_judg=='New')]
    diff=(k.groupby('subj').frontal.mean()-cr.groupby('subj').frontal.mean()).dropna()
    add('targets_vs_lures','frontal_KCR',k.subj.isin(diff.index).sum()+cr.subj.isin(diff.index).sum(),diff)
    out=pd.DataFrame(rows)
    out.to_csv(root/'transfer.csv',index=False,float_format='%.9g')
    print(out.round(5).to_string(index=False))
if __name__=='__main__':run()
