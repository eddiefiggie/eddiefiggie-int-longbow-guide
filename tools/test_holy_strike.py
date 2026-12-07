"""A separately sourced feat eligibility receipt gates the selected interaction."""
import json, unittest, subprocess
from pathlib import Path
import re
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
def validate(html, receipt):
 assert receipt['exact_text']['Prerequisite']=='Level 22', 'Holy Strike eligibility'
 assert receipt['exact_text']['Category']=='Epic Destiny feats', 'feat category'
 assert receipt['displayed_revision']==678926
 assert 'Not accessed' in receipt['historical_view_access']
 assert 'double the Dodge and Fortification bypass' in receipt['interaction_evidence']['Shiradi_Champion']['text']
 table=html[html.index('id="epic-and-legendary-feats"'):]
 table=table[:table.index('</table>')]
 assert '<tr><td>22</td><td>Holy Strike</td>' in table, 'level22 selected feat'
 assert '10% dodge and fortification bypass each' in html
 assert 'Without that coverage, take Pierce Adamantine instead' in html
 assert 'Morphic and Metalline are mutually exclusive' in html
class HolyStrike(unittest.TestCase):
 def test_receipt_selection_and_mutations(self):
  html=(ROOT/'index.html').read_text();r=json.loads((ROOT/'evidence/holy-strike-2026-12-07.json').read_text());validate(html,r)
  for text in ('Level 22','Epic Destiny feats'):
   bad=json.loads(json.dumps(r));key='Prerequisite' if text=='Level 22' else 'Category';bad['exact_text'][key]='unknown'
   with self.assertRaises(AssertionError):validate(html,bad)
  with self.assertRaises(AssertionError):validate(html.replace('<td>Holy Strike</td>','<td>Pierce Adamantine</td>'),r)
 def test_alternative_feat_levels_and_pdf(self):
  html=(ROOT/'index.html').read_text()
  note=re.search(r'<p id="hybrid-conditional-feats">.*?</p>',html)[0]
  def check(text):
   assert 'At level 34, Titan’s Blood gives +10% Legendary HP' in text
   assert 'Epic Spell Power gives +20 to the selected element.' in text
   assert '; Titan’s Blood' not in text
  check(note)
  with self.assertRaises(AssertionError):check(note.replace('At level 34,','At level 22,'))
  from field_guide_data import collect
  rows=dict(collect(ROOT)['epic_feats'])
  self.assertEqual(rows['22'],'Holy Strike')
  self.assertEqual(rows['34'],'Titan’s Blood with Cold Iron coverage; otherwise Pierce Cold Iron')
 def test_pdf_and_preserved_plans(self):
  text=' '.join(p.extract_text() for p in PdfReader(ROOT/'field-guide.pdf').pages)
  for fragment in ('Holy Strike','10% dodge and fortification bypass each','Pierce Adamantine instead'):self.assertIn(fragment,text)
  for path in ('tools/fixtures/dps-enhancements/selection.json','tools/fixtures/tree-source-review/reference.json','tools/fixtures/tree-source-review/destiny-purchases.json','evidence/tree-image-sources.json','enhancement-planner.html'):
   self.assertEqual((ROOT/path).read_bytes(),subprocess.check_output(['git','show','37d49c6b26d90c6250b40f036891a776e75dfa8e:'+path]))
