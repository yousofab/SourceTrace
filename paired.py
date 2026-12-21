"""Audit de-identified, normalized trials outside Git. Only aggregate output."""
import csv
import json
import random
import sys
from collections import Counter, defaultdict
from statistics import quantiles

COLUMNS = 'writer trial prompt kind truth old response'.split()
COUNTS = Counter(target=40, known=8, novel=12)
LABELS = {'HH','AH','HA','AA'}

def validate(rows):
    groups = defaultdict(list)
    keys = set()
    for i,r in enumerate(rows,2):
        def check(ok):
            if not ok:
                raise ValueError(f'Invalid or ambiguous normalized record at row {i}')
        check(set(r)==set(COLUMNS) and all(isinstance(v,str) and v==v.strip() for v in r.values()))
        check(all(r[k] for k in ('writer','trial','prompt')))
        key = (r['writer'],r['trial'])
        check(key not in keys)
        keys.add(key)
        check(r['kind'] in COUNTS and r['old'] in ('0','1'))
        check(r['truth'] in LABELS if r['kind']=='target' else not r['truth'])
        check(r['response'] in LABELS if r['old']=='1' else not r['response'])
        groups[key[0]].append(r)
    if not groups or any(Counter(r['kind'] for r in g)!=COUNTS for g in groups.values()):
        raise ValueError('Expected complete 40/8/12 blocks. Review exclusions before analysis.')
    return groups

def summarize(rows,replicates=5000,seed=332):
    groups=validate(rows)
    counts=Counter()
    pairs=[]
    for group in groups.values():
        sub=Counter((r['truth'] or r['kind'],r['response'] or 'miss') for r in group)
        counts.update(sub)
        def one(label,answer):
            n=sum(sub[label,k] for k in LABELS)
            return sub[label,answer],n,n+sub[label,'miss']
        pairs.append(one('AH','HH')+one('HA','AA'))
    def diff(sample):
        a,b,c,d,e,f=map(sum,zip(*sample))
        return [a/b-d/e if b and e else None, a/c-d/f if c and f else None]
    rng=random.Random(seed)
    point=diff(pairs)
    draws=[diff(rng.choices(pairs,k=len(pairs))) for _ in range(replicates)]
    def ci(i):
        if len(pairs)<2 or any(d[i] is None for d in draws):
            return None
        q=quantiles([d[i] for d in draws],n=1000,method='inclusive')
        return [q[24],q[974]]
    return dict(writers=len(groups),matches_expected_n=len(groups)==184,
                by_truth={k:{v:counts[k,v] for v in sorted(LABELS|{'miss'})}
                          for k in sorted(LABELS|{'known','novel'})},
                mirror_AH_HH_minus_HA_AA={
                    label:dict(difference=point[i],writer_bootstrap_percentile95=ci(i))
                    for i,label in enumerate(['recognized','all_targets'])},
                seed=seed,replicates=replicates)

if __name__=='__main__':
    with open(sys.argv[1],newline='',encoding='utf-8-sig') as f:
        rows=csv.DictReader(f)
        if rows.fieldnames!=COLUMNS:
            raise ValueError('Incorrect normalized schema')
        print(json.dumps(summarize(rows),indent=2))
