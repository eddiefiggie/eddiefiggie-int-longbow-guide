from metalline_preservation import prior_bytes
"""Current reader path, unchanged selections and exact preserved release history."""
import hashlib,json,re,unittest
from html.parser import HTMLParser
from pathlib import Path
from current_cleanup_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
class Text(HTMLParser):
 def __init__(self,s):
  super().__init__();self.parts=[];self.skip=0;self.feed(s)
 def handle_starttag(self,tag,attrs):
  if tag in ('script','style'):self.skip+=1
 def handle_endtag(self,tag):
  if tag in ('script','style'):self.skip-=1
 def handle_data(self,s):
  if not self.skip:self.parts.append(s)
def reader_text(s):return ' '.join(' '.join(Text(s).parts).split())
BANNED=('Quicken','Arrow of Discord','Increased Empathy','Favored Hunter is no longer','Vistani splash','What the audit changed','earlier passive Doubleshot 128','39-point challenger','former level-20 kit','dataset','solver','transferred model','source packet was unavailable','report was not replayed','independent reviewer','implementation received','supplied report','repeating crossbows','direct recheck unavailable','rechecks remain unavailable','structural checks','source receipts','selected model','13-item model','this model does not prove')
def validate(s):
 t=reader_text(s)
 for phrase in BANNED:assert phrase.casefold() not in t.casefold(),phrase
 row=re.search(r'<tr><td>35</td>.*?</tr>',s,re.S).group()
 assert '+3% dodge bypass' in row and '+3% dodge</td>' not in row
 for phrase in ('only rank 3 adds +1 Sneak Attack Die','Neither damage bonus needs a Listen save','only against a stunnable target','shared Epic Strike cooldown','41 HW / 12 DWS / 16 Harper / 11 AA','Technician 1 is the default at level 29','Jack 2 gives +2 all skills','Healing Amplification +63','one negative level on a Lawful wearer'):
  assert phrase in s,phrase
 return True
class CurrentCleanup(unittest.TestCase):
 def test_current_reader_contract(self):self.assertTrue(validate((ROOT/'index.html').read_text()))
 def test_rejected_advice_and_mechanics_mutations_fail(self):
  s=(ROOT/'index.html').read_text()
  for phrase in BANNED:
   with self.subTest(phrase=phrase),self.assertRaises(AssertionError):validate(s.replace('</main>',f'<p>{phrase}</p></main>'))
  for a,b in [('+3% dodge bypass</td>','+3% dodge</td>'),('only rank 3 adds +1 Sneak Attack Die','rank 1 adds +1 Sneak Attack Die'),('only against a stunnable target','against any target')]:
   self.assertIn(a,s)
   with self.subTest(a=a),self.assertRaises(AssertionError):validate(s.replace(a,b))
 def test_selected_records_generated_tables_and_history_unchanged(self):
  d=json.loads((ROOT/'evidence/current-cleanup-2026-11-29.json').read_text());current=(ROOT/'index.html').read_text()
  from reader_followthrough_preservation import predecessor_html as before_followthrough
  s=before_followthrough(current)
  for path,digest in d['protected_files'].items():self.assertEqual(hashlib.sha256(prior_bytes(path)).hexdigest(),digest,path)
  for block,digest in d['generated_blocks'].items():
   raw=re.search(r'<!-- '+re.escape(block)+r':start -->.*?<!-- '+re.escape(block)+r':end -->',s,re.S).group()
   self.assertEqual(hashlib.sha256(raw.encode()).hexdigest(),digest,block)
  before=predecessor_html(current);fixture=json.loads((ROOT/'tools/fixtures/current-cleanup/preservation.json').read_text())
  self.assertEqual(hashlib.sha256(before.encode()).hexdigest(),fixture['before_sha256'])
  self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),fixture['after_sha256'])
  self.assertTrue(set(re.findall(r'\bid="([^"]+)"',before))<=set(re.findall(r'\bid="([^"]+)"',s)))
