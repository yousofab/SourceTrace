"""Fresh cohorts. Exceedance count relative to independently simulated null panels."""
from model import *
from audit import nulls,cases,root
import csv

def run():
    with (root/'benchmark.csv').open() as f:
        cut=float(next(r for r in csv.DictReader(f) if r['mode']=='visit')['cut'])
    def counts(seed,case):
        data,_=simulate(seed,4000,case)
        return (infer(evidence(*data,'visit'))[0]>cut).reshape(200,20).sum(1)
    seeds=np.random.SeedSequence(120032).spawn(len(nulls)+len(cases))
    limit=max(np.sort(counts(s,c))[190] for s,c in zip(seeds,nulls))
    with (root/'groups.csv').open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(['case','size','groups','minimum_screens','flagged_groups','flagged_people'])
        for s,c in zip(seeds[len(nulls):],cases):
            n=counts(s,c)
            wr.writerow([c,20,len(n),limit+1,(n>limit).sum(),n.sum()])
if __name__=='__main__':run()
