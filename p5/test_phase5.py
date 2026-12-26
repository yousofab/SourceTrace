import csv
import unittest
import numpy as np
from recovery import ROOT,T,I,E,W,mean,design


def rows(name):
    with (ROOT/name).open() as f:
        return list(csv.DictReader(f))


class Check(unittest.TestCase):
    def test_inverse(self):
        mu = mean(.4+.06*T,.1+.03*T,.01+.08*T)
        np.testing.assert_allclose(W@mu,[.06,.03,.08])

    def test_equivalence(self):
        np.testing.assert_allclose(mean(.44+.09*T,.08,.02)+.09*T*E,
                                   mean(.44,.08+.09*T,.02))

    def test_design(self):
        self.assertEqual(design(T>=0),(6,6))
        self.assertEqual(design(T>=0,True),(6,7))
        self.assertEqual(design(I==E),(4,6))
        self.assertEqual(design(T==1),(3,6))

    def test_sums(self):
        r=rows('recovery.csv')
        self.assertEqual(len(r),50)
        for x in r:
            self.assertAlmostEqual(sum(float(v) for v in list(x.values())[-8:]),1)

    def test_bias(self):
        p=rows('parameters.csv')
        self.assertEqual(len(p),150)
        self.assertLess(max(abs(float(x['bias'])) for x in p if x['scenario']=='base'),.01)

    def test_randomization(self):
        r=rows('cue.csv')
        self.assertEqual(len(r),9)
        for x in r:
            v=float(x['residual'])
            np.testing.assert_allclose([float(x[k]) for k in ('D','C','B','cue')],
                                       [.09-v,v,0,.09],atol=.006)

    def test_counts(self):
        r=rows('benchmark.csv')
        self.assertEqual(len(r),4)
        self.assertAlmostEqual(float(r[0]['foil_expected']),137/207,places=6)
        self.assertAlmostEqual(float(r[3]['wrong_expected']),477/1488,places=6)
