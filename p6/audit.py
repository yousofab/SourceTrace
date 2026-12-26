"""Rebuild standalone HTML and audit lexical cues with unseen domains."""
import csv,json,re,statistics
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import LeaveOneGroupOut,cross_val_predict
from sklearn.metrics import balanced_accuracy_score
from collections import Counter
import numpy as np
root=Path(__file__).parent
rows=list(csv.reader((root/'items.tsv').open(encoding='utf8'),delimiter='\t'))[1:]
assert len(rows)==64 and set(Counter(r[0] for r in rows).values())=={8}
assert all(len(r)==7 and all(x.strip() for x in r) for r in rows)
assert all(len(set(r[j] for r in rows))==64 for j in range(1,7))
page=root/'index.html'
html=page.read_text(encoding='utf8')
data=json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c')
page.write_text(re.sub(r'(<script id="data" type="application/json">).*?(</script>)',lambda m:m[1]+data+m[2],html),encoding='utf8')
import subprocess
from sklearn.pipeline import make_pipeline
out=[]
result=json.loads(subprocess.check_output(['node',str(root/'test.cjs')]))
plans=result['plans']
for v,a in enumerate(plans):
    assert len({x['id'] for x in a})==64
    assert Counter(x['T'] for x in a if not x['old'])=={0:8,1:8}
    groups=Counter(tuple(x[k] for k in 'IEFT') for x in a if x['old'])
    assert len(groups)==16 and set(groups.values())=={3}
    for cell in groups:
        assert {x['J'] for x in a if x['old'] and tuple(x[k] for k in 'IEFT')==cell}=={0,1}
    assert sum(x['J'] for x in a if x['old'])==24
for i in range(64):
    item=[x for a in plans for x in a if x['id']==i and x['old']]
    assert len(item)==96 and len(Counter(tuple(x[k] for k in 'IEFTJ') for x in item))==32
    assert set(Counter(tuple(x[k] for k in 'IEFTJ') for x in item).values())=={3}
for lang,g,h in [('fa',3,6),('en',1,5)]:
    cards=result['cards'][int(lang=='en')]
    assert len(set(cards))==256
    assert all(rows[i//4][g] in card and rows[i//4][g+1] in card and rows[i//4][h] not in card for i,card in enumerate(cards))
    groups=np.repeat([r[0] for r in rows],4)
    vector=TfidfVectorizer(analyzer='char',ngram_range=(3,5))
    x=vector.fit_transform([r[g+1] for r in rows]+[r[h] for r in rows])
    sim=(x[:64].multiply(x[64:])).sum(1).A1
    for F in (0,1):
        ix=np.where((np.arange(256)//2%2)==F)[0]
        texts=np.array(cards)[ix]
        model=make_pipeline(vector,LogisticRegression(C=10))
        pred=cross_val_predict(model,texts,ix%2,groups=groups[ix],cv=LeaveOneGroupOut())
        score=balanced_accuracy_score(ix%2,pred)
        lengths=[len(t.split()) for t in texts]
        out.append([lang,F,round(score,4),min(lengths),max(lengths),round(statistics.mean(lengths),2),round(float(sim.mean()),4),round(float(sim.max()),4),int(sim.argmax())])
with (root/'audit.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('lang,full,style_balanced_accuracy,min_tokens,max_tokens,mean_tokens,mean_action_hint_cos,max_action_hint_cos,max_id_zero_based'.split(','))
    w.writerows(out)
print(out)
from summarize import summarize
for sample in result['samples']:
    summary=summarize(sample)
    assert sum(summary.values())==(160 if sample['phase']=='end' else 96)
    assert '<test>' not in json.dumps(summary)
