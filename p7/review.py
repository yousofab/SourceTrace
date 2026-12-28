"""Generate complementary blinded forms and a separate scoring key."""
import csv,random
from audit import rows,save

def make():
    key=[['form','code','id','field','match']]
    for form in range(4):
        formrows=[['code','English','فارسی','same_0_1','fluency_1_5','notes']]
        rng=random.Random(741+form)
        ids=list(range(64))
        rng.shuffle(ids)
        for k,i in enumerate(ids):
            row=rows[i]
            match=(i%2)^(form%2)
            field=((i//2)%2)^(form//2)
            code='ABCD'[form]+str(k+101)
            formrows.append([code,row[2+3*field],row[4+2*(field^(1-match))],'','',''])
            key.append(['ABCD'[form],code,i,'hint' if field else 'action',match])
        save('form'+'ABCD'[form]+'.csv',formrows)
    assert all(sum(x[-1] for x in key[1:] if x[2]==i)==2 for i in range(64))
    save('key.csv',key)
if __name__=='__main__':
    make()
    import csv
    from audit import root
    with (root/'alignment.csv').open() as f:
        scores=list(csv.DictReader(f))
    flagged=sorted({int(x['id']) for x in scores if float(x['credit'])<1})
    save('review_queue.csv',[['id','topic','action_en','action_fa','hint_en','hint_fa']]+[
        [i,rows[i][0],rows[i][2],rows[i][4],rows[i][5],rows[i][6]] for i in flagged])
