"""Regressions for the capped-BAB projection and explicit activation limits."""
import unittest,json
from pathlib import Path
from doubleshot_accounting import projections,render
ROOT=Path(__file__).resolve().parents[1]
class DoubleshotAccounting(unittest.TestCase):
 def test_arithmetic_and_uncredited_effect(self):
  self.assertEqual(projections(),[110.5,120.5,129.5,131.5,166.5])
  d=json.loads((ROOT/'evidence/doubleshot-accounting-2026-11-29.json').read_text())
  self.assertEqual(d['uncredited_dark_imbuement'],2)
  self.assertEqual(d['reaper_memento'],dict(bonus=30,duration_seconds=30,cooldown_seconds=40,charge_cost_per_activation=1,reaper_only=True))
 def test_shared_current_outputs(self):
  for name in ['index.html','endgame-stacking-audit.html']:
   s=(ROOT/name).read_text();self.assertIn(render(),s)
   self.assertNotIn('whole-build stacking remains unverified',s)
   self.assertNotIn('Whole-character Doubleshot, weapon damage, imbue scaling and target DPS remain unverified',s)
 def test_source_receipts_and_preserved_choices(self):
  d=json.loads((ROOT/'evidence/doubleshot-accounting-2026-11-29.json').read_text())
  for k,v in {'Base_Attack_Bonus':728076,'Manyshot':721096,'Sentient_Weapon/Filigrees':719306,'Shadowdancer':720964,'Reaper_enhancements':719523}.items():self.assertEqual(d['receipts'][k],v)
  self.assertIn('Coordinating root',d['observer'])
  self.assertIn('Reapers</a> and', (ROOT/'index.html').read_text())

 def test_exact_predecessor_and_mutations(self):
  from doubleshot_preservation import predecessor
  from hashlib import sha256
  d=json.loads((ROOT/'tools/fixtures/doubleshot-accounting/preservation.json').read_text())
  for path,row in d['files'].items():
   raw=(ROOT/path).read_bytes()
   self.assertEqual(sha256(predecessor(raw,path)).hexdigest(),row['before_sha256'])
   with self.assertRaises(AssertionError):predecessor(raw+b'\n',path)

 def test_current_precision_and_historical_access_limit(self):
  for path in ['index.html','endgame-stacking-audit.html']:
   text=(ROOT/path).read_text()
   self.assertIn('costs one Reaper charge per activation',text)
   self.assertNotIn('one charge',text)
   self.assertNotIn('at25',text)
   self.assertNotIn('Current direct DDO Wiki access was blocked',text)
  self.assertIn('During the Nov 28 transfer, direct Wiki access was unavailable; the Nov 29 Doubleshot sources below were checked directly.',(ROOT/'endgame-stacking-audit.html').read_text())
  r=json.loads((ROOT/'evidence/doubleshot-accounting-2026-11-29.json').read_text())['receipts']
  for k in ['Base_Attack_Bonus','Doubleshot_(epic_past_life_feat)','Reaper_race','Devil_race']:self.assertIn(k,r)
