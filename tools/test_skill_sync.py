from metalline_preservation import prior_bytes
"""Current skill schedules: source rules, arithmetic, rendering and scope."""
import copy,hashlib,json,re,unittest
from pathlib import Path
from skill_sync import load,sources,schedule,validate,render
from build_skill_schedule import build
from skill_sync_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
class SkillSync(unittest.TestCase):
 def test_source_receipts_and_rule_distinctions(self):
  r=sources();self.assertFalse(r['executor_direct_wiki_read']);self.assertFalse(r['in_game_test'])
  self.assertEqual(r['receipts'],{'Skill':701579,'Class_skill':449534,'Cross-class_skill':578481,'Intelligence':731485,'Item:Ability_tome':723195,'Human':684656,'Aasimar_Scourge':690304,'Fighter':671324})
  self.assertEqual(r['class_points'],{'Rogue':8,'Ranger':6,'Fighter':2})
  for c in r['class_skills']:self.assertNotIn('Spellcraft',r['class_skills'][c])
  self.assertIn('Heal',r['class_skills']['Ranger']);self.assertNotIn('Heal',r['class_skills']['Rogue'])
  self.assertEqual(r['rules']['tome_tiers'],[[1,2],[3,3],[7,4],[11,5],[15,6],[19,7],[22,8]])
  self.assertFalse(r['rules']['bank_points']);self.assertEqual(r['rules']['creation_tome'],0)
 def test_main_and_scourge_every_step(self):
  s=load()
  self.assertEqual(s['routes']['main'],['Rogue']*2+['Ranger']*9+['Rogue']*9)
  self.assertEqual(s['routes']['scourge'],['Ranger','Rogue']+['Ranger']*18)
  for route,total in [('main',322),('scourge',296)]:
   rows=schedule(s['routes'][route]);self.assertTrue(validate(rows,s['routes'][route]));self.assertEqual(sum(r['points'] for r in rows),total)
   for r in rows:
    lv=r['level']
    for k in s['critical']:
     expected=0 if route=='scourge' and lv==1 and k=='Disable Device' else 2 if route=='scourge' and lv==1 and k=='Use Magic Device' else lv+3
     self.assertEqual(r['ranks'][k],expected,(route,lv,k))
    self.assertEqual(r['ranks']['Spellcraft'],11 if lv==20 else (lv+3)/2)
    if route=='main' or lv>=11:
     for k in ['Open Lock','Tumble']:self.assertEqual(r['ranks'][k],lv+3)
   self.assertEqual(rows[-1]['ranks']['Jump'],10);self.assertEqual(rows[-1]['ranks']['Listen'],13)
  sc=schedule(s['routes']['scourge'])
  self.assertEqual([(r['ranks']['Open Lock'],r['ranks']['Tumble']) for r in sc[:11]],[(0,2),(2,2),(3,3),(4.5,4),(5.5,5.5),(7,6.5),(8,8),(9.5,9.5),(11,11),(12.5,12.5),(14,14)])
  self.assertTrue(all(r['optional_points']==0 for r in sc[1:11]))
  self.assertEqual(sc[12]['ranks']['Jump'],10);self.assertEqual(sc[15]['ranks']['Listen'],13)
 def test_timing_human_and_optional_half_rank(self):
  s=load();a=schedule(s['routes']['main']);human=schedule(s['routes']['main'],human=True)
  self.assertEqual(a[0]['points'],48);self.assertEqual(a[0]['int'],18)
  self.assertEqual([r['tome'] for r in a],[0,2,2,3,3,3,3,4,4,4,4,5,5,5,5,6,6,6,6,7])
  self.assertEqual(sum(r['points'] for r in human)-sum(r['points'] for r in a),23)
  alt=copy.deepcopy(s);alt['spellcraft_final_purchased']=11.5;b=schedule(s['routes']['main'],alt)
  self.assertEqual(a[-1]['optional_points'],b[-1]['optional_points']+1)
  self.assertEqual(int(a[-1]['ranks']['Spellcraft']),int(b[-1]['ranks']['Spellcraft']))
 def test_fighter_exception_is_not_a_new_allocation(self):
  classes=['Rogue']+['Ranger']*9+['Fighter']*10
  r=schedule(classes);self.assertEqual(sum(x['points'] for x in r),262)
  available=sum(x['points'] for x in r[10:]);self.assertEqual(available,105)
  self.assertEqual(10*(6*2+1)-available,25)
  human=schedule(classes,human=True);self.assertEqual(130-sum(x['points'] for x in human[10:]),15)
  self.assertEqual(load()['fighter_exception'],'Keep previous past-life priorities; no new compromise selected.')
 def test_bad_purchases_timing_caps_and_banking_are_rejected(self):
  s=load();original=schedule(s['routes']['scourge'])
  for kind in ['creation_tome','future_tome','untrainable','overspend','spellcap','cost','class','bank','missing']:
   r=copy.deepcopy(original)
   if kind=='creation_tome':r[0]['tome']=2
   if kind=='future_tome':r[2]['tome']=3
   if kind=='untrainable':r[0]['ranks']['Open Lock']=1
   if kind=='overspend':r[1]['optional_points']=-1
   if kind=='spellcap':r[-1]['ranks']['Spellcraft']=23
   if kind=='cost':r[1]['purchases']['Tumble']=1
   if kind=='class':r[1]['class']='Ranger'
   if kind=='bank':r[2]['points']+=1
   if kind=='missing':del r[1]['ranks']['Spellcraft']
   with self.subTest(kind=kind),self.assertRaises(AssertionError):validate(r,s['routes']['scourge'])
 def test_current_guide_generated_schedule_and_reader_claims(self):
  text=(ROOT/'index.html').read_text();self.assertEqual(build(text),text);self.assertIn(render(),text)
  for claim in ['48 points on Rogue or 40 on Ranger','11.5 purchased ranks still give only +11','25 points short','15 short with Human','No new Fighter tradeoff','Heal and Balance use leftover points','build '+__import__('build_snapshot').current_build(text)]:
   self.assertIn(claim,text)
  for stale in ['52 at the build’s Intelligence 20','<tr><td>Open Lock</td><td>Whatever is left','Tumble to 10 trained ranks for the third charge (20 on Rogue lives)']:
   self.assertNotIn(stale,text)
 def test_historical_records_and_unrelated_selected_content_unchanged(self):
  protected=json.loads((ROOT/'tools/fixtures/skill-sync/protected.json').read_text())
  from reader_preservation import predecessor
  for name,digest in protected.items():self.assertEqual(hashlib.sha256(predecessor(prior_bytes(name),name)).hexdigest(),digest,name)
  from skill_integration import predecessor
  current=predecessor((ROOT/'index.html').read_bytes(),target='skills').decode();d=json.loads((ROOT/'tools/fixtures/skill-sync/preservation.json').read_text());old=predecessor_html(current)
  self.assertEqual(hashlib.sha256(current.encode()).hexdigest(),d['after_sha256']);self.assertEqual(hashlib.sha256(old.encode()).hexdigest(),d['before_sha256'])
  note=json.loads((ROOT/'tools/fixtures/skill-sync/ruby-note.json').read_text())['html']
  self.assertEqual(current.count(note),1)
  unrelated=current.replace('\n'+note,'',1)
  self.assertEqual(unrelated[unrelated.index('<h2 id="enhancements-80-ap">'):],old[old.index('<h2 id="enhancements-80-ap">'):])
  for row in re.findall(r'<tr>.*?</tr>',old[old.index('<h2 id="class-split">'):old.index('<h2 id="skills">')],re.S):self.assertIn(row,current)

 def test_damage_ruby_note_matches_unchanged_selected_sockets(self):
  text=(ROOT/'index.html').read_text();note=re.search(r'<p id="bow-ruby-mechanics">.*?</p>',text)[0]
  for phrase in ['Damage rubies are not Spell Power','10d6 Acid and 10d6 Electric damage on hit','neither Spell Power nor bonus imbue dice','one active element','Elemental Inferno follows its element']:
   self.assertIn(phrase,note)
  self.assertIn('Orange: Ruby of Acid (10d6); Purple: Ruby of Shock (10d6)',text)
  self.assertEqual(sources()['additional_ruby_receipt']['revisions']['Arcane_Archer_enhancements'],730899)

 def test_current_skill_explanations_reject_stale_priorities(self):
  text=(ROOT/'index.html').read_text()
  required=['Main/Scourge: max Search, Spot, Disable Device, UMD, Open Lock and Tumble','48 points on Rogue or 40 on Ranger','11.5 purchased ranks still give only +11','Scourge cannot train Disable Device or Open Lock at Ranger 1','Open Lock and Tumble are 2','reaching full ranks at 11','Neither has a fixed rank target or priority over the other','not banked points','No new Fighter tradeoff is selected here']
  def check(s):
   assert all(x in s for x in required),'selected skill guidance missing'
   section=s[s.index('<h2 id="skills">'):s.index('<h2 id="enhancements-80-ap">')]
   assert 'Bluff and Diplomacy not trained' not in section
   assert 'nothing in the build uses them' not in section
   assert build(s)==s,'generated rank schedules disagree'
  check(text)
  for phrase in required:
   with self.subTest(phrase=phrase),self.assertRaises(AssertionError):check(text.replace(phrase,''))
  for false in ['Bluff and Diplomacy not trained','nothing in the build uses them']:
   with self.subTest(false=false),self.assertRaises(AssertionError):check(text.replace('<h2 id="skills">','<h2 id="skills">'+false))
