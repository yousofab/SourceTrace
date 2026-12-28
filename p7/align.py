"""Small-bank alignment baseline. Fit both vocabularies and map only on training topics."""
from audit import rows,save
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

def project(lang,train,test):
    text=[r[j] for r in rows for j in lang]
    tf=TfidfVectorizer(analyzer='char',ngram_range=(2,4),sublinear_tf=True)
    a=tf.fit_transform([text[i] for i in train])
    b=tf.transform([text[i] for i in test])
    return a,b

def score(a,b,c,d):
    # Ridge map X -> Y in the dual, projected queries compared by cosine.
    gram=(a@a.T).toarray()
    w=np.linalg.solve(gram+np.eye(len(gram)),(a@b.T).toarray()).T
    pred=w@c
    return (pred@d.T)/np.maximum(np.linalg.norm(pred,axis=1,keepdims=True),1e-12)

def main():
    domains=np.repeat([r[0] for r in rows],3)
    output=[['topic','direction','id','field','paired_margin','credit']]
    for topic in sorted(set(domains)):
        train,test=np.where(domains!=topic)[0],np.where(domains==topic)[0]
        assert len(train)==168 and len(test)==24
        a,b=project([1,2,5],train,test)
        c,d=project([3,4,6],train,test)
        for direction,m in [('en-fa',score(a,b,c,d)),('fa-en',score(c,d,a,b))]:
            for i,j in enumerate(test):
                field=j%3
                if not field:continue
                gap=m[i,i]-m[i,i+3-2*field]
                output.append([topic,direction,j//3,['goal','action','hint'][field],round(float(gap),8),.5 if abs(gap)<1e-10 else int(gap>0)])
    save('alignment.csv',output)
    assert len(output)==257
    for direction in ['en-fa','fa-en']:
        print(direction,np.mean([x[-1] for x in output[1:] if x[1]==direction]))
if __name__=='__main__':
    main()
