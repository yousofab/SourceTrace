"""Public CC0 data. Run with a private cache on a large local volume."""
from pathlib import Path
import pandas as pd,numpy as np,subprocess,sys,hashlib,os
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parent
cache=Path(os.environ.get('ST18_CACHE',root.parent.parent/'raw'))
cache.mkdir(exist_ok=True,parents=True)
base='https://s3.amazonaws.com/openneuro.org'
def urlget(url,dest,span=None):
    cmd=['curl','--http1.1','-fsSL','--retry','4','--retry-all-errors','--max-time','120']
    if span:cmd+=['--range','%d-%d'%span]
    part=str(dest)+'.part'
    subprocess.run(cmd+[url,'-o',part],check=True)
    if span:assert Path(part).stat().st_size==span[1]-span[0]+1
    os.replace(part,dest)
def get(name):
    dst=cache/Path(name).name
    if not dst.exists():urlget(base+'/ds009147/'+name,dst)
    return dst
def subpath(s):return f'{s}/eeg/{s}_task-productioneffect_'
def subjects():
    a=pd.read_csv(get('participants.tsv'),sep='\t')
    return a.loc[a.included_in_analysis=='yes','participant_id'].tolist()
def metadata():
    if not (cache/'objects').exists():urlget(base+'?prefix=ds009147/sub-',cache/'objects')
    jobs=['dataset_description.json']+['derivatives/analysis-manuscript/'+x for x in ['behavior.tsv','erp_mean_amplitudes.tsv','erp_mean_amplitudes.json']]
    jobs+=[subpath(s)+ext for s in subjects() for ext in ['events.tsv','eeg.vhdr','eeg.vmrk']]
    with ThreadPoolExecutor(12) as pool:list(pool.map(get,jobs))
def objects():
    return {e.findtext('{*}Key').split('/')[-1]:(int(e.findtext('{*}Size')),e.findtext('{*}ETag').strip('"')) for e in ET.parse(cache/'objects').findall('{*}Contents')}
if __name__=='__main__':metadata()
