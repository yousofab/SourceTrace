"""Finite-menu screening for matched-endpoint retention models."""
import csv,itertools as it
from pathlib import Path
import numpy as np
from scipy.special import entr
ROOT=Path(__file__).parent
CELLS=np.array(list(it.product([-1,1],repeat=3)))
TIMES=[1,2,4,6,8,12,18,24,36,48,56,72,96,112,120,144]
def save(file,header,rows):
    with (ROOT/file).open('w',encoding='utf8',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([header,*rows])

def retention(t,r,tau):
    t=np.asarray(t)
    h=t/168 if tau==0 else np.log1p(t/tau)/np.log1p(168/tau)
    return r**h

def law(t,tau,mechanism,a,r,g,b,cells=CELLS):
    R=retention(t,r,tau)[...,None]
    I,E,J=cells.T
    z={'D':0,'C':E,'R':J,'M':(E+J)/2}[mechanism]
    return (1+a*R*I+g*(1-R)*z-b)/2

def js(p,q):
    h=lambda x:entr(x)+entr(1-x)
    return (h((p+q)/2)-(h(p)+h(q))/2)/np.log(2)

def screen():
    # Allow a rival exponential to re-fit both its amplitude and endpoint.
    grid=np.array(list(it.product(np.linspace(.32,.78,47),np.linspace(.12,.88,39))))
    a,r=grid.T
    ts=np.array([0,*TIMES,168])
    rival=(1+a[:,None]*retention(ts,r[:,None],0))/2
    costs=[]
    for tau,m,end in it.product([1,6,24,72],[.45,.65],[.25,.45,.65]):
        p=(1+m*retention(ts,end,tau))/2
        costs.append(js(p,rival))
    costs=np.array(costs)
    out=[]
    for i,j in it.combinations(range(1,len(ts)-1),2):
        idx=[0,i,j,len(ts)-1]
        loss=costs[:,:,idx].mean(-1).min(-1)
        # Local binomial Fisher information for a,r,log(tau) in the D submodel.
        theta=np.array([.55,.45,np.log(24)])
        def f(x):return (1+x[0]*retention(ts[idx],x[1],np.exp(x[2])))/2
        p=f(theta)
        G=np.array([(f(theta+u)-f(theta-u))/2e-5 for u in 1e-5*np.eye(3)])
        F=(G/(p*(1-p)))@G.T
        out.append([ts[i],ts[j],int(ts[i]>=6 and ts[j]-ts[i]>=18 and ts[j]<=120),
                    loss.mean(),loss.min(),np.linalg.slogdet(F)[1]])
    save('screen.csv',['h1','h2','feasible','mean_profile_js_bits','min_profile_js_bits','local_logdet'],out)
    return out

def schedules():
    out=screen()
    best=max((r for r in out if r[2]),key=lambda r:r[4])
    avg=max((r for r in out if r[2]),key=lambda r:r[3])
    return {'endpoints':[0,0,168,168],'even':[0,56,112,168],'practical':[0,24,72,168],
            'mean':[0,*avg[:2],168],'robust':[0,*best[:2],168]}

if __name__=='__main__':print(schedules())
