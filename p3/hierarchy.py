"""Small hierarchical Bayesian probit benchmark. Quadrature over writer effects, Laplace intervals."""
import numpy as np
from scipy.special import log_ndtr,logsumexp
from scipy.optimize import minimize
from numpy.polynomial.hermite import hermgauss
from .recovery import ROOT
from phase2 import save

D,T,I=np.array(list(np.ndindex(2,2,3)),float).T
T-=.5
I-=1
# Baseline sensitivity, criterion, changes, incentive, log residual scale, log writer SD.
PRIOR=np.array([1.,0.,0.,0.,.4,0.,np.log(.4)])
WIDTH=np.array([.8,.7,.6,.5,.4,.4,.6])

def panel(scenario,seed=163,n=96,m=4):
    rng=np.random.default_rng(seed)
    w=rng.normal(0,.4,(n,1))
    sd=np.where(D==1,1.45 if scenario=='scale' else 1.,1.)
    shift=np.where(D==1,.35 if scenario=='incentive' else .5,.5)
    delta=-.5 if scenario=='both' else 0
    crit=-.25 if scenario=='both' else 0
    if scenario=="writer":
        w=w*(1-.45*D)
    p=(T*(1.15+D*delta)+.25-D*crit-w+shift*I)/sd
    from scipy.special import ndtr
    if scenario=='prompt':
        # Same 12 prompt families with random display-by-truth shifts for every writer.
        slopes=rng.normal(0,.45,12)
        return sum(rng.binomial(1,ndtr(p+T*D*slopes[(np.arange(12)+3*j)%12]))
                   for j in range(m)),m
    return rng.binomial(m,ndtr(p)),m

def objective(k,m,nodes=31,width=WIDTH,standard=False):
    prior=np.r_[PRIOR,0.][:len(width)]
    x,weights=hermgauss(nodes)
    x=x[:,None]*np.sqrt(2)
    lw=np.log(weights/np.sqrt(np.pi))
    def fun(theta):
        d,c,dd,dc,b,s,u=theta[:7]
        db=theta[7] if len(theta)==8 else 0.
        g=np.ones_like(D) if standard else np.exp(-D*s)
        w=x*np.exp(u+D*s) if standard else x*np.exp(u)
        z=(T*(d+D*dd)-c-D*dc+(b+db*D)*I-w)*g
        lp,lq=log_ndtr(z),log_ndtr(-z)
        ll=k@(lp-lq).T+m*lq.sum(1)+lw
        norm=logsumexp(ll,axis=1)
        mass=np.exp(ll-norm[:,None])
        hits=mass.T@k
        misses=m*mass.sum(0)[:,None]-hits
        logphi=-.5*z*z-.5*np.log(2*np.pi)
        a=hits*np.exp(logphi-lp)-misses*np.exp(logphi-lq)
        grad=np.array([(a*v).sum() for v in (T*g,-g,T*D*g,-D*g,I*g,(-D*w if standard else -D*z),-w*g,I*D*g)[:len(theta)]])
        return .5*np.sum(((theta-prior)/width)**2)-norm.sum(),(theta-prior)/width**2-grad
    return fun

def fit(k,m,nodes=31,width=WIDTH,standard=False):
    f=objective(k,m,nodes,width,standard)
    opt=minimize(f,np.r_[PRIOR,0.][:len(width)],jac=True,method='BFGS',options={'gtol':1e-5})
    if np.max(abs(opt.jac))>1e-4:
        raise ArithmeticError(opt.message)
    x=opt.x
    h=1e-4
    H=np.array([(f(x+v)[1]-f(x-v)[1])/(2*h) for v in np.eye(len(x))*h])
    cov=np.linalg.inv((H+H.T)/2)
    np.linalg.cholesky(cov)
    return x,np.sqrt(np.diag(cov))

if __name__=='__main__':
    rows=[['generator','nodes','log_scale_prior_sd','term','mode','laplace_lo','laplace_hi']]
    for scenario in ['base','both','scale','incentive']:
        k,m=panel(scenario)
        for nodes,sd in [(31,.4),(61,.4),(61,.8)]:
            width=WIDTH.copy()
            width[5]=sd
            x,se=fit(k,m,nodes,width)
            for term,v,a in zip(['d','c','delta_d','delta_c','incentive','log_scale','log_writer_sd'],x,se):
                rows.append([scenario,nodes,sd,term,v,v-1.96*a,v+1.96*a])
    save(ROOT/'hierarchy.csv',rows)
