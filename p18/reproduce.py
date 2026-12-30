"""Reproduce from a fresh cache, or resume a trusted run with unchanged code."""
from extract import *
from external import fetch

def check_inputs():
    names=['participants.tsv','dataset_description.json','behavior.tsv','erp_mean_amplitudes.tsv','erp_mean_amplitudes.json']
    names += [Path(subpath(s)+ext).name for s in subjects() for ext in ['events.tsv','eeg.vhdr','eeg.vmrk']]
    digest=hashlib.sha256()
    for name in sorted(names):
        digest.update(name.encode()+b'\0'+hashlib.sha256((cache/name).read_bytes()).digest())
    obj=objects()
    for s in sorted(subjects()):
        name=Path(subpath(s)+'eeg.eeg').name
        digest.update(str((name,*obj[name])).encode())
    return digest.hexdigest()

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions must be enabled')
    metadata()
    assert check_inputs()=='acc5c0fbddeba5c3061c241a28f8c02849aeaad98556152b7e4a226394a51d48', 'OpenNeuro inputs changed; check snapshot before analysis'
    for s in subjects():
        if not (cache/(s+'.csv')).exists():
            download(s)
            process(s,True)
    fetch()
    if not (cache/'objects.csv').exists():
        subprocess.run(['Rscript','--vanilla',str(root/'objects.R'),str(cache.resolve())],check=True)
    for script in ('effects','predict','quality','transfer','audit'):
        subprocess.run([sys.executable,str(root/(script+'.py'))],check=True)
