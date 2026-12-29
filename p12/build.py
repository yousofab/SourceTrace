import re,json,csv
from pathlib import Path
from itertools import product
root=Path(__file__).parent
with (root.parent/'p6/items.tsv').open(encoding='utf8') as f:
    data=[r[:5] for r in list(csv.reader(f,delimiter='\t'))[1:]]
assert len(data)==64 and len(set(map(tuple,data)))==64
font='\n'.join(re.findall(r'@font-face[^}]+}',(root.parent/'p9/index.html').read_text(encoding='utf8')))
assert font.count('@font-face')==2
s=(root/'app.html').read_text(encoding='utf8').replace('FONTS_HERE',font).replace('BANK_HERE',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')).replace('TIMES_HERE','{"practical":[0,24,72,168]}')
(root/'index.html').write_text(s,encoding='utf8')
cells=list(product(range(2),repeat=3))+[(i,e,-1) for i,e in product(range(2),repeat=2)]
with (root/'allocation.csv').open('w',newline='') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['list','block','id','idea','draft','guess'])
    for v in range(64):
        for t in range(4):
            for c,x in enumerate(cells):
                k=12*t+c
                writer.writerow([v,t,8*((k+v)%8)+(k//8+v//8)%8,*x])
