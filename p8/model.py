"""Synthetic agents using the v7 page's own ordering. All coefficients hypothetical."""
import json,subprocess,csv
from pathlib import Path
import numpy as np
ROOT=Path(__file__).parent
SCHEDULE=json.loads(subprocess.check_output(['node',str(ROOT/'bridge.cjs'),'schedule']))
TEST=[a+b for _,a,b in SCHEDULE]
ARR={k:np.array([[x.get(k,0) for x in p] for p in TEST]) for k in ['old','I','E','F','T','id','J','order']}
TRAITS=['memory','decay','copy','tilt','style','uptake','learning','speed']

def save(name,lines):
    with (ROOT/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(lines)

def simulate(v,rng,effect=-.12,stress=False,topics=None,items=None,full=True):
    n=len(v)
    ix=slice(None) if full else slice(20,None)
    old,I,E,F,T,id,J,Q=(ARR[k][v,ix] for k in ARR)
    shape=I.shape
    u=lambda: rng.uniform(-1,1,(n,1))
    m=.54+.10*u()
    d=.12+.055*u()
    c=.065+.05*u()
    b=.035+.06*u()
    style=.065*u()
    trust=.75+.20*u()
    learning=.045*u()
    speed=.27*u()
    if topics is None: topics=rng.uniform(-.13,.13,8)
    if items is None: items=rng.uniform(-.035,.035,64)
    def draw(p): return rng.random(shape)<p
    A=I*draw(trust)
    B=E*draw(trust)
    status=2*A-1
    s2=2*B-1
    pos=(np.arange(shape[1])%20)/19-.5
    strength=m-d*T+effect*F*T+topics[id//8]*(.12+.55*T)
    # Source evidence, copy tendency, net unaided tilt, presentation and serial drift.
    mu=strength*status+c*s2-b+style*(2*J-1)+learning*pos+items[id]
    mu=np.where(old,mu,-.32+style*(2*J-1))
    assert np.abs(mu).max()<1
    idea=draw((1+mu)/2)
    result=dict(v=v,traits=np.hstack([m,d,c,b,style,trust,learning,speed]),id=id,
                old=old,I=I,E=E,F=F,T=T,J=J,Q=Q,A=A,B=B,y=idea,mu=mu)
    if not full:return result
    recognized=draw(np.where(old,.79-.16*T+.55*(m-.54)+items[id],.14+.05*T))
    draft=draw((1+np.where(old,(m-.8*d*T)*s2+c*status-b,-.32))/2)
    conf=np.clip(np.floor(.85+2.6*abs(mu)+.5*recognized+rng.normal(0,.62,shape)),0,3).astype(int)
    # Latencies and confidence are synthetic correlates of evidence, never ground truth inputs to scoring.
    rt=np.rint(1000*np.exp(.44+speed-.45*abs(mu)+rng.normal(0,.31,shape))).astype(int)
    uncertain=draw(.035+.08*(abs(mu)<.2))
    skip=draw(.018+.018*T)
    if stress:
        bad=draw(.14)
        idea=np.where(bad,draw(.5),idea)
        rt=np.where(bad,220,rt)
        conf=np.where(bad,3,conf)
        skip|=draw(.30*F*T*(idea!=A))
    report=np.where(skip,-1,np.where(uncertain,2,idea)).astype(int)
    result.update(rec=recognized.astype(int),draft=draft.astype(int),conf=conf,rt=rt,report=report)
    return result

def bridge(z,language=None):
    batch=[]
    for i,v in enumerate(z['v']):
        at={int(x):j for j,x in enumerate(z['id'][i])}
        use=[dict(idea=int(z['A'][i,at[w['id']]]),draft=int(z['B'][i,at[w['id']]])) for w in SCHEDULE[v][0]]
        clicks=[]
        for j in range(40):
            rec,idea,draft,conf,rt,q=[int(z[k][i,j]) for k in ['rec','report','draft','conf','rt','Q']]
            src=[[{0:1,1:0,2:2,-1:3}[idea],rt],[1-draft,rt+60]]
            clicks.append([[1-rec,850],*(src[::-1] if q else src),[conf,500]])
        batch.append(dict(v=int(v),fa=bool(i%2) if language is None else language=='fa',use=use,clicks=clicks))
    return json.loads(subprocess.check_output(['node',str(ROOT/'bridge.cjs')],input=json.dumps(batch).encode()))
