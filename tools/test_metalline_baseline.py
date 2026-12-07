import unittest,copy,json,subprocess
from pathlib import Path
from collections import Counter
from build_enhancement_plan import load,validate
from check_tree_sources import references,check_source_bindings,check_enhancements
ROOT=Path(__file__).resolve().parents[1]
class MetallineBaseline(unittest.TestCase):
 def test_retained_source_and_four_paths(self):
  d=load();r=references();check_source_bindings(r);check_enhancements(d,r)
  for path in d['paths']:
   rows=validate(d,path)
   self.assertEqual(rows[17]['bank'],1)
   self.assertEqual(d['paths'][path][19][-1],'a-metalline')
   self.assertEqual(Counter(k for row in d['paths'][path] for k in row)['h-va2'],2)
   for a,b in zip(d['paths'][path][:17],d['no_metalline_paths'][path][:17]):self.assertEqual(a,b)
 def test_early_purchase_and_overspend_rejected(self):
  for mode in ('early','overspend','ranger'):
   d=copy.deepcopy(load())
   if mode=='early':d['paths']['ordinary'][17].append('a-metalline');d['paths']['ordinary'][19].remove('a-metalline')
   if mode=='overspend':d['paths']['ordinary'][17].append('h-va2')
   if mode=='ranger':d['ranger_levels']['ordinary'][19]=5
   with self.subTest(mode=mode),self.assertRaises(AssertionError):validate(d,'ordinary')
 def test_no_metalline_and_tome_options(self):
  d=load();old=copy.deepcopy(d);old['paths']=d['no_metalline_paths'];old['totals']=d['no_metalline_totals']
  for p in old['paths']:validate(old,p)
  # Buy a single additional reviewed Harper rank after legal baseline spending.
  for path in d['paths']:
   rows=validate(d,path);counts=Counter(k for row in d['paths'][path] for k in row);p=d['catalog']['h-va2']
   self.assertEqual(counts['h-va2'],2);self.assertGreaterEqual(rows[-1]['spent']['Harper'],p['gate']);self.assertEqual(p['cost'],1)
   self.assertEqual(sum(rows[-1]['spent'].values())+p['cost'],81)
  self.assertFalse(d['universal_tome_option']['racial_points_eligible'])
 def test_feat_gate_and_unchanged_gear_skills_destinies(self):
  s=(ROOT/'index.html').read_text()
  self.assertIn('Level 22: keep Pierce Adamantine for now.',s)
  self.assertIn('an exact retained Wiki eligibility row for Holy Strike is missing',s)
  self.assertIn('Morphic and Metalline are mutually exclusive',s)
  for p in ('tools/fixtures/wisdom-loadout/selection.json','tools/fixtures/skill-sync/selection.json','tools/fixtures/tree-source-review/destiny-purchases.json'):
   self.assertEqual((ROOT/p).read_bytes(),subprocess.check_output(['git','show','f0ccb52d9b5751b6cacca8f6385d402177787025:'+p]))
