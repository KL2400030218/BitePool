import unittest
from engine import optimize,DEMO,MENU
class EngineTests(unittest.TestCase):
 def test_demo(self):
  d=optimize(DEMO); m=d['metrics']; self.assertGreater(m['matched'],0); self.assertEqual(m['matched']+len(d['unmatched']),len(DEMO)); self.assertEqual(m['student_savings'],m['baseline_spend']-m['pooled_spend']); ids=[]
  for p in d['pools']:
   self.assertTrue(3<=len(p['members'])<=6)
   for x in p['members']:
    r=DEMO[x['id']]; ids.append(x['id']); self.assertEqual(r['hub'],p['hub']); self.assertEqual(r['window'],p['window']); self.assertLessEqual(x['total'],r['budget']); self.assertTrue(any(a['name']==x['meal'] and a['diet']==r['diet'] and a['restaurant']==p['restaurant'] for a in MENU))
  self.assertEqual(len(ids),len(set(ids)))
 def test_empty(self): self.assertEqual(optimize([])['metrics']['matched'],0)
 def test_isolated(self): self.assertEqual(optimize(DEMO[:1])['metrics']['matched'],0)
 def test_budget(self): self.assertEqual(optimize([dict(x,budget=50) for x in DEMO])['metrics']['matched'],0)
 def test_invalid(self):
  with self.assertRaises(ValueError): optimize(DEMO,capacity=3,min_pool=4)
  with self.assertRaises(ValueError): optimize([dict(DEMO[0],budget=-1)])
 def test_no_discount(self): self.assertEqual(optimize(DEMO,discount_pct=0)['metrics']['restaurant_discount'],0)
if __name__=='__main__': unittest.main()
