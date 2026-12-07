from metalline_preservation import prior_bytes, predecessor as before_metalline
"""Narrow .6 cleanup: rejected prose, positive facts, immutable build/history."""
import hashlib,json,re,unittest
from pathlib import Path
from test_current_cleanup import reader_text
from reader_followthrough_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
BANNED=('Empower Healing Spell','Shot on the Run','Feats not taken','Feat pages read 29 October','no feat swap is required','Legendary Demon’s Arc is not selected','Tempest is not active','No Quickblade','Epic Strike Upgrade II','Just a Taste')
REQUIRED=('Ranger spell access','Wisdom gear alone does not establish usable healing','+2 to confirm and +2 critical damage before multipliers','Shooting while moving carries this build’s −4 attack-roll penalty','Distant Diversion 22%','no quiver credited','Same-type bonuses can overlap','Healing Amplification +63','Dreadnought remains an optional comparison')
def validate(s):
 t=reader_text(s)
 for x in BANNED:assert x.casefold() not in t.casefold(),x
 for x in REQUIRED:assert x in t,x
 assert '<a href="#appendix-optimizer">Gear bonus reference</a>' in s
 assert '<a href="#affix-priority">Gear bonus totals</a>' in s
 assert '<h3 id="affix-priority">' not in s
 return True
class ReaderFollowthrough(unittest.TestCase):
 def test_current_prose_and_mutations(self):
  s=(ROOT/'index.html').read_text();self.assertTrue(validate(s))
  for x in BANNED:
   with self.subTest(x=x),self.assertRaises(AssertionError):validate(s.replace('</main>',f'<p>{x}</p></main>'))
  for x in REQUIRED:
   self.assertIn(x,s)
   with self.subTest(x=x),self.assertRaises(AssertionError):validate(s.replace(x,'[removed]'))
 def test_history_sources_and_selections_unchanged(self):
  d=json.loads((ROOT/'evidence/reader-followthrough-2026-11-29.json').read_text())
  for f,h in d['protected_files'].items():self.assertEqual(hashlib.sha256(prior_bytes(f)).hexdigest(),h,f)
  current=(ROOT/'index.html').read_text();before=predecessor_html(current)
  from player_trim_preservation import predecessor_html as before_trim
  s=before_trim(current)
  d=json.loads((ROOT/'tools/fixtures/reader-followthrough/preservation.json').read_text())
  self.assertEqual(hashlib.sha256(before.encode()).hexdigest(),d['before_sha256'])
  self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),d['after_sha256'])
  self.assertTrue(set(re.findall(r'\bid="([^"]+)"',before))<=set(re.findall(r'\bid="([^"]+)"',s)))
