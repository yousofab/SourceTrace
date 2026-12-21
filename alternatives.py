"""Descriptive counterexamples on two ROC points per judgment. No sampling model."""
from phase2 import save,metrics,rates,z,Phi

def compare(stage):
    a,b=[metrics(*rates(stage,c)) for c in 'HA']
    d=(a[3]+b[3])/2
    s=(a[5]+b[5])/2
    # Evidence for H ~ N(0,1), A ~ N(mu,sigma^2).
    # At response threshold t, zF=-t, zH=(mu-t)/sigma.
    sigma=(z(b[1])-z(a[1]))/(z(b[0])-z(a[0]))
    mu=sigma*z(a[0])-z(a[1])
    out=[]
    for c,(h,f,ba,dc,k,sc,g) in zip('HA',(a,b)):
        t=-z(f)
        guess=(h+f-s)/(2*(1-s))
        assert sigma>0 and 0<=guess<=1
        for model,x,y in [
                ('equal_variance_shared_d',Phi(d/2-k),Phi(-d/2-k)),
                ('unequal_variance_shared_distributions',Phi((mu-t)/sigma),Phi(-t)),
                ('threshold_shared_s',s+(1-s)*guess,(1-s)*guess)]:
            out.append(['idea' if stage==0 else 'elaboration',model,c,h,f,x,y,
                        max(abs(h-x),abs(f-y))*100])
    return out,(d,s,mu,sigma)

if __name__=='__main__':
    rows=[['judgment','model','context','hit','fp','reconstructed_hit','reconstructed_fp','max_gap_pp']]
    pars=[['judgment','shared_d','shared_s','unequal_mu','unequal_sigma']]
    for j in (0,1):
        estimates,p=compare(j)
        rows.extend(estimates)
        pars.append([estimates[0][0],*p])
    save('alternatives.csv',rows)
    save('parameters.csv',pars)
