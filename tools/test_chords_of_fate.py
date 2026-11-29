"""Source-relay and selected-scope regression checks, not mechanics certification."""
import json,re,unittest
from pathlib import Path
from hashlib import sha256
from sonata_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
def validate(html,data):
 html=predecessor_html(html)
 block=re.search(r'<div id="chords-of-fate">.*?</div>',html,re.S)
 assert block and block.group()+'\n'==data['paragraph_html']
 assert html.index('id="fatesinger-14"')<block.start()<html.index('id="third-tree-fatesinger-or-legendary-dreadnought-build-decision"')
 for phrase in ('30 seconds','cap at three','5-second cooldown','2 seconds with no save','15-second cooldown','consumes all Chords','highest ability modifier + Stunning bonuses','1 second per Chord','restores 10 SP','Pluck is designated an Epic Strike','unselected tier-4 investment','does not specify a Sonic-damage component for ranged Arrow'):
  assert phrase in block.group(),phrase
 return True
class ChordsOfFate(unittest.TestCase):
 def test_actual_explanation_and_relay(self):
  d=json.loads((ROOT/'evidence/chords-of-fate-2026-11-28.json').read_text())
  self.assertTrue(validate((ROOT/'index.html').read_text(),d))
  self.assertEqual(d['observed_at'],'2026-11-28T18:50:00Z')
  self.assertEqual(d['source'],'https://ddowiki.com/page/Fatesinger')
  self.assertIn('relayed',d['provenance'])
 def test_conditions_cannot_be_lost(self):
  d=json.loads((ROOT/'evidence/chords-of-fate-2026-11-28.json').read_text());s=(ROOT/'index.html').read_text()
  for old,new in [('Both stuns require a stunnable target','Both stuns bypass immunity'),('This does not establish an independent timer for Arrow','Arrow has an independent timer'),('30 seconds','60 seconds'),('cap at three','cap at five'),('consumes all Chords','consumes one Chord'),('unselected tier-4 investment','selected investment'),('restores 10 SP','restores 30 SP'),('Pluck is designated an Epic Strike','independent cooldowns')]:
   with self.subTest(old=old),self.assertRaises(AssertionError):validate(s.replace(old,new),d)
 def test_allocation_and_published_snapshot_are_literal(self):
  d=json.loads((ROOT/'evidence/chords-of-fate-2026-11-28.json').read_text())
  for path,key in [('tools/fixtures/hybrid-build/selection.json','allocation_sha256'),('versions/11-28-26.3.html','prior_snapshot_sha256')]:
   self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(),d[key])

class ChordsPrecision(unittest.TestCase):
 def test_current_reconciliation_and_immunity(self):
  d=json.loads((ROOT/'evidence/chords-precision-2026-11-28.json').read_text());s=(ROOT/'index.html').read_text()
  self.assertEqual(d['observed_at'],'2026-11-28T19:30:00Z')
  for change in d['edits']:self.assertEqual(predecessor_html(s).count(change['after']),1)
  for phrase in ('Both stuns require a stunnable target','no-save does not bypass stun immunity','https://ddowiki.com/page/Stunned'):
   self.assertIn(phrase,s)
  self.assertEqual(sha256((ROOT/'versions/11-28-26.4.html').read_bytes()).hexdigest(),d['published_snapshot_sha256'])
