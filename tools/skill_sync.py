"""Heroic rank arithmetic from separately relayed Wiki rules; not in-game proof."""
import json
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
def load():
 return json.loads((ROOT/'tools/fixtures/skill-sync/selection.json').read_text())
def sources():
 return json.loads((ROOT/'evidence/skill-sync-sources-2026-11-29.json').read_text())
def schedule(classes,selection=None,human=False):
 s=selection or load();ref=sources();rules=ref['rules'];skills=s['critical']+s['additional']+list(s['secondary_targets'])
 ranks={k:0 for k in skills};seen=set();rows=[]
 for lv,cls in enumerate(classes,1):
  seen.add(cls);tome=max([0]+[value for level,value in rules['tome_tiers'] if level<lv])
  intelligence=s['base_int']+lv//rules['levelup_int_interval']+tome
  points=(ref['class_points'][cls]+(intelligence-10)//2)*(rules['creation_multiplier'] if lv==1 else 1)+(4 if lv==1 else 1)*human
  left=points;before=ranks.copy()
  caps={k:2*(lv+3) if any(k in ref['class_skills'][c] for c in seen) else lv+3 for k in skills}
  for k in ref['training_restricted']:
   if not any(k in ref['class_skills'][c] for c in seen):caps[k]=0
  target=dict(caps)
  if lv==20:target['Spellcraft']=int(s['spellcraft_final_purchased']*2)
  for k,v in s['secondary_targets'].items():target[k]=min(caps[k],v*2)
  def buy(k):
   nonlocal left
   step=2 if k in ref['class_skills'][cls] else 1
   if left and ranks[k]+step<=target[k]:ranks[k]+=step;left-=1;return True
   return False
  for k in s['critical']+['Spellcraft']:
   while buy(k):pass
  while left:
   eligible=[k for k in ['Open Lock','Tumble'] if ranks[k]+(2 if k in ref['class_skills'][cls] else 1)<=target[k]]
   if not eligible:break
   buy(min(eligible,key=lambda k:(ranks[k],k)))
  for k in s['secondary_targets']:
   while buy(k):pass
  rows.append({'level':lv,'class':cls,'int':intelligence,'tome':tome,'points':points,'purchases':{k:(ranks[k]-before[k])/2 for k in skills},'ranks':{k:v/2 for k,v in ranks.items()},'optional_points':left})
 return rows

def validate(rows,classes,selection=None,human=False):
 """Audit submitted purchases without relying on the allocation algorithm."""
 s=selection or load();ref=sources();previous={k:0 for k in s['critical']+s['additional']+list(s['secondary_targets'])};seen=set()
 assert len(rows)==len(classes)==20,'twenty heroic levels required'
 for lv,(row,cls) in enumerate(zip(rows,classes),1):
  assert row['level']==lv and row['class']==cls,'class sequence'
  assert set(row['ranks'])==set(row['purchases'])==set(previous),'missing or extra skill'
  seen.add(cls);tome=max([0]+[v for at,v in ref['rules']['tome_tiers'] if at<lv]);score=s['base_int']+lv//4+tome
  points=(ref['class_points'][cls]+(score-10)//2)*(4 if lv==1 else 1)+(4 if lv==1 else 1)*human
  assert (row['int'],row['tome'],row['points'])==(score,tome,points),'INT/tome/points at '+str(lv)
  spent=0
  for k,rank in row['ranks'].items():
   trained=any(k in ref['class_skills'][c] for c in seen);cap=lv+3 if trained else (lv+3)/2
   if k in ref['training_restricted'] and not trained:cap=0
   delta=rank-previous[k];cost=delta*(1 if k in ref['class_skills'][cls] else 2)
   assert delta>=0 and cost==int(cost),'purchase price '+k
   assert 0<=rank<=cap,'rank cap/eligibility '+k
   assert row['purchases'][k]==delta,'purchase/rank mismatch '+k
   spent+=cost
  assert row['optional_points']>=0 and spent+row['optional_points']==points,'overspend/banked points'
  previous=row['ranks']
 return True

def num(x):return str(int(x)) if x==int(x) else str(x)
def render():
 s=load();parts=['<p><strong>Read these as trained ranks, not final skill checks.</strong> Search, Spot, Disable Device and UMD stay at character level + 3 after Rogue arrives. At Scourge level 1, Search/Spot are 4, UMD is 2 and Disable Device/Open Lock are unavailable. Other points must be spent at that level: choose Heal and Balance as useful, without a fixed order. If both hit their ceilings, spend the rest on another eligible utility skill; points cannot be saved.</p>']
 for route,label in [('main','Main: Rogue 1–2 / Ranger 3–11 / Rogue 12–20'),('scourge','Scourge: Ranger 1 / Rogue 2 / Ranger 3–20')]:
  rows=schedule(s['routes'][route]);validate(rows,s['routes'][route]);parts.append('<h4 id="skill-schedule-'+route+'">'+label+'</h4><div class="tw" tabindex="0" role="region" aria-label="'+escape(label)+' skill ranks"><table><thead><tr><th>Level</th><th>Class</th><th>INT for training</th><th>Points</th><th>Open Lock</th><th>Tumble</th><th>Spellcraft</th><th>Jump / Listen</th><th>Other points this level</th></tr></thead><tbody>')
  for row in rows:
   v=row['ranks'];values=[row['level'],row['class'],row['int'],row['points'],num(v['Open Lock']),num(v['Tumble']),num(v['Spellcraft']),num(v['Jump'])+' / '+num(v['Listen']),row['optional_points']]
   parts.append('<tr>'+''.join('<td>'+escape(str(x))+'</td>' for x in values)+'</tr>')
  parts.append('</tbody></table></div>')
 return '\n'.join(parts)
