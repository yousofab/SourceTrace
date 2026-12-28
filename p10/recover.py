"""Bayesian family comparison with a common panel-level parameter grid."""
from design import *
from scipy.special import logsumexp
LABELS=['Exp-D','Exp-C','Exp-R','Pow-D','Pow-C','Pow-R']

def templates(ts,cells,labels=LABELS):
    groups=[]
    for label in labels:
        curve,mechanism=label.split('-')
        grid=it.product([0] if curve=='Exp' else [1,6,24,72],[.45,.55,.65],[.25,.45,.65],
                        [0] if mechanism=='D' else [.14,.28,.42],[-.06,0,.06])
        p=np.array([law(ts,t,mechanism,a,r,g,b,cells).ravel() for t,a,r,g,b in grid])
        assert (p>0).all() and (p<1).all()
        groups.append((np.log(p).T,np.log1p(-p).T))
    return groups

def posterior(y,n,groups):
    logp=np.stack([logsumexp(y@yes+(n-y)@no,axis=1)-np.log(yes.shape[1]) for yes,no in groups],1)
    return np.exp(logp-logsumexp(logp,axis=1,keepdims=True))

def run(ts,scenario,N,seed,reps=400):
    rng=np.random.default_rng(seed)
    cells=CELLS.copy()
    if scenario=='aliased':cells[:,2]=cells[:,1]
    groups=templates(ts,cells)
    metrics=[];conf=[]
    for index,name in enumerate(LABELS):
        curve,mechanism=name.split('-')
        if scenario=='blend' and mechanism!='C':continue
        probs=[]
        for _ in range(reps):
            a,r,g,b=rng.uniform([.44,.24,.15,-.06],[.66,.66,.41,.06])
            tau=0 if curve=='Exp' else np.exp(rng.uniform(0,np.log(72)))
            if scenario=='slow' and tau:tau=144
            if scenario=='weak':g=.075
            p=law(ts,tau,'M' if scenario=='blend' else mechanism,a,r,g,b,cells)
            if scenario=='stress':p=.86*p+.07
            probs.append(p.ravel())
        probs=np.array(probs)
        n=np.full_like(probs,N,dtype=int)
        if scenario=='stress':
            kept=(rng.random((reps,N,1))<np.array([1,.9,.8,.7])).sum(1)
            n=np.repeat(kept,8,axis=1)
        y=rng.binomial(n,probs)
        post=posterior(y,n,groups)
        def winners(z):
            win=np.isclose(z,z.max(1,keepdims=True),rtol=0,atol=1e-10)
            return win/win.sum(1,keepdims=True)
        curvewin=winners(post.reshape(-1,2,3).sum(2))
        mech=post.reshape(-1,2,3).sum(1)
        top=winners(post)
        label=name if scenario!='blend' else curve+'-M'
        exact=top[:,index].mean() if scenario!='blend' else ''
        correct=winners(mech)[:,index%3].mean() if scenario!='blend' else ''
        metrics.append([label,reps,exact,curvewin[:,index//3].mean(),correct,
                        (post.max(1)>=.9).mean(),(mech.max(1)>=.9).mean()])
        conf.append([label,*top.mean(0)])
    return metrics,conf

def main():
    designs=schedules()
    cases=[('clean',64),('clean',128),('clean',256),('stress',128),('slow',128),
           ('weak',128),('aliased',128),('blend',128)]
    metrics=[];matrix=[]
    for k,(scenario,n) in enumerate(cases):
        for d,(name,ts) in enumerate(designs.items()):
            prefix=[name,ts[1],ts[2],scenario,n]
            m,c=run(ts,scenario,n,10400+100*k+d)
            metrics.extend([prefix+x for x in m])
            matrix.extend([prefix+x for x in c])
    cols=['design','h1','h2','scenario','writers','truth']
    save('recovery.csv',cols+['panels','exact','curve','mechanism','confident_joint','confident_mechanism'],metrics)
    save('confusion.csv',cols+LABELS,matrix)
    print(sum(x[6] for x in metrics),'panels')
if __name__=='__main__':main()
