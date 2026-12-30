"""Build a standalone offline file from the pinned phase 14 stimuli and fonts."""
import json,re
from pathlib import Path
p=Path(__file__).resolve().parent
src=p.parent/'p14'
frame=(src/'index.html').read_text(encoding='utf8').split('const $=id=>')[0]
core=(src/'core.js').read_text(encoding='utf8').split('function plan')[0]
bank=json.JSONDecoder().raw_decode(frame.split(',bank=')[1])[0]
assert len(bank)==64 and len(set(x[3] for x in bank))==64
words=[r.split('\t') for r in (p/'words.tsv').read_text(encoding='utf8').splitlines()]
assert len(words)==48 and all(len(set(c))==48 for c in zip(*words))
frame=re.sub('<title>.*?</title>','<title>SourceTrace 19 | حافظه منبع و زمینه</title>',frame)
frame=frame.replace('</style>',(p/'style.css').read_text(encoding='utf8')+'</style>')
html=frame+core+'const words='+json.dumps(words,ensure_ascii=False)+';\n'+(p/'task.js').read_text(encoding='utf8')+'</script></html>'
assert "connect-src 'none'" in html and html.count('@font-face')==2
assert not set('ۀةٔ').intersection(html)
(p/'index.html').write_bytes(html.encode())
