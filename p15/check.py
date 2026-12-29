from analyze import *
import tempfile,uuid
from scipy.optimize import minimize
js="""const {plan}=require('./station.cjs');console.log(JSON.stringify(Array.from({length:64},(_,i)=>plan(i))))"""
plans=json.loads(subprocess.check_output(['node','-e',js],cwd=root))
for v,plan in enumerate(plans):
    assert np.array_equal(np.array([[x[k] for x in plan] for k in ['id','i','e','j']]),np.array(design(v)))
rng=np.random.default_rng(77)
for _ in range(10):
    n=rng.integers(10,300,(1,2,2))
    y=rng.binomial(n,.2)
    s=fit(n,y)[3][0,1]
    def loss(b,raw=False):
        a=np.array(b[:2])[:,None]+b[2]*np.arange(2)
        return ((n+(0 if raw else 1))*np.logaddexp(0,a)-(y+(0 if raw else .5))*a).sum()
    est=minimize(loss,[0.,0.,0.]).x
    assert abs(2*loss(est,True)+3*np.log(n.sum())-s)<.0001
assert fit(np.zeros((1,2,2)),np.zeros((1,2,2)))[1][0]==3
with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)
    d=[]
    for lang in ['fa','en']:
        for v in range(64):
            d.append(dict(id=str(uuid.uuid4()),lang=lang,consent='pilot14-v1',version='14.0',list=v,duration=70000,
              study=[[x['id'],500] for x in plans[v]],rows=[[x['id'],x['i'],1+(k%4),x['i'],500,500,0] for k,x in enumerate(plans[v])]))
    file=folder/'test.st14.json'
    file.write_text(json.dumps(dict(format='st14-backup',sessions=d+d[:1])))
    g=load(folder)
    assert len(g)==128
    r=analyze(g,{})
    assert r['language_screen']==dict(shared_of_256=256,items_of_64=64,descriptive_fa_minus_en=0)
    assert r['fa']['all']['choices']==['undecided']*3
    for c,incident,status in [(20,True,'pause'),(15,False,'review'),(16,False,'criteria met')]:
        assert analyze(g[:15],{'fa':[20,c,incident]})['fa']['feasibility']==status
    assert analyze([],{})['fa']['feasibility']=='missing tally or imports'
    assert analyze([],{'en':[20,0,False]})['en']['feasibility']=='review'
print('PASS independent optimizer, cross-language coverage, all lists, deduplication, feasibility and insufficient data')
