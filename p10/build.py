from design import *
from holdout import slot
import json,re
def build():
    with (ROOT.parent/'p6/items.tsv').open(encoding='utf8') as f:
        rows=list(csv.reader(f,delimiter='\t'))[1:]
    times={k:list(map(int,v)) for k,v in schedules().items()}
    assert len(rows)==64 and len(set(tuple(x) for x in rows))==64
    fonts='\n'.join(re.findall(r'@font-face[^}]+}',(ROOT.parent/'p9/index.html').read_text(encoding='utf8')))
    data=json.dumps([r[:5] for r in rows],ensure_ascii=False).replace('<',r'\u003c')
    html=(ROOT/'app.html').read_text(encoding='utf8').replace('FONTS_HERE',fonts).replace('BANK_HERE',data).replace('TIMES_HERE',json.dumps(times))
    (ROOT/'index.html').write_text(html,encoding='utf8')
    save('allocation.csv',['list','block','id','idea','draft','guess'],
          [[v,t,slot(v,t,c),*(CELLS[c]>0).astype(int)] for v in range(64) for t in range(4) for c in range(8)])
    table=[]
    for schedule,ts in times.items():
        for t,h in enumerate(ts):
            values=np.array([law([h],tau,mech,.55,.45,.28,0)[0] for tau in [0,6] for mech in 'DCRM'])
            for c,cell in enumerate(CELLS):
                table.append([schedule,t,h,*cell,*values[:,c],np.ptp(values[:,c])])
    save('predictions.csv',['schedule','block','hours','idea','draft','guess']+[a+b for a in ('Exp','Pow') for b in 'DCRM']+['spread'],table)
if __name__=='__main__':build()
