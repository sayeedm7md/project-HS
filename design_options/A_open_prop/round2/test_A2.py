"""Post-run deterministic checks. Never executes missions, allocates seeds or invokes a solver."""
from paper_A2 import *
from audit_A2 import sample,digest
import unittest
d=read(H/'installed.json')
l=read(H/'landing.json')
a=read(H/'torque.json')
class Checks(unittest.TestCase):
    def test_lock(self):
        lock=read(H/'seeds_A2.lock');audit=read(H/'audit_A2.json')
        self.assertEqual(lock['audit'],digest(audit))
        self.assertTrue(audit['clear'])
        indices=[i for lo,hi in lock['blocks'].values() for i in range(lo,hi+1)]
        self.assertEqual(len(set(indices)),688)
        self.assertEqual(lock['ordered_draws'],digest([sample(i) for i in indices]))
        self.assertTrue(all(not any(lo<=i<=hi for lo,hi in audit['known']) for i in indices))
    def test_install(self):
        m=d['A8']['m'];it=d['items']
        self.assertAlmostEqual(m,sum(v[0] for v in it.values()))
        self.assertAlmostEqual(m,p.m+sum(d['delta_kg'].values()))
        for k,v in d['common_g'].items():
            self.assertAlmostEqual(v,d['B_common_items'][k][0]*1000)
        for z in d['layouts']:
            row,=z['solutions'];f,r,e=row['positions_mm']
            self.assertAlmostEqual(r-f,1000*(info['packs'][1]-info['packs'][0]))
            self.assertAlmostEqual(row['margin']*100,z['target'])
            self.assertFalse(row['fit'])
        # Even letting the ESC and front pack overlap in a best-case bound.
        shift=max(.3015-it['front pack'][1],.6765-it['rear pack'][1])
        cg=d['A8']['xcg']+(1.27*shift+.18*(.27835-.760))/m
        self.assertGreater(cg,info['xnp']-.04*p.mac)
        print('optimistic forward CG bound mm',cg*1000,'initial margin',(info['xnp']-d['A8']['xcg'])/p.mac)
    def test_landing(self):
        self.assertEqual({(r['h'],r['az']) for r in l['rows']},{(h,n) for h in [0,.25,.5] for n in range(0,360,15)})
        for r in l['rows']:
            self.assertLess(max(r['res_N'],r['res_Nm']),1e-9)
            self.assertLessEqual(r['h'],l['mu_assumed'])
        self.assertTrue(all(n[2]==3 for n in l['nodes']))
        self.assertLess(min(l['SF_root']),1.5)
        self.assertGreater(min(l['SF_euler']),1.5)
        print('prior six',[(x['az'],np.round(x['N'][1:],2)) for x in l['rows'] if x['h']==.5 and x['az'] in (105,120,135,225,240,255)])
    def test_hover(self):
        self.assertEqual(len(a),40)
        for x in a:
            self.assertAlmostEqual(x['T']*(1-x['loss'])-x['model_loss']-x['hardware']-x['profile_induced'],x['W'],places=6)
            self.assertEqual(x['bounded_excess_N'],0)
            if x['name']=='A8':
                self.assertLess(np.linalg.norm(x['net']),1e-9)
                self.assertAlmostEqual(.0625*sum(x['achieved_lift']),x['Q'],places=8)
                self.assertEqual(x['panel_ok'],x['scale']==1)
                self.assertLess(x['servo_fraction'],.30)
                self.assertFalse(x['thrust_ok'])
                self.assertGreater(x['legacy_excess_N'],0)
            if x['name']=='B' and x['m']==d['B_frozen']:self.assertTrue(x['passed'])
    def test_sweep(self):
        # Circumscribe the chord about its pivot by a 60 x 7.2 mm rectangle.
        angle=np.deg2rad(np.linspace(0,30,301))
        along=max(45*np.cos(angle)+3.6*np.sin(angle))
        ahead=max(15*np.cos(angle)+3.6*np.sin(angle))
        side=max(45*np.sin(angle)+3.6*np.cos(angle))
        arm=[]
        for phi in np.pi/8+np.arange(4)*np.pi/2:
            yz=.1555*np.array([np.cos(phi),np.sin(phi)])
            for j in (1,2):
                b=np.r_[.845,yz]
                mat=np.stack([anc[j]-pins[j],[-.230,0,0]],axis=1)
                t=lsq_linear(mat,b-pins[j],bounds=(0,1)).x
                arm.append(1e3*np.linalg.norm(mat@t+pins[j]-b)-9)
        gaps=dict(row_axial=65-along-ahead,same_row=np.sqrt(2)*(28-side),
           servo_radial=122-12.5-97,arm_blade=155.5-5-139.7,rail_blade=155.5-5-139.7,
           brace_arm=min(arm),front_panel_blade=1010-ahead-905,
           clevis_with_16mm_envelopes=l['clevis_centres_mm']-16)
        print('unloaded gaps mm', {k:round(v,3) for k,v in gaps.items()})
        save('gaps.json',gaps)
        self.assertGreater(gaps['row_axial'],0)
        self.assertGreater(gaps['same_row'],0)
if __name__=='__main__':unittest.main(verbosity=2)
