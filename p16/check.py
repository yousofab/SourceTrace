from analysis import *
root=Path(__file__).resolve().parent
import subprocess,csv
js="""const {plan,ids}=require('./station.cjs');
console.log(JSON.stringify(Array.from({length:64},(_,v)=>[plan(v),ids({v,mask:v*65},1)])))"""
plans=json.loads(subprocess.check_output(['node','-e',js],cwd=root))
records=[]
for v,(plan,ids) in enumerate(plans):
    m=design(v,v*65)
    assert set(ids)=={key for key,(_,r,_) in m.items() if r}
    assert all(m[x['id']][0]==x['j'] and m[x['id']][2]==x['i'] for x in plan)
    visits={}
    for w in ['0','1','7']:
        rows=[]
        for key,(j,retest,i) in m.items():
            if w=='1' and not retest:continue
            opp=j>=0 and j!=i
            rows.append([key,i if w=='0' else i^opp,3]+([i] if w=='0' else [j%3] if w=='7' else []))
        visits[w]={'rows':rows}
    records.append(dict(lang='fa',frame=v%2,v=v,mask=v*65,visits=visits))
r=analyze(records)['fa']
assert abs(r['frame_DID'])<1e-10
s=r['None']
assert s['7F']['P_opp_gt_none']>.999 and s['7F']['worst_case_raw_RD'][0]==[1,1]
assert np.trace(s['source_check']['guess_matrix'])==64*24
assert s['retest']['mean_DID']==0
for d in records[:32]:del d['visits']['7']
assert analyze(records)['fa']['None']['7F']['worst_case_raw_RD'][0]==[0,1]
mu,p=posterior(np.arange(17)[:,None],np.full((17,1),16))
assert np.allclose(p,p[::-1,::-1]) and np.allclose(p.sum(1),1)
a=list(csv.DictReader(open(root/'audit.csv')))
assert len(a)==20 and sum(int(x['starts'])*int(x['replicates']) for x in a)==1450000
assert all(float(x['fresh_opp'])<=.05 for x in a if x['scenario']=='retest')
assert np.loadtxt(root/'sensitivity.csv',delimiter=',',skiprows=1)[:,-1].sum()==0
print('PASS JS/Python mappings, posterior symmetry, attrition bounds, source scoring, audit')
