"""Required content/version gate for the downloadable endgame reference."""
from pathlib import Path
from hashlib import sha256
import json,re,ast
from collections import Counter
from pypdf import PdfReader
from field_guide_data import collect, skill_timing
ROOT=Path(__file__).resolve().parents[1]
def normal(text):
    return re.sub(r'\s+',' ',text).replace('’',"'").strip()
def check_selected_rows(text,facts):
    assert skill_timing(facts) in text, 'PDF skill timing differs from Scourge schedule'
    for row in facts['heroic_feats']+facts['epic_feats']:
        assert normal(row[0]+' '+row[1]) in text,('PDF feat level/pick',row)
    # Tree headings delimit each set of rows in PDF reading order.
    ordered=[('HW','Horizon Walker','AP'),('DWS','Deepwood Stalker','AP'),('Harper','Harper Agent','AP'),('AA','Arcane Archer','AP'),('Shiradi','Shiradi','DP'),('Shadowdancer','Shadowdancer','DP'),('Fatesinger','Fatesinger','DP')]
    headings=[name+' · '+str(sum(n['cost'] for n in facts['trees'][tree]))+' '+unit for tree,name,unit in ordered]
    for idx,(tree,_,_) in enumerate(ordered):
        assert headings[idx] in text,('PDF tree budget heading',headings[idx])
        start=text.index(headings[idx])
        end=text.index(headings[idx+1],start) if idx+1<len(headings) else text.index('Read the table',start)
        block=text[start:end]
        for n in facts['trees'][tree]:
            tier='C' if n['tier'] in ('Core',0) else str(n['tier'])
            label=' '.join([tier,n['name'],str(n['selected'])+'/'+str(n['max_ranks']),str(n['cost'])])
            assert normal(label) in block,('PDF selected tree/tier/name/rank/cost',tree,label)
    # Bind fills to their host row, not merely somewhere on the page.
    order=['Main Hand','Armor','Helmet','Goggles','Necklace','Trinket','Cloak','Belt','Bracers','Gloves','Boots','Ring']
    items=sorted(facts['items'],key=lambda i:order.index(i['slot']))
    for idx,item in enumerate(items):
        start=text.index(normal(item['id']))
        end=text.index(normal(items[idx+1]['id']),start) if idx+1<len(items) else text.index('* Higher-level augment',start)
        row=text[start:end]
        ml=str(item['filled_ml'])+('*' if item['filled_ml']>item['base_ml'] else '')
        assert ml in row,('PDF item finished ML',item['id'])
        for sock in item['sockets']:
            label=sock['color']+': '+sock['fill'].replace('(Legendary)','(Leg.)')+' ['+str(sock['ml'])+']'
            assert normal(label) in row,('PDF host/socket/fill/ML',item['id'],label)
    return True

def check_navigation(pdf):
    titles=['Cover','Start, feats and skills','Enhancements and destinies','Endgame equipment']
    assert len(pdf.outline)==4, 'PDF requires four section bookmarks'
    for i,(outline,title) in enumerate(zip(pdf.outline,titles)):
        assert outline['/Title']==title, 'PDF bookmark label'
        assert pdf.get_destination_page_number(outline)==i, 'PDF bookmark destination'
    assert pdf.page_mode=='/UseOutlines', 'PDF should open with bookmarks available'
    for page in pdf.pages[1:]:
        links=[a.get_object() for a in page.get('/Annots',[]) if a.get_object().get('/Dest') is not None]
        assert len(links)==4, 'PDF requires four section tabs per reference page'
        for i,(link,title) in enumerate(zip(links,titles)):
            assert pdf.get_page_number(link['/Dest'][0].get_object())==i, 'PDF tab destination'
            assert list(link['/Rect'])==[28+i*169,966,185+i*169,990], 'PDF tab hit area'
            assert link.get('/Contents')=='Go to '+title+' (page '+str(i+1)+')', 'PDF tab accessible label'
        text=page.extract_text()
        for label in ('Cover','Start / feats','Trees','Gear'):
            assert label in text, 'PDF visible section tab'
    return True

def check(root=ROOT):
    m=json.loads((root/'field-guide-manifest.json').read_text());facts=collect(root)
    for k,v in facts.items():assert m[k]==v, ('Stale PDF fact/source',k)
    assert m['generator_sha256']==sha256((root/'tools/build_field_guide.py').read_bytes()).hexdigest(),'Stale PDF generator'
    raw=(root/'field-guide.pdf').read_bytes()
    assert m['pdf_sha256']==sha256(raw).hexdigest(),'PDF bytes differ from checked output'
    pdf=PdfReader(root/'field-guide.pdf');assert len(pdf.pages)==4,'Scourge field guide must have four pages'
    text=normal(' '.join(p.extract_text() or '' for p in pdf.pages))
    assert m['build'] in text and m['build'] in str(pdf.metadata),'PDF version'
    check_selected_rows(text,facts)
    for route in ('scourge',):
        counts=Counter(facts['skills']['routes'][route])
        for cls,amount in counts.items():assert f'{cls} {amount}' in text,('PDF class split',route,cls,amount)
    for item in facts['items']:
        assert normal(item['id']) in text,('PDF item',item['id'])
        for sock in item['sockets']:
            assert normal(sock['fill'].replace('(Legendary)','(Leg.)')) in text,('PDF socket',sock)
    totals=facts['totals']
    labels={'Ranged Power':'RP ', 'Doubleshot':'DS ', 'Intelligence':'INT +', 'Constitution':'CON +', 'Wisdom':'WIS +', 'Deadly':'Deadly ', 'Seeker':'Seeker ', 'Armor-Piercing':'Armor-Piercing ', 'Accuracy':'Accuracy ', 'Sneak Attack Dice':'Sneak dice +', 'Imbue Dice':'Imbue dice +', 'Spot':'Spot +', 'Spellcraft':'Spellcraft +', 'Physical Sheltering':'PRR ', 'Magical Sheltering':'MRR ', 'Fortification':'Fortification ', 'Dodge':'Dodge ', 'Healing Amplification':'HA '}
    for affix,label in labels.items():assert label+str(totals[affix]) in text,('PDF total',affix)
    code=ast.parse((root/'tools/build_field_guide.py').read_text())
    crafts=next(ast.literal_eval(n.value) for n in code.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='crafts' for t in n.targets))
    for item in facts['items']:
        if item['id'] in crafts:
            for line in crafts[item['id']].split('<br/>'):assert normal(line) in text,('PDF craft',item['id'],line)
    for host in ('Bow','Artifact'):
        groups={}
        for f in facts['filigrees']:
            if f['host']==host:
                name,value=f['name'].split(': ',1);groups.setdefault(name,[]).append(value)
        for name,values in groups.items():
            assert normal(name+': '+'; '.join(values)) in text,('PDF filigrees',host,name)
    assert '11 effective trained' in text and 'optional 11.5 purchased' in text,'PDF skill cap distinction'
    assert 'CON 16' in text and 'cost 32 points; leave the other four flexible' in text,'PDF CON point buy'
    assert 'Seeker25; 30 only if' in text,'PDF Seeker conflict'
    assert 'INT33 uses Volley16; generic craft15 gives32' in text,'PDF INT conflict'
    assert 'Ophael: +18 qualifying hit / +27 damage' in text,'PDF qualifying sneak damage'
    assert 'Vest base MDB20' in text,'PDF base armor cap distinction'
    assert 'Neutral 14/15; Chaotic 16/17, including selected Long Shadow' in text,'PDF selected finished imbue dice'
    assert 'R10 field experience' in text and 'Repeat first-time Reaper XP' in text,'PDF purpose'
    for page in pdf.pages[1:]:
        assert 'View the full online guide ↗' in (page.extract_text() or ''),'Missing visible PDF return label'
        links=[a.get_object().get('/A',{}).get('/URI') for a in page.get('/Annots',[])]
        assert m['return_url'] in links,'Missing PDF return link'
        targets=[a.get_object() for a in page.get('/Annots',[]) if a.get_object().get('/A',{}).get('/URI')==m['return_url']]
        assert any(list(a['/Rect'])==[410,7,692,25] for a in targets),'PDF return button hit area'
    check_navigation(pdf)
    html=(root/'index.html').read_text()
    assert re.search(r'<a href="field-guide.pdf" download>Download Field Guide \(PDF\)</a>',html),'Download button'
    assert html.index('Download Field Guide')<html.index('id="the-build-in-one-page"'),'Button must follow title'
    return True
if __name__=='__main__':
    check();print('Four-page Scourge PDF source/content/version/link gate passed.')
