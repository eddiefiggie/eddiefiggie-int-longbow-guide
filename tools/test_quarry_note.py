from metalline_preservation import prior_bytes
"""Quarry damage/control distinction and unchanged purchases/history."""
import hashlib,json,unittest
from pathlib import Path
from quarry_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
class QuarryNoteTests(unittest.TestCase):
 def test_current_damage_and_control_distinction(self):
  s=(ROOT/'index.html').read_text()
  for text in ('id="quarry-damage-without-listen"','+40% damage on a 20-second cooldown','36d6 at level 36, scaling with Ranged Power','Neither damage bonus needs a Listen save','Reflex against Corner’s 12-second immobilization','Will against Banish’s extraplanar banishment','bosses are immune to these control effects','not Listen for crowd control','only rank 3 adds +1 Sneak Attack Die','This build keeps Stealthy 3 for that damage die'):
   self.assertIn(text,s)
 def test_exact_predecessor_and_unchanged_inputs(self):
  s=(ROOT/'index.html').read_text();d=json.loads((ROOT/'tools/fixtures/quarry-note/preservation.json').read_text())
  from current_cleanup_preservation import predecessor_html as before_cleanup
  self.assertEqual(hashlib.sha256(before_cleanup(s).encode()).hexdigest(),d['after_sha256'])
  self.assertEqual(hashlib.sha256(predecessor_html(s).encode()).hexdigest(),d['before_sha256'])
  r=json.loads((ROOT/'evidence/quarry-note-2026-11-29.json').read_text())
  for path,sha in r['unchanged_sha256'].items():self.assertEqual(hashlib.sha256(prior_bytes(path)).hexdigest(),sha,path)
