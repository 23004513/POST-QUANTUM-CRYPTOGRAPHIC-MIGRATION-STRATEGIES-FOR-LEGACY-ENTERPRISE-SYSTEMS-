import copy
import math
import tempfile
import unittest
from pathlib import Path
from inventory import load, validate
from sim import gen, prepare, run, qes, strat_opts

class PlannerTests(unittest.TestCase):
    def asset(self, **changes):
        a=dict(id=0,type='Public web/API',proto='TLS',alg='RSA-2048',X=1.,expo='internet',src=True,vendor=True,rt=0.,kind='transit',c=10.,crit=3,deps=[])
        a.update(changes)
        return a
    def test_single_and_lead_time(self):
        a=self.asset(); r=run([a],'full',C=100)
        self.assertEqual(r['done'][0],5) # S2 lead 0.4 years, rounded up
        self.assertEqual(r['t90top'],5)
        self.assertAlmostEqual(r['curve'][5],.2)
    def test_unfinished_not_success(self):
        r=run([self.asset(X=11.)],'full',C=.001,H=12)
        self.assertEqual(r['unfinished'],1)
        self.assertTrue(math.isinf(r['allmo']))
        self.assertTrue(math.isinf(r['t50']))
        self.assertEqual(r['miss'],1)
        self.assertEqual(r['curve'][-1],1)
    def test_future_deadline_not_counted_as_observed_miss(self):
        r=run([self.asset(X=1.)],'full',C=.001,H=12)
        self.assertEqual(r['miss'],0)
        self.assertEqual(r['unresolved_deadlines'],1)
    def test_dependency_completion(self):
        r=run([self.asset(),self.asset(id=1,deps=[0])],'full',C=100)
        self.assertEqual(r['done'],{0:5,1:10})
    def test_capacity_and_monotonic_exposure(self):
        assets=gen(7,40); r=run(assets,'full',C=5,H=120)
        self.assertLessEqual(r['effort_used'],600+1e-8)
        self.assertTrue(all(0<=x<=5+1e-8 for x in r['monthly_effort']))
        for a in assets:
            if a['id'] in r['started']:
                for d in a['deps']:
                    self.assertLessEqual(r['done'][d],r['started'][a['id']])
        self.assertTrue(all(x>=y for x,y in zip(r['curve'],r['curve'][1:])))
        self.assertTrue(all(0<=x<=1 for x in r['curve']))
    def test_reject_invalid_graphs(self):
        for assets in ([],[self.asset(),self.asset()],[self.asset(deps=[2])],
                       [self.asset(deps=[1]),self.asset(id=1,deps=[0])]):
            with self.assertRaises(ValueError): validate(assets)
    def test_reject_invalid_values(self):
        for change in (dict(c=0),dict(X=float('nan')),dict(rt=2),dict(crit=6),dict(alg='unknown'),dict(src='false')):
            with self.assertRaises(ValueError): prepare([self.asset(**change)])
        for change in (dict(C=0),dict(per=-1),dict(H=0),dict(Z=float('inf'))):
            with self.assertRaises(ValueError): run([self.asset()],'full',**change)
    def test_score_response(self):
        a=self.asset(); self.assertGreater(qes(dict(a,X=20),1),qes(a,1))
        self.assertGreater(qes(a,4),qes(a,1))
        self.assertLess(qes(dict(a,X=5),1,Z=20),qes(dict(a,X=5),1,Z=12))
        self.assertEqual(qes(a,1,Z=20),qes(a,1,Z=12)) # clipped margin plateau
    def test_signatures_cannot_use_tunnels(self):
        self.assertEqual(set(strat_opts(self.asset(alg='ECDSA-P384'))),{'S1'})
        self.assertEqual(set(strat_opts(self.asset(kind='found',src=False,vendor=False))),{'REP'})
        self.assertEqual(set(strat_opts(self.asset(alg='RSA-1024',src=False,vendor=False))),{'REP'})
    def test_multi_estate_requires_seed(self):
        path=Path(__file__).parent/'dataset/all_20_estates.csv'
        with self.assertRaises(ValueError): load(path)
        self.assertEqual(len(load(path,7)),400)
    def test_csv_boolean_error(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.csv'
            p.write_text('id,type,proto,alg,X,expo,src,vendor,rt,kind,c,crit,deps\n0,Public web/API,TLS,RSA-2048,1,internet,maybe,True,0,transit,10,3,\n')
            with self.assertRaisesRegex(ValueError,'boolean'): load(p)
    def test_deterministic(self):
        self.assertEqual(run(gen(7,20),'full'),run(gen(7,20),'full'))
    def test_criticality_beats_large_ids(self):
        r=run([self.asset(id=10000,crit=5),self.asset(id=0,crit=1)],'b2',C=10)
        self.assertEqual(r['started'][10000],0)
        self.assertEqual(r['started'][0],1)
    def test_z_parameter_is_applied(self):
        a=self.asset(X=10.)
        run([a],'full',Z=8)
        self.assertEqual(a['D'],-2)
        run([a],'full',Z=16)
        self.assertEqual(a['D'],6)
    def test_import(self):
        from import_legacy import convert
        source=Path(__file__).resolve().parents[2]/'legacy_enterprise_system/hsm_cryptographic_inventory.csv'
        assets,audit=convert(source)
        self.assertEqual(len(assets),5); self.assertEqual(len(audit),7)
        self.assertIn('RSA-1024',{a['alg'] for a in assets})

if __name__=='__main__': unittest.main()
