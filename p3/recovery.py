"""Balanced recognized-target benchmark. The replication unit is one writer panel."""
from pathlib import Path
import numpy as np
from scipy.special import ndtr,ndtri,log_ndtr
from phase2 import save
ROOT=Path(__file__).parent
# Response and truth are coded relative to actual elaboration assistance.
# Axes: panel, writer, display, match truth, incentive, repeat.
DISPLAY=np.array([-.5,.5])[:,None,None,None]
TRUTH=np.array([-.5,.5])[None,:,None,None]
INC=np.array([-1.,0.,1.])[None,None,:,None]
MODELS={'null':(0.,0.),'criterion':(0.,-.25),'sensitivity':(-.50,0.),'both':(-.50,-.25)}
R=400

def generate(rng,b,n,m,delta,stress='base'):
    d,c=delta
    shape=(b,n,1,1,1,1)
    writer=rng.standard_normal(shape)*.4
    slope=rng.standard_normal(shape)*.3
    # Unit marginal variance of baseline evidence after integrating writer effects.
    noise=np.sqrt(1-.4**2-(.3/2)**2)
    eta=TRUTH*(1.15+slope+d*DISPLAY)+.25-writer-c*DISPLAY+.5*INC
    if stress=='incentive':
        eta=eta-.15*(DISPLAY+.5)*INC
    if stress=='scale':
        noise=noise*(1+.45*(DISPLAY+.5))
    if stress=='nonlinear':
        eta=eta+.35*(INC==0)*DISPLAY
    if stress=='weak':
        eta=eta-.40*INC
    shape=(b,n,2,2,3,m)
    evidence=rng.standard_normal(shape)
    # Display is randomized after recognition. This stress changes eligibility by truth.
    eligible=True
    if stress=='selection':
        eligible=(.5+.65*evidence+.76*rng.standard_normal(shape)+.45*TRUTH)>0
    y=(eta+noise*evidence>0)
    return (y*eligible).sum((1,5)),np.broadcast_to(eligible,shape).sum((1,5))

def estimate(k,t):
    # Training only on extreme incentives. Predict neutral on the probit scale.
    z=ndtri((k+.5)/(t+1))
    center=z[:,:,:,[0,2]].mean(-1)
    shift=center[:,1]-center[:,0]
    return np.stack((shift[:,1]-shift[:,0],-shift.mean(1)),1),center

def scoring(k,t,center):
    # Four nested structures. Project neutral prediction onto each contrast space.
    shift=center[:,1]-center[:,0]
    d=(shift[:,1]-shift[:,0])[:,None,None]
    c=-shift.mean(1)[:,None,None]
    y=k[:,:,:,1]
    n=t[:,:,:,1]
    scores=[]
    for a,b in MODELS.values():
        u=center.mean(1,keepdims=True)+DISPLAY[:,:,0,0]*(TRUTH[:,:,0,0]*d*bool(a)-c*bool(b))
        scores.append((y*log_ndtr(u)+(n-y)*log_ndtr(-u)).sum((1,2)))
    return np.stack(scores,1)

def experiment(n,m,label,stress='base',r=R):
    seed=[332,n,m,list(MODELS).index(label)]
    rng=np.random.default_rng(seed)
    delta=MODELS[label]
    estimates=[]
    scores=[]
    for start in range(0,r,20):
        k,t=generate(rng,min(20,r-start),n,m,delta,stress)
        fit,center=estimate(k,t)
        estimates.append(fit)
        scores.append(scoring(k,t,center))
    e=np.vstack(estimates)
    sc=np.vstack(scores)
    # A two-nat predictive tolerance is an engineering choice, not a significance threshold.
    eligible=sc>=sc.max(1,keepdims=True)-2
    complexity=np.array([0,1,1,2])
    shortlist=eligible & (complexity==np.where(eligible,complexity,99).min(1)[:,None])
    pick=np.where(shortlist,sc,-np.inf).argmax(1)
    err=e-delta
    return [stress,n,12*m,label,r,*np.bincount(pick,minlength=4),
            *(err.mean(0)),*np.sqrt((err**2).mean(0)),
            float(np.mean(pick==list(MODELS).index(label))),
            float(np.mean(sc.argmax(1)==list(MODELS).index(label)))]

def run():
    header=['scenario','writers','targets_per_writer','generator','panels',*MODELS,
            'bias_d','bias_c','rmse_d','rmse_c','recovery_tol2','recovery_tol0']
    rows=[experiment(n,m,label) for n,m in [(48,2),(96,2),(192,2),(96,4),(192,4)]
          for label in MODELS]
    rows.extend(experiment(96,4,label,stress) for stress in ['scale','selection','weak','nonlinear']
                for label in MODELS)
    save(ROOT/'recovery.csv',[header,*rows])

if __name__=='__main__':
    run()
