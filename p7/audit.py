"""Finite-list diagnostics and transfer tests. No participant observations."""
from collections import Counter,defaultdict
from pathlib import Path
import csv, json,subprocess
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import LeaveOneGroupOut,cross_val_predict
from sklearn.pipeline import make_pipeline
from summarize import summarize

root=Path(__file__).parent
rows=list(csv.reader((root.parent/'p6/items.tsv').open(encoding='utf8'),delimiter='\t'))[1:]
def save(name,lines):
    with (root/name).open('w',newline='',encoding='utf8') as f:
        csv.writer(f,lineterminator='\n').writerows(lines)

def majority(data,label,fields):
    cells=defaultdict(Counter)
    for x in data:
        cells[tuple(x[k] for k in fields)][x[label]]+=1
    return sum(max(c.values()) for c in cells.values())/len(data)

def transfer(data,label):
    # Fit the polarity of a two-cue XOR rule on the other seven topics.
    z=np.array([1 if (x['J']^x['order'])==x[label] else -1 for x in data])
    domains=np.array([rows[x['id']][0] for x in data])
    score=[]
    for topic in sorted(set(domains)):
        held=domains==topic
        polarity=np.sign(z[~held].sum())
        score.extend((1+polarity*z[held])/2)
    return np.mean(score)

def verify(plans):
    assert len(plans)==256
    for p in plans:
        assert len(p)==len({x['id'] for x in p})==40
        assert Counter(x['T'] for x in p if not x['old'])=={0:4,1:4}
        cells=defaultdict(list)
        for x in p:
            cells[tuple(x[k] for k in ['F','T','K','J','order'])].append(x)
        assert len(cells)==8
        for group in cells.values():
            assert len(group)==5 and sum(x['old'] for x in group)==4
            assert len({(x['I'],x['E']) for x in group if x['old']})==4
        for label in ['I','E']:
            assert majority([dict(x,topic=rows[x['id']][0]) for x in p if x['old']],label,['F','T','K','J','order','topic'])==.5
        assert majority([dict(x,topic=rows[x['id']][0],both=2*x['I']+x['E']) for x in p if x['old']],'both',['F','T','K','J','order','topic'])==.25
        for key in ['I','E','F','T','J','order']:
            assert sum(x[key] for x in p if x['old'])==16
    for i in range(64):
        cases=[x for p in plans for x in p if x['id']==i]
        assert len(cases)==160
        assert Counter(x['T'] for x in cases if not x['old'])=={0:16,1:16}
        c=Counter(tuple(x[k] for k in ['I','E','F','T','J','order']) for x in cases if x['old'])
        assert len(c)==64 and set(c.values())=={2}

def main():
    out=[['phase','label','predictor','lists','mean','min','max']]
    style=[['phase','language','full','cards','J_accuracy_unseen_topic']]
    for phase in [6,7]:
        result=json.loads(subprocess.check_output(['node',str(root.parent/f'p{phase}/test.cjs')]))
        plans=result['plans']
        if phase==7:
            verify(plans)
            for x in result['samples']:
                assert sum(summarize(x).values())==(104 if x['phase']=='end' else 64)
        for label in ['I','E']:
            for fields in [['order'],['J'],['J','order'],['F','T','J','order']+(['K'] if phase==7 else []),None]:
                values=[]
                for p in plans:
                    data=[x for x in p if x['old']]
                    values.append(majority(data,label,fields) if fields else transfer(data,label))
                out.append([phase,label,'+'.join(fields) if fields else 'xor_unseen_topic',len(plans),
                            *[round(f(values),6) for f in (np.mean,min,max)]])
        for lang,cards in zip(['fa','en'],result['cards']):
            rep=12 if phase==7 else 4
            assert len(cards)==len(set(cards))==64*rep
            groups=np.repeat([r[0] for r in rows],rep)
            for i,t in enumerate(cards):
                g=3 if lang=='fa' else 1
                goal,action=rows[i//rep][g:g+2]
                assert goal in t and action in t and (t.index(goal)>t.index(action))==bool(i%2)
            for F in (0,1):
                k=np.where(np.arange(len(cards))//2%2==F)[0]
                model=make_pipeline(TfidfVectorizer(analyzer='char',ngram_range=(3,5)),LogisticRegression(C=10))
                pred=cross_val_predict(model,np.array(cards)[k],k%2,groups=groups[k],cv=LeaveOneGroupOut())
                style.append([phase,lang,F,len(k),round(float((pred==k%2).mean()),6)])
    save('leakage.csv',out)
    save('style.csv',style)
if __name__=='__main__':
    main()
