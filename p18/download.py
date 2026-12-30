from acquire import *
import time,tempfile
spool=Path(os.environ.get('ST18_SPOOL',cache/'spool'))
def download(s):
    spool.mkdir(exist_ok=True,parents=True)
    name=subpath(s)+'eeg.eeg'
    size,etag=objects()[Path(name).name]
    dest=spool/Path(name).name
    if (cache/(s+'.csv')).exists() or dest.exists():return
    with tempfile.TemporaryDirectory(dir=spool) as tmp:
        step=10000000
        def piece(i):
            p=Path(tmp)/str(i)
            urlget(base+'/ds009147/'+name,p,(i,min(i+step,size)-1))
            return p
        with ThreadPoolExecutor(4) as pool:
            parts=list(pool.map(piece,range(0,size,step)))
        out=Path(tmp)/'full'
        md=hashlib.md5()
        with out.open('wb') as f:
            for part in parts:
                data=part.read_bytes();md.update(data);f.write(data);part.unlink()
        assert out.stat().st_size==size and md.hexdigest()==etag,(s,md.hexdigest(),etag)
        out.rename(dest)
        print(s,'verified',size,flush=True)
