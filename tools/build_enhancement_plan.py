"""Generate and validate the maintained enhancement purchase map, not game certification."""
from collections import Counter
from html import escape
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'tools/fixtures/dps-enhancements/selection.json'
NAMES={'HW':'Horizon Walker','DWS':'Deepwood Stalker','Harper':'Harper Agent','AA':'Arcane Archer'}
SLUGS={'HW':'hw','DWS':'dws','Harper':'harper','AA':'aa'}
def load():return json.loads(SOURCE.read_text())
def validate(data,path):
    counts=Counter();spent=dict.fromkeys(NAMES,0);result=[];bank=0
    sequence=data['paths'][path];assert len(sequence)==20
    for level,purchases in enumerate(sequence,1):
        bank+=4;events=[]
        for key in purchases:
            p=data['catalog'][key];tree=p['tree'];assert counts[key]<p['max_ranks'],(level,key,'ranks')
            assert spent[tree]>=p['gate'],(level,key,'spent gate')
            assert level>=p['level'] and data['ranger_levels'][path][level-1]>=p['ranger'],(level,key,'level gate')
            assert all(counts[r] for r in p['requires']),(level,key,'prerequisite')
            cost=p.get('rank_costs',[p['cost']]*p['max_ranks'])[counts[key]]
            assert bank>=cost,(level,key,'available AP')
            if p['tier']==5:assert tree=='HW'
            bank-=cost;spent[tree]+=cost;counts[key]+=1
            events.append(f"{NAMES[tree]}: {p['label']}"+(f" (Tier {p['tier']})" if key in ('h-hit','h-damage','a-damage2','a-damage3') else '')+(f" rank {counts[key]}" if p['max_ranks']>1 else ''))
        assert sum(spent.values())+bank==4*level
        result.append(dict(level=level,spent=spent.copy(),bank=bank,events=events))
    expected=data['totals']['scourge_keep_int' if path=='scourge_keep_int' else 'ordinary']
    assert spent==expected and bank==0
    return result

def table(data,path):
    rows=[]
    for r in validate(data,path):
        buys='; '.join(r['events'])+(f". Bank {r['bank']}." if r['bank'] else '')
        rows.append(f"<tr><td>{r['level']}</td><td>{4*r['level']}</td><td>{escape(buys)}</td><td>"+', '.join(f'{t} {v}' for t,v in r['spent'].items())+'</td></tr>')
    return '<div class="tw"><table><thead><tr><th>Level</th><th>AP earned</th><th>Buy in this order</th><th>Cumulative spent</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>'

def progression(data):
    intro='<p>Four AP per heroic level; banked points remain available. This order keeps the existing early milestones and buys Versatile Adept II at level 18, tier-2 Elemental Damage at level 19 and tier 3 at level 20. The validator checks every purchase’s prior spend, class/character level, rank, prerequisite and available AP. These are Wiki-backed plan checks, not an in-game training receipt.</p>'
    s=intro+table(data,'ordinary')
    s+='<p>Ordinary: Rogue1, Ranger2–10, then the past-life class. Sniper Shot is legal at7 (Ranger6). Scourge: Ranger1, Rogue2, Ranger3–20; it also reaches Ranger6 at7. Racial Rogue1–2 lives reach Ranger6 at8: swap level7’s Sniper Shot for Eye for Accuracy rank1, then buy Sniper Shot before Eye ranks2–3 and Opening Shot at8. No future AP are borrowed.</p>'
    s+='<details id="scourge-ap-path"><summary>Aasimar Scourge: full keep-INT purchase order</summary><p>Choose this variant when +1 INT preserves a useful modifier or trance breakpoint. The DPS variant follows the ordinary purchase order exactly, with Scourge’s Ranger-first class levels; the validator checks that separately.</p>'+table(data,'scourge_keep_int')+'</details>'
    return s

def planner(data):
    counts=Counter(x for row in data['paths']['ordinary'] for x in row)
    levels={k:[l for l,row in enumerate(data['paths']['ordinary'],1) for x in row if x==k] for k in counts}
    css='body{margin:0;padding:24px;background:#f5eddc;color:#202d31;font:16px/1.4 system-ui}main{max-width:1100px;margin:auto}a{color:#075c78}.tree-map{padding:24px;margin:24px 0;background:#fffaf0;border:2px solid #294b51;border-radius:12px}.tier{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:12px 0}.tier h3{grid-column:1/-1;margin:0;color:#294b51;font-size:17px}.pick{border:1px solid #8ba0a0;border-left:5px solid #176f69;border-radius:6px;padding:10px;background:#f0f7f3;min-height:74px}.pick strong{display:block}.pick small{display:block;margin-top:6px}.tag{font-weight:600;color:#176f69}.caption{color:#4b5556}.tree-map h2{margin:0;font-size:26px}@media(max-width:650px){body{padding:12px}.tree-map{padding:16px}.tier{grid-template-columns:1fr}}@media print{.tree-map{break-before:page}.tier{grid-template-columns:repeat(3,1fr)}}'
    s=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>INTiana enhancement purchase map</title><style>{css}</style></head><body><main><h1>INTiana enhancement purchase map</h1><p>Planner visualization — not an in-game capture or third-party planner. Selected ordinary cap: 41 HW / 12 DWS / 15 Harper / 12 AA = 80 AP. Unselected nodes are omitted. <a href="index.html#enhancements-80-ap">Back to the Guide</a>.</p>'
    for tree in NAMES:
        map_build='11-29-26.3' if tree in NAMES else '11-29-26.1'
        s+=f'<section class="tree-map" id="tree-{SLUGS[tree]}"><h2>{NAMES[tree]} · {data["totals"]["ordinary"][tree]} AP</h2><p class="caption">INTiana · {map_build} · selected purchase map<br>Planner visualization, not an in-game capture</p>'
        if tree=='Harper':s+='<p><strong>Tier 3, not Core 3:</strong> Strategic Combat II gives INT to damage. Strategic Combat I is in Tier 1 for INT to hit. Core 3 is Agent of Good II, which is not selected in the ordinary 15-AP plan.</p>'
        for tier in [5,4,3,2,1,'Core']:
            picks=[(k,p) for k,p in data['catalog'].items() if p['tree']==tree and p['tier']==tier and counts[k]]
            if not picks:continue
            s+=f'<div class="tier"><h3>{"Cores" if tier=="Core" else "Tier "+str(tier)}</h3>'
            for k,p in picks:
                gates=f'{p["gate"]} AP already spent; character {p["level"]}'+(f'; Ranger {p["ranger"]}' if p['ranger'] else '')
                s+=f'<div class="pick"><strong>{escape(p["label"])}</strong><span class="tag">{counts[k]}/{p["max_ranks"]} ranks · {sum(p.get('rank_costs',[p['cost']]*p['max_ranks'])[:counts[k]])} AP</span><small>Buy at level '+', '.join(map(str,dict.fromkeys(levels[k])))+f'</small><small>{gates}</small></div>'
            s+='</div>'
        source=next(x for x in data['sources'] if x['tree']==tree)
        s+=f'<p class="caption">Source: <a href="{source["url"]}">DDO Wiki — {NAMES[tree]}</a>, revision {source["revision"]}. Gates checked before each purchase.</p>'
        if tree=='Harper':s+='<p>Scourge keep-INT variant: add Harper Training I (+1 INT), 2 AP at level 20. Harper 17; omit AA tier 3 to stay at 80.</p>'
        if tree=='AA':s+='<p>Scourge keep-INT variant omits Elemental Damage III: AA 10. Morphic and regular elemental imbue can coexist.</p>'
        if tree=='HW':s+='<p>Protection from Evil and Good: selected rank 1 of 3, 1 AP. Rank 1 gives +2 Deflection AC and +2 Resistance saves against Evil attacks. Unselected rank 2 costs 1 AP and adds Good; rank 3 costs 2 AP and wards against magical mental control and compulsions from both. All three cost 4 AP.</p>'
        s+='</section>'
    return s+'</main></body></html>\n'

def render(s,data):
    for path in data['paths']:validate(data,path)
    s,n=re.subn(r'<!-- DPS-PROGRESSION:start -->.*?<!-- DPS-PROGRESSION:end -->','<!-- DPS-PROGRESSION:start -->\n'+progression(data)+'\n<!-- DPS-PROGRESSION:end -->',s,flags=re.S);assert n==1
    for tree,slug in SLUGS.items():
        alt=f'{NAMES[tree]}, {data["totals"]["ordinary"][tree]} AP: selected ordinary-life ranks and purchase levels. Guide planner visualization; not in-game.'
        image_name={'Harper':'harper-tier-clarification','HW':'hw-rank-clarification','DWS':'dws-rank-clarification','AA':'aa-current-tree'}.get(tree,'dps-'+slug)
        fig=f'<figure class="tree tree-current"><a href="img/{image_name}.png" aria-label="Enlarge {NAMES[tree]} purchase map"><img src="img/{image_name}.png" alt="{alt}" loading="lazy" style="width:min(100%,900px);height:auto"></a><figcaption>{alt} <a href="enhancement-planner.html#tree-{slug}">Accessible text map</a>; click image to zoom.</figcaption></figure>'
        s,n=re.subn(r'<!-- DPS-TREE-'+slug+r':start -->.*?<!-- DPS-TREE-'+slug+r':end -->','<!-- DPS-TREE-'+slug+':start -->\n'+fig+'\n<!-- DPS-TREE-'+slug+':end -->',s,flags=re.S);assert n==1
    return s
if __name__=='__main__':
    data=load();p=ROOT/'index.html';p.write_text(render(p.read_text(),data));(ROOT/'enhancement-planner.html').write_text(planner(data))
