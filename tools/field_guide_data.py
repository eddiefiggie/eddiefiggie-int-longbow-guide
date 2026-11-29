"""Preparation only: derive PDF tree and gear facts from maintained Guide inputs."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json,sys,re
from html import unescape
from audit12_accounting import current_totals, RECEIPT
from skill_sync import schedule, validate

def skill_timing(facts):
    m=facts['scourge_skill_milestones']
    targets=facts['skills']['secondary_targets']
    return f"Open Lock/Tumble catch up at {m['Open Lock/Tumble']}; Jump {targets['Jump']} at {m['Jump']} and Listen {targets['Listen']} at {m['Listen']}."

def collect(root):
    def read(path):return json.loads((root/path).read_text())
    paths=['tools/fixtures/wisdom-loadout/selection.json','tools/fixtures/dps-enhancements/selection.json','tools/fixtures/tree-source-review/reference.json','tools/fixtures/tree-source-review/destiny-purchases.json','tools/fixtures/skill-sync/selection.json']
    gear,ap,ref,dp,skills=[read(p) for p in paths]
    trees={}
    counts=Counter(k for row in ap['paths']['scourge_dps'] for k in row)
    for key,n in counts.items():
        p=ap['catalog'][key]
        trees.setdefault(p['tree'],[]).append({'id':key,'name':p['label'],'tier':p['tier'],'selected':n,'max_ranks':p['max_ranks'],'cost':sum(p.get('rank_costs',[p['cost']]*p['max_ranks'])[:n])})
    counts=Counter()
    for keys in dp['baseline'].values():
        for key in keys:
            counts[key.lstrip('-')]+= -1 if key.startswith('-') else 1
    for key,n in counts.items():
        if not n:continue
        p=ref['nodes'][key];name=p['name']+(': '+p['selector'] if p.get('selector') else '')
        trees.setdefault(p['tree'],[]).append({'id':key,'name':name,'tier':p['tier'],'selected':n,'max_ranks':p['max_ranks'],'cost':sum(p['rank_costs'][:n])})
    catalog_path='evidence/hybrid-component-transfer-2026-11-28.json'
    catalog=read(catalog_path)['catalog_rows']
    filigrees=[{'host':'Bow' if row['host'].startswith('Bow') else 'Artifact','name':row['component'].split(']')[0][1:]} for row in catalog if row['category']=='Filigree']
    paths.append(catalog_path)
    paths.append(RECEIPT)
    paths.extend(['tools/skill_sync.py','evidence/skill-sync-sources-2026-11-29.json'])
    skill_rows=schedule(skills['routes']['scourge'],selection=skills)
    validate(skill_rows,skills['routes']['scourge'],selection=skills)
    catchup=next(row['level'] for i,row in enumerate(skill_rows) if all(all(r['ranks'][k]==r['level']+3 for k in ('Open Lock','Tumble')) for r in skill_rows[i:]))
    skill_milestones={'Open Lock/Tumble':catchup,**{k:next(row['level'] for row in skill_rows if row['ranks'][k]>=v) for k,v in skills['secondary_targets'].items()}}
    html=(root/'index.html').read_text()
    stamp=re.search(r'class="build-date">build ([^<]+)',html)[1]
    def table_rows(anchor):
        tail=html[html.index('id="'+anchor+'"'):]
        table=re.search(r'<table\b.*?</table>',tail,re.S)[0]
        rows=[]
        for row in re.findall(r'<tr>.*?</tr>',table,re.S):
            cols=[unescape(re.sub(r'<[^>]+>','',v)).strip() for v in re.findall(r'<td[^>]*>(.*?)</td>',row,re.S)]
            if cols:rows.append(cols)
        return rows
    heroic=table_rows('aasimar-scourge-feats')[:7]
    epic=table_rows('epic-and-legendary-feats')
    return {'scourge_skill_milestones':skill_milestones,'audience':'Aasimar Scourge', 'ap_path':'scourge_dps', 'ap_conditional_path':'scourge_keep_int', 'filigrees':filigrees,'heroic_feats':[v[:3] for v in heroic], 'epic_feats':[v[:2] for v in epic], 'build':stamp,'sources':{p:sha256((root/p).read_bytes()).hexdigest() for p in paths},'items':gear['items'],'totals':current_totals(gear),'trees':trees,'skills':skills,'dp_extension':dp['extension']}
if __name__=='__main__':
    print(json.dumps(collect(Path(sys.argv[1])),indent=2))
