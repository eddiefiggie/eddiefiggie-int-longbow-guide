"""Maintained hybrid recipe transcribed from authorized transfer, not a solver replay."""
from pathlib import Path
from hashlib import sha256
from html import escape as h
from collections import Counter
import json
import re
from doubleshot_accounting import render as doubleshot_render
from audit12_accounting import qualification
from sinew_rocard import AUDIT_STYLE, AUDIT_NAV, cells, table, listing

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'hybrid-transfer-v1'
SOURCE = 'evidence/hybrid-component-transfer-2026-11-28.json'
SOURCE_SHA256 = 'f80adc343c4b7640e050e52cb8cf7be8e9c9356a68563605782ec53e5adf9623'

def validate_catalog(source):
    rows=source['catalog_rows']
    if Counter(r['category'] for r in rows)!=Counter(Gear=13,Augment=34,Filigree=15,Craft=12,Prerequisite=9):
        raise ValueError('Incomplete component catalog')
    filigrees=[r for r in rows if r['category']=='Filigree']
    expected={"BowLegendary Demogorgon's Sinew":10,"ArtifactRocard, Champion's Cuffs":5}
    if Counter(r['host'] for r in filigrees)!=Counter(expected):
        raise ValueError('Wrong filigree host allocation')
    if len({r['component'] for r in filigrees})!=15:
        raise ValueError('Duplicate selected filigree')

def validate(data):
    def require(ok, message):
        if not ok: raise ValueError(message)
    require(data.get('schema') == SCHEMA, 'Unsupported hybrid schema')
    require(data['selection'] == {'status':'transfer-derived-not-replayed','certified_mechanics':False,'full_kit_ml':36}, 'Evidence status drift')
    require(data['provenance'] == {'path':SOURCE,'sha256':SOURCE_SHA256}, 'Provenance drift')
    raw=(ROOT/SOURCE).read_bytes()
    require(sha256(raw).hexdigest()==SOURCE_SHA256, 'Source transfer changed')
    source=json.loads(raw)
    validate_catalog(source)
    for key in ['items','reported_totals','limitations','reported_contributors','reported_overlap_notes']: require(data[key]==source[key], key+' differs from transfer')
    for stat, rows in data['reported_contributors'].items():
        require(sum(r['value'] for r in rows)==data['reported_totals'][stat], 'Transferred sum mismatch: '+stat)
        require(len({r['type'] for r in rows})==len(rows), 'Duplicate counted bonus type: '+stat)
    items=data['items']
    require(len(items)==len({i['id'] for i in items})==13, 'Thirteen distinct items required')
    require(Counter(i['slot'] for i in items)==Counter(['Main Hand','Armor','Helmet','Goggles','Necklace','Trinket','Cloak','Belt','Ring','Ring','Gloves','Boots','Bracers']), 'Slot occupancy changed')
    require([i['id'] for i in items if i['minor_artifact']]==["Rocard, Champion's Cuffs"], 'Sole artifact changed')
    require(data['augment_sets']==[] and data['quiver'] is None, 'Unselected augment sets/quiver')
    for i in items:
        require(i['filled_ml']==max([i['base_ml']]+[s['ml'] for s in i['sockets']]), 'Effective ML mismatch')
        require(len(i['sockets'])==len({s['color'] for s in i['sockets']}), 'Duplicate socket')
    count=sum(len(i['sockets']) for i in items)
    require(count==34 and max(i['filled_ml'] for i in items)==36, 'Incomplete selected fills/level')
    return dict(items=13,artifacts=1,sockets=count,occupied=count,certified_mechanics=False)

def limits(data):
    return '<p class="note">Gear bonuses below exclude character stats and filigrees. Healing Amplification +63 procurement remains conditional; follow the listed crafting prerequisites and irreversible steps.</p>'

def markdown_links(text):
    pattern=r'\[([^]]+)\]\((?:<([^>]+)>|([^)]*))\)'
    out=[];pos=0
    for match in re.finditer(pattern,text):
        out.append(h(text[pos:match.start()]));url=match[2] or match[3]
        out.append('<a href="'+h(url,quote=True)+'">'+h(match[1])+'</a> ');pos=match.end()
    return ''.join(out)+h(text[pos:])

def rich_listing(values):
    return '<ul>'+''.join('<li>'+markdown_links(v)+'</li>' for v in values)+'</ul>' if values else 'None selected'

CRAFT_EFFECTS = {'Dolorous Silencer (legendary)':'2 Profane Sneak Attack Dice','Melancholic Plating (legendary)':'160 Enhancement Fortification','Miserable: Legendary Armor Piercing':'5 Legendary Armor-Piercing','Woeful: Quality Seeker':'3 Quality Seeker','Dolorous Quality Accuracy (legendary)':'5 Quality Accuracy','Melancholic Doubleshot (legendary)':'9 Enhancement Doubleshot'}

def recipe_rows(data):
    rows=[]
    for i in data['items']:
        crafts=[c['name']+(' ('+CRAFT_EFFECTS[c['name']]+')' if c['name'] in CRAFT_EFFECTS else '')+' — '+c['acquisition'] for c in i['crafts']]
        fills=[s['color']+': '+s['fill']+' (ML'+str(s['ml'])+')' for s in i['sockets']]
        rows.append(cells([h(i['slot']),'<a href="'+h(i['wiki_url'],quote=True)+'">'+h(i['id'])+'</a>'+(' — sole Minor Artifact' if i['minor_artifact'] else ''),str(i['base_ml'])+' → '+str(i['filled_ml']),rich_listing(crafts),listing(fills)]))
    return rows

def component_name(text):
    return text.split('](',1)[0].lstrip('[')

def render_filigrees(data):
    source=json.loads((ROOT/SOURCE).read_text())
    validate_catalog(source)
    rows=[r for r in source['catalog_rows'] if r['category']=='Filigree']
    counts=Counter('Bow' if r['host'].startswith('Bow') else 'Artifact' for r in rows)
    if counts != Counter(Bow=10,Artifact=5) or len({r['component'] for r in rows}) != 15:
        raise ValueError('Filigree plan must contain ten bow and five artifact distinct fills')
    plan=[cells([h('Bow' if r['host'].startswith('Bow') else 'Rocard artifact'),h(component_name(r['component'])),markdown_links(r['acquisition'])]) for r in rows]
    prereqs=[component_name(r['component'])+' — '+r['acquisition'] for r in source['catalog_rows'] if r['category']=='Prerequisite']
    return '<h4>Separate 15-filigree plan</h4><p>This plan is excluded from the gear totals above. Spines 4 / Crackshot 4 / Wildhunter 4 / Long Shadow 3; the raid dual filigree counts toward Spines and Wreath. Long Shadow’s two bonus imbue dice belong to the selected finished filigree layout, separate from the gear-only four imbue dice. Before filigrees the ordinary Neutral build has 12 bonus / 13 active dice; finished with this set it has 14 / 15 (Chaotic 16 / 17). Keep-INT Scourge has two fewer. Check the required rarity and set activation on your character.</p>'+table('Ten bow and five artifact filigrees',['Host','Selected filigree','Where to get it'],plan)+'<h4>Construction and sentience prerequisites</h4><p>Bow: ordinary sentient jewel, 210,000 sentient XP and Dream, Memory and Logic sparks for ten slots. Rocard: feed 10,000 artifact XP directly for five slots; no jewel or sparks. <a href="https://ddowiki.com/index.php?oldid=704408">Minor Artifact</a>; <a href="https://ddowiki.com/index.php?oldid=704141">Sentient Weapon</a>.</p>'+rich_listing(prereqs)

def render_recipe(data):
    validate(data)
    return ('<section id="wisdom-loadout-selection" aria-labelledby="wisdom-loadout-title"><h3 id="wisdom-loadout-title">Hybrid Monolith / Sinew–Rocard kit</h3><p><span class="tag">FINISHED LEVEL 36</span> Thirteen equipped items, distinct rings, Rocard sole Minor Artifact, 34 selected augment fills; no quiver credited. Legendary Sun/Moon versions are selected. Paralyzing retained.</p><p class="note"><strong>Alignment:</strong> Sinew imposes one negative level on a Lawful wearer.</p>'
            +table('Exact hybrid equipment, crafts and selected socket fills',['Slot','Item','Base → finished ML','Selected crafts / construction','Selected sockets'],recipe_rows(data))
            +'<p><strong>Set:</strong> Legendary Eyes of the Black Earth and Legendary The Earth and the Sky activate the two-piece Legendary Temple’s Monolith. No augment-set bonus is credited.</p><p><strong>Permanent preparation:</strong> Nearly Complete selects Volley’s item-listed Enhancement INT +16 (generic table +15; gear INT33/32), Divinity Insight INT +7 and Queen Insight CON +7 (25 Legendary Abyssal Gems each); another copy is needed to change a completed choice. Construct the Compass from the Legendary precursor, catalyst and five gems; remove precursor augments before consumption. Rocard selects Quality INT +3, and Ophael Quality CON +3. The six Viktranium fills need 225 each of the four common Legendary Bleak materials, 100 Wires, 100 Transformers and 50 raid-only Mementos; Miserable/Woeful require the Wicked device. Use a Viktranium Pick to preserve replaced fills.</p>'
            +render_filigrees(data)+'</section>')

ACQUISITION_START = '<!-- hybrid-acquisition:start -->'
ACQUISITION_END = '<!-- hybrid-acquisition:end -->'

def render_acquisition(data):
    validate(data)
    source=json.loads((ROOT/SOURCE).read_text())
    rows=[cells([h(r['category']),markdown_links(r['component']),h(r['host']),h(r['minimum_level']),markdown_links(r['acquisition'])]) for r in source['catalog_rows']]
    return '<section id="endgame-selected-acquisition" aria-labelledby="endgame-selected-acquisition-title"><h4 id="endgame-selected-acquisition-title">Hybrid farming, construction and acquisition</h4><p>Use the checklist for items, augments, crafts and sentience prerequisites. Healing Amplification +63 and some ML36 augment vendors remain unconfirmed. Item equip level differs from quest level. Festive diamonds require seasonal availability or trade.</p>'+table('Equipment and crafting checklist',['Category','Component','Host / slot','Component ML','Where to get it'],rows)+'</section>'

def acquisition_link(data):
    validate(data)
    return '<section id="endgame-selected-acquisition" aria-labelledby="endgame-selected-acquisition-title"><h4 id="endgame-selected-acquisition-title">Endgame farming checklist</h4><p><a href="endgame-acquisition.html">Open the complete farming and crafting reference</a>: all 83 items, augments, crafts, filigrees and prerequisites, with locations and source links. Healing Amplification +63 and some ML36 augment vendors remain unconfirmed; Festive diamonds need seasonal availability or trade.</p></section>'

def acquisition_page(data):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>INTiana endgame farming checklist</title><style>'+AUDIT_STYLE+'body{max-width:1100px;margin:auto;padding:1rem}table{width:100%}td{overflow-wrap:anywhere}@media(max-width:600px){table{font-size:.82rem}}@page{margin:12mm}@media print{:root{color-scheme:light;background:white;color:black}a{color:black}body{padding:0;background:white;color:black}table{font-size:9pt}th,td{background:white;color:black}.tw{overflow:visible}tr{break-inside:avoid}}</style></head><body><nav><a href="index.html#endgame-selected-acquisition">Back to the Guide</a> · <a href="index.html#wisdom-loadout-selection">Exact equipped recipe</a></nav><h1>Endgame farming checklist</h1><p>On a narrow screen, scroll the table sideways to see acquisition locations.</p>'+render_acquisition(data)+'</body></html>'

def replace_acquisition(html,data):
    if ACQUISITION_START not in html:
        start=html.index('<section id="endgame-selected-acquisition"')
        end=html.index('</section>',start)+len('</section>')
        return html[:start]+ACQUISITION_START+'\n'+acquisition_link(data)+'\n'+ACQUISITION_END+html[end:]
    start=html.index(ACQUISITION_START)+len(ACQUISITION_START)
    end=html.index(ACQUISITION_END,start)
    return html[:start]+'\n'+acquisition_link(data)+'\n'+html[end:]

def total_rows(data):
    rows=[]
    for k,v in data['reported_totals'].items():
        qualified=qualification(k)
        value,note=qualified if qualified else (str(v),h('; '.join(str(r['value'])+' '+r['type']+' — '+r['source'] for r in data['reported_contributors'][k]) or 'No contribution from this gear; character bonuses are separate'))
        rows.append(cells([h(k),value,note]))
    return rows

def render_priorities(data):
    validate(data)
    return '<section id="current-affix-priority"><h3 id="current-affix-priority-title"><span id="affix-priority">Gear bonus totals</span></h3><p>These estimated gear-only bonuses exclude filigrees, feats, enhancements, ranks, ability modifiers and buffs. Same-type bonuses can overlap.</p>'+table('Estimated gear bonuses',['Bonus','Gear total','Contributors'],total_rows(data))+'</section>'

def render_onepage_rows(data):
    validate(data)
    return '<tr data-loadout-summary="priority"><th scope="row">Gear priorities</th><td><a href="#current-affix-priority">Gear bonuses</a>, separate from character stats, buffs and filigrees.</td></tr>\n<tr data-loadout-summary="kit"><th scope="row">Endgame kit</th><td><a href="#wisdom-loadout-selection">Hybrid Monolith / Sinew–Rocard</a>, finished ML36; 13 items, distinct rings, Rocard sole artifact; no quiver or augment-set credit. Gear-only RP44, DS35, INT33 (32 under the generic craft), Deadly27, AP38, Spellcraft39; separate filigrees excluded. Sinew gives Lawful wielders one negative level; HA63 procurement remains conditional.</td></tr>'

def audit_summary(data):
    validate(data)
    return '<!-- selected-stacking-summary:start --><section id="selected-stacking-summary"><h3 id="selected-stacking-title">Using the gear totals</h3>'+limits(data)+'<p>See <a href="#current-affix-priority">the gear-bonus table</a> for each value and its contributing bonus types.</p></section><!-- selected-stacking-summary:end -->'

def audit_detail(data):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hybrid gear evidence audit</title><style>'+AUDIT_STYLE+'</style></head><body><nav>'+AUDIT_NAV+'</nav><h1>Hybrid gear evidence audit</h1>'+audit_summary(data).replace('href="#current-affix-priority"', 'href="index.html#current-affix-priority"')+'<h2 id="components">Selected components</h2>'+'<p>Current corrections: conservative Seeker 25 (30 only if the conflicting helm effect is truly Exceptional); Ophael adds 27 qualifying sneak damage and 18 qualifying hit; Vest MDB20 is base armor, not an additive modifier. <a href="docs/knowledge-base/AUDIT-11-29-26.12.md">Full audit and source limitations</a>.</p>'+table('Transferred exact recipe',['Slot','Item','Base → finished ML','Crafts','Fills'],recipe_rows(data))+'<h3>Reported overlaps</h3>'+listing(data['reported_overlap_notes'])+'<h2 id="unverified">Unverified log</h2>'+listing([('During the Nov 28 transfer, direct Wiki access was unavailable; the Nov 29 Doubleshot sources below were checked directly.' if note.startswith('Current direct DDO Wiki access was blocked.') else note) for note in data['limitations']])+'<p id="gap-survival-whole-build">Whole-character survival and effective Dodge/mitigation caps remain unverified.</p><section id="gap-whole-build-doubleshot">'+doubleshot_render(include_past_life_reference=True)+'</section><h2 id="rules">Rules and evidence boundary</h2><p>Validation checks exact source transcription, 13 distinct equipment identities, slots, 34 fills, effective ML36, one artifact, and exclusion of quiver and augment sets. Displayed contributor sums and unique counted types are checked against the transferred totals. This arithmetic is not a new source-qualified mechanics or interaction proof. Historical positive stacking proofs remain preserved for their own selections.</p><h2 id="sources">Source receipts</h2><p><a href="'+SOURCE+'">Sanitized source transfer</a> contains the 83-row acquisition catalog, selected recipe and transferred totals; it is not the raw optimizer output. <a href="tools/fixtures/wisdom-loadout/selection.json">Maintained recipe and original transfer totals</a>. <a href="evidence/sinew-rocard-report-extract-2026-11-18.json">Historical Sinew–Rocard report</a> remains unchanged.</p></body></html>'

def build_audit(data):
    validate(data)
    (ROOT/'endgame-stacking-audit.html').write_text(audit_detail(data))
    (ROOT/'endgame-acquisition.html').write_text(acquisition_page(data))
    path=ROOT/'index.html';text=path.read_text();start=text.index('<!-- selected-stacking-summary:start -->');end=text.index('<!-- selected-stacking-summary:end -->',start)+len('<!-- selected-stacking-summary:end -->')
    path.write_text(text[:start]+audit_summary(data)+text[end:])
