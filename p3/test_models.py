import unittest
import numpy as np
from scipy.special import ndtr
from .ratings import read,gates
from .hierarchy import fit,objective,panel,PRIOR,WIDTH
from .recovery import generate,estimate,MODELS,scoring
from .scale import adjust

class Models(unittest.TestCase):
    def test_table(self):
        x=read()
        self.assertEqual(x.sum(),5760)
        a=list(gates(x))
        self.assertEqual(a[-1][3],2384)
        self.assertEqual(a[0][3],1262)
        self.assertTrue(np.all(np.diff(np.array(a)[:,5])>=0))

    def test_auc(self):
        x=read()
        m,f=x[:2].sum(1)
        a,b=[np.repeat(np.arange(6),v) for v in (m,f)]
        self.assertAlmostEqual(list(gates(x))[-1][-1],
            np.mean(a[:,None]>b)+.5*np.mean(a[:,None]==b))

    def test_gradients(self):
        k,m=panel('both')
        for standard in [True,False]:
            f=objective(k,m,31,np.r_[WIDTH,.4],standard)
            x=np.r_[PRIOR,.1]+.13
            actual=f(x)[1]
            numerical=[(f(x+dx)[0]-f(x-dx)[0])/2e-5 for dx in np.eye(8)*1e-5]
            np.testing.assert_allclose(actual,numerical,atol=2e-6)

    def test_quadrature(self):
        k,m=panel('scale')
        for standard in (True,False):
            a,b=[fit(k,m,n,np.r_[WIDTH,.4],standard)[0] for n in (31,61)]
            np.testing.assert_allclose(a,b,atol=.005)

    def test_neutral_is_held_out(self):
        k,t=generate(np.random.default_rng(413),5,24,2,MODELS['both'])
        a,center=estimate(k,t)
        s=scoring(k,t,center)
        k[:,:, :,1]=0
        np.testing.assert_equal(estimate(k,t)[0],a)
        self.assertFalse(np.allclose(s,scoring(k,t,center)))

    def test_common_scale_alias(self):
        d,c,b,w,sd=1.15,-.25,.35,.4,1.
        t=np.linspace(-2,2,21)
        def prediction(d,c,b,w,sd):
            return ndtr((.5*d-c+b-w*t)/sd)
        np.testing.assert_allclose(prediction(d,c,b,w,sd),
             prediction(*(v*1.45 for v in (d,c,b,w,sd))))

    def test_zero_anchor(self):
        n=np.full((2,2,2,3),100)
        self.assertFalse(adjust(n//2,n)[1].any())

    def test_simulation(self):
        rng=np.random.default_rng(4)
        k,n=generate(rng,5,96,4,(0,0),'selection')
        self.assertTrue(np.all(k<=n))
        self.assertLess(n.sum(),5*96*48)

    def test_schedule(self):
        from .prompts import design
        for p in (12,24,48,96):
            family,x,y=design(p)
            arms=2*x+y
            for arm in range(4):
                self.assertTrue(((arms==arm).sum(1)==12).all())
                self.assertTrue((np.bincount(family[arms==arm])==1152//p).all())
