"""Render current destiny purchases; release validation is a separate source gate."""
from collections import Counter
from html import escape
from pathlib import Path
import json,re
from check_tree_sources import references,display
ROOT=Path(__file__).resolve().parents[1]
SLUGS={'Shiradi':'shiradi','Shadowdancer':'shadowdancer','Fatesinger':'fatesinger'}
def selected():
 p=json.loads((ROOT/'tools/fixtures/tree-source-review/destiny-purchases.json').read_text());counts=Counter();levels={}
 for lv,ks in p['baseline'].items():
  for key in ks:
   if key.startswith('-'):counts[key[1:]]-=1;continue
   counts[key]+=1;levels.setdefault(key,[]).append(lv)
 return counts,levels

def planner(ref):
 counts,levels=selected()
 # Shared visual language with the enhancement maps, without pretending to be a game screen.
 from build_enhancement_plan import planner as ap,load
 style=re.search(r'<style>(.*?)</style>',ap(load()),re.S).group()
 s='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>INTiana epic destiny purchase maps</title>'+style+'</head><body><main><h1>INTiana epic destiny purchase maps</h1><p>76-point baseline: 35 Shiradi / 27 Shadowdancer / 14 Fatesinger. Guide planner visualization, not an in-game capture. <a href="index.html#epic-destinies-76-points">Back to Guide</a>. <a href="fatesinger-planner.html">77–91 point extension</a>.</p>'
 for tree,slug in SLUGS.items():
  total=sum(sum(p['rank_costs'][:counts[k]]) for k,p in ref['nodes'].items() if p['tree']==tree)
  s+=f'<section class="tree-map" id="tree-{slug}"><h2>{tree} · {total} DP</h2><p class="caption">INTiana · 11-29-26.4 · selected purchase map<br>Planner visualization, not an in-game capture</p>'
  for tier in (5,4,3,2,1,0):
   rows=[(k,p) for k,p in ref['nodes'].items() if p['tree']==tree and p['tier']==tier and counts[k]]
   if not rows:continue
   s+='<div class="tier"><h3>'+('Cores' if tier==0 else f'Tier {tier}')+'</h3>'
   for k,p in rows:
    s+=f'<div class="pick" data-node="{k}"><strong>{escape(display(p))}</strong><span class="tag">{counts[k]}/{p["max_ranks"]} ranks · {sum(p["rank_costs"][:counts[k]])} DP</span><small>Buy at level '+', '.join(dict.fromkeys(levels[k]))+f'</small><small>{p["gate"]} DP already spent; character {p["level"]}+</small></div>'
   s+='</div>'
  if tree=='Shiradi':s+='<p>Wild Magics 1 is temporary at 30–31; reset it into Fey Countenance at 32. Flickering Fingers uses the stricter tier-4 gate (20 spent), despite its row listing 10.</p>'
  if tree=='Shadowdancer':s+='<p>Cut to the Soul grants dodge bypass, not Dodge. Default: Technician 1 at 29 for +2 Search, Spot, Disable Device and Open Lock. Reflex alternative: Stealthy 1 (+1 Reflex, +2 Hide/Move Silently); same cost and gates. Lithe 3 arrives at 91 total DP.</p>'
  if tree=='Fatesinger':s+='<p>Jack 2 at baseline; Sonata 1–3 at 77–79, Jack 3 at 81 and Music 1–2 at 82–83 total DP. Master uses the stricter tier-3 gate (10 spent), despite its row listing 5. Fourth core requires level 32.</p>'
  s+=f'<p class="caption">Source: <a href="{ref["sources"][tree]["url"]}">DDO Wiki — {tree}</a>. <a href="tools/fixtures/tree-source-review/reference.json">Reviewed rows and limitations</a>.</p></section>'
 return s+'</main></body></html>\n'

def guide_table(tree,ref):
 counts,_=selected();effects=json.loads((ROOT/'tools/fixtures/tree-source-review/destiny-guide-effects.json').read_text())[tree]
 out='<table>\n<thead><tr><th>Tier</th><th>Picks (selected/max ranks)</th><th>Pts</th><th>What it does (<a class="cite" href="#sources">wiki</a>)</th></tr></thead>\n<tbody>\n'
 for tier,effect in effects.items():
  nodes=[(k,p) for k,p in ref['nodes'].items() if p['tree']==tree and p['tier']==int(tier) and counts[k]]
  picks=[]
  for key,p in nodes:
   label=display(p)+(f" {counts[key]}/{p['max_ranks']}" if p['max_ranks']>1 else '')
   picks.append(f'<span data-tree-node="{key}">'+escape(label)+'</span>')
  cost=sum(sum(p['rank_costs'][:counts[k]]) for k,p in nodes)
  out+='<tr><td>'+('Cores' if tier=='0' else tier)+'</td><td>'+', '.join(picks)+f'</td><td>{cost}</td><td>{effect}</td></tr>\n'
 return out+'</tbody>\n</table>'

def progression_table(ref):
 plan=json.loads((ROOT/'tools/fixtures/tree-source-review/destiny-purchases.json').read_text())
 counts=Counter();spent=Counter();bank=0;rows=[]
 for level,keys in plan['baseline'].items():
  bank+=12 if level=='20' else 4;groups={};changed=[]
  for key in keys:
   refund=key.startswith('-');key=key.lstrip('-');p=ref['nodes'][key];tree=p['tree']
   if tree not in changed:changed.append(tree)
   if refund:
    counts[key]-=1;cost=p['rank_costs'][counts[key]];spent[tree]-=cost;bank+=cost;groups.setdefault(tree,[]).append('reset Wild Magics');continue
   cost=p['rank_costs'][counts[key]];counts[key]+=1;spent[tree]+=cost;bank-=cost
   if key not in groups.setdefault(tree,[]):groups[tree].append(key)
  labels=[]
  for tree,ks in groups.items():
   parts=[]
   for key in ks:
    if key=='reset Wild Magics':parts.append(key);continue
    p=ref['nodes'][key];label=(p['selector'] or p['name']).replace("Fate's",'Fate’s')
    if p['max_ranks']>1:label+=' '+str(counts[key])
    if key=='f-harmonic':label+=' (2 points)'
    parts.append(label)
   labels.append(tree+': '+', '.join(parts))
  text='. '.join(labels)+(f'. Bank {bank}.' if bank else '')
  rows.append(f'<tr><td>{level}</td><td>{12+4*(int(level)-20)}</td><td>{escape(text)}</td><td>'+', '.join(f'{tree} {spent[tree]}' for tree in changed)+'</td></tr>')
 return '<table>\n<thead><tr><th>Level</th><th>Pts</th><th>Buy</th><th>Totals</th></tr></thead>\n<tbody>\n'+'\n'.join(rows)+'\n</tbody>\n</table>'

def render(s):
 ref=references()
 for tree,slug in SLUGS.items():
  anchor={'Shiradi':'shiradi-champion-35','Shadowdancer':'shadowdancer-27','Fatesinger':'fatesinger-14'}[tree]
  pos=s.index('id="'+anchor+'"');mt=re.search(r'<table>.*?</table>',s[pos:],re.S);assert mt
  a=pos+mt.start();b=pos+mt.end();s=s[:a]+guide_table(tree,ref)+s[b:]
  total={'Shiradi':35,'Shadowdancer':27,'Fatesinger':14}[tree]
  image=f'img/11-29-26.4-{slug}-tree.png';alt=f'{tree}, {total} DP: current 76-point baseline, selected ranks and purchase levels. Guide planner visualization, not an in-game capture.'
  fig=f'<figure class="tree tree-current"><a href="{image}" aria-label="Enlarge {tree} purchase map"><img src="{image}" alt="{alt}" loading="lazy" style="width:min(100%,900px);height:auto"></a><figcaption>{alt} <a href="destiny-planner.html#tree-{slug}">Accessible text map</a>; click image to zoom.</figcaption></figure>'
  marker='CURRENT-DESTINY-'+slug
  pat=r'<!-- '+marker+r':start -->.*?<!-- '+marker+r':end -->'
  if re.search(pat,s,re.S):s=re.sub(pat,'<!-- '+marker+':start -->\n'+fig+'\n<!-- '+marker+':end -->',s,flags=re.S)
  else:
   anchor={'Shiradi':'shiradi-champion-35','Shadowdancer':'shadowdancer-27','Fatesinger':'fatesinger-14'}[tree];start=s.index('id="'+anchor+'"');m=re.search(r'<figure class="tree">.*?</figure>',s[start:],re.S);assert m
   a=start+m.start();b=start+m.end();s=s[:a]+'<!-- '+marker+':start -->\n'+fig+'\n<!-- '+marker+':end -->'+s[b:]
 pos=s.index('id="destiny-points-by-level"');mt=re.search(r'<table>.*?</table>',s[pos:],re.S);assert mt
 a=pos+mt.start();b=pos+mt.end();s=s[:a]+progression_table(ref)+s[b:]
 return s
if __name__=='__main__':
 (ROOT/'destiny-planner.html').write_text(planner(references()));p=ROOT/'index.html';p.write_text(render(p.read_text()))
