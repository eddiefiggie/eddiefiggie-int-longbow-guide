from metalline_preservation import prior_bytes
"""Scourge PDF rows must match actual selections, levels, tiers and hosts."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,re,unittest,subprocess
from pypdf import PdfReader
from field_guide_data import collect
from check_field_guide import normal,check_selected_rows
from field14_preservation import predecessor
ROOT=Path(__file__).resolve().parents[1]
class ScourgeFieldGuide(unittest.TestCase):
 def setUp(self):
  self.f=collect(ROOT)
  self.pdf=PdfReader(ROOT/'field-guide.pdf')
  self.text=normal(' '.join(p.extract_text() or '' for p in self.pdf.pages))
 def test_actual_scourge_rows_and_budget(self):
  self.assertEqual(self.f['ap_path'],'scourge_dps')
  self.assertEqual([(r[0],r[1]) for r in self.f['heroic_feats']][-3:],[('12','Weapon Finesse'),('15','Weapon Focus: Ranged'),('18','Power Critical')])
  self.assertEqual(Counter(self.f['skills']['routes']['scourge']),{'Ranger':19,'Rogue':1})
  self.assertEqual({t:sum(n['cost'] for n in ns) for t,ns in self.f['trees'].items()},{'HW':41,'DWS':12,'Harper':14,'AA':13,'Shiradi':35,'Shadowdancer':27,'Fatesinger':14})
  self.assertTrue(check_selected_rows(self.text,self.f))
 def test_skill_timing_comes_from_actual_scourge_schedule(self):
  from skill_sync import schedule,validate
  rows=schedule(self.f['skills']['routes']['scourge'],selection=self.f['skills'])
  self.assertTrue(validate(rows,self.f['skills']['routes']['scourge'],selection=self.f['skills']))
  self.assertEqual(self.f['scourge_skill_milestones'],{'Open Lock/Tumble':11,'Jump':13,'Listen':16})
  self.assertEqual((rows[11]['ranks']['Jump'],rows[11]['ranks']['Listen']),(7,4))
  self.assertEqual(rows[12]['ranks']['Jump'],10)
  self.assertEqual(rows[15]['ranks']['Listen'],13)
  # Pin the PDF-derived milestones to the visible canonical training table too.
  html=(ROOT/'index.html').read_text();table=html.split('id="skill-schedule-scourge"',1)[1].split('</table>',1)[0]
  parsed={}
  for row in re.findall(r'<tr>(.*?)</tr>',table,re.S):
   cells=re.findall(r'<td>(.*?)</td>',row,re.S)
   if cells:parsed[int(cells[0])]=cells
  for lv in (11,12,13,16):
   r=rows[lv-1]['ranks'];self.assertEqual(parsed[lv][7],str(int(r['Jump']))+' / '+str(int(r['Listen'])))
  self.assertIn('These are finished ranks: follow the online purchase order',self.text)
  for anchor in ('#action-points-by-level','#destiny-points-by-level'):
   links=[a.get_object().get('/A',{}).get('/URI','') for a in self.pdf.pages[2].get('/Annots',[])]
   self.assertTrue(any(u.endswith(anchor) for u in links))
 def test_wrong_level_rank_cost_tier_and_host_rejected(self):
  mutations=[('Jump 10 at 13 and Listen 13 at 16','Jump 10 at 12 and Listen 13 at 12'),('Horizon Walker · 41 AP','Horizon Walker · 40 AP'),('12 Weapon Finesse','12 Improved Precise Shot'),('2 Protection from Evil and Good 1/3 1','2 Protection from Evil and Good 1/1 1'),('3 Strategic Combat II 1/1 2','C Strategic Combat II 1/1 2'),('1 Stealthy 3/3 3','1 Stealthy 3/3 2'),('Orange: Ruby of Acid (10d6) [36]','Orange: Ruby of Shock (10d6) [36]')]
  for old,new in mutations:
   self.assertIn(old,self.text)
   with self.subTest(old=old),self.assertRaises(AssertionError):check_selected_rows(self.text.replace(old,new,1),self.f)
 def test_conditions_grants_and_no_other_route(self):
  for s in ('Scourge adds +2 WIS after point buy','cost 32 points; leave the other four flexible','12 Improved Precise Shot (Ranger 11)','1 Favored Enemy: Undead (Scourge)','optional 11.5 purchased','41 / 12 / 16 / 11','Wiki slot conflict unresolved','Master the Acoustics uses the stricter 10-point tier gate','Fey Sight’s blindness immunity has a documented bug'):
   self.assertIn(normal(s),self.text)
  for s in ('Rogue 11 / Ranger 9','Shadar-kai','Fighter past-life exception','three Plucks'):
   self.assertNotIn(s,self.text)
 def test_cover_links_and_content_bounds(self):
  self.assertEqual(len(self.pdf.pages),4)
  old=PdfReader(ROOT/'tools/fixtures/field-guide/cover.pdf')
  self.assertEqual(self.pdf.pages[0].get_contents().get_data(),old.pages[0].get_contents().get_data())
  for i,p in enumerate(self.pdf.pages[1:],2):
   self.assertIn(f'{i}/4',p.extract_text())
   links=[a.get_object().get('/A',{}).get('/URI') for a in p.get('/Annots',[])]
   self.assertIn('https://eddiefiggie.github.io/eddiefiggie-int-longbow-guide/',links)
 def test_exact_predecessor_and_protected_inputs(self):
  d=json.loads((ROOT/'tools/fixtures/field14/preservation.json').read_text())
  for path,v in d['files'].items():
   raw=(ROOT/path).read_bytes()
   self.assertEqual(sha256(predecessor(raw,path)).hexdigest(),v['before_sha256'])
   with self.assertRaises(AssertionError):predecessor(raw+b'\n',path)
  d=json.loads((ROOT/'evidence/field-guide-2026-11-29-14.json').read_text())
  for path,h in d['protected_inputs'].items():self.assertEqual(sha256(prior_bytes(path)).hexdigest(),h,path)
