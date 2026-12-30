from models import *
import csv
def design():
    rng=np.random.default_rng(1701)
    ids=np.tile(np.arange(len(GRID)),250)
    truth=ids//12
    with open('design.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['sessions','foil_total','measure','bits','mcse','accuracy'])
        for n in [1,20,80]:
            for foil in range(0,13,3):
                x=draw(rng,P[ids],foil,n)
                for metric in ['choice','time','joint']:
                    post=fit(x,metric)
                    out.writerow([n,foil*2,metric,*np.round(utility(post,truth),6),round(np.mean(post.argmax(1)==truth),5)])
def stress(foil):
    rng=np.random.default_rng(1702)
    with open('stress.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['scenario','sessions','truth','rule',*NAMES,'uncertain','wrong_decisive','correct_decisive'])
        for case in ['matched','off_grid','leak','delay','alias']:
            for n in [20,80,160]:
                for t in range(4):
                    ids=rng.integers(12,size=1000)+12*t
                    def generate(j):
                        _,r,m,s=GRID[j]
                        if case=='off_grid':
                            r=.68
                            m,s=[(0,0),(.27,0),(0,.27),(1-np.sqrt(.73),)*2][t]
                        return predict(r,m,s,leak={'leak':.6,'alias':1}.get(case,0),delay=.09 if case=='delay' else 0,imitate=case=='alias')
                    x=draw(rng,np.array([generate(j) for j in ids]),foil,n)
                    ch,jo=fit(x,'choice'),fit(x,'joint')
                    def select(p):return np.where(p.max(1)>=.90,p.argmax(1),4)
                    c,j=select(ch),select(jo)
                    for name,v in [('choice',c),('joint',j),('agree',np.where(c==j,j,4))]:
                        bins=np.bincount(v,minlength=5)
                        out.writerow([case,n,NAMES[t],name,*bins,1000-bins[4]-bins[t],bins[t]])
if __name__=='__main__':
    design()
    rows=list(csv.DictReader(open('design.csv')))
    best=max((r for r in rows if r['sessions']=='20' and r['measure']=='joint' and 0<int(r['foil_total'])<24),key=lambda r:float(r['bits']))
    print(best)
    stress(int(best['foil_total'])//2)
