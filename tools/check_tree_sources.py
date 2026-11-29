"""Required release gate: independent source rows, purchases and rendered outputs.

References are reviewed evidence, never emitted from the selection catalog. Missing
source fields deliberately block publication instead of blessing a self-comparison.
"""
from collections import Counter
from pathlib import Path
import hashlib,json,re
from html import unescape
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT/'tools/fixtures/tree-source-review/reference.json'
def references():return json.loads(REF.read_text())
def require(ok,node,field,actual=None,expected=None):
 if not ok:raise AssertionError(f'{node}: {field}: actual={actual!r}; reviewed={expected!r}')
def check_complete(ref):
 require(not ref['unresolved'],'source review','unresolved',ref['unresolved'],[])
 for key,p in ref['nodes'].items():
  for field in ('tree','name','tier','max_ranks','rank_costs','gate','source_progression','level','requires'):
   require(p.get(field) is not None,key,'missing '+field)
  require(len(p['rank_costs'])==p['max_ranks'],key,'rank costs',p['rank_costs'],p['max_ranks'])
CAPTURE_SHA='29fc46587d42a96912ac2ca67d85f61698cb6b3fd6c9fbfad6ee989cd56819a8'
FATE_CAPTURE_SHA='3a29bd7c79c4688d03f18b4483d60d7c8bf0dfc9f2d177f5c0be210f3118bb09'
def check_source_bindings(ref):
 """Compare typed rows to preserved Wiki text, not to authored selection values."""
 capture=ROOT/'evidence/endgame-stacking/source-excerpts.json'
 require(hashlib.sha256(capture.read_bytes()).hexdigest()==CAPTURE_SHA,'retained Wiki','capture hash')
 sources=json.loads(capture.read_text())['sources']
 fate=ROOT/'tools/fixtures/endgame-evidence/retained/Fatesinger.saved.json'
 require(hashlib.sha256(fate.read_bytes()).hexdigest()==FATE_CAPTURE_SHA,'retained Fatesinger','capture hash')
 fate_text=json.loads(fate.read_text())['text']
 for key,p in ref['nodes'].items():
  binding=p.get('source_binding')
  require(bool(binding),key,'source binding missing')
  quote=p['source_excerpt'];full=fate_text if p['tree']=='Fatesinger' else sources[binding['key']]['quote']
  require(quote in full,key,'exact source excerpt')
  header=p.get('source_tier_heading','');require(header in full,key,'exact tier heading')
  require(hashlib.sha256(quote.encode()).hexdigest()==binding['quote_sha256'],key,'excerpt hash')
  line=quote.splitlines()[-1]
  rank=re.search(r'Ranks:\s*(\d+)',line)
  if rank:require(int(rank[1])==p['max_ranks'],key,'source rank cap',p['max_ranks'],int(rank[1]))
  else:require(key=='z-core2' and p['max_ranks']==1 and p.get('rank_field_note'),key,'blank rank resolution')
  prog=int(re.search(r'Progression: (\d+)',line)[1]);require(p['source_progression']==prog,key,'source progression')
  cost=re.search(r'(?:AP|EDP) Cost: ([^\t]+)',line)[1]
  expected=[1,1,2] if key=='w-protect' else [int(cost)]*p['max_ranks']
  require(p['rank_costs']==expected,key,'source rank costs',p['rank_costs'],expected)
  name=p['name'].replace('’',"'");first=quote.splitlines()[0].replace('’',"'")
  require(first.startswith(name+':'),key,'source node name',p['name'],first)
  if p.get('selector'):
   choices=p['selector'].replace(')','').split(' (or ') if ' (or ' in p['selector'] else [p['selector']]
   for choice in choices:require(choice.replace('’',"'") in quote.replace('’',"'"),key,'literal source selector',choice)
  # Independently parse costs/ranks, tier heading, class/level and named
  # prerequisites from the immutable capture. A changed reference cannot bless
  # a changed plan by merely copying its numbers.
  tier=p['tier'];position=full.index(quote)
  headings=list(re.finditer(r'Tier (One|Two|Three|Four|Five)\[edit\]',full[:position]))
  expected_tier=(['One','Two','Three','Four','Five'].index(headings[-1][1])+1) if headings else (0 if p['tree'] in ('Shiradi','Shadowdancer','Fatesinger') else 'Core')
  require(tier==expected_tier,key,'source tier',tier,expected_tier)
  heading_gate=re.search(r'(\d+) (?:APs?|points) spent',header)
  effective=max(prog,int(heading_gate[1]) if heading_gate else 0)
  require(p['gate']==effective,key,'effective progression',p['gate'],effective)
  required=line.split('Requires:',1)[1].strip() if 'Requires:' in line else ''
  combined=header+' '+required
  ranger=re.search(r'Ranger [Ll]evel (\d+)',combined)
  require(p.get('ranger',0)==(int(ranger[1]) if ranger else 0),key,'source class level')
  without_ranger=re.sub(r'Ranger [Ll]evel \d+','',combined)
  char=re.search(r'(?:[Cc]haracter )?[Ll]evel (\d+)',without_ranger)
  expected_level=int(char[1]) if char else (20 if p['tree'] in ('Shiradi','Shadowdancer','Fatesinger') else 1)
  require(p['level']==expected_level,key,'source character level',p['level'],expected_level)
  req=re.sub(r'(?:[Cc]haracter |Ranger )?[Ll]evel \d+','',required)
  names=[x.strip() for x in req.split(',') if x.strip() and x.strip().lower()!='none']
  if p['tree']=='DWS' and tier==1:names.append('Far Shot')
  if p['tree']=='AA' and tier==1:names.append('Arcane Archer')
  expected=[]
  aliases={"Fatesinger's Repertoire":'f-core1','Third core':{'Shiradi':'s-core3','Shadowdancer':'z-core3','Fatesinger':'f-core3'}.get(p['tree']), 'Elemental Arrows (Tier 1)':'a-element','Elemental Arrows (Tier 2)':'a-damage2'}
  for name in names:
   if name in aliases:expected.append(aliases[name]);continue
   matches=[k for k,v in ref['nodes'].items() if v['tree']==p['tree'] and v['name'].replace('’',"'").split(' / ')[0]==name.replace('’',"'")]
   require(len(matches)==1,key,'unresolved source prerequisite',name,matches);expected+=matches
  require(set(p['requires'])==set(expected),key,'source prerequisites',p['requires'],expected)

def display(p):return p['name']+(': '+p['selector'] if p.get('selector') else '')
def check_node(key,p,q):
 fields={'tree':'tree','tier':'tier','max_ranks':'max_ranks','gate':'gate','level':'level','ranger':'ranger','requires':'requires'}
 for a,b in fields.items():
  if b in q and q[b] is not None:
   if b=='requires':require(set(q[b]).issubset(p[a]),key,a,p[a],q[b])
   else:require(p[a]==q[b],key,a,p[a],q[b])
 require(p['label']==display(q),key,'display name/selector',p['label'],display(q))
 costs=p.get('rank_costs',[p['cost']]*p['max_ranks'])
 require(costs==q['rank_costs'],key,'per-rank costs',costs,q['rank_costs'])
def check_enhancements(data,ref):
 for key,p in data['catalog'].items():
  require(key in ref['nodes'],key,'independent row missing')
  q=ref['nodes'][key]
  for field in ('level','ranger','requires'):require(q.get(field) is not None,key,'source field missing '+field)
  check_node(key,p,q)
 for path,rows in data['paths'].items():
  for row in rows:
   for key in row:require(key in data['catalog'] and key in ref['nodes'],key,'selected node missing in '+path)
 from build_enhancement_plan import validate
 for path in data['paths']:validate(data,path)
def simulate_destinies(plan,ref,reflex_alternative=False):
 counts=Counter();spent=Counter();bank=0;result=[]
 def buy(key,level):
  nonlocal bank
  if reflex_alternative and key=='z-technician':key='z-stealth'
  remove=key.startswith('-');key=key.lstrip('-');p=ref['nodes'][key];tree=p['tree']
  if remove:
   require(counts[key]>0,key,'refund unowned');counts[key]-=1;cost=p['rank_costs'][counts[key]];spent[tree]-=cost;bank+=cost;return
  require(counts[key]<p['max_ranks'],key,'rank cap',counts[key]+1,p['max_ranks'])
  require(spent[tree]>=p['gate'],key,'prior spend',spent[tree],p['gate'])
  require(level>=p['level'],key,'level',level,p['level'])
  require(p['requires'] is not None,key,'unreviewed prerequisites')
  for req in p['requires']:require(counts[req]>0,key,'prerequisite',req,'purchased')
  cost=p['rank_costs'][counts[key]];require(bank>=cost,key,'available DP',bank,cost)
  counts[key]+=1;spent[tree]+=cost;bank-=cost
  require(sum(1 for tree in ('Shiradi','Shadowdancer','Fatesinger') if any(counts[k] and n['tree']==tree and n['tier']==5 for k,n in ref['nodes'].items()))<=1,key,'one tier-five tree')
 for lv,ks in plan['baseline'].items():
  lv=int(lv);bank+=12 if lv==20 else 4
  for k in ks:buy(k,lv)
  require(sum(spent.values())+bank==12+4*(lv-20),str(lv),'total budget')
  result.append((lv,dict(spent),bank,dict(counts)))
 require(dict(spent)==dict(Shiradi=35,Fatesinger=14,Shadowdancer=27),'76 DP','allocation',dict(spent))
 for point,ks in plan['extension'].items():
  bank+=1
  for k in ks:buy(k,36)
  require(sum(spent.values())+bank==int(point),point,'extension budget')
  result.append((int(point),dict(spent),bank,dict(counts)))
 require(dict(spent)==dict(Shiradi=35,Fatesinger=28,Shadowdancer=28),'91 DP','allocation',dict(spent))
 return result

def check_fatesinger(data,ref):
 for k,p in data['catalog'].items():
  q=ref['nodes']['f-'+k]
  for a,b in [('tier','tier'),('ranks','max_ranks'),('level','level')]:require(p[a]==q[b],'f-'+k,a,p[a],q[b])
  # A first-core purchase is a conservative plan gate, not a claim that the Wiki row says 1.
  require(p['gate']==q['gate'] or (q['tier']==1 and q['gate']==0 and p['gate']==1),'f-'+k,'progression',p['gate'],q['gate'])
  require([p['cost']]*p['ranks']==q['rank_costs'],'f-'+k,'costs')
  label=q['selector'] or q['name'];require(p['name']==label,'f-'+k,'name/selector',p['name'],label)

EXPECTED_CAPTURES={
 'img/hw-rank-clarification.png':'#tree-hw',
 'img/dws-rank-clarification.png':'#tree-dws',
 'img/harper-tier-clarification.png':'#tree-harper',
 'img/aa-current-tree.png':'#tree-aa',
 'img/11-29-26.4-shiradi-tree.png':'#tree-shiradi',
 'img/11-29-26.4-shadowdancer-tree.png':'#tree-shadowdancer',
 'img/11-29-26.4-fatesinger-tree.png':'#tree-fatesinger',
}
def check_capture_inventory(manifest):
 require(set(manifest)==set(EXPECTED_CAPTURES),'capture manifest','exact seven current images',sorted(manifest),sorted(EXPECTED_CAPTURES))
 for path,selector in EXPECTED_CAPTURES.items():
  require(manifest[path].get('selector')==selector,path,'expected capture selector',manifest[path].get('selector'),selector)

def check_outputs(ref):
 from build_enhancement_plan import load,planner,render
 from build_fatesinger_plan import load as fl,planner as fp
 from build_destiny_planner import planner as dp,render as dr
 html=(ROOT/'index.html').read_text()
 require(render(html,load())==html,'guide','enhancement generated blocks')
 require(planner(load())==(ROOT/'enhancement-planner.html').read_text(),'enhancement planner','generated source')
 require(dr(html)==html,'guide','destiny generated figures')
 require(dp(ref)==(ROOT/'destiny-planner.html').read_text(),'destiny planner','generated source')
 require(fp(fl())==(ROOT/'fatesinger-planner.html').read_text(),'Fatesinger planner','generated source')
 for text in ('<td>Tier 1</td><td>Strategic Combat I','<td>Tier 3</td><td>Strategic Combat II','Core 3 is Agent of Good II','Protection from Evil and Good 1/3','Favored Defense 1/3','Avoid spending Ranger choices on those same types','+3% dodge bypass and fortification bypass'):
  require(text in html,'guide',text)
 require('Core 3 Strategic Combat' not in html,'guide','false Harper core label')
 manifest=json.loads((ROOT/'evidence/tree-image-sources.json').read_text())
 check_capture_inventory(manifest)
 for image,m in manifest.items():
  require(hashlib.sha256((ROOT/image).read_bytes()).hexdigest()==m['image_sha256'],image,'image hash')
  require(hashlib.sha256((ROOT/m['source']).read_bytes()).hexdigest()==m['source_sha256'],image,'render source hash')
  require(m['reference_sha256']==hashlib.sha256(REF.read_bytes()).hexdigest(),image,'reviewed source hash')
  require('src="'+image+'"' in html,image,'current Guide image missing')
  source=(ROOT/m['source']).read_text();fragment=re.search(r'<section[^>]*id="'+re.escape(m['selector'][1:])+r'"[^>]*>.*?</section>',source,re.S)
  require(fragment is not None,image,'capture selector')
  text=unescape(re.sub(r'<[^>]+>',' ',fragment.group()))
  require(''.join(text.split())==''.join(m['visible_text'].split()),image,'captured expected text')
  require(m['kind']=='rendered Guide planner capture; not in-game',image,'capture description')

def main():
 ref=references();check_complete(ref);check_source_bindings(ref)
 from build_enhancement_plan import load
 from build_fatesinger_plan import load as fl
 check_enhancements(load(),ref);check_fatesinger(fl(),ref)
 plan=json.loads((ROOT/'tools/fixtures/tree-source-review/destiny-purchases.json').read_text())
 f=fl()
 for lv,keys in f['purchases'].items():require(['f-'+k for k in keys]==[k for k in plan['baseline'][lv] if k.startswith('f-')],lv,'Fatesinger purchase records disagree')
 for point,keys in f['extension'].items():require(['z-lithe' if k=='lithe3' else 'f-'+k for k in keys]==plan['extension'][point],point,'Fatesinger extension records disagree')
 simulate_destinies(plan,ref);simulate_destinies(plan,ref,True);check_outputs(ref)
 print('Reviewed enhancement/destiny source, sequence and rendering gate passed.')
if __name__=='__main__':main()
