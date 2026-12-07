"""Release must compare independent source receipts, not a plan to itself."""
import copy,json,unittest
from pathlib import Path
import check_tree_sources as gate
from build_enhancement_plan import load
ROOT=Path(__file__).resolve().parents[1]
class ReviewedTreeGate(unittest.TestCase):
 def test_required_release_gate(self):gate.main()
 def test_missing_source_cannot_pass(self):
  r=copy.deepcopy(gate.references());r['unresolved']=['Missing direct source observation']
  with self.assertRaisesRegex(AssertionError,'unresolved'):gate.check_complete(r)
 def test_all_source_rows_require_bound_capture(self):
  r=gate.references();gate.check_source_bindings(r)
  for key in r['nodes']:
   q=copy.deepcopy(r);q['nodes'][key].pop('source_binding')
   with self.subTest(node=key),self.assertRaisesRegex(AssertionError,key+': source binding missing'):
    gate.check_source_bindings(q)
 def test_exact_seven_capture_inventory_required(self):
  m=json.loads((ROOT/'evidence/tree-image-sources.json').read_text());gate.check_capture_inventory(m)
  for path in m:
   q=copy.deepcopy(m);del q[path]
   with self.subTest(missing=path),self.assertRaisesRegex(AssertionError,'exact seven current images'):
    gate.check_capture_inventory(q)
  with self.assertRaisesRegex(AssertionError,'exact seven current images'):gate.check_capture_inventory({})
  q=copy.deepcopy(m);q['img/11-29-26.4-fatesinger-tree.png']['selector']='#tree-shiradi'
  with self.assertRaisesRegex(AssertionError,'expected capture selector'):gate.check_capture_inventory(q)
 def test_old_rank_caps_and_harper_core_label_rejected(self):
  for key,field,value in [('w-protect','max_ranks',1),('d-defense','max_ranks',1),('h-damage','tier','Core'),('h-damage','label','Core 3 Strategic Combat'),('w-protect','rank_costs',[1,1,1])]:
   d=copy.deepcopy(load());gate.check_node(key,d['catalog'][key],gate.references()['nodes'][key]);d['catalog'][key][field]=value
   # Only the named source row is compared here; real gate checks full selection.
   with self.subTest(key=key,field=field),self.assertRaisesRegex(AssertionError,key+': '+('display name/selector' if field=='label' else 'per-rank costs' if field=='rank_costs' else field)):
    gate.check_node(key,d['catalog'][key],gate.references()['nodes'][key])
 def test_future_core_and_overspend_rejected(self):
  r=gate.references();p=json.loads((ROOT/'tools/fixtures/tree-source-review/destiny-purchases.json').read_text())
  gate.simulate_destinies(p,r)
  for mutate in ('early','excess'):
   q=copy.deepcopy(p)
   if mutate=='early':q['baseline']['20'].insert(0,'f-core4')
   else:q['extension']['77']=['f-sonata']*4
   with self.subTest(mutate=mutate),self.assertRaises(AssertionError):gate.simulate_destinies(q,r)
 def test_gate_is_required_before_full_suite(self):
  s=(ROOT/'.github/workflows/guide-checks.yml').read_text()
  self.assertLess(s.index('python3 tools/check_tree_sources.py'),s.index('python3 -m unittest'))
  self.assertIn('timeout-minutes: 25',s)

 def test_only_approved_purchase_swap_and_budget(self):
  prior=json.loads((ROOT/'tools/fixtures/tree-source-review/prior-purchases.json').read_text());d=load()
  for path,rows in prior['enhancements']['paths'].items():
   expected=[[v for key in row for v in (['w-navigator']*2 if key=='w-two' else [key])] for row in rows]
   expected[17].remove('h-va2');expected[19].append('a-metalline')
   self.assertEqual(d['paths'][path],expected)
  self.assertEqual(d['ranger_levels'],prior['enhancements']['ranger_levels'])
  for path,totals in prior['enhancements']['totals'].items():
   expected=dict(totals);expected['Harper']-=1;expected['AA']+=1
   self.assertEqual(d['totals'][path],expected)
  from build_fatesinger_plan import load as fl
  expected=copy.deepcopy(prior['fatesinger'])
  expected['purchases']['25']=['jack' if k=='music' else k for k in expected['purchases']['25']]
  expected['extension']['82']=['music'];expected['extension']['83']=['music']
  for key in ('purchases','extension'):self.assertEqual(fl()[key],expected[key])
 def test_lower_skull_swap_remains_legal(self):
  from build_enhancement_plan import validate
  d=copy.deepcopy(load())
  for path,rows in d['paths'].items():
   for row in rows:
    if 'w-navigator' in row:
     self.assertEqual(row.count('w-navigator'),2);idx=row.index('w-navigator');row[:]=[k for k in row if k!='w-navigator'];row.insert(idx,'w-two')
   validate(d,path)
 def test_default_defense_copy_and_sources(self):
  s=(ROOT/'index.html').read_text();active=s[:s.index('id="reaper-10"')]
  for text in ('Skilled Navigator 2','+4 saves vs traps','does not establish immunity to Command','does not depend on an ability-score breakpoint'):
   self.assertIn(text,active)
  for text in ('Displacement on demand','so Displacement never lapses','Displacement up, Mark','Protection from Evil blocks Command'):
   self.assertNotIn(text,active)
  self.assertIn('older 30% cap claim unresolved',s)

 def test_reference_cannot_bless_changed_plan_values(self):
  r=gate.references();gate.check_source_bindings(r)
  for key,field,value in [('w-protect','max_ranks',1),('w-protect','rank_costs',[1,1,1]),('h-damage','tier','Core'),('f-core4','level',26),('s-venom','requires',[]),('s-crooked','gate',10),('f-master','gate',5),('f-pluck','selector','Arrow of Discord')]:
   q=copy.deepcopy(r);q['nodes'][key][field]=value
   with self.subTest(key=key,field=field),self.assertRaisesRegex(AssertionError,key):gate.check_source_bindings(q)
