"""Private on-disk research registry. Does not stage or push files."""
from pathlib import Path
import json,sqlite3,csv,re,os,sys,contextlib
ROOT=Path(__file__).resolve().parent
DEFAULT=ROOT/'private'/'registry.sqlite'
with (ROOT/'allocation.csv').open() as f:
    TABLE=list(csv.DictReader(f))

def mapping(v):
    return {int(r['id']):tuple(map(int,[r['block'],r['idea'],r['draft'],r['guess']]))
            for r in TABLE[48*v:48*(v+1)]}

def require(ok):
    if not ok: raise ValueError('invalid result')

def validate(d):
    require(type(d)==dict and set(d)==set('version code demo fa v rows'.split()))
    require(d['version']=='12.0' and type(d['code'])==str and
            re.fullmatch('ST12-[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}',d['code']))
    require(type(d['demo'])==type(d['fa'])==bool and type(d['v'])==int and 0<=d['v']<64)
    require(type(d['rows'])==list and len(d['rows'])==48)
    items=mapping(d['v'])
    last=0
    for k,row in enumerate(d['rows']):
        require(type(row)==list and len(row)==6)
        i,y,ms,c,lost,sec=row
        require(type(i)==int and i in items and items.pop(i)[0]==k//12)
        require(y is None or (type(y)==int and y in (0,1,2)))
        require(c is None or (y in (0,1) and type(c)==int and 1<=c<=4))
        require(type(ms)==int and 0<=ms<=86400000 and type(lost)==bool)
        require(type(sec)==int and last<=sec<=31536000)
        require(d['demo'] or sec>=[0,24,72,168][k//12]*3600)
        last=sec

def connect(path):
    path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    db=sqlite3.connect(path)
    db.execute('CREATE TABLE IF NOT EXISTS results (code TEXT PRIMARY KEY, payload TEXT NOT NULL)')
    return db

def register(d,path=DEFAULT):
    validate(d)
    value=json.dumps(d,sort_keys=True,separators=(',',':'))
    with contextlib.closing(connect(path)) as db,db:
        n=db.execute('INSERT OR IGNORE INTO results VALUES (?,?)',(d['code'],value)).rowcount
        if not n:
            require(db.execute('SELECT payload FROM results WHERE code=?',(d['code'],)).fetchone()[0]==value)
    return bool(n)

def analyze(d):
    import numpy as np
    from model import evidence,infer
    validate(d)
    items=mapping(d['v'])
    c,y,ms,conf,t=[],[],[],[],[]
    for i,a,rt,r,lost,sec in d['rows']:
        _,idea,draft,guess=items[i]
        c.append([2*idea-1,2*draft-1,0 if guess==-1 else 2*guess-1])
        y.append(2*a-1 if a in (0,1) else 0)
        ms.append(rt if not lost and 150<=rt<=60000 and a in (0,1) else np.nan)
        conf.append(0 if r is None else (1 if r>=3 else -1))
        t.append(sec/3600)
    args=[np.array([v]) for v in (c,y,ms,conf)]
    R=.45**(np.log1p(np.array(t)/6)/np.log(29))
    # No calibrated decisions on human records or rehearsal timing.
    score,state,change=infer(evidence(*args,'visit',R))
    return dict(code=d['code'],demo=d['demo'],valid_choices=sum(map(abs,y)),
                log_ratio=float(score[0]),conditional_draft=state[0].tolist(),
                conditional_switch=change[0].tolist())

if __name__=='__main__':
    os.umask(0o077)
    for p in sys.argv[1:]:
        f=Path(p)
        if not f.name.endswith('.result.json') or f.stat().st_size>16000:raise ValueError('Use result files only')
        print('added' if register(json.loads(f.read_text(encoding='utf8'))) else 'duplicate')
    with contextlib.closing(connect(DEFAULT)) as db:
        data=[json.loads(r[0]) for r in db.execute('SELECT payload FROM results')]
    print('Rehearsals:',sum(d['demo'] for d in data),'Timed:',sum(not d['demo'] for d in data))
    out=[analyze(d) for d in data if not d['demo']]
    (DEFAULT.parent/'exploratory.json').write_text(json.dumps(out,allow_nan=False))
