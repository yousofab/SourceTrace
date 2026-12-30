from acquire import *
import tempfile
URL='https://files.osf.io/v1/resources/esr5q/providers/osfstorage/66552d0f77ff4c44ace0439d'
SHA='5e8776293bf1429f7dc5ee23941b3e8a76c6ac3926d19bb4ae322100c68549a7'
def fetch():
    size=249600425
    dst=cache/'objects.RData'
    if not dst.exists():
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            def part(i):
                dest=Path(tmp)/str(i);urlget(URL,dest,(i,min(i+10000000,size)-1));return dest
            with ThreadPoolExecutor(5) as pool:
                files=list(pool.map(part,range(0,size,10000000)))
            with (cache/'objects.part').open('wb') as f:
                for p in files:f.write(p.read_bytes());p.unlink()
            os.replace(cache/'objects.part',dst)
    with dst.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==SHA
    return dst
