"""Selected leveling scope and channel arithmetic; not game certification."""
import json,re,subprocess,unittest
from pathlib import Path
from build_leveling_strategy import render,print_sheet
ROOT=Path(__file__).resolve().parents[1]
BASE='0da0dcdf5cae364d7b2b5687960058ef50da8739'
class LevelingStrategy(unittest.TestCase):
 def test_generated_entry_and_print_are_fresh(self):
  s=(ROOT/'index.html').read_text();self.assertEqual(render(s),s)
  self.assertEqual(print_sheet(s),(ROOT/'leveling-gear-print.html').read_text())
  self.assertIn('href="leveling-gear-print.html"',s)
 def test_incumbent_identities_and_endgame_unchanged(self):
  s=(ROOT/'index.html').read_text();old=subprocess.check_output(['git','show',BASE+':index.html'],cwd=ROOT).decode()
  for level in ('15-19','20-29'):
   def rows(t):
    t=t.split('id="gear-band-'+level+'"',1)[1].split('</table>',1)[0]
    return re.findall(r'<tr><td>[^<]+</td><td>(.*?)</td>',t)
   self.assertEqual(rows(s),rows(old));self.assertEqual(len(rows(s)),14)
  for marker in ('wisdom-loadout-recipe','wisdom-affix-priority'):
   pattern=r'<!-- '+marker+r':start -->.*?<!-- '+marker+r':end -->'
   self.assertEqual(len(re.findall(pattern,s,re.S)),1)
   self.assertEqual(re.findall(pattern,s,re.S),re.findall(pattern,old,re.S))
  for path in ('tools/fixtures/wisdom-loadout/selection.json','tools/fixtures/hybrid-build/selection.json'):
   self.assertEqual((ROOT/path).read_bytes(),subprocess.check_output(['git','show',BASE+':'+path],cwd=ROOT))
 def test_channel_arithmetic_and_overlap_cautions(self):
  self.assertAlmostEqual(3*3.5*1.11,11.655);self.assertAlmostEqual(6*3.5*1.11,23.31)
  self.assertEqual(6*3.5,21)
  s=(ROOT/'index.html').read_text()
  for text in ('no incremental Doubleshot','no increase while Raven’s Eye is active','Keep Resistance +4','11.655','23.31'):
   self.assertIn(text,s)
  for stale in ('All other sockets stay empty.','only the two rogue-skill augments below','Only the specified rogue-skill augments are selected.'):
   self.assertNotIn(stale,s)
 def test_previous_snapshots_literal(self):
  names=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'versions'],cwd=ROOT).decode().splitlines()
  for name in names:
   self.assertEqual((ROOT/name).read_bytes(),subprocess.check_output(['git','show',BASE+':'+name],cwd=ROOT),name)
