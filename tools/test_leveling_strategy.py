"""Selected leveling scope and channel arithmetic; not game certification."""
import json,re,unittest
from hashlib import sha256
from pathlib import Path
from build_leveling_strategy import render,print_sheet
ROOT=Path(__file__).resolve().parents[1]
BASELINE=ROOT/'tools/fixtures/leveling-strategy/baseline.json'
BASELINE_SHA='92494361093ac45a2ff277b5c4d0b30a6e9e526f7d00222c548a278fe8eb0cbf'
def baseline():
 raw=BASELINE.read_bytes();assert sha256(raw).hexdigest()==BASELINE_SHA
 return json.loads(raw)
class LevelingStrategy(unittest.TestCase):
 def test_generated_entry_and_print_are_fresh(self):
  s=(ROOT/'index.html').read_text();self.assertEqual(render(s),s)
  self.assertEqual(print_sheet(s),(ROOT/'leveling-gear-print.html').read_text())
  self.assertIn('href="leveling-gear-print.html"',s)
 def test_incumbent_identities_and_endgame_unchanged(self):
  s=(ROOT/'index.html').read_text();old=baseline()
  for level in ('15-19','20-29'):
   def rows(t):
    t=t.split('id="gear-band-'+level+'"',1)[1].split('</table>',1)[0]
    return re.findall(r'<tr><td>[^<]+</td><td>(.*?)</td>',t)
   self.assertEqual(rows(s),old['items'][level]);self.assertEqual(len(rows(s)),14)
  for marker in ('wisdom-loadout-recipe','wisdom-affix-priority'):
   pattern=r'<!-- '+marker+r':start -->.*?<!-- '+marker+r':end -->'
   self.assertEqual(len(re.findall(pattern,s,re.S)),1)
   from current_cleanup_preservation import predecessor_html
   prior=predecessor_html(s)
   self.assertEqual(sha256(re.findall(pattern,prior,re.S)[0].encode()).hexdigest(),old['blocks'][marker])
  for path in ('tools/fixtures/wisdom-loadout/selection.json','tools/fixtures/hybrid-build/selection.json'):
   self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(),old['files'][path])
 def test_channel_arithmetic_and_overlap_cautions(self):
  self.assertAlmostEqual(3*3.5*1.11,11.655);self.assertAlmostEqual(6*3.5*1.11,23.31)
  self.assertEqual(6*3.5,21)
  s=(ROOT/'index.html').read_text()
  for text in ('no incremental Doubleshot','no increase while Raven’s Eye is active','Keep Resistance +4','11.655','23.31'):
   self.assertIn(text,s)
  for stale in ('Only two selected socket fills.', 'Every other socket is unfilled.', 'All other sockets stay empty.','only the two rogue-skill augments below','Only the specified rogue-skill augments are selected.'):
   self.assertNotIn(stale,s)
 def test_previous_snapshots_literal(self):
  for name,digest in baseline()['files'].items():
   self.assertEqual(sha256((ROOT/name).read_bytes()).hexdigest(),digest,name)
