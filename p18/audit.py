"""Independent aggregation, sensitivity to frontal activity and random signs."""
from predict import *

def audit():
    x=task(load())
    assert len(x)==3939 and x.y.sum()==1783
    rows=[]
    for limit in [None,40,25]:
        d=x if limit is None else x[x.eye.abs()<=limit]
        cells=d.pivot_table(index='id',columns=['aloud','y'],values='parietal',aggfunc='mean')
        assert cells.shape==(28,4) and not cells.isna().any().any()
        v=((cells[1,1]-cells[1,0])+(cells[0,1]-cells[0,0]))/2
        if limit is None:
            e=pd.read_csv(root/'effects.csv')
            val=e[(e.method=='150')&(e.feature=='parietal')]['mean'].item()
            assert abs(v.mean()-val)<1e-8
        rng=np.random.default_rng(1802)
        null=rng.choice([-1,1],(100000,28))@v.to_numpy()/28
        p=(1+(abs(null)>=abs(v.mean())).sum())/100001
        rows.append(dict(max_abs_fp2=limit,trials=len(d),sign_p=p,**summarize(v)))
    out=pd.DataFrame(rows)
    out.to_csv(root/'audit.csv',index=False,float_format='%.9g')
    print(out.round(5).to_string(index=False))
if __name__=='__main__':audit()
