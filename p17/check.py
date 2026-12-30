from review import *
from rank import jac,rank
import tempfile,subprocess
from scipy.integrate import quad
from scipy.stats import norm
# Independent first-exit image expansion for the upper boundary.
for v in [0,1.7]:
    b=.68
    def flux(t):
        j=np.arange(-12,13)
        dist=b+4*b*j
        return np.exp(v*b-v*v*t/2)*np.sum(dist*norm.pdf(dist/np.sqrt(t)))/t**1.5
    assert abs(quad(flux,0,.53)[0]-kernel(v)[0])<1e-8
assert np.allclose(P.sum(2),1) and P.min()>0
for r in [.45,.6,.75,.9]:
    for h in [.18,.36,.54]:
        loss=predict(r,h,0)
        report=predict(r,0,h)
        assert np.allclose(loss[1].reshape(2,2).sum(1),report[1].reshape(2,2).sum(1))
        assert not np.allclose(loss[3],report[3])
        assert np.allclose(loss,predict(r,0,h,1,0,True))
assert rank(jac(np.array([.7,.26,.23]),'choice',slice(2)))==2
assert rank(jac(np.array([.7,.26,.23]),'choice',slice(4)))==3
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['node','test.cjs',tmp],check=True)
    records=[json.loads(f.read_text()) for f in Path(tmp).glob('*.json')]
    result=review(records*20)
    for lang in ['fa','en']:
        assert result[lang]['counts']==[[120,0,0,0]]*4
        assert abs(sum(result[lang]['adjusted'].values())-1)<.0001
    records[0]['rows'][0]['hidden']=True
    assert read(records[0]).sum()==23
    records[0]['events'][48][0]+=300
    try:read(records[0])
    except ValueError:pass
    else:raise AssertionError
for file,N in [('stress.csv',180),('validation.csv',84)]:
    rows=list(csv.DictReader(open(file)))
    assert len(rows)==N and all(sum(int(r[k]) for k in NAMES+['uncertain'])==1000 for r in rows)
print('PASS independent diffusion integral, equivalence, rank, QA ingestion, summaries')
