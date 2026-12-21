import unittest
from itertools import product
from phase2 import metrics,rates,Phi
from paired import summarize,validate
from audit import bounds,data

def example():
    return [dict(writer=w,trial=str(i),prompt='demo',kind='target' if i<40 else 'known' if i<48 else 'novel',
                 truth=('AH' if i<20 else 'HA') if i<40 else '',old='1' if i<40 and i!=0 else '0',
                 response=('HH' if i<10 else 'AH' if i<20 else 'HA') if 0<i<40 else '')
            for w in ['a','b'] for i in range(60)]

class TestPhaseTwo(unittest.TestCase):
    def test_roundtrip(self):
        for j,c in product(range(2),'HA'):
            h,f,ba,d,k,s,g=metrics(*rates(j,c))
            for actual,expected in [(Phi(d/2-k),h),(Phi(-d/2-k),f),
                                    (s+(1-s)*g,h),((1-s)*g,f)]:
                self.assertAlmostEqual(actual,expected)
    def test_independent_lp(self):
        # Exhaustive integer coupling check for all four published pairs.
        for p,q,*_ in data.values():
            cells=[(q-i,i,p-q+i,1000-p-i) for i in range(1001)
                   if min(q-i,p-q+i,1000-p-i)>=0]
            self.assertEqual(bounds(p,q),[(min(c),max(c)) for c in zip(*cells)])
    def test_context(self):
        self.assertAlmostEqual(metrics(*rates(0,'A'))[4]-metrics(*rates(0,'H'))[4],-1.1021441)
    def test_denominators(self):
        a=summarize(example(),100)['mirror_AH_HH_minus_HA_AA']
        self.assertAlmostEqual(a['recognized']['difference'],9/19)
        self.assertAlmostEqual(a['all_targets']['difference'],9/20)
    def test_reject(self):
        for key,bad in [('trial','1'),('response','AA'),('kind','other'),('truth',''),('text','extra')]:
            rows=example()
            rows[0][key]=bad
            with self.assertRaises(ValueError):
                validate(rows)
    def test_missing(self):
        with self.assertRaises(ValueError):
            validate(example()[:-1])
    def test_empty_denominator(self):
        rows=example()
        for row in rows:
            if row['truth']=='AH':
                row.update(old='0',response='')
        self.assertIsNone(summarize(rows,100)['mirror_AH_HH_minus_HA_AA']['recognized']['difference'])
    def test_equal_distribution_counterexample(self):
        from alternatives import compare
        for j in [0,1]:
            rows,params=compare(j)
            self.assertGreater(params[-1],0)
            for row in rows:
                if row[1].startswith('unequal'):
                    self.assertLess(row[-1],1e-10)
                if j==0 and row[1].startswith('equal'):
                    self.assertLess(row[-1],.54)
    def test_benchmark(self):
        from benchmark import TOTAL,summary,pool
        self.assertEqual(sum(TOTAL),4427)
        self.assertEqual(sum(summary(TOTAL,k)[0] for k in range(1,5)),2565)
        self.assertEqual(sum(summary(TOTAL,k)[1] for k in range(1,5)),1335)
        self.assertAlmostEqual(pool([summary(TOTAL,2)])[1],-.03836928,places=6)
    def test_mixture(self):
        from benchmark import summary,pool
        # AA trials: perfect within each person's constant answers, positive pooled association.
        a,b=[0]*25,[0]*25
        a[21]=b[24]=9
        self.assertEqual(pool([summary(a,4),summary(b,4)]),(.5,.25,0))
