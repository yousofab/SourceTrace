from robust import *
import subprocess
from collections import defaultdict

def run():
    assert np.linalg.matrix_rank(X)==4
    assert np.linalg.matrix_rank(X[[0,3]])==2
    assert np.linalg.matrix_rank(X[[0,1,3,4]])==3
    assert np.linalg.matrix_rank(np.column_stack([X,X[:,3]]))==4
    rng=np.random.default_rng(1905)
    for _ in range(500):
        beta=rng.uniform(-.02,.04,4)
        control=rng.uniform(.68,.81,3)
        table=np.tile(control,(3,1))
        table[1:]-=(X@beta).reshape(2,3)
        assert np.allclose(contrasts(table),[*beta,0,0])
        assert np.allclose(contrasts(table)[3],table[1,0]-table[1,1]-table[2,0]+table[2,1])
    for index,other,case in [(1,2,'source_alias'),(4,4,'label_alias')]:
        a=sample(np.random.default_rng(99),80,100,PROFILES[index],.10,'reference')
        b=sample(np.random.default_rng(99),80,100,PROFILES[other],.10,case)
        assert np.array_equal(a,b)
    # Check every reported rate against independent count totals.
    def rows(name):
        with open(HERE/(name+'.csv')) as f:return list(csv.DictReader(f))
    for r,c in zip(rows('recovery'),rows('confusion'),strict=True):
        assert all(r[k]==c[k] for k in ['case','n','method','truth','cohorts'])
        n=int(c['cohorts'])
        assert sum(int(c[k]) for k in NAMES+['abstain'])==n
        assert int(c.get(c['truth'],0))/n==float(r['correct'])
        assert int(c['abstain'])/n==float(r['abstain'])
    for r in rows('recovery')+rows('validation'):
        assert np.isclose(sum(float(r[k]) for k in ['correct','wrong','abstain']),1)
    groups=defaultdict(list)
    for r in rows('validation'):
        groups[r['case'],r['method']].append(r)
    result=[]
    for (case,method),v in groups.items():
        assert len(v)==6
        result.append(dict(case=case,method=method,total=sum(int(r['cohorts']) for r in v),
                           **{k:round(sum(float(r[k]) for r in v)/6,7) for k in ['correct','wrong','abstain']}))
    write('summary',result)
    subprocess.run(['node','schedule_test.cjs'],cwd=HERE,check=True)
    print('Contrasts, observational equivalences and simulation tables verified.')
if __name__=='__main__':run()
