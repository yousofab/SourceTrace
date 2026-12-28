"""Replay synthetic input through the actual v7 JavaScript and legacy summary."""
import sys
from model import *
sys.path.insert(0,str(ROOT.parent/'p7'))
from summarize import summarize

def replay():
    lines=[['list','language','writes','tests','unsure','refused','summary_events']]
    rng=np.random.default_rng(180)
    for start in range(0,256,16):
        z=simulate(np.arange(start,start+16),rng,stress=True)
        for i,s in enumerate(bridge(z)):
            assert s['synthetic'] and s['v']==start+i and len(s['log'])==72
            count=sum(summarize(s).values())
            assert count==104
            used={r['id']:(r['ideaUsed'],r['draftUsed']) for r in s['log'][:32]}
            for j,r in enumerate(s['log'][32:]):
                assert r['id']==z['id'][i,j]
                if r['old']:assert used[r['id']]==(z['A'][i,j],z['B'][i,j])
                assert r['ideaReport']==(None if z['report'][i,j]==-1 else z['report'][i,j])
                assert r['draftReport']==z['draft'][i,j] and r['confidence']==z['conf'][i,j]
                assert r['recognized']==z['rec'][i,j]
                assert next(e['ms'] for e in r['events'] if e['key']=='ideaReport')==z['rt'][i,j]
            lines.append([s['v'],'fa' if s['fa'] else 'en',32,40,(z['report'][i]==2).sum(),(z['report'][i]<0).sum(),count])
    assert len(lines)==257
    save('replay.csv',lines)
if __name__=='__main__':replay()
