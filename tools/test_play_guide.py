from metalline_preservation import prior_bytes, predecessor as before_metalline
"""Current tactical copy plus exact unchanged build/reference contracts."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,re,unittest
from play13_preservation import predecessor
ROOT=Path(__file__).resolve().parents[1]
def validate(s,d):
 ids=re.findall(r'\bid="([^"]+)"',s)
 assert len(ids)==len(set(ids)) and set(d['old_ids'])<=set(ids),'anchors'
 assert set(d['source_links'])<=set(re.findall(r'href="(https:[^"]+)"',s)),'source links'
 tables=Counter(sha256(x.encode()).hexdigest() for x in re.findall(r'<table\b.*?</table>',before_metalline(s.encode(),'index.html').decode(),re.S))
 for key,count in Counter(d['protected_tables']).items():assert tables[key]>=count,'canonical table changed'
 for anchor in ('critical-profile','doubleshot-at-cap','synergy-audit'):
  assert re.search(r'<details class="reference-detail"><summary>[^<]+</summary>\s*(?:<!--[^>]*-->\s*)?<h[23] id="'+anchor+r'"',s),anchor
 play=s[s.index('<h2 id="playing-it"'):s.index('<h2 id="gear"')]
 for text in ('How to Play','tactical recommendations','share the Epic Strike cooldown','does not remove sneak immunity','Only one elemental imbue is active','separate on-hit damage, not Spell Power','once its three pieces are equipped','ordinary Neutral to Stay Loud’s second','in-combat self-healing retains 4%','retain 64%','Pierce Deception is bought at 24, not 23','slot conflict unresolved','not every hazard','starts at ML4, not 1'):
  assert text in play,text
 for text in ('The rotation','On R4 and up it is not','safe by design','then Discord','Arrow of Discord'):
  assert text not in play,text
 for anchor in ('skull-table','abilities-explained','rotation-build-decision','skills','action-points-by-level','destiny-points-by-level'):
  assert 'href="#'+anchor+'"' in play,anchor
 return True
class PlayGuide(unittest.TestCase):
 def setUp(self):self.s=(ROOT/'index.html').read_text();self.d=json.loads((ROOT/'evidence/play-guide-2026-11-29.json').read_text())
 def test_current_tactics_and_canonical_tables(self):self.assertTrue(validate(self.s,self.d))
 def test_missing_conditions_build_changes_and_links_fail(self):
  for a,b in [('share the Epic Strike cooldown','independent cooldowns'),('does not remove sneak immunity','removes immunity'),('once its three pieces are equipped','always'),('slot conflict unresolved','confirmed legal'),('starts at ML4, not 1','starts at ML1'),('id="play-trapping"','id="skills"')]:
   self.assertIn(a,self.s)
   with self.subTest(a=a),self.assertRaises(AssertionError):validate(self.s.replace(a,b),self.d)
  table=re.findall(r'<table\b.*?</table>',self.s,re.S)[1]
  with self.assertRaises(AssertionError):validate(self.s.replace(table,table.replace('Elf','Wrong choice',1)),self.d)
 def test_selections_evidence_and_history_unchanged(self):
  for path,h in self.d['protected_inputs'].items():self.assertEqual(sha256(prior_bytes(path)).hexdigest(),h,path)
 def test_exact_outer_restoration(self):
  d=json.loads((ROOT/'tools/fixtures/play13/preservation.json').read_text())
  for p,v in d['files'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha256(predecessor(raw,p)).hexdigest(),v['before_sha256'])
   with self.assertRaises(AssertionError):predecessor(raw+b'\n',p)
 def test_lazy_image_space_matches_actual_assets(self):
  from PIL import Image
  paths=re.findall(r'<img[^>]+src="([^"]+)"',self.s)
  self.assertEqual(len(paths),8)
  for src in paths:
   with Image.open(ROOT/src) as im:w,h=im.size
   rule='img[src$="'+src+'"]{aspect-ratio:'+str(w)+' / '+str(h)+'}'
   self.assertIn(rule,self.s,src)
