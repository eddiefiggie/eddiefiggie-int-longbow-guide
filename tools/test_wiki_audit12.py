"""Current source conflicts must not disappear behind synchronized artifacts."""
import unittest,json,re,copy
from pathlib import Path
from hashlib import sha256
from audit12_accounting import current_totals,qualification
from audit12_preservation import predecessor
ROOT=Path(__file__).resolve().parents[1]
class Audit12(unittest.TestCase):
 def test_corrected_totals_preserve_original_evidence(self):
  d=json.loads((ROOT/'tools/fixtures/wisdom-loadout/selection.json').read_text())
  t=current_totals(d)
  self.assertEqual(t['Seeker'],sum(r['value'] for r in d['reported_contributors']['Seeker'] if r['source']!='Warblade helm'))
  self.assertEqual(t['Seeker'],25);self.assertEqual(t['Sneak Attack Damage'],18+9)
  self.assertIn('33 with Volley +16; 32',qualification('Intelligence')[0])
  self.assertIn('20 base armor MDB',qualification('Maximum Dexterity Bonus')[0])
  self.assertEqual(d['reported_totals']['Seeker'],30)
  self.assertEqual(d['reported_totals']['Sneak Attack Damage'],0)
  self.assertIn('685371',qualification('Seeker')[1]);self.assertIn('685480',qualification('Sneak Attack Damage')[1]);self.assertIn('685325',qualification('Max Dex Bonus')[1])
 def test_source_coverage_is_bounded(self):
  d=json.loads((ROOT/'evidence/wiki-audit-2026-11-29.json').read_text())
  self.assertEqual(d['coverage']['component_catalog_rows'],83)
  self.assertEqual(d['coverage']['endgame_inserts_reported_checked'],34)
  self.assertEqual(d['coverage']['craft_construction_rows_reported_checked'],12)
  self.assertEqual(len(d['endgame_insert_receipts']),34)
  self.assertEqual(d['receipts']['Reaper_difficulty']['revision'],739065)
  self.assertGreater(len(d['remaining_fresh_checks']),5)
 def test_current_copy_and_mutations(self):
  s=(ROOT/'index.html').read_text()
  required=['finished Neutral 14 bonus / 15 active; Chaotic 16 bonus / 17 active','These are prefiligree totals','No racial Doubleshot purchase is assumed','no listed augment slot','23% in raids','only 8 AA points','base-level-30+ Legendary dungeon','Conservative']
  # HTML uses lower-case conservative in explanatory cell.
  required[-1]='conservative subtotal'
  required += ['20 base armor MDB; 0 additive gear modifier','33 with Volley +16; 32 with generic +15 craft','does not grant fear immunity']
  def check(t):
   for x in required:assert x in t,x
   for x in ['under-ranked','do nothing useful','capped at 30%','(6 s at R10)','optional filigree +2','The finished selected kit, AA, Scion and Shiradi total 12']:assert x not in t,x
   assert t.count('<h2 id="the-build-in-one-page">')==1
  check(s)
  for x in required:
   with self.assertRaises(AssertionError):check(s.replace(x,''))
 def test_selected_aa_swap_fails_real_gate(self):
  from build_enhancement_plan import load,validate
  d=copy.deepcopy(load());removed=0
  # Keep first Awareness rank, remove the next two from the actual path.
  seen=0
  for row in d['paths']['ordinary']:
   keep=[]
   for k in row:
    if k=='a-awareness':
     seen+=1
     if seen>1:removed+=1;continue
    keep.append(k)
   row[:]=keep
  self.assertEqual(removed,2)
  with self.assertRaises(AssertionError):validate(d,'ordinary')
 def test_exact_historical_reversal(self):
  d=json.loads((ROOT/'tools/fixtures/wiki-audit12/preservation.json').read_text())
  for p,v in d['files'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha256(predecessor(raw,p)).hexdigest(),v['before_sha256'])
   with self.assertRaises(AssertionError):predecessor(raw+b'\n',p)

 def test_class_rounded_bab_routes(self):
  from fractions import Fraction
  from collections import Counter
  def bab(classes,rate):
   c=Counter(classes)
   return c['Ranger']+int(c['Rogue']*Fraction(3,4))+int(c['Base']*rate)
  for rate in [Fraction(1,2),Fraction(3,4)]:
   iconic=['Base','Rogue']+['Ranger']*9+['Base']*9
   ordinary=['Rogue']+['Ranger']*9+['Base']*10
   self.assertEqual(bab(iconic[:9],rate),7)
   self.assertEqual(bab(iconic[:12],rate),10)
   self.assertGreaterEqual(bab(iconic[:12],rate),8)
   self.assertGreaterEqual(bab(iconic[:15],rate),11)
   self.assertEqual(bab(ordinary[:12],rate),10)
   self.assertGreaterEqual(bab(ordinary[:15],rate),11)
  shadar=['Rogue','Rogue']+['Ranger']*8+['Rogue']*10
  self.assertEqual(bab(shadar[:9],Fraction(3,4)),8)
  self.assertEqual(bab(shadar[:12],Fraction(3,4)),11)
  s=(ROOT/'index.html').read_text()
  required=['Shadar-kai combines its Rogue levels','Weapon Finesse at 9, Improved Critical: Ranged at 12, Improved Precise Shot at 15, and Weapon Focus: Ranged at 18','oldid=728076','oldid=644943','oldid=683999','oldid=673463','Legendary Trick Shot (slot conflict unresolved)','oldid=725538','oldid=652993','Cold Iron: level 22; Titan’s Blood: level 34']
  def check(t):
   for x in required:assert x in t,x
  check(s)
  for x in required:
   with self.assertRaises(AssertionError):check(s.replace(x,''))
