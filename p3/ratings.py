"""Recompute all recognition gates from Slotnick & Dodson Table 1."""
from pathlib import Path
import numpy as np
from scipy.special import ndtri
from phase2 import save

ROOT=Path(__file__).parent

def read():
    raw=np.genfromtxt(ROOT/'ratings.csv',dtype=str,delimiter=',',skip_header=1)
    assert raw.shape==(18,9)
    assert list(raw[:,0])==['M']*6+['F']*6+['new']*6
    a=raw[:,1:].astype(int)
    assert np.array_equal(a[:,0],np.tile(np.arange(6,0,-1),3))
    assert np.array_equal(a[:,1:7].sum(1),a[:,7])
    x=a[:,1:7].reshape(3,6,6)
    assert np.array_equal(x.sum(1),[[107,255,522,356,229,451],
                                    [537,319,492,328,144,100],
                                    [78,244,883,550,128,37]])
    return x

def gates(x):
    for k in range(1,7):
        m,f,new=x[:,:k].sum(1)
        n=m.sum()+f.sum()
        good=m[3:].sum()+f[:3].sum()
        h=m[3:].sum()/m.sum()
        fp=f[3:].sum()/f.sum()
        auc=m@(np.tril(np.ones((6,6)),-1)+np.eye(6)*.5)@f/(m.sum()*f.sum())
        yield [7-k,n,new.sum(),good,good/n,good/3840,h,fp,ndtri(h)-ndtri(fp),auc]

if __name__=='__main__':
    save(ROOT/'gates.csv',[['min_old','targets','foils','correct_source','conditional',
         'joint_all_targets','hit_M','false_M','d_prime','auc_ties_half'],*gates(read())])
