from model import *
from pathlib import Path
import csv
root=Path(__file__).parent
nulls=['fixed','fatigue','drift','iid','pause','newpause']
cases=nulls+['switch','one','weak','short','missing','unlinked','reversed']
modes=['choice','joint','robust','visit']
def run():
    seeds=np.random.SeedSequence(120031).spawn(len(nulls)+len(cases))
    cal={k:[] for k in modes}
    for seed,kind in zip(seeds,nulls):
        data,_=simulate(seed,1000,kind)
        for k in modes:
            score=infer(evidence(*data,k))[0]
            cal[k].append(np.sort(score)[950])
    rows=[]
    for seed,kind in zip(seeds[len(nulls):],cases):
        data,z=simulate(seed,2000,kind)
        for k in modes:
            score,state,edge=infer(evidence(*data,k))
            limit=max(cal[k])
            initial=max(cal[k][:4])
            accepted=score>limit
            calls=(edge>=.5)&accepted[:,None]
            truth=z[:,1:]!=z[:,:-1]
            hit=(calls&truth).sum()
            # iid and continuous drift have no persistent strategy target.
            valid=kind not in ('iid','drift')
            rows.append([kind,k,len(z),limit,initial,(score>initial).sum(),accepted.sum(),(score>0).sum(),
                         ((state>.5)==(z>0)).mean() if valid else '',
                         calls.sum(),hit if valid else '',truth.sum() if valid else '',
                         np.mean(abs(edge.argmax(1)-truth.argmax(1))<=1) if kind=='one' else ''])
    with (root/'benchmark.csv').open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['case','mode','n','cut','early_cut','early_screen','screen','raw','state_accuracy','called_edges','exact_hits','true_edges','peak_within_one'],*rows])
if __name__=='__main__':run()
