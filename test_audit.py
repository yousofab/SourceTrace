import unittest
from audit import bounds, data, planning, contrast

class Audit(unittest.TestCase):
    def test_exact_grid(self):
        for p in range(0,1001,50):
            for q in range(0,1001,50):
                feasible=[(x,q-x,p-x,1000-p-q+x) for x in range(1001)
                          if min(x,q-x,p-x,1000-p-q+x)>=0]
                self.assertEqual(bounds(p,q),[(min(c),max(c)) for c in zip(*feasible)])
    def test_mirror(self):
        self.assertEqual(contrast(bounds(*data['AH'][:2])[1],bounds(*data['HA'][:2])[1]),(53,463))
    def test_stress(self):
        self.assertEqual(bounds(419,763)[1][0]-bounds(602,825)[1][1],-54)
    def test_planning(self):
        self.assertGreater(planning(.05,.4,4,.1)[0],planning(.08,.4,4,.1)[0])
        with self.assertRaises(ValueError):
            planning(.3,.2,4,.1)
