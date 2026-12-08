"""Approved single-point swap, both complete sequences and planning caveats."""
import json,unittest
from pathlib import Path
import check_tree_sources as gate
ROOT=Path(__file__).resolve().parents[1]
class DestinyPlanningTests(unittest.TestCase):
 def test_exact_only_technician_swap(self):
  receipt=json.loads((ROOT/'evidence/destiny-planning-2026-11-29.json').read_text())
  prior=receipt['prior_destiny_purchases'];current=json.loads((ROOT/'tools/fixtures/tree-source-review/destiny-purchases.json').read_text())
  expected=json.loads(json.dumps(prior));expected['baseline']['29']=['z-technician' if k=='z-stealth' else k for k in expected['baseline']['29']]
  expected['baseline']['25']=['f-jack' if k=='f-music' else k for k in expected['baseline']['25']]
  expected['extension']['82']=['f-music'];expected['extension']['83']=['f-music']
  self.assertEqual(current,expected)
  for alternative in (False,True):
   result=gate.simulate_destinies(current,gate.references(),alternative)
   for level,spent,bank,counts in result:
    if level>=29:
     self.assertEqual(counts.get('z-stealth',0),int(alternative));self.assertEqual(counts.get('z-technician',0),int(not alternative))
   self.assertEqual(result[-1][3]['f-jack'],3);self.assertEqual(result[-1][3]['f-music'],2)
   self.assertEqual(result[-1][1],{'Shiradi':35,'Fatesinger':28,'Shadowdancer':28})
 def test_current_notes_and_timing(self):
  s=(ROOT/'index.html').read_text();active=s[:s.index('id="reaper-10"')]
  for text in ('Technician 1 is the default at level 29','no damage change','not a universal winner','Holy Strike supplies Ghost Touch at 22; Vision overlaps it at 23','Pierce Deception is purchased at 24','+5% <em>Doubleshot</em>','separately selected feat at 30','Fey Sight 3’s blindness immunity as nonfunctional','bought at 36','future optimization note, not a change to the exact gear recipe','Darkest Luck upgrades our permanent Evasion at 35','Temporary effects such as Walker’s Guidance do not qualify','normal Evasion armor rules still apply','Jack 2 gives +2 all skills','Music 1–2 at 82–83 for +6 Universal Spell Power','RP-scaled Pluck and Stay Loud are unaffected'):
   self.assertIn(text,active)
  self.assertNotIn('traps find themselves from level 23',active)
  self.assertIn('This build keeps Stealthy 3',active)
 def test_versioned_maps_and_timeout_only(self):
  m=json.loads((ROOT/'evidence/tree-image-sources.json').read_text());gate.check_capture_inventory(m)
  for tree in ('shiradi','shadowdancer','fatesinger'):self.assertIn('img/11-29-26.4-'+tree+'-tree.png',m)
  r=json.loads((ROOT/'evidence/destiny-planning-2026-11-29.json').read_text())
  from reader_preservation import predecessor as before_reader
  self.assertEqual(before_reader((ROOT/'.github/workflows/guide-checks.yml').read_bytes(), '.github/workflows/guide-checks.yml').decode(),r['prior_workflow'].replace('timeout-minutes: 15','timeout-minutes: 25'))
