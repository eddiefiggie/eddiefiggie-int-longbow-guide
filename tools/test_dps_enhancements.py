"""Current plan, purchase legality, render and preservation tests, not game proof."""
import copy,json,unittest,hashlib,re
from pathlib import Path
from build_enhancement_plan import load,validate,render,planner
from dps_enhancement_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
class DPSPlan(unittest.TestCase):
 def test_every_purchase_all_paths(self):
  d=load()
  for path in d['paths']:
   rows=validate(d,path);self.assertEqual(sum(rows[-1]['spent'].values()),80)
   self.assertEqual(rows[6]['spent']['DWS'],11 if path=='racial_delayed_ranger' else 12)
   self.assertEqual(rows[7]['spent']['DWS'],12)
  self.assertEqual(validate(d,'ordinary')[-1]['spent'],dict(HW=41,DWS=12,Harper=14,AA=13))
  self.assertEqual(validate(d,'scourge_keep_int')[-1]['spent'],dict(HW=41,DWS=12,Harper=16,AA=11))
 def test_mutations_fail_at_actual_gates(self):
  d=load()
  cases=[]
  x=copy.deepcopy(d);x['paths']['ordinary'][18]=['a-damage3','a-awareness'];cases.append(x)
  x=copy.deepcopy(d);x['paths']['ordinary'][0].append('h-va2');cases.append(x)
  x=copy.deepcopy(d);x['ranger_levels']['ordinary'][6]=5;cases.append(x)
  x=copy.deepcopy(d);x['paths']['ordinary'][19].append('h-int');cases.append(x)
  x=copy.deepcopy(d);x['paths']['ordinary'][18]=['a-awareness','a-damage3'];cases.append(x)
  for x in cases:
   with self.assertRaises(AssertionError):validate(x,'ordinary')
 def test_source_and_render_are_current(self):
  d=load();s=(ROOT/'index.html').read_text();self.assertEqual(render(s,d),s);self.assertEqual(planner(d),(ROOT/'enhancement-planner.html').read_text())
  self.assertEqual({x['revision'] for x in d['sources']},{730899,723355,723274,721857,720961})
  for text in ('12 bonus / 13 active dice on Neutral; 14 bonus / 15 active while Chaotic','41 HW / 12 DWS / 16 Harper / 11 AA','depend on your actual Favored Enemies','19.425','31.08','not in-game captures'):
   self.assertIn(text,s)
  for tree in ('hw','dws','harper','aa'):
   self.assertTrue((ROOT/f'img/dps-{tree}.png').read_bytes().startswith(b'\x89PNG'))
   self.assertIn(f'href="enhancement-planner.html#tree-{tree}"',s)
 def test_exact_predecessor_and_unchanged_allocations(self):
  d=json.loads((ROOT/'tools/fixtures/dps-enhancements/preservation.json').read_text());s=(ROOT/'index.html').read_text();r=d['files']['index.html']
  from sonata_preservation import predecessor_html as before_sonata
  current=s;s=before_sonata(s)
  self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),r['after_sha256'])
  self.assertEqual(hashlib.sha256(predecessor_html(current).encode()).hexdigest(),r['before_sha256'])
  old=predecessor_html(current)
  # DP table, feats and gear blocks remain literal; revised AP-dependent ruby arithmetic is separately source-owned.
  for start,end in [('id="heroic-feats"','id="skills"'),('id="destiny-points-by-level"','id="playing-it"')]:
   self.assertEqual(s[s.index(start):s.index(end)],old[old.index(start):old.index(end)])
  for anchor in ('shiradi-champion-35','shadowdancer-27','fatesinger-14'):
   def first_table(t):return re.search(r'<table.*?</table>',t[t.index('id="'+anchor+'"'):],re.S).group()
   self.assertEqual(first_table(s),first_table(old))
  for marker in ('wisdom-loadout-recipe','wisdom-affix-priority'):
   pat='<!-- '+marker+':start -->.*?<!-- '+marker+':end -->';self.assertEqual(re.search(pat,s,re.S).group(),re.search(pat,old,re.S).group())
