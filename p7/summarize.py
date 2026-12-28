"""Private per-file descriptive summary. Excludes drafts and identifiers."""
import json,sys
from collections import Counter
from pathlib import Path

def summarize(s):
    if s['version']!='7.0' or s['phase'] not in ('end','readerEnd') or s['demo']:
        raise ValueError('Use a completed non-demo file')
    written={x['id']:x for x in s['log'] if x['phase']=='write'}
    tests=[x for x in s['log'] if x['phase']!='write']
    reader=s['phase']=='readerEnd'
    if len(tests)!=(32 if reader else 40) or len({x['id'] for x in tests})!=len(tests):
        raise ValueError('Unexpected trial count')
    if not reader and (len(written)!=32 or set(written)!={x['id'] for x in tests if x['old']}):
        raise ValueError('Encoding mismatch')
    counts=Counter()
    for x in tests:
        phase=x['phase']
        if not reader:
            name='target' if x['old'] else 'foil'
            counts[f"{phase}.{name}.recognition.{x['recognized']}"]+=1
        for stage in ('idea','draft'):
            y=x[stage+'Report']
            if reader:
                counts[f"reader.{stage}.F{x['F']}.J{x['J']}.response.{y}"]+=1
            elif x['old']:
                w=written[x['id']]
                outcome=('skipped_encoding' if 'refused' in w else 'declined' if y is None else
                         'unsure' if y==2 else 'match' if y==w[stage+'Used'] else 'mismatch')
                counts[f'{phase}.{stage}.{outcome}']+=1
    return dict(counts)

if __name__=='__main__':
    print(json.dumps(summarize(json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))),sort_keys=True,indent=2))
