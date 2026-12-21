"""Descriptive reconstruction only. No person-level observations."""
from csv import writer
from itertools import product
from statistics import NormalDist
from math import log, exp
from audit import data

z = NormalDist().inv_cdf
Phi = NormalDist().cdf

def metrics(h, f):
    if not 0 < f < h < 1:
        raise ValueError("Require 0 < F < H < 1 for both parameterizations")
    s = h-f
    return (h, f, (1+s)/2, z(h)-z(f), -(z(h)+z(f))/2, s, f/(1-s))

def rates(stage, context, endpoint=None):
    labels = ('A'+context,'H'+context) if stage == 0 else (context+'A',context+'H')
    i,j = (stage,stage) if endpoint is None else [2+stage*2+v for v in endpoint]
    return data[labels[0]][i]/1000, 1-data[labels[1]][j]/1000

def save(path,rows):
    with open(path,'w',newline='') as stream:
        writer(stream,lineterminator='\n').writerows(
            [round(x,7) if isinstance(x,float) else x for x in row] for row in rows)

def logit(p):
    return log(p/(1-p))

def run():
    names=['hit','false_positive','balanced_accuracy','d_prime','criterion','threshold_s','threshold_guess_A']
    rows=[['judgment','other_stage']+names]
    changes=[['judgment','A_minus_H_context','central','endpoint_min','endpoint_max']]
    for stage,name in enumerate(('idea','elaboration')):
        a,b=[metrics(*rates(stage,c)) for c in 'HA']
        rows.extend([[name,'H',*a],[name,'A',*b]])
        corners=[]
        for e in product((0,1), repeat=4):
            x,y=[metrics(*rates(stage,c,k)) for c,k in zip('HA',(e[:2],e[2:]))]
            corners.append([v-u for u,v in zip(x,y)])
        for k,m in enumerate(names):
            vals=[r[k] for r in corners]
            changes.append([name,m,b[k]-a[k],min(vals),max(vals)])
    save('decomposition.csv',rows)
    save('sensitivity.csv',changes)
    # Check compatibility with printed treatment-coded log odds for Table 2.
    # Propagate rounding of both probability inputs and the two-decimal coefficient.
    out=[['table','term','reported','table_implied','round_min','round_max','overlaps']]
    back=[['table','cell','implied_HH']]
    for table,ps,betas in [(2,[.976,.973,.947,.879],[-.50,-1.19,-.41]),
                            (3,[.924,.377,.640,.793],[-3.05,-1.97,3.81]),
                            (4,[.915,.790,.800,.892],[-1.05,-.99,1.77])]:
        a,b,i=betas
        for cell,p,offset in zip(['AH','HA','AA'],ps[1:],[a,b,a+b+i]):
            back.append([table,cell,1/(1+exp(offset-logit(p)))])
        for term,beta,weights in zip(['idea','elaboration','interaction'],betas,
                                     [(-1,1,0,0),(-1,0,1,0),(1,-1,-1,1)]):
            def implied(t):
                return sum(w*logit(p+w*t) for w,p in zip(weights,ps))
            lo,hi=implied(-.0005),implied(.0005)
            out.append([table,term,beta,implied(0),lo,hi,lo<=beta+.005 and hi>=beta-.005])
    save('coefficient_check.csv',out)
    save('reverse_baseline.csv',back)

if __name__ == '__main__':
    run()
