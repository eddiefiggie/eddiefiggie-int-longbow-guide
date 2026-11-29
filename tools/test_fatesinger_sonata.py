"""Current selection, source gates and historical scope; not in-game proof."""
import unittest,copy,json,re,hashlib
from pathlib import Path
from build_fatesinger_plan import load,validate,planner
from sonata_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
class SonataPlan(unittest.TestCase):
 def test_baseline_and_extensions(self):
  d=load();a,b=validate(d);self.assertEqual(a[-1][2],14);self.assertEqual(b[-1][2],28)
  self.assertEqual([d['extension'][str(x)] for x in (77,78,79)],[['sonata']]*3)
  self.assertEqual(d['extension']['88'],[])
 def test_gate_rank_budget_mutations(self):
  d=load()
  for mode in range(5):
   x=copy.deepcopy(d)
   if mode==0:x['purchases']['25']=['master','master','pianissimo','pianissimo']
   if mode==1:x['extension']['80']=['sonata']
   if mode==2:x['extension']['77']=['core4']
   if mode==3:x['extension']['88']=['resonance']
   if mode==4:x['purchases']['24']=['core2','harmonic']
   with self.subTest(mode=mode),self.assertRaises(AssertionError):validate(x)
 def test_current_plan_and_render(self):
  s=(ROOT/'index.html').read_text();d=load()
  self.assertEqual(planner(d),(ROOT/'fatesinger-planner.html').read_text())
  for a in ('fatesinger-14','levelling-roadmap','destiny-points-by-level'):
   block=s[s.index('id="'+a+'"'):];block=re.split(r'<h[23] ',block,1)[0]
   self.assertIn('Music of the Spider Queen 2',block)
  self.assertIn('The 76-point baseline gains no Sonata bypass',s)
  self.assertIn('77–79',s);self.assertIn('Bank point 88, buy at 89',s)
  self.assertIn('not an in-game capture',s)
  self.assertTrue((ROOT/'img/fatesinger-music.png').read_bytes().startswith(b'\x89PNG'))
  self.assertNotIn('Master the Acoustics is “Progression: 5” on the wiki, so it opens with tier 2',s)
  play=s[s.index('id="playing-it"'):s.index('id="gear',s.index('id="playing-it"'))]
  self.assertNotIn('Pluck, Pluck, Pluck, then Discord',play)
  self.assertNotIn('after three Plucks',play)
  self.assertIn('Arrow of Discord (optional swap only)',play)
 def test_optional_chords_conditions(self):
  s=(ROOT/'index.html').read_text();block=re.search(r'<div id="chords-of-fate">.*?</div>',s,re.S).group()
  for t in ('not selected','optional swap','30 seconds','cap at three','consumes all Chords','Both stuns require a stunnable target','no-save does not bypass stun immunity','does not establish an independent timer','unselected tier-4 investment'):
   self.assertIn(t,block)
 def test_unchanged_other_trees_gear_feats_ap_and_history(self):
  s=(ROOT/'index.html').read_text();old=predecessor_html(s)
  from harper_preservation import predecessor_html as before_harper
  s=before_harper(s)
  receipt=json.loads((ROOT/'tools/fixtures/fatesinger-sonata/preservation.json').read_text())
  self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),receipt['after_sha256'])
  self.assertEqual(hashlib.sha256(old.encode()).hexdigest(),receipt['before_sha256'])
  for anchor in ('shiradi-champion-35','shadowdancer-27','heroic-feats'):
   def table(t):return re.search(r'<table.*?</table>',t[t.index('id="'+anchor+'"'):],re.S).group()
   self.assertEqual(table(s),table(old))
  for name in ('DPS-PROGRESSION','wisdom-loadout-recipe','wisdom-affix-priority'):
   pat='<!-- '+name+':start -->.*?<!-- '+name+':end -->';self.assertEqual(re.search(pat,s,re.S).group(),re.search(pat,old,re.S).group())
  for path,h in receipt['historical_sha256'].items():self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),h,path)
