from design import *
from collections import defaultdict
groups=defaultdict(list)
with (ROOT/'recovery.csv').open() as f:
    for row in list(csv.reader(f))[1:]:
        groups[tuple(row[:5])].append(row)
out=[]
for k,rows in groups.items():
    out.append([*k,sum(int(r[6]) for r in rows),*[np.mean([float(r[j]) for r in rows]) if rows[0][j] else '' for j in range(7,12)]])
save('summary.csv','design,h1,h2,scenario,n,panels,exact,curve,mechanism,confident_joint,confident_mechanism'.split(','),out)
