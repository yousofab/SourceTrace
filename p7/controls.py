"""Negative control, conditioning on topic, item and field type."""
import numpy as np
from align import rows,project,save

def contrasts(a,b,c,d):
    gram=(a@a.T).toarray()
    w=np.linalg.solve(gram+np.eye(len(gram)),(a@b.T).toarray()).T
    # Compare correct versus alternative with raw dot products (same ordering as cosine).
    delta=(d[1::3]-d[2::3])
    return w,(c@delta.T).toarray()

def main():
    domains=np.repeat([r[0] for r in rows],3)
    rng=np.random.default_rng(7053)
    scores=np.zeros((2,1001))
    for topic in sorted(set(domains)):
        train,test=np.where(domains!=topic)[0],np.where(domains==topic)[0]
        a,b=project([1,2,5],train,test)
        c,d=project([3,4,6],train,test)
        idx=np.tile(np.arange(len(train)),(1001,1))
        flips=rng.integers(2,size=(500,len(train)//3))
        idx[1:501,1::3]+=flips
        idx[1:501,2::3]-=flips
        for k in range(501,1001):
            idx[k]=rng.permutation(len(train))
        for direction,args in enumerate([(a,b,c,d),(c,d,a,b)]):
            w,z=contrasts(*args)
            for i in range(8):
                for f,sign in [(1,1),(2,-1)]:
                    gaps=(z[idx,i]@w[3*i+f])*sign
                    scores[direction]+=np.where(abs(gaps)<1e-12,.5,gaps>0)
    out=[['direction','aligned','scrambled_mean','scrambled_p025','scrambled_p975','full_shuffle_mean','full_shuffle_p025','full_shuffle_p975']]
    for name,x in zip(['en-fa','fa-en'],scores/128):
        out.append([name,x[0],x[1:501].mean(),*np.quantile(x[1:501],[.025,.975]),x[501:].mean(),*np.quantile(x[501:],[.025,.975])])
    save('controls.csv',out)
if __name__=='__main__':
    main()
