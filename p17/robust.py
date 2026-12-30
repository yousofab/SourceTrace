from models import *
import csv
# Average equally across nuisance settings within each hypothesis.
@lru_cache(None)
def logbank():
    return np.log(np.array([predict(r,m,s,l,d) for _,r,m,s in GRID
        for d in [0,.045,.09] for l in [0,.3,.6]]).reshape(-1,16))
def adjusted(x):
    raw=x.reshape(len(x),16)@logbank().T
    return softmax(logsumexp(raw.reshape(len(x),4,-1),axis=2),axis=1)
def classify(x):
    a=fit(x,'joint')
    b=adjusted(x)
    c=fit(x,'choice')
    def vote(q):return np.where(q.max(1)>=.9,q.argmax(1),4)
    d=vote(b)
    return dict(original=vote(a),adjusted=d,guard=np.where(d==vote(c),d,4))
def study():
    rng=np.random.default_rng(1703)
    with open('validation.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['condition','truth','rule',*NAMES,'uncertain','correct','wrong'])
        for case in ['clean','delay90','delay65','leak45','combined','alias','subject_variation']:
            for t,name in enumerate(NAMES):
                pars=[GRID[i] for i in rng.integers(12,size=1000)+12*t]
                delay=dict(delay90=.09,delay65=.065,combined=.065).get(case,0)
                leak=dict(leak45=.45,combined=.45,alias=1).get(case,0)
                def probs(r,m,s):
                    return predict(r,m,s,leak,delay,case=='alias')
                if case=='subject_variation':
                    # 40 participants of each subtype share a common generating model.
                    x=sum(draw(rng,np.array([probs(r+k*.08,m,s) for _,r,m,s in pars]),6,40) for k in (-1,1))
                else:x=draw(rng,np.array([probs(r,m,s) for _,r,m,s in pars]),6,80)
                for rule,y in classify(x).items():
                    b=np.bincount(y,minlength=5)
                    out.writerow([case,name,rule,*b,b[t],1000-b[4]-b[t]])
if __name__=='__main__':study()
