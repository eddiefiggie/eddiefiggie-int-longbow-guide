"""Conservative source-bound purchase checks and accessible planner rendering."""
from pathlib import Path
from collections import Counter
from html import escape
import json
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'tools/fixtures/fatesinger-sonata/selection.json').read_text())
def validate(d):
 counts=Counter();spent=0;events=[]
 def buy(k,level):
  nonlocal spent
  p=d['catalog'][k]
  assert spent>=p['gate'],(k,'spend gate')
  assert level>=p['level'],(k,'level gate')
  assert counts[k]<p['ranks'],(k,'ranks')
  assert all(counts[r] for r in p['requires']),(k,'prerequisites')
  counts[k]+=1;spent+=p['cost']
  return p['name']+(' '+str(counts[k]) if p['ranks']>1 else '')
 limits={22:3,24:6,25:10,27:11,28:14}
 assert set(map(int,d['purchases']))==set(limits)
 for level,ks in d['purchases'].items():
  level=int(level);labels=[buy(k,level) for k in ks]
  assert spent==limits[level],(level,'DP budget')
  events.append((str(level),'; '.join(labels),spent))
 assert counts==Counter(core1=1,pluck=1,harmonic=1,core2=1,core3=1,jack=2,pianissimo=2,master=3)
 bank=0;shadow=27;extra=[]
 assert list(map(int,d['extension']))==list(range(77,92))
 for point,ks in d['extension'].items():
  point=int(point);bank+=1;labels=[]
  for k in ks:
   if k=='lithe3':cost=1;shadow+=1;assert shadow==28;label='Shadowdancer: Lithe 3'
   else:cost=d['catalog'][k]['cost'];label=buy(k,36)
   assert bank>=cost,(point,'bank');bank-=cost;labels.append(label)
  assert 35+shadow+spent+bank==point
  extra.append((str(point),'; '.join(labels) or 'Bank 1',spent))
 assert (spent,shadow,bank)==(28,28,0)
 assert counts['sonata']==3 and counts['rhythm']==1
 return events,extra

def planner(d):
 events,extras=validate(d)
 counts=Counter(k for row in d['purchases'].values() for k in row)
 s='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>INTiana Fatesinger purchase map</title><style>body{font:18px/1.45 system-ui;background:#f5eddc;color:#203234;padding:24px}main{max-width:900px;margin:auto}section{background:#fffaf0;border:2px solid #294b51;border-radius:12px;padding:24px}.row{display:flex;gap:12px;flex-wrap:wrap}.pick{background:#eaf3ef;border:1px solid #75978b;padding:12px;flex:1;min-width:180px}h2{font-size:20px}a{color:#075c78}td,th{padding:8px;text-align:left}table{width:100%;border-collapse:collapse}tr{border-bottom:1px solid #aaa}@media(max-width:600px){body{padding:10px}.pick{min-width:130px}section{padding:14px}}@media print{body{background:white}section{break-inside:avoid}}</style><main><section id="tree"><h1>Fatesinger · 14 DP</h1><p>INTiana 11-29-26.4 · Guide planner visualization<br>Selected purchases only — not an in-game capture</p>'
 for tier in [3,2,1,0]:
  s+='<h2>'+('Cores' if tier==0 else 'Tier '+str(tier))+'</h2><div class="row">'
  for k,p in d['catalog'].items():
   if p['tier']!=tier or not counts[k]:continue
   levels=[l for l,ks in d['purchases'].items() for x in ks if x==k]
   s+=f'<div class="pick"><strong>{escape(p["name"])}</strong><br>{counts[k]}/{p["ranks"]} ranks · {counts[k]*p["cost"]} DP<br>Buy at level '+', '.join(dict.fromkeys(levels))+f'<br>{p["gate"]} spent; level {p["level"]}+</div>'
  s+='</div>'
 s+='<p>Jack 2: +2 all skills. Music 1–2 returns at 82–83 total DP. No Arrow or Sonata at 76 total DP. Master uses the conservative 10-point gate; see the source discrepancy below.</p></section><p><a href="index.html#fatesinger-14">Back to Guide</a> · <a href="evidence/sonata-gate-investigation-2026-11-29.json">Wiki conflict and pinned builder evidence</a></p>'
 for title,rows in [('Leveling purchases',events),('Extra total DP (at level 36)',extras)]:
  s+='<h2>'+title+'</h2><table><tr><th>Level / total DP</th><th>Buy</th><th>Fatesinger spent</th></tr>'+''.join(f'<tr><td>{a}</td><td>{escape(b)}</td><td>{c}</td></tr>' for a,b,c in rows)+'</table>'
 return s+'</main></html>\n'
if __name__=='__main__':(ROOT/'fatesinger-planner.html').write_text(planner(load()))
