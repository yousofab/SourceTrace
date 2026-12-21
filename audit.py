"""SourceTrace. Python 3.9+. Only published summaries and hypothetical design inputs."""
import csv
from math import ceil, sqrt
from statistics import NormalDist

# Idea and elaboration accuracy in thousandths, CHI 2026 Tables 3 and 4.
# H = noAI, A = withAI. Last four fields are printed marginal CI endpoints.
data = dict(HH=(924,915,915,932,901,927), AH=(377,790,336,419,763,815),
            HA=(640,800,602,676,773,825), AA=(793,892,759,824,872,910))

def bounds(p,q):
    """Output cells in order both correct, idea wrong only, text wrong only, both wrong."""
    if not (0 <= p <= 1000 and 0 <= q <= 1000):
        raise ValueError('invalid marginal')
    def cells(x):
        return x, q-x, p-x, 1000-p-q+x
    low, high = cells(max(0,p+q-1000)), cells(min(p,q))
    return [(min(a,b),max(a,b)) for a,b in zip(low,high)]

def contrast(a,b):
    return a[0]-b[1],a[1]-b[0]

def planning(delta, discordance, pairs, rho, retention=.8):
    # Approximation for the paired risk difference under a common variance.
    if not(abs(delta)<=discordance<=1 and 0<delta<1 and 0<=rho<1 and pairs>=1 and 0<retention<=1):
        raise ValueError('invalid planning parameter')
    z = NormalDist().inv_cdf
    variance = (discordance-delta**2)*(1+(pairs-1)*rho)/pairs
    n = ceil((z(.975)+z(.8))**2 * variance / delta**2)
    return n,ceil(n/retention)

if __name__ == '__main__':
    with open('bounds.csv','w',newline='') as f:
        out=csv.writer(f, lineterminator='\n')
        out.writerow(['condition','response','min_per_1000','max_per_1000'])
        for label,(p,q,*_) in data.items():
            for i,(l,h) in enumerate(bounds(p,q)):
                response=''.join('AH'['AH'.index(c)^((i>>j)&1)] for j,c in enumerate(label))
                out.writerow([label,response,l,h])
    def interval(label,stress):
        p,q,pl,ph,ql,qh=data[label]
        if stress:
            return bounds(ph,ql)[1][0],bounds(pl,qh)[1][1]
        return bounds(p,q)[1]
    for stress in (False,True):
        print('AH to HH minus HA to AA per thousand, endpoint stress', stress,
              contrast(interval('AH',stress),interval('HA',stress)))
    with open('planning.csv','w',newline='') as f:
        out=csv.writer(f, lineterminator='\n')
        out.writerow(['difference','discordance','pairs','icc_of_differences','complete','invite_at_80pct_retention'])
        for d in (.03,.05,.08,.10):
            for discord in (.2,.4):
                for m in (4,8):
                    for rho in (0,.1,.25):
                        out.writerow([d,discord,m,rho,*planning(d,discord,m,rho)])
