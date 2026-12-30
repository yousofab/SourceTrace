"""Fresh cohorts after inspecting the original adverse common-shift scenario."""
from simulate import *

def adjusted(y,n):
    # Marginalize an uncertain common EEG offset and AI-standard latency.
    # Integrate zero-mean normal nuisance priors using covariance addition.
    cov=np.kron(np.diag([.21,1.,1.]),PAIR)/n
    cov[12:,12:]+=.25**2
    cov[9,9]+=.15**2
    w=np.linalg.inv(cov)
    mu=TEMPLATES
    score=y@(mu@w).T-.5*((mu@w)*mu).sum(1)
    post=softmax(logsumexp(score.reshape(len(y),len(NAMES),-1),axis=2),axis=1)
    return np.where(post.max(1)>=.90,post.argmax(1),-1)

def validate():
    rng=np.random.default_rng(1903)
    rows=[]
    for case,erp,rt in [('clean',0,0),('original',.22,0),('small',.13,0),('large',.31,0),('negative',-.18,0),('combined',.17,.12),('weak_context',0,0)]:
        for i,b in enumerate(PROFILES):
            y=sample(rng,80,2000,b,.10,case)
            y[:,12:]+=erp
            y[:,9]+=rt
            base,rt_model,joint,guard=decisions(y,80)
            adj=adjusted(y,80)
            for name,v in [('joint',joint),('adjusted',adj),('agreement',np.where(adj==base,adj,-1))]:
                rows.append(dict(case=case,truth=NAMES[i],method=name,cohorts=len(y),
                    correct=(v==i).mean(),wrong=((v>=0)&(v!=i)).mean(),abstain=(v<0).mean()))
    write('validation',rows)
if __name__=='__main__':validate()
