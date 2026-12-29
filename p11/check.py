from audit import *
from itertools import product

# Every cell has all 64 items exactly once across lists.
x=np.loadtxt(ROOT/'allocation.csv',skiprows=1,delimiter=',',dtype=int).reshape(64,48,6)
assert all(sorted(ids)==list(range(64)) for ids in x[:,:,2].T)
assert all(len(set(ids))==48 for ids in x[:,:,2])
assert np.array_equal(2*x[0,:,3:5]-1,np.c_[I,E])
assert np.array_equal(np.select([x[0,:,5]<0],[0],2*x[0,:,5]-1),J)
assert np.array_equal(np.c_[I,E,J][cue],np.tile(CELLS,(4,1)))
assert np.allclose(marginal(np.eye(8),names),np.eye(4)[[0,1,2,0,1,2,3,3]])
perm=np.arange(7,-1,-1)
assert np.array_equal(marginal(np.eye(8)[:,perm],names[::-1]),marginal(np.eye(8),names))
# Independently enumerate trial and person strategies for a tiny panel.
y=np.array([[[1,-1],[-1,-1]]])
p,q=np.array([.7,.3]),np.array([.35,.8])
for w in [0,.37,1]:
    a,b=log_models(y,p,q,np.array([w]))
    def direct(stable):
        total=0
        for z in product([0,1],repeat=2 if stable else 4):
            z=np.array(z)
            prob=np.prod(np.where(z,w,1-w))
            mu=np.where(z.reshape(2,-1),p,q)
            total+=prob*np.prod(np.where(y==1,mu,1-mu))
        return total
    for value,stable in [(a,False),(b,True)]:
        assert np.isclose(np.exp(value.item())*np.prod(np.where(y==1,q,1-q)),direct(stable))
    assert np.isclose(direct(False),np.prod(np.where(y==1,w*p+(1-w)*q,1-w*p-(1-w)*q)))
for f,count in [('stress.csv',44),('planning.csv',48)]:
    rows=list(csv.DictReader((ROOT/f).open()))
    assert len(rows)==count
    for row in rows:
        if 'high10' in row:
            assert sum(int(row['top'+m]) for m in 'DCRM')==int(row['reps'])
            assert int(row['high_afterPerson'])<=int(row['high10'])
        else:
            assert int(row['high_correct'])+int(row['high_wrong'])<=int(row['reps'])
print('Design, label invariance, exact likelihood and counts passed')
