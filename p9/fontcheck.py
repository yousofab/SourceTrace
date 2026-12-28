"""Check embedded WOFFs. Optional first argument points at the supplied original fonts."""
from pathlib import Path
import base64,io,re,sys
from fontTools.ttLib import TTFont
r=Path(__file__).parent
def read(data):
    f=TTFont(io.BytesIO(data))
    assert f['name'].getDebugName(1)=='B Nazanin'
    assert all(ord(c) in f.getBestCmap() for c in 'آییکپگژ۱۲۳۴۵۶۷۸۹۰')
    return f['OS/2'].usWeightClass,{k:f.getTableData(k) for k in f.keys() if k not in ('GlyphOrder','head')}
orig={}
if len(sys.argv)>1:
    for p in Path(sys.argv[1]).glob('B Nazanin*'):
        k,t=read(p.read_bytes())
        orig[k]=t
    assert set(orig)=={400,700}
for path in [r.parent/'p6/index.html',r.parent/'p7/index.html',r/'index.html',r/'Reports.fa.html',r.parent/'p10/index.html']:
    html=path.read_text(encoding='utf8')
    fonts=re.findall(r'font/woff;base64,([A-Za-z0-9+/=]+)',html)
    assert len(fonts)==2
    for w,data in zip([400,700],fonts):
        k,t=read(base64.b64decode(data))
        assert w==k
        if orig:assert orig[w]==t
    print(path.name,'regular and bold verified')
