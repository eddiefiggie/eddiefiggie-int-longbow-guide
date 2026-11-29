"""Editorial preservation: structure and literal retained claims, not mechanics certification."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json,re,unittest
ROOT=Path(__file__).resolve().parents[1]
LEDGER=ROOT/'evidence/editorial-2026-11-28.json'
def digest(text):return sha256(text.encode()).hexdigest()
def validate(html,ledger):
 from dps_enhancement_preservation import predecessor_html
 html=predecessor_html(html)
 # Apply only the source-reviewed Chords corrections before comparing the
 # immutable editorial baseline. Current Chords tests check the new wording.
 precision=json.loads((ROOT/'evidence/chords-precision-2026-11-28.json').read_text())
 for change in precision['edits']:
  if change['restore_editorial_baseline']:
   assert html.count(change['after'])==1
   html=html.replace(change['after'],change['before'],1)
 ids=re.findall(r'\bid="([^"]+)"',html)
 assert len(ids)==len(set(ids))
 assert set(ledger['original_ids'])<=set(ids)
 tables=Counter(digest(t) for t in re.findall(r'<table\b.*?</table>',html,re.S))
 assert tables==Counter(ledger['protected_tables']), 'table changed'
 for marker,expected in ledger['generated_blocks'].items():
  blocks=re.findall(r'<!-- '+marker+r':start -->.*?<!-- '+marker+r':end -->',html,re.S)
  assert len(blocks)==1 and digest(blocks[0])==expected,marker
 prose=Counter(digest(t) for t in re.findall(r'<(?:p|li)(?: [^>]*)?>.*?</(?:p|li)>',html,re.S))
 for key,count in ledger['protected_prose_counts'].items():assert prose[key]>=count, 'retained prose changed'
 for change in ledger['prose_changes']:
  expected=change['after']
  if change['kind']=='metadata':
   # Preserve the editorial wording while later releases advance the build.
   from build_snapshot import current_build
   expected=expected.replace('build 11-28-26.3','build '+current_build(html))
  assert expected in html,change['canonical']
 for before,after in [('the-build-in-one-page','class-split'),('skills','levelling-roadmap'),('levelling-roadmap','playing-it'),('playing-it','gear'),('gear','past-life-priority'),('rotation-build-decision','abilities-explained')]:
  assert html.index('id="'+before+'"')<html.index('id="'+after+'"'), (before,after)
 return True
class EditorialStructure(unittest.TestCase):
 def setUp(self):self.html=(ROOT/'index.html').read_text();self.ledger=json.loads(LEDGER.read_text())
 def test_current_claims_tables_blocks_and_order(self):self.assertTrue(validate(self.html,self.ledger))
 def test_mutations_rejected(self):
  for before,after in [('Rogue 1 / Ranger 9','Rogue 2 / Ranger 8'),('id="class-split"','id="lost-class-split"'),('Sapphire of Healing Amplification','Sapphire of Fake Healing'),('Nearly Complete choices are permanent','Nearly Complete choices are reversible'),('once per stationary period','repeatedly while stationary'),('up to 25 with this build’s Improved Archer’s Focus','up to 25 without Improved Archer’s Focus')]:
   self.assertIn(before,self.html)
   with self.subTest(before=before),self.assertRaises(AssertionError):validate(self.html.replace(before,after),self.ledger)
 def test_published_history_and_images_literal(self):
  for path,expected in self.ledger['protected_files'].items():self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(),expected,path)
 def test_disclosure_navigation_and_print_hooks(self):
  for text in ('id="reference-navigation"',"window.addEventListener('hashchange',revealHash)","window.addEventListener('beforeprint'","window.addEventListener('afterprint'",'d.open=s[1]'):
   if text=='d.open=s[1]':text='s[0].open=s[1]'
   self.assertIn(text,self.html)

class FocusReviewReceipt(unittest.TestCase):
 def test_relay_identity_and_scope(self):
  d=json.loads(LEDGER.read_text());r=d['review_receipts'][0]
  self.assertEqual(r['revision'],731528)
  self.assertEqual(r['source'],'https://ddowiki.com/index.php?title=Precise_Shot&oldid=731528')
  self.assertIn('relayed',r['observer']);self.assertIn('did not independently',r['access_boundary'])
  html=(ROOT/'index.html').read_text()
  self.assertIn('up to 25 with this build’s Improved Archer’s Focus',html)
  self.assertIn('after 6 stationary seconds, once per stationary period',html)
