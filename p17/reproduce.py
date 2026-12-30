"""Re-run in an isolated copy. Compare saved tables byte by byte."""
import tempfile,pathlib,subprocess,sys,os,shutil
root=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    for source in (root,root.parent/'p14'):
        dest=pathlib.Path(tmp)/source.name
        dest.mkdir()
        for f in source.glob('*.*'):
            if f.suffix in ('.js','.py','.cjs') or (source.name=='p14' and f.name=='index.html'):shutil.copy(f,dest)
    d=pathlib.Path(tmp)/'p17'
    for script in ('build','rank','audit','robust','check'):
        subprocess.run([sys.executable,script+'.py'],cwd=d,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'},check=True)
    for f in [*root.glob('*.csv'),root/'index.html']:
        if f.read_bytes()!=(d/f.name).read_bytes():raise RuntimeError('Mismatch '+f.name)
    print('Exact replication of tables and HTML')
