"""Balanced moment estimators and synthetic stress tests. No participant records."""
from pathlib import Path
from itertools import product
import csv
import numpy as np
from scipy.stats import t

ROOT = Path(__file__).parent
T, I, E, F = np.array(list(product([0, 1], [-1, 1], [-1, 1], [-1, 1]))).T
W = np.array([-I-E, E, -np.ones_like(I)]) * (2*T-1) / 8
LABELS = [''.join(l for j,l in enumerate('DCB') if m & (1<<j)) or 'null'
          for m in range(8)]


def mean(d, c, b):
    return (1-d-c)*I + c*E - b


def design(mask, style=False):
    x = np.stack([np.ones_like(I), I, E, -T*I, T*(E-I), -T], axis=1)
    if style:
        x = np.column_stack([x, T*E])
    return np.linalg.matrix_rank(x[mask]), x.shape[1]


def write(name, header, rows):
    with (ROOT/name).open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(header)
        for row in rows:
            out.writerow([round(float(v), 7) if isinstance(v, (float,np.floating)) else v for v in row])


def benchmark():
    with (ROOT.parent/'p4/external.csv').open() as f:
        raw = list(csv.reader(f))[1:]
    assert len(raw)==12
    rows = []
    for k in range(0,12,3):
        group = raw[k:k+3]
        assert [x[3] for x in group]==list('EUN')
        a = np.array([x[4:] for x in group],int)
        assert np.all(a.sum(1)==32*int(group[0][2]))
        h,g,foil = a[:,0]/a[:,:2].sum(1)
        # Expected-source guess under symmetric correct retrieval, otherwise guess.
        s = h-g
        q = g/(1-s)
        rows.append([*group[0][:2],h,g,s,q,foil,foil-q])
    write('benchmark.csv','experiment,arm,hit,wrong_expected,separation,implied_guess,foil_expected,foil_minus_guess'.split(','),rows)


def simulate(rng, n, delta, reps, scenario):
    """One writer has 3 independent items per cell. Random writer intercepts/slopes."""
    d,c,b = delta
    shape = (reps,n,1)
    u = lambda scale: rng.uniform(-scale,scale,shape)
    loss = .44+u(.08)+T*(d+u(.045))
    copy = .08+u(.03)+T*(c+u(.02))
    shift = .02+u(.06)+T*(b+u(.04))
    assert np.all((abs(shift)<=loss)&(loss+copy<=1)&(copy>=0))
    mu = mean(loss,copy,shift)
    if scenario=='style':
        mu += .09*T*E
    if scenario=='final_only':
        mu += .18*T*E*(F==1)
    assert np.max(abs(mu))<=1
    y = 2*rng.binomial(3,(1+mu)/2)/3-1
    stats = y @ W.T
    # Difference in changes of elaboration slope between final and keyword.
    interaction = y @ (2*F*W[1])
    return stats,interaction


def evaluate(n, amp, truth, scenario, seed, reps=1000):
    rng = np.random.default_rng(seed)
    delta = amp*((truth & np.array([1,2,4]))>0)
    estimates,errors,checks = [],[],[]
    for _ in range(0,reps,50):
        a,h = simulate(rng,n,delta,50,scenario)
        estimates.append(a.mean(1))
        errors.append(a.std(1,ddof=1)/np.sqrt(n))
        checks.append(abs(h.mean(1))>t.ppf(.975,n-1)*h.std(1,ddof=1)/np.sqrt(n))
    est,se = map(np.vstack,(estimates,errors))
    crit = t.ppf(1-.05/6,n-1)
    detected = abs(est)>crit*se
    choice = detected @ np.array([1,2,4])
    cover = abs(est-delta)<=crit*se
    correct = (choice==truth)&(np.all((est>0)|(delta==0),axis=1))
    row = [scenario,n,amp,LABELS[truth],reps,correct.mean(),cover.all(1).mean(),
           np.mean(checks),*np.bincount(choice,minlength=8)/reps]
    pars = [[scenario,n,amp,LABELS[truth],label,value,x.mean()-value,
             np.sqrt(np.mean((x-value)**2)),ok.mean()]
            for label,value,x,ok in zip('DCB',delta,est.T,cover.T)]
    return row,pars


def run():
    benchmark()
    cases = [(n,a,m,'base') for n in (48,96,128) for a in (.04,.09) for m in range(8)]
    cases += [(128,.09,1,s) for s in ('style','final_only')]
    rows,pars = [],[]
    for k,args in enumerate(cases):
        row,p = evaluate(*args,seed=522600+k)
        rows.append(row)
        pars.extend(p)
    write('recovery.csv',['scenario','writers','shift','truth','panels','signed_exact',
                         'joint_coverage','display_flag',*LABELS],rows)
    write('parameters.csv','scenario,writers,shift,truth,parameter,value,bias,rmse,coverage'.split(','),pars)
    write('rank.csv',['design','rank','columns'],[[name,*design(mask,s)] for name,mask,s in [
        ('full',T>=0,False),('late_only',T==1,False),('matched_only',I==E,False),
        ('discordant_only',I!=E,False),('free_style',T>=0,True)]])


if __name__=='__main__':
    run()
