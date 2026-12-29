from pathlib import Path
import csv,re,json
p=Path(__file__).parent
rows=list(csv.reader((p.parent/'p6/items.tsv').read_text(encoding='utf8').splitlines(),delimiter='\t'))[1:]
assert len(rows)==len(set(tuple(x[:5]) for x in rows))==64
bank=json.dumps([x[1:5] for x in rows],ensure_ascii=False).replace('<',r'\u003c')
fonts='\n'.join(re.findall(r'@font-face[^}]+}',(p.parent/'p9/index.html').read_text(encoding='utf8')))
assert fonts.count('@font-face')==2
for name,source in [('index','pilot'),('dashboard','manager'),('public/index','pilot')]:
    public=name.startswith('public')
    html=(p/'frame.html').read_text(encoding='utf8')
    for key,value in [('FONTS',fonts),('PROGRAM',((p/'stats.js').read_text() if source=='manager' else '')+(p/(source+'.js')).read_text(encoding='utf8')),('COMMON',(p/'core.js').read_text(encoding='utf8')),('BANK',bank if source=='pilot' else '[]'),('DEMO',json.dumps(public))]:
        html=html.replace('@@'+key+'@@',value)
    dest=p.parent/'docs/index.html' if public else p/(name+'.html')
    dest.parent.mkdir(exist_ok=True)
    assert '@@' not in html
    dest.write_text(html,encoding='utf8')
