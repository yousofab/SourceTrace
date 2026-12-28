"""Audit conditional disclosure from the design, assuming access to cell frequencies."""
import json,subprocess
from collections import Counter
import numpy as np
from audit import root,rows,majority,save

out=[['version','features','I','E','same_workflow_status','I_E_joint','target_vs_foil_balanced']]
for phase in (6,7,8):
    plans=json.loads(subprocess.check_output(['node',str(root.parent/f'p{min(7,phase)}/test.cjs')]))['intermediate' if phase==7 else 'plans']
    for topic in (False,True):
        keys=['F','T','J','order']+(['K'] if phase>=7 else [])+(['topic'] if topic else [])
        scores=[]
        for p in plans:
            for x in p:
                x['topic']=rows[x['id']][0]
                if x['old']:
                    x['same']=int(x['I']==x['E'])
                    x['both']=x['I']*2+x['E']
            a=[x for x in p if x['old']]
            b=[x for x in p if not x['old']]
            old,new=[Counter(tuple(x[k] for k in keys) for x in subset) for subset in [a,b]]
            bal=sum(max(old[k]/len(a),new[k]/len(b)) for k in set(old)|set(new))/2
            scores.append([majority(a,y,keys) for y in ['I','E','same','both']]+[bal])
        out.append([{6:'6',7:'7-candidate-48',8:'7-final-32'}[phase],'+'.join(keys),*np.round(np.mean(scores,axis=0),6)])
save('residual.csv',out)
