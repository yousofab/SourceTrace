"""Optional local-only cross-language retrieval screen. No model downloads."""
import argparse,csv,json
from pathlib import Path
import numpy as np
parser=argparse.ArgumentParser()
parser.add_argument('snapshot',type=Path,help='Trusted local multilingual sentence-transformers snapshot')
args=parser.parse_args()
if not args.snapshot.is_dir():
    parser.error('Supply a local directory')
from sentence_transformers import SentenceTransformer
model=SentenceTransformer(str(args.snapshot.resolve()),local_files_only=True,trust_remote_code=False)
rows=list(csv.reader(Path(__file__).with_name('items.tsv').open(encoding='utf8'),delimiter='\t'))[1:]
def encode(j):
    return model.encode([r[j] for r in rows],normalize_embeddings=True,show_progress_bar=False)
groups=np.array([r[0] for r in rows])
for name,en,fa in [('goal',1,3),('action',2,4),('hint',5,6)]:
    score=encode(en)@encode(fa).T
    for direction,x in [('en-fa',score),('fa-en',score.T)]:
        other=(groups[:,None]==groups[None,:])&~np.eye(len(rows),dtype=bool)
        margin=x.diagonal()-np.where(other,x,-np.inf).max(1)
        print(json.dumps(dict(field=name,direction=direction,accuracy=float((x.argmax(1)==np.arange(len(rows))).mean()),
                              within_topic_review=np.flatnonzero(margin<=0).tolist(),median_margin=float(np.median(margin)))))
