from metalline_preservation import prior_bytes
"""Current editorial contracts plus immutable purchases and complete moved catalog."""
import hashlib,json,re,unittest
from pathlib import Path
from hybrid_loadout import acquisition_page,render_acquisition
from wisdom_loadout import load
from player_trim_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
sha=lambda s:hashlib.sha256(s).hexdigest()
def validate_current(s,reference):
 for phrase in ('endgame-acquisition.html','Ability reference: effects, cooldowns and use','Troubleshooting: champions, Reapers and other dangers','Dimension Door returns to the quest entrance, once per rest with a ten-minute cooldown','heavy-armored ally effectively receives only its trap-save bonus','Precision supplies 25% fortification bypass','Tier A triples at lives 1–18, seven one-off class lives at 19–25, then Tier B triples at 26–37.'):
  assert phrase in s,phrase
 assert s.count('Ability reference:')==1
 assert 'I already have Evasion, so what is this for?' not in s
 assert render_acquisition(load()) in reference,'Incomplete relocated acquisition catalog'
 assert 'index.html#wisdom-loadout-selection' in reference
 return True
class PlayerTrim(unittest.TestCase):
 def test_live_copy_and_reference_mutations(self):
  s=(ROOT/'index.html').read_text();ref=(ROOT/'endgame-acquisition.html').read_text()
  self.assertTrue(validate_current(s,ref));self.assertEqual(ref,acquisition_page(load()))
  for before in ('endgame-acquisition.html','heavy-armored ally effectively receives only its trap-save bonus','Precision supplies 25% fortification bypass','Tier A triples at lives 1–18, seven one-off class lives at 19–25, then Tier B triples at 26–37.'):
   with self.subTest(before=before),self.assertRaises(AssertionError):validate_current(s.replace(before,''),ref)
  with self.assertRaises(AssertionError):validate_current(s,ref.replace('Healing Amplification +63',''))
 def test_all_selected_tables_images_history_and_evidence_unchanged(self):
  d=json.loads((ROOT/'evidence/player-trim-2026-11-29.json').read_text());current=(ROOT/'index.html').read_text()
  from skill_sync_preservation import predecessor_html as before_skills
  s=before_skills(current)
  from reader_preservation import predecessor
  for path,digest in d['protected_files'].items():self.assertEqual(sha(predecessor(prior_bytes(path),path)),digest,path)
  for block,digest in d['generated_blocks'].items():
   m=re.search(r'<!-- '+re.escape(block)+r':start -->.*?<!-- '+re.escape(block)+r':end -->',s,re.S)
   self.assertIsNotNone(m,block);self.assertEqual(sha(m[0].encode()),digest,block)
  old=predecessor_html(current)
  # Every prior table stays literal after reversing only the authorized
  # journey milestone wording; route choices are independently checked.
  combined=s+(ROOT/'endgame-acquisition.html').read_text()
  corrections=json.loads((ROOT/'tools/fixtures/player-trim/journey-corrections.json').read_text())
  for change in corrections['edits']:
   self.assertIn(change['after'],combined)
   combined=combined.replace(change['after'],change['before'])
  for row in re.findall(r'<table\b.*?</table>',old,re.S):self.assertIn(row,combined)
  self.assertTrue(set(d['old_ids'])<=set(re.findall(r'\bid="([^"]+)"',s)))
  self.assertTrue(set(d['old_links'])<=set(re.findall(r'href="([^"]+)"',combined)))
 def test_exact_editorial_reversal(self):
  s=(ROOT/'index.html').read_text();d=json.loads((ROOT/'tools/fixtures/player-trim/preservation.json').read_text())
  from skill_sync_preservation import predecessor_html as before_skills
  self.assertEqual(sha(before_skills(s).encode()),d['after_sha256']);self.assertEqual(sha(predecessor_html(s).encode()),d['before_sha256'])
