"""Generate one reviewable aggregate. No raw submissions in the working tree."""
import json,contextlib,sqlite3
from registry import DEFAULT,ROOT

def aggregate(rows):
    timed=[d for d in rows if not d['demo']]
    if len(timed)<20:raise ValueError('Need 20 distinct timed session IDs for this export policy')
    y=[r[1] for d in timed for r in d['rows']]
    return {'version':'12.0','timed_sessions':len(timed),'trials':len(y),
            'binary':sum(a in (0,1) for a in y),'unsure':y.count(2),'declined':y.count(None)}
if __name__=='__main__':
    with contextlib.closing(sqlite3.connect(DEFAULT.as_uri()+'?mode=ro',uri=True)) as db:
        stats=aggregate([json.loads(r[0]) for r in db.execute('SELECT payload FROM results')])
    (ROOT/'aggregate.json').write_text(json.dumps(stats,indent=2)+'\n')
