"""Explicit player locations and unchanged legal purchases; not game verification."""
import unittest,re,json,hashlib,copy
from pathlib import Path
from build_enhancement_plan import load,validate,planner,render
from harper_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
class HarperTiers(unittest.TestCase):
 def test_locations_and_all_unchanged_paths(self):
  d=load()
  for key,tier,cost,gate in [('h-hit',1,2,1),('h-damage',3,2,10)]:
   p=d['catalog'][key];self.assertEqual((p['tier'],p['cost'],p['gate']),(tier,cost,gate))
  for path in d['paths']:
   rows=validate(d,path);self.assertEqual(rows[2]['spent']['Harper'],12)
   self.assertEqual(rows[-1]['spent']['Harper'],17 if path=='scourge_keep_int' else 15)
  for path in d['paths']:
   ks=[k for row in d['paths'][path] for k in row]
   cores={k for k in ks if d['catalog'][k]['tree']=='Harper' and d['catalog'][k]['tier']=='Core'}
   self.assertEqual(cores,{'h-core','h-int'} if path=='scourge_keep_int' else {'h-core'})
 def test_early_damage_purchase_rejected(self):
  d=copy.deepcopy(load());d['paths']['ordinary'][2]=['h-damage','h-kta','h-va1']
  with self.assertRaises(AssertionError):validate(d,'ordinary')
 def test_current_labels_image_and_source(self):
  s=(ROOT/'index.html').read_text();d=load();self.assertEqual(render(s,d),s)
  self.assertEqual(planner(d),(ROOT/'enhancement-planner.html').read_text())
  for text in ('<td>Tier 1</td><td>Strategic Combat I','<td>Tier 3</td><td>Strategic Combat II','Core 3 is Agent of Good II','Strategic Combat II (Tier 3)','Strategic Combat I (Tier 1)'):
   self.assertIn(text,s)
  self.assertIn('not selected in the ordinary 15-AP plan',planner(d))
  self.assertTrue((ROOT/'img/harper-tier-clarification.png').read_bytes().startswith(b'\x89PNG'))
  r=json.loads((ROOT/'evidence/harper-tier-labels-2026-11-29.json').read_text());self.assertEqual(r['actual_core_3']['requires'],'Harper Training I');self.assertFalse(r['actual_core_3']['selected_ordinary'])
 def test_exact_preservation(self):
  from quarry_preservation import predecessor_html as before_quarry
  s=before_quarry((ROOT/'index.html').read_text());r=json.loads((ROOT/'tools/fixtures/harper-tier-labels/preservation.json').read_text())
  self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),r['after_sha256'])
  self.assertEqual(hashlib.sha256(predecessor_html((ROOT/'index.html').read_text()).encode()).hexdigest(),r['before_sha256'])
  for p,h in r['preserved_sha256'].items():self.assertEqual(hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),h,p)
