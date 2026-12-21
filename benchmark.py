"""Ford & Nieznański R+K preview. No argument reproduces pooled estimates.
Optional path to original workbook checks the extraction and repeats the bootstrap.
"""
from pathlib import Path
import sys
import csv

TRUTH=['N','BA','BB','AB','AA']
RESP=['N','AA','BA','AB','BB']
HEADER=[t+'_'+r for t in TRUTH for r in RESP]
TOTAL=[1453,5,4,9,5,98,55,305,82,198,113,28,220,103,274,
       98,120,57,393,70,77,363,48,207,42]
# Results of participant resampling from the full visible R+K worksheet.
# Columns are pooled lower/upper, within estimate, within lower/upper.
CHECKS=[
 (.020054,.048467,.0359043,.0216990,.0506849),
 (-.053592,-.023170,-.0405028,-.0566792,-.0251152),
 (.016573,.052127,.0392461,.0229202,.0557982),
 (-.001897,.026723,.0106829,-.0042980,.0262230)]

def summary(r,k):
    truth=TRUTH[k]
    v=r[k*5+1:k*5+5]
    n=sum(v)
    good=v[RESP.index(truth)-1]
    a,b=[sum(x for x,label in zip(v,RESP[1:]) if label[i]==truth[i]) for i in [0,1]]
    return n,good,a,b,good*n-a*b,n*(n-1)

def pool(stats):
    n,g,a,b,d,w=map(sum,zip(*stats))
    return g/n,(g*n-a*b)/(n*n),d/w

def verify(rows):
    if len(rows)!=82 or list(map(sum,zip(*rows)))!=TOTAL:
        raise ValueError('Preview and file differ. Inspect version before analysis.')
    if sorted(map(sum,rows))!=[53]+[54]*81:
        raise ValueError('Unexpected trial totals')
    seed=332
    def draw():
        nonlocal seed
        seed=(1664525*seed+1013904223)%2**32
        return seed*82//2**32
    samples=[[draw() for _ in rows] for _ in range(5000)]
    for k,target in enumerate(CHECKS,1):
        stats=[summary(row,k) for row in rows]
        bs=[pool([stats[j] for j in sample]) for sample in samples]
        p,w=[sorted(b[i] for b in bs) for i in (1,2)]
        answers=[p[125],p[4874],pool(stats)[2],w[125],w[4874]]
        if any(abs(x-y)>0.00000051 for x,y in zip(answers,target)):
            raise ValueError('Check row order and coding before use')
    print('Verified worksheet totals and bootstrap')

def workbook(path):
    import openpyxl
    ws=openpyxl.load_workbook(Path(path),read_only=True,data_only=True).worksheets[0]
    rows=ws.values
    names=list(next(rows))
    indices=[names.index(h) for h in HEADER]
    return [[r[i] for i in indices] for r in rows if any(x is not None for x in r)]

if __name__=='__main__':
    if len(sys.argv)>1:
        verify(workbook(sys.argv[1]))
    with open('independent.csv','w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow(['truth','N','AA','BA','AB','BB','recognized','joint_correct_given_old',
                      'pooled_cov','pool_lo','pool_hi','within_cov','within_lo','within_hi'])
        for k,truth in enumerate(TRUTH[1:],1):
            n,g,a,b,d,w=summary(TOTAL,k)
            out.writerow([truth,*TOTAL[k*5:k*5+5],n,round(g/n,7),round(d/n**2,7),*CHECKS[k-1]])
