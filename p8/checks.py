import unittest
from model import *
from power import contrast,allocation

class Check(unittest.TestCase):
    def test_quartet(self):
        for v in range(256):
            seq=[(v&~48)+16*i for i in range(4)]
            for j in range(8):
                ft={(x['F'],x['T']) for u in seq for x in TEST[u] if x['id']//8==j}
                self.assertEqual(len(ft),4)
    def test_exact_contrast(self):
        z=simulate(np.arange(256),np.random.default_rng(99))
        expected=.75*(-.12)
        mu=(.54-.12*z['T']-.12*z['F']*z['T'])*(1.5*z['I']-1)
        np.testing.assert_allclose(contrast(z,(1+mu)/2),expected)
        np.testing.assert_allclose(contrast(z,np.ones_like(mu)),0)
        np.testing.assert_allclose(contrast(z,z['I']*z['F']),1)
    def test_null(self):
        rng=np.random.default_rng(888)
        z=simulate(allocation(rng,4096,'quartet'),rng,effect=0)
        self.assertLess(abs(contrast(z,z['y']).mean()),.03)
    def test_support(self):
        z=simulate(np.arange(256),np.random.default_rng(10),stress=True)
        self.assertTrue((z['A']<=z['I']).all() and (z['B']<=z['E']).all())
        self.assertEqual(set(np.unique(z['report'])),{-1,0,1,2})
        self.assertTrue((z['rt']>0).all())
        self.assertTrue((abs(z['mu'])<1).all())
    def test_no_truth_in_features(self):
        from recover import features
        z=simulate(np.arange(256),np.random.default_rng(70))
        x=features(z,True)
        for k in ('traits','y','mu'):del z[k]
        np.testing.assert_array_equal(features(z,True),x)
    def test_repro(self):
        for k,v in simulate(np.arange(5),np.random.default_rng(23)).items():
            np.testing.assert_array_equal(v,simulate(np.arange(5),np.random.default_rng(23))[k])

if __name__=='__main__':unittest.main()
