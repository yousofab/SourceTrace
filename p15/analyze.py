"""Private analysis on an operator-screened directory. Only aggregate outputs."""
from model import *
import subprocess,sys,json

def load(folder):
    files=sorted(folder.glob('*.st14.json'))
    if not files:raise ValueError('No eligible .st14.json files')
    items=[]
    for f in files:
        if f.stat().st_size>10000000:raise ValueError('Oversize')
        d=json.loads(f.read_text('utf8'))
        items.extend(d['sessions'] if d.get('format')=='st14-backup' else [d])
    js="""const {metrics,merge}=require('./station.cjs');
    let all=[...merge(new Map(),JSON.parse(require('fs').readFileSync(0,'utf8'))).values()];
    console.log(JSON.stringify(all.map(d=>[d,metrics(d)])))"""
    return json.loads(subprocess.run(['node','-e',js],cwd=root,input=json.dumps(items,allow_nan=False).encode(),stdout=subprocess.PIPE,check=True).stdout)

def evaluate(data):
    n=np.zeros((3,2,2),int)
    y=n.copy()
    for d,_ in data:
        ids,i,e,j=design(d['list'])
        cues=dict(zip(ids,j))
        for key,a,c,b,*_ in d['rows']:
            if max(a,b)>1 or not c:continue
            cue=cues[key]
            opp=int(cue>=0 and a!=cue)
            for k in range(1+int(cue<0 or opp)):
                ix=k,int(c<=2),opp
                n[ix]+=1
                y[ix]+=int(a!=b)
            if not opp:
                ix=2,int(c<=2),int(cue>=0)
                n[ix]+=1
                y[ix]+=int(a!=b)
    out={'sessions':len(data),'eligible_pairs':int(n[0].sum()),'cells':n.tolist(),'flips':y.tolist()}
    if not data:return out
    out.update({k:float(np.mean([m[k] for _,m in data])) for k in ['effect','lower','upper','flag']})
    out['minutes']=float(np.median([m['min'] for _,m in data]))
    if len(data)<20:return out
    _,choice,eff,scores=fit(n,y)
    labels=[(names+['undecided'])[x] for x in choice]
    labels[2]=["repeat","agreement","gated_agreement","undecided"][choice[2]]
    out.update(choices=labels,delta_score=(scores-scores.min(1)[:,None]).round(3).tolist(),
               unrestricted_log_OR=eff.round(3).tolist(),
               review='possible agreement stabilization' if choice[1]==0 and choice[2] in (1,2) and eff[2].max()<0 else (labels[0] if labels[0]==labels[1] and choice[2]==0 else 'inspect separate arms'))
    return out

def matched(groups):
    counts=np.zeros((2,64,2,2,2),int)
    for l,g in enumerate(groups):
        for d,_ in g:
            ids,i,e,_=design(d['list'])
            for key,a,*_ in d['rows']:
                if a<2:
                    k=int(np.where(ids==key)[0][0])
                    counts[l,key,i[k],e[k],int(a==i[k])]+=1
    n=counts.sum(-1)
    ok=(n>=5).all(0)
    acc=counts[...,1]/n.clip(1)
    return dict(shared_of_256=int(ok.sum()),items_of_64=int(ok.any((1,2)).sum()),
                descriptive_fa_minus_en=float((acc[0]-acc[1])[ok].mean()) if ok.any() else None)

def analyze(data,tally):
    result={}
    groups=[]
    for lang in ['fa','en']:
        g=[pair for pair in data if pair[0]['lang']==lang]
        groups.append(g)
        r=evaluate(g)
        status='missing tally or imports'
        if lang in tally:
            s,c,incident=tally[lang]
            if not(type(s)==type(c)==int and type(incident)==bool and 0<=len(g)<=c<=s<=20):raise ValueError('Invalid tally')
            status='pause' if incident else ('pending' if s<20 else 'review')
            if s==20 and c>=16 and g and r['minutes']<=15 and r['flag']<=.2 and not incident:status='criteria met'
        if lang in tally and s:
            z=1.959964
            center=(c+z*z/2)/(s+z*z)
            rad=z*np.sqrt(c*(1-c/s)+z*z/4)/(s+z*z)
            r.update(starts=s,complete=c,wilson95=[max(0.,center-rad),min(1.,center+rad)],file_yield=len(g)/s)
        result[lang]=dict(all=r,unflagged=evaluate([x for x in g if not x[1]['flag']]),feasibility=status)
    result['language_screen']=matched(groups)
    return result
if __name__=='__main__':
    tally=json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv)>2 else {}
    print(json.dumps(analyze(load(Path(sys.argv[1])),tally),indent=2,allow_nan=False))
