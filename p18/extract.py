from download import *
import mne,shutil,re
from scipy.signal import butter,sosfiltfilt,detrend
mne.set_log_level('ERROR')
def process(s,remove=False):
    pre=subpath(s).split('/')[-1]
    src=spool/(pre+'eeg.eeg')
    size,etag=objects()[src.name]
    with src.open('rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==etag
    for ext in ['eeg.vhdr','eeg.vmrk']:shutil.copy(cache/(pre+ext),spool/(pre+ext))
    d=pd.read_csv(cache/(pre+'events.tsv'),sep='\t')
    d=d[d.trial_type.str.startswith(('study_','test_'))].copy().reset_index(drop=True)
    raw=mne.io.read_raw_brainvision(spool/(pre+'eeg.vhdr'),preload=False)
    assert raw.info['sfreq']==500 and len(raw.ch_names)==31
    # Compare annotation samples against the event table. BrainVision is one-based.
    mrk=[(round(t*500),int(x.split('S')[-1])) for t,x in zip(raw.annotations.onset,raw.annotations.description)
        if re.search(r'S\s*\d+$',x) and 101<=int(x.split('S')[-1])<=220]
    times=np.array([t for t,v in mrk])
    assert len(d)==600 and len(times)==len(d) and np.array_equal(d.value,[v for t,v in mrk]),(len(d),len(times))
    assert np.max(abs(times-d['sample'].to_numpy()))<=1
    rois=[['F3','Fz','F4'],['P3','Pz','P4'],['Fz','FC1','FC2'],['Fp2']]
    ix=[[raw.ch_names.index(c) for c in roi] for roi in rois]
    sos=butter(4,30,fs=500,output='sos')
    acc=[]
    for start in range(0,len(d),20):
        ts=times[start:start+20]
        block=raw.get_data(start=int(ts[0])-350,stop=int(ts[-1])+750)
        a=np.stack([block[:,t:t+1100] for t in ts-ts[0]])*1e6
        assert np.isfinite(a).all()
        # Restore implicit zero Fp1 and average-reference across all 32 sites.
        a-=a.sum(1,keepdims=True)/32
        a=sosfiltfilt(sos,a,axis=-1)
        z=np.stack([a[:,idx].mean(1) for idx in ix],axis=1)
        swing=np.ptp(a[:,sum(ix,[]),250:800],axis=2).max(1)
        def win(i,l,h):return z[:,i,350+l//2:350+h//2].mean(1)
        def erp(i,l,h):return win(i,l,h)-win(i,-200,0)
        spec=np.fft.rfft(detrend(z[:,2,400:800],axis=-1)*np.hanning(400),n=500)
        th=10*np.log10((abs(spec[:,4:8])**2).mean(1)/400**2+1e-12)
        acc.append(pd.DataFrame(dict(swing=swing,frontal=erp(0,300,500),parietal=erp(1,500,900),
                p3=erp(1,300,500),late=erp(1,600,1000),theta=th,
                preF=win(0,-300,-100)-win(0,-550,-350),preP=win(1,-300,-100)-win(1,-550,-350),eye=erp(3,300,900))))
    raw.close()
    out=pd.concat([d[['phase','condition','response','response_time','subsequent_memory','memory_outcome']],pd.concat(acc,ignore_index=True)],axis=1)
    out['length']=d.word.str.len();out['position']=d.groupby('phase').cumcount()
    out.to_csv(cache/(s+'.tmp'),index=False,float_format='%.8f')
    os.replace(cache/(s+'.tmp'),cache/(s+'.csv'))
    if remove:src.unlink()
    print(s,len(out),int((out.swing<=150).sum()),flush=True)
