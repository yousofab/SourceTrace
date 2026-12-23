"""Logistic chain with crossed Gaussian penalties. Evaluate the joint predictive mass."""
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,hstack
from .panels import panel,sample,ROOT,save

def split(d,seed):
    rng=np.random.default_rng(seed)
    held=[]
    for key in ('w','p'):
        g=np.unique(d[key])
        held.append(np.isin(d[key],rng.choice(g,len(g)//4,replace=False)))
    i,j=held
    return (~i&~j, i&~j, ~i&j, i&j)

def basis(d,crossed):
    n=len(d['r'])
    factors=[]
    for idx in (4*d['x']+d['a'],d['w'],d['p']):
        factors.append(csr_matrix((np.ones(n),(np.arange(n),idx)),shape=(n,int(idx.max())+1)))
    return hstack([factors[0],csr_matrix(d['l'][:,None])]+(factors[1:] if crossed else []),format='csr')

def fit(X,y,train):
    a=X[train]
    b=y[train]
    penalty=np.full(X.shape[1],4.)
    penalty[:9]=.25
    def objective(beta):
        v=a@beta
        return (np.sum(np.logaddexp(0,v)-b*v)+.5*np.dot(beta*penalty,beta),
                a.T@(expit(v)-b)+beta*penalty)
    opt=minimize(objective,np.zeros(a.shape[1]),method='L-BFGS-B',jac=True,
                 options={'ftol':1e-11,'maxiter':300})
    if not opt.success:
        raise ArithmeticError(opt.message)
    return opt.x

def prob(d,train,complete,mode):
    x=basis(d,mode!='fixed')
    n=len(train)
    def model(y,parents):
        def features(cols):
            return hstack([x,csr_matrix(np.column_stack(cols))],format='csr') if cols else x
        coef=fit(features([d[k] for k in parents]),d[y],train if y=='r' else train&complete)
        return lambda **v:expit(features([np.full(n,v[k]) for k in parents])@coef)
    r=model('r',[])()
    ii=model('i',['r'])
    ee=model('e',['r'] if mode=='independent' else ['r','i'])
    out=[]
    for a in range(2):
        i=ii(r=a)
        for b in range(2):
            e=ee(r=a,i=b)
            path=(r if a else 1-r)*(i if b else 1-i)
            out.extend((path*(1-e),path*e))
    return np.column_stack(out)

def run(reps=32):
    rows=[['coupling','sampling','model','test','panels','nll','paired_gain_vs_independent','gain_mcse','brier_joint']]
    for coupling,q in [(.9,1.),(.9,.25),(0.,.25),(-.9,.25)]:
        stats={}
        for seed in range(50000,50000+reps):
            d=panel(seed,dependence=coupling)
            train,*test=split(d,seed+405)
            complete=sample(d,q)[1]
            y=4*d['r']+2*d['i']+d['e']
            for mode in ('fixed','independent','chain'):
                mass=prob(d,train,complete,mode)
                loss=-np.log(mass[np.arange(len(y)),y])
                err=(mass[:,[3,7]].sum(1)-d['i']*d['e'])**2
                for name,ix in zip(('writer','prompt','both'),test):
                    stats.setdefault((mode,name),[]).append([loss[ix].mean(),err[ix].mean()])
        for (mode,name),a in stats.items():
            ll,bs=np.array(a).T
            gain=np.array(stats['independent',name])[:,0]-ll
            rows.append([coupling,q,mode,name,reps,ll.mean(),gain.mean(),gain.std(ddof=1)/np.sqrt(reps),bs.mean()])
    save(ROOT/'prediction.csv',rows)
if __name__=='__main__':
    run()
