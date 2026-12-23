import unittest
import numpy as np
from .panels import panel,contrast,estimates,sample
from .predict import split,prob
from .external import counts
from .efficiency import estimate
from .auxiliary import features

class Joint(unittest.TestCase):
    def test_published(self):
        x=counts()
        self.assertEqual(x.sum(),23136)
        self.assertEqual(x[1,:2,:2].sum(),2853)
        self.assertEqual(x[3,:2].sum(),3904)

    def test_balance(self):
        for n,p,m in [(96,48,48),(96,96,48),(192,96,24),(240,240,24)]:
            d=panel(84,n,p,m)
            for k in ('w','p'):
                cells=np.bincount(8*d[k]+4*d['x']+d['a']).reshape(-1,8)
                self.assertTrue(np.all(cells==cells[:,0:1]))
            self.assertEqual(len(np.unique(p*d['w']+d['p'])),n*m)

    def test_split(self):
        d=panel(454)
        tr,w,p,b=split(d,312)
        self.assertTrue(np.all(np.stack([tr,w,p,b]).sum(0)==1))
        for key in ('w','p'):
            self.assertFalse(set(d[key][tr]) & set(d[key][b]))

    def test_no_test_label_leak(self):
        d=panel(66)
        train,*_=split(d,67)
        _,complete,_=sample(d,.25)
        a=prob(d,train,complete,'chain')
        for k in ('r','i','e'):
            d[k][~train]=1-d[k][~train]
        b=prob(d,train,complete,'chain')
        np.testing.assert_allclose(a,b)
        np.testing.assert_allclose(a.sum(1),1)
        self.assertTrue((a>0).all())

    def test_phase3_identity(self):
        d=panel(2)
        same=np.isin(d['a'],[0,3])
        match=np.where(same,d['i'],1-d['i'])
        rates=[[match[(d['x']==x)&(same==a)].mean() for a in (0,1)] for x in (0,1)]
        self.assertAlmostEqual(np.diff(np.diff(rates,axis=1),axis=0).item(),2*contrast(d['i'],d))

    def test_missing(self):
        d=panel(9)
        a=estimates(d,.25)
        _,ok,_=sample(d,.25)
        d['e'][~ok]=1-d['e'][~ok]
        self.assertEqual(a,estimates(d,.25))
        with self.assertRaises(ValueError):
            sample(d,0.)

    def test_bounds(self):
        d=panel(319)
        _,_,lo,hi,_=estimates(d,.25,True)
        v=estimates(d,.25)[1]
        self.assertLessEqual(lo,v)
        self.assertLessEqual(v,hi)

    def test_full(self):
        d=panel(203)
        _,full,est,_=estimate(d,1.,.5)
        self.assertEqual(full,est)

    def test_aux(self):
        a,b=panel(78),panel(78,stress='fatigue')
        for k in ('r','i','e'):
            np.testing.assert_equal(a[k],b[k])
        np.testing.assert_equal(features(a,'baseline').toarray(),features(b,'baseline').toarray())

    def test_centering_unbiased(self):
        for offset in (.0,.5):
            for y in (0.,1.):
                for q in (.10,.25,.5):
                    self.assertAlmostEqual((1-q)*offset+q*(offset+(y-offset)/q),y)
