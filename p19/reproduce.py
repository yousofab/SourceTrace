"""Rebuild in an isolated folder and compare with shipped results."""
from pathlib import Path
import tempfile,subprocess,sys,shutil,os
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Assertions required')
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)/'p19'
    t.mkdir()
    (t.parent/'p14').mkdir()
    for f in root.iterdir():
        if f.suffix in ('.js','.py','.tsv','.css','.cjs'):shutil.copy(f,t)
    for name in ('core.js','index.html'):shutil.copy(root.parent/'p14'/name,t.parent/'p14')
    env={**os.environ,'OPENBLAS_NUM_THREADS':'1','ST18_CACHE':str(Path(os.environ.get('ST18_CACHE',root.parent.parent/'raw')).resolve())}
    scripts=['build','simulate','robust','check','dashboard']
    if '--negative' in sys.argv:scripts.append('negative')
    if '--browser' in sys.argv:scripts.append('browser_test')
    for s in scripts:subprocess.run([sys.executable,s+'.py'],cwd=t,env=env,check=True)
    for f in [root/'index.html',root/'results.fa.html',*sorted(root.glob('*.csv'))]:
        if f.name=='negative.csv' and 'negative' not in scripts:continue
        if (t/f.name).read_bytes()!=f.read_bytes():raise RuntimeError('Mismatch: '+f.name)
        print(f.name,'OK')
