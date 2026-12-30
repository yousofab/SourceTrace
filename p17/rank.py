from models import *
import csv
def jac(theta,metric,arms):
    def f(t):
        p=predict(*t)[arms].reshape(-1,2,2)
        return (p.sum(-1) if metric=='choice' else p).ravel()
    eps=1e-5
    return np.array([(f(theta+e)-f(theta-e))/(2*eps) for e in eps*np.eye(len(theta))]).T
def rank(j):
    return int(np.sum(np.linalg.svd(j,compute_uv=False)>1e-7))
def info(p):
    q=p.reshape(4,12,-1).mean(1)
    return np.sum(q*np.log2(q/q.mean(0)))/4
if __name__=='__main__':
    with open('local.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['design','measure','parameters','rank','min_singular'])
        for arms in [slice(2),slice(4)]:
            for metric in ['choice','joint']:
                for d in [3,4,5]:
                    theta=np.array([.7,.26,.23,.35,.04])[:d]
                    j=jac(theta,metric,arms)
                    w.writerow([arms.stop,metric,d,rank(j),round(np.linalg.svd(j,compute_uv=False)[-1],8) if rank(j)==d else 0])
    with open('information.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['arm','choice_bits','time_bits','joint_bits'])
        for i in range(4):
            q=P[:,i].reshape(-1,2,2)
            w.writerow([i,*np.round([info(q.sum(2)),info(q.sum(1)),info(q)],8)])
