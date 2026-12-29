from model import *
from registry import mapping,register,analyze,validate,ROOT
from itertools import product
import json,tempfile,csv
# Exact small-case enumeration independent of the forward-backward recursion.
for n in (2,4,8):
    ll=np.linspace(-2,3,n)
    h=np.linspace(.05,.4,n-1)
    paths=np.array(list(product([0,1],repeat=n)))
    diff=paths[:,1:]!=paths[:,:-1]
    weight=.5*np.where(diff,h,1-h).prod(1)*np.exp(paths@ll)
    ev,state,edge=smooth(ll[None],h)
    assert np.allclose(ev,np.log(weight.sum()))
    assert np.allclose(state,weight@paths/weight.sum())
    assert np.allclose(edge,weight@diff/weight.sum())
for v in range(64):
    m=mapping(v)
    assert len(m)==48 and len(set(m.values()))==48
data,_=simulate(1,20,'missing')
for mode in ('joint','choice','robust','visit'):
    x=evidence(*data,mode)
    a,b,c=infer(x)
    aa,bb,cc=infer(-x)
    assert np.allclose(a,aa) and np.allclose(b,1-bb) and np.allclose(c,cc)
with (ROOT/'benchmark.csv').open() as f:
    rows=list(csv.DictReader(f))
    assert len(rows)==52
    for row in rows:
        assert int(row['screen'])<=int(row['early_screen'])<=int(row['n'])
        if row['exact_hits']:assert int(row['exact_hits'])<=min(int(row['called_edges']),int(row['true_edges']))
print('Exact path enumeration, symmetry, design, benchmark passed')
