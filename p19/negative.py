"""Randomize labels on existing phase 18 triplets. Requires the private cache."""
from simulate import *
from robust import adjusted
import os
import hashlib

def run():
    path=Path(os.environ.get('ST18_CACHE',HERE.parent.parent/'raw'))
    files=sorted(path.glob('sub-??.csv'))
    assert len(files)==28
    sig=hashlib.sha256()
    people=[]
    for f in files:
        sig.update(f.read_bytes())
        with f.open() as stream:
            eligible=[(int(r['memory_outcome'].startswith('hit_')),np.log(float(r['response_time'])),float(r['parietal']))
                      for r in csv.DictReader(stream) if r['phase']=='test' and r['condition'] in ('aloud','silent') and float(r['swing'])<=150 and float(r['response_time'])>0]
        x=np.array(eligible)
        if len(x)<54:continue
        assert np.isfinite(x).all()
        x[:,1:]=(x[:,1:]-x[:,1:].mean(0))/x[:,1:].std(0)
        people.append(x)
    n=len(people)
    assert n==27
    print('Input fingerprint',sig.hexdigest(),sum(map(len,people)))
    rng=np.random.default_rng(1904)
    rows=[]
    for name,reps in [('balanced',[6]*9),('focused',[4,4,6,8,8,4,8,8,4])]:
        estimates=[];pred={}
        for _ in range(25):
            batch=[]
            for x in people:
                # A permutation of trial keys keeps behavior, RT, ERP together.
                ix=rng.random((200,len(x))).argsort(axis=1)[:,:54]
                means=np.add.reduceat(x[ix],np.cumsum([0]+reps[:-1]),axis=1)/np.array(reps)[None,:,None]
                batch.append(means.reshape(200,3,3,3))
            a=np.array(batch)
            label=contrasts(a[...,0])[...,3]
            estimates.append(np.c_[label.mean(0),label.std(0,ddof=1)/np.sqrt(n)])
            if name=='balanced':
                u=a.mean(0)
                y=((u[:,0:1]-u[:,1:])*[1,-1,1]).transpose(0,3,1,2).reshape(200,18)
                for k,v in zip(METHODS+['adjusted'],decisions(y,n)+[adjusted(y,n)]):
                    pred.setdefault(k,[]).extend(v)
        est,se=np.concatenate(estimates).T
        rows.append(dict(allocation=name,metric='two_sided_label',runs=len(est),flagged=(abs(est)>t.ppf(.975,n-1)*se).mean(),
                      abstain='',mean=round(est.mean(),6),sd=round(est.std(ddof=1),6)))
        for k,v in pred.items():
            v=np.asarray(v)
            rows.append(dict(allocation=name,metric=k,runs=len(v),flagged=(v>0).mean(),abstain=(v<0).mean(),mean='',sd=''))
    write('negative',rows)
if __name__=='__main__':run()
