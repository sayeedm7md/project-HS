import unittest
from study import *
class Rules(unittest.TestCase):
    def test_moments(self):
        for key in ['A11w','A11nw']:
            p,info=old.build(old.OPT[key])
            for n,x in moments(info['items']).items():
                self.assertAlmostEqual(x,getattr(p,n),places=10)
            for t in (False,True):
                for goal in [.04,.06,.08]:
                    z=layout(key,t,goal,np.zeros(200))
                    self.assertAlmostEqual(goal,z['margin'])
                    self.assertTrue(old.MISSING.keys()<=z['items'].keys())
                    f,r=z['pack_mm']/1000
                    self.assertAlmostEqual(r-f,info['packs'][1]-info['packs'][0])
                    total=sum(v[0] for v in z['items'].values())
                    self.assertAlmostEqual(total,z['model']['m'])
                    self.assertAlmostEqual(sum(v[0]*(v[1]-z['model']['xcg']) for v in z['items'].values()),0.)
    def test_mix(self):
        l=1.055-.585
        for inp,expected in [((1,0,0),[0,2,0,0,0,-2*l]),((0,1,0),[0,0,2,0,2*l,0]),((0,0,1),[0,0,0,.28,0,0])]:
            np.testing.assert_allclose(V.wrench(V.mix(*inp),.585),expected,atol=1e-12)
    def test_seeds(self):
        groups=[set(range(a,b+1)) for a,b in [(0,23),(200,263),(18000,18199),(31000,31199),(12000,12399),(33000,33399)]]
        self.assertEqual(sum(map(len,groups)),len(set.union(*groups)))
        for group in groups:
            if 18000 not in group:
                for s in group:self.assertRaises(ValueError,draw,s)
        for s in groups[2]:
            self.assertAlmostEqual(draw(s),.02*np.random.default_rng(s).random(7)[6]-.01)
    def test_leg(self):
        controls=old.build(old.OPT['A11w'])[1]['leg']
        leg=S.leg(4.1)
        self.assertAlmostEqual(controls['cable_least_N'],leg['minimum_N'])
        self.assertAlmostEqual(controls['buckling_use'],1/leg['buckling_factor'])
        self.assertAlmostEqual(controls['cable_use'],1/leg['cable_factor'])
        self.assertEqual(len(leg['rows']),72)
        for r in leg['rows']:self.assertEqual(r['feasible'],min(r['cables_N'])>=0)
        self.assertAlmostEqual(S.buckling(16)/leg['euler_N'],1.,places=5)
if __name__=='__main__':unittest.main(verbosity=2)

