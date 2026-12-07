"""Navigation destinations and literal selections survive PDF presentation changes."""
from pathlib import Path
from copy import deepcopy
import json,subprocess,unittest
from pypdf import PdfReader
from pypdf.generic import NameObject,NumberObject,TextStringObject
from check_field_guide import check_navigation,normal
from field_guide_data import collect
from pdf_navigation_preservation import predecessor
ROOT=Path(__file__).resolve().parents[1]
BASE='4b28290d21460e9da48e6b9144762e593bc6d27a'
class PdfNavigation(unittest.TestCase):
 def reader(self):return PdfReader(ROOT/'field-guide.pdf')
 def test_navigation_and_exact_targets(self):self.assertTrue(check_navigation(self.reader()))
 def test_missing_and_wrong_destinations_rejected(self):
  for mutate in ('missing','wrong','label','bookmark'):
   pdf=self.reader()
   if mutate=='bookmark':pdf.trailer['/Root']['/Outlines']['/First'][NameObject('/Title')]=TextStringObject('Wrong')
   else:
    page=pdf.pages[1];links=[a for a in page['/Annots'] if a.get_object().get('/Dest') is not None]
    if mutate=='missing':page['/Annots'].remove(links[0])
    elif mutate=='wrong':links[0].get_object()['/Dest'][0]=pdf.pages[3].indirect_reference
    else:links[0].get_object()[NameObject('/Contents')]=TextStringObject('Wrong')
   with self.subTest(mutation=mutate),self.assertRaises(AssertionError):check_navigation(pdf)
 def test_facts_unchanged_from_approved_scourge_release(self):
  old=json.loads(subprocess.check_output(['git','show',BASE+':field-guide-manifest.json']))
  facts=collect(ROOT)
  prior=json.loads(subprocess.check_output(['git','show','f0ccb52d9b5751b6cacca8f6385d402177787025:field-guide-manifest.json']))
  # Explicit current allocation delta; all other canonical facts remain frozen.
  for row in old['trees']['Harper']:
   if row['id']=='h-va2':row['selected']-=1;row['cost']-=1
  old['trees']['AA'].append({'id':'a-metalline','name':'Metalline Arrows','tier':'Core','selected':1,'max_ranks':1,'cost':1})
  for row in old['epic_feats']:
   if row[0]=='22':row[1]='Holy Strike'
   if row[0]=='34':row[1]='Titan’s Blood with Cold Iron coverage; otherwise Pierce Cold Iron'
  for k,v in facts.items():
   if k not in ('build','sources'):self.assertEqual(v,old[k],k)
  for path,value in facts['sources'].items():
   if path not in ('index.html','tools/fixtures/dps-enhancements/selection.json','tools/fixtures/tree-source-review/reference.json'):self.assertEqual(value,old['sources'][path],path)
 def test_online_guide_exact_reviewed_ux_diff(self):
  for path in ('index.html','heroic-crafting-print.html'):
   raw=(ROOT/path).read_bytes()
   self.assertEqual(predecessor(raw,path),subprocess.check_output(['git','show',BASE+':'+path]))
   with self.assertRaises(AssertionError):predecessor(raw+b'\n',path)
 def test_explicit_labels_and_unchanged_type_size(self):
  pdf=self.reader();text=normal(' '.join(p.extract_text() for p in pdf.pages))
  for label in ('TRAIN — heroic feat','TRAIN — epic / destiny / legendary','AUTO — granted, no feat slot spent','AUGMENT SLOTS / FILLS','CRAFTED CHOICES','No craft selected'):
   self.assertIn(label,text)
  self.assertEqual(text.count('CRAFT:'),8)
  # Each tree retains separate Rank and AP/DP columns; no reduction in row font.
  self.assertEqual(normal(pdf.pages[2].extract_text()).count('T Pick Rank'),7)
  source=(ROOT/'tools/build_field_guide.py').read_text()
  self.assertIn("[18,w-72,30,24],9.1)",source)
 def test_reader_navigation_preserves_tables_links_and_all_existing_text(self):
  from html.parser import HTMLParser
  from collections import Counter
  import re
  old=subprocess.check_output(['git','show',BASE+':index.html']).decode()
  from metalline_preservation import predecessor as before_metalline
  new=before_metalline((ROOT/'index.html').read_bytes(),'index.html').decode()
  corrections=json.loads((ROOT/'tools/fixtures/pdf-navigation/reviewed-prose.json').read_text())
  for c in corrections:
   self.assertEqual(old.count(c['before']),1)
   self.assertEqual(new.count(c['after']),1)
   self.assertNotIn(c['before'],new)
   old=old.replace(c['before'],c['after'])
  self.assertEqual(Counter(re.findall(r'<table\b.*?</table>',old,re.S)),Counter(re.findall(r'<table\b.*?</table>',new,re.S)))
  class Read(HTMLParser):
   def __init__(self):super().__init__();self.hidden=0;self.text=[];self.ids=[];self.links=[]
   def handle_starttag(self,t,a):
    a=dict(a)
    if t in ('style','script'):self.hidden+=1
    if a.get('id'):self.ids.append(a['id'])
    if a.get('href'):self.links.append(a['href'])
   def handle_endtag(self,t):
    if t in ('style','script'):self.hidden-=1
   def handle_data(self,d):
    d=' '.join(d.split()).replace('11-30-26.1','11-29-26.14').replace('30 November 2026','29 November 2026')
    if d and not self.hidden:self.text.append(d)
  before=Read();before.feed(old);after=Read();after.feed(new)
  self.assertFalse(Counter(before.text)-Counter(after.text),'Lost reader text')
  self.assertFalse(Counter(before.links)-Counter(after.links),'Lost source/navigation link')
  self.assertEqual(set(before.ids),set(after.ids))
  self.assertEqual(len(after.ids),len(set(after.ids)))
  self.assertLess(new.index('class="quick-jumps"'),new.index('class="cover"'))
  self.assertLess(new.index('<h2 id="levelling-roadmap"'),new.index('<h2 id="class-split"'))

 def test_route_and_relative_link_regressions_rejected(self):
  def validate(s):
   corrections=json.loads((ROOT/'tools/fixtures/pdf-navigation/reviewed-prose.json').read_text())
   for c in corrections:
    assert s.count(c['after'])==1, 'Missing reviewed route/link correction'
    assert c['before'] not in s, 'Stale route/link wording'
   assert 'Start with your <a href="#gear-milestones">level milestone</a>' not in s
  route=collect(ROOT)['skills']['routes']['scourge']
  self.assertEqual(next(i for i in range(1,len(route)+1) if route[:i].count('Ranger')==6),7)
  s=(ROOT/'index.html').read_text();validate(s)
  mutations=[('Scourge starts Ranger 1 / Rogue 2 / Ranger 3–20','Scourge starts Rogue 1 / Ranger 2–20'),('reaches Ranger 6 at character level 7','reaches Ranger 6 at character level 8'),('href="#aasimar-scourge-feats">Scourge feats</a> and','href="#heroic-feats">Scourge feats</a> and'),('href="#action-points-by-level">AP purchase notes','href="#enhancements-80-ap">AP purchase notes'),('href="#past-76-priority-order-for-tomes-machrotechnic-and-epic-past-lives">Past 76 purchase order','href="#destiny-points-by-level">Past 76 purchase order')]
  for a,b in mutations:
   self.assertIn(a,s)
   with self.subTest(before=a),self.assertRaises(AssertionError):validate(s.replace(a,b,1))
