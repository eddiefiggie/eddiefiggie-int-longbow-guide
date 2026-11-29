"""Concrete build choices, linked explanations and immutable purchase recipes."""
from pathlib import Path
from hashlib import sha256
import json,re,unittest
ROOT=Path(__file__).resolve().parents[1]
def validate(s):
 assert s.index('id="the-build-in-one-page"')<s.index('<p class="cover">')<s.index('id="class-split"')
 assert '<h2 id="the-build-in-one-page">How to Build INTiana</h2>' in s
 for phrase in ('INT 18, DEX 14 and aim for CON 16','16 + 6 + 10 = 32','leaving four flexible points','Racial adjustments come after point buy','every level-up into INT','Its R10 viability comes from player experience','PDF</a> is the endgame reference'):
  assert phrase in s,phrase
 t=re.search(r'id="favored-enemy-picks".*?</table>',s,re.S)[0]
 for row in ('<td>1</td><td>Elf</td><td>Elf</td>','<td>5</td><td>Undead</td><td>Lawful Outsider</td>','<td>10</td><td>Not reached on Ranger 9 routes</td><td>Construct</td>','<td>15</td><td>Not reached on Ranger 9 routes</td><td>Chaotic Outsider</td>'):
  assert row in t,row
 assert 'href="#ranger-favored-enemy-choices"' in t
 for phrase in ('Avoid spending Ranger choices on those same types','Scourge finishes Ranger 19','different matching types stack','a flat +2 ranged weapon damage','plus +1 save versus spells and another +1 per Favored Enemy feat','not a measured ranking of encounter frequency'):
  assert phrase in s,phrase
 for stale in ('whatever is left','these exact recipes have not been verified in game','The exact kit has not been verified in game'):
  assert stale not in s,stale
 assert not re.search(r'\btrips?\b',re.sub('<[^>]*>','',s),re.I)
 assert '45 lives played, 90 past-life rewards' in s
 assert 'Healing Amplification +63 procurement remains conditional' in s
 assert 'reroll destroys upgrades' in s
 return True
class ReaderRecipe(unittest.TestCase):
 def test_current_and_mutations(self):
  s=(ROOT/'index.html').read_text();self.assertTrue(validate(s))
  for a,b in [('CON 16','CON 17'),('leaving four flexible points','leaving eight flexible points'),('<td>Undead</td><td>Lawful Outsider</td>','<td>Evil Outsider</td><td>Undead</td>'),('a flat +2 ranged weapon damage','+2 ranged weapon damage per Favored Enemy'),('another +1 per Favored Enemy feat','another +2 per Favored Enemy feat'),('reroll destroys upgrades','reroll preserves upgrades')]:
   with self.subTest(a=a),self.assertRaises(AssertionError):validate(s.replace(a,b))
 def test_purchase_data_history_and_images(self):
  d=json.loads((ROOT/'tools/fixtures/field-guide/protected.json').read_text())
  for path,h in d.items():self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(),h,path)
 def test_required_release_checks_preserve_existing_checks(self):
  s=(ROOT/'.github/workflows/guide-checks.yml').read_text()
  for text in ('timeout-minutes: 25','tools/check_tree_sources.py',"python3 -m unittest discover -s tools -p 'test_*.py' -v",'tools/check_release_stamp.py','tools/check_field_guide.py','tools/requirements-field-guide.txt'):
   self.assertIn(text,s)
