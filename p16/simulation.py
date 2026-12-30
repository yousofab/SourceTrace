from analysis import *
import csv
from scipy.special import expit
rng=np.random.default_rng(161230)
R=500
def run(N,mode):
    # 12 trials per half, 4 per cue. Both halves share a person intercept.
    shape=(R,N,2,12)
    j=np.arange(12)%3-1
    truth=(np.arange(12)//6)
    a=np.where(rng.random(shape)<.72,truth,1-truth)
    opp=(j>=0)&(a!=j)
    agree=(j>=0)&~opp
    u=rng.normal(0,.7,(R,N,1,1))
    base=-2+u
    gain=rng.normal(1,.55,(R,N,1,1))
    returned1=rng.random((R,N,1,1))<.8
    repeated=returned1 & (np.arange(2)[:,None]==1)
    retain=expit(1.25-1.6*gain) if mode=='selective' else .8
    keep=rng.random((R,N,1,1))<retain
    eta=base+opp*(gain if mode in ['persistent','selective'] else 0)
    if mode=='retest':eta+=opp*repeated*1.6
    if mode=='stabilize':eta-=agree*1.5
    b=rng.random(shape)<expit(eta)
    valid=keep&(rng.random(shape)>.06)
    result=[]
    for group in [np.ones((2,1),bool),np.arange(2)[:,None]==0]:
        n,y=[],[]
        for arm in [j<0,opp,agree]:
            use=valid&arm&group
            n.append(use.sum((2,3)))
            y.append((use&b).sum((2,3)))
        mu,p=posterior(np.concatenate(y),np.concatenate(n))
        p0,po,pa=np.split(p,3)
        pc=superiority(po,p0)
        ps=superiority(p0,pa)
        result.extend([np.mean(pc>.95),np.mean(ps>.95),np.mean((po-p0)@mu)])
    return [mode,N,R,round(keep.mean(),4),*np.round(result,5)]
if __name__=='__main__':
    with open('audit.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['scenario','starts','replicates','retained','all_opp','all_agree','all_RD','fresh_opp','fresh_agree','fresh_RD'])
        for mode in ['transient','persistent','stabilize','retest','selective']:
            for n in [20,80,160,320]:writer.writerow(run(n,mode))
