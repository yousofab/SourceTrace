"""Optional local archive. Node runs the same data contract as the dashboard."""
from pathlib import Path
import contextlib,json,os,sqlite3,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parent
def sync(files,folder):
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    js=(ROOT/'core.js').read_text(encoding='utf8')+'''
const items=JSON.parse(require('fs').readFileSync(0,'utf8'));
items.forEach(validate);
'''
    incoming=[]
    for f in files:
        if f.stat().st_size>10000000:raise ValueError('File too large')
        d=json.loads(f.read_text(encoding='utf8'))
        incoming.extend(d['sessions'] if d.get('format')=='st13-backup' else [d])
    subprocess.run(['node','-e',js],input=json.dumps(incoming,allow_nan=False).encode(),check=True)
    with contextlib.closing(sqlite3.connect(folder/'pilot.sqlite')) as db:
        with db:
            db.execute('CREATE TABLE IF NOT EXISTS pilot (id TEXT PRIMARY KEY, payload TEXT NOT NULL)')
            for d in incoming:
                value=json.dumps(d,sort_keys=True,allow_nan=False)
                db.execute('INSERT OR IGNORE INTO pilot VALUES (?,?)',(d['id'],value))
                if db.execute('SELECT payload FROM pilot WHERE id=?',(d['id'],)).fetchone()[0]!=value:
                    raise ValueError('Conflicting session ID. Batch rolled back.')
        data=[json.loads(r[0]) for r in db.execute('SELECT payload FROM pilot ORDER BY id')]
    with tempfile.NamedTemporaryFile('w',dir=folder,delete=False) as t:
        json.dump({'format':'st13-backup','sessions':data},t,separators=(',',':'))
    os.replace(t.name,folder/'private.st13.json')
    return len(data)
if __name__=='__main__':
    os.umask(0o077)
    print(sync([Path(f) for f in sys.argv[1:]],ROOT/'private'),'sessions')
