"""Maintained hybrid recipe transcribed from authorized transfer, not a solver replay."""
from pathlib import Path
from hashlib import sha256
from html import escape as h
from collections import Counter
import json
import re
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
    return '<p class="note"><strong>Transferred model; review guidance.</strong> Maintained records reproduce the selected recipe and source-reported gear totals. Structural checks do not certify mechanics or reproduce the optimizer.</p>'+listing(data['limitations'])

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
    return '<h4>Separate 15-filigree plan</h4><p>This plan is excluded from the gear totals above. Spines 4 / Crackshot 4 / Wildhunter 4 / Long Shadow 3; the raid dual filigree counts toward Spines and Wreath. Long Shadow’s two bonus imbue dice are conditional and are not added to the reported gear-only four imbue dice. Individual effects, rarity and in-game activation are not independently certified here.</p>'+table('Ten bow and five artifact filigrees',['Host','Selected filigree','Reported acquisition'],plan)+'<h4>Construction and sentience prerequisites</h4><p>Bow: ordinary sentient jewel, 210,000 sentient XP and Dream, Memory and Logic sparks for ten slots. Rocard: feed artifact XP directly for five slots; no artifact sparks.</p>'+rich_listing(prereqs)

def render_recipe(data):
    validate(data)
    return ('<section id="wisdom-loadout-selection" aria-labelledby="wisdom-loadout-title"><h3 id="wisdom-loadout-title">Hybrid Monolith / Sinew–Rocard kit</h3><p><span class="tag">TRANSFERRED MODEL · FINISHED ML36</span> Thirteen equipped items, distinct rings, Rocard sole Minor Artifact, 34 selected augment fills; no quiver credited. Legendary Sun/Moon versions are selected. Paralyzing retained.</p><p class="note"><strong>Alignment:</strong> Sinew imposes one negative level on a Lawful wearer.</p>'
            +table('Exact hybrid equipment, crafts and selected socket fills',['Slot','Item','Base → finished ML','Selected crafts / construction','Selected sockets'],recipe_rows(data))
            +'<p><strong>Set:</strong> Legendary Eyes of the Black Earth and Legendary The Earth and the Sky activate the two-piece Legendary Temple’s Monolith. Tempest is not active. No augment-set bonus is credited.</p><p><strong>Permanent preparation:</strong> Nearly Complete selects Volley Enhancement INT +16, Divinity Insight INT +7 and Queen Insight CON +7 (25 Legendary Abyssal Gems each); another copy is needed to change a completed choice. Construct the Compass from the Legendary precursor, catalyst and five gems; remove precursor augments before consumption. Rocard now selects Quality INT +3, and Ophael Quality CON +3. The six Viktranium fills need 225 each of the four common Legendary Bleak materials, 100 Wires, 100 Transformers and 50 raid-only Mementos; Miserable/Woeful require the Wicked device. Use a Viktranium Pick to preserve replaced fills.</p>'
            +render_filigrees(data)+limits(data)+'<p><a href="'+SOURCE+'">Transferred component and acquisition record</a> · <a href="endgame-stacking-audit.html">Current evidence audit</a>. Earlier Sinew–Rocard and Quickblade records remain historical; their item selections and proofs are not carried into this kit.</p></section>')

ACQUISITION_START = '<!-- hybrid-acquisition:start -->'
ACQUISITION_END = '<!-- hybrid-acquisition:end -->'

def render_acquisition(data):
    validate(data)
    source=json.loads((ROOT/SOURCE).read_text())
    rows=[cells([h(r['category']),markdown_links(r['component']),h(r['host']),h(r['minimum_level']),markdown_links(r['acquisition'])]) for r in source['catalog_rows']]
    return '<section id="endgame-selected-acquisition" aria-labelledby="endgame-selected-acquisition-title"><h4 id="endgame-selected-acquisition-title">Hybrid farming, construction and acquisition</h4><p>The transferred catalog contains 13 gear pieces, 34 augment fills, 15 filigrees, 12 crafts/construction entries and nine prerequisites. Acquisition references are source-reported, not a promise of current stock or ownership. In particular HA63 and unspecified ML36 augment vendors remain unverified; item equip level is distinct from quest level. Festive diamonds require their listed seasonal source or trade availability.</p>'+table('Hybrid component acquisition catalog',['Category','Component','Host / slot','Component ML','Reported acquisition'],rows)+'</section>'

def replace_acquisition(html,data):
    if ACQUISITION_START not in html:
        start=html.index('<section id="endgame-selected-acquisition"')
        end=html.index('</section>',start)+len('</section>')
        return html[:start]+ACQUISITION_START+'\n'+render_acquisition(data)+'\n'+ACQUISITION_END+html[end:]
    start=html.index(ACQUISITION_START)+len(ACQUISITION_START)
    end=html.index(ACQUISITION_END,start)
    return html[:start]+'\n'+render_acquisition(data)+'\n'+html[end:]

def total_rows(data):
    return [cells([h(k),str(v),h('; '.join(str(r['value'])+' '+r['type']+' — '+r['source'] for r in data['reported_contributors'][k]) or 'No modeled contribution; not a complete character value')]) for k,v in data['reported_totals'].items()]

def render_priorities(data):
    validate(data)
    return '<section id="current-affix-priority"><h3 id="current-affix-priority-title">Hybrid model contributions</h3><p>The transferred finite model reports 54 optimal stages (dataset prefix 52a3974e). This implementation does not replay that search or infer an unpublished complete priority query. These gear-only values exclude the separate filigree plan and all character contributions.</p>'+table('Reported hybrid contributions',['Affix','Reported value','Transferred contributors'],total_rows(data))+'</section>'

def render_onepage_rows(data):
    validate(data)
    return '<tr data-loadout-summary="priority"><th scope="row">Gear priorities</th><td><a href="#current-affix-priority">Hybrid reported contributions</a>; finite transferred model, no optimizer replay or global optimum claim.</td></tr>\n<tr data-loadout-summary="kit"><th scope="row">Endgame kit</th><td><a href="#wisdom-loadout-selection">Hybrid Monolith / Sinew–Rocard</a>, finished ML36; 13 items, distinct rings, Rocard sole artifact; no quiver or augment-set credit. Gear-only RP44, DS35, INT33, Deadly27, AP38, Spellcraft39; separate filigrees excluded. Sinew gives Lawful wielders one negative level; HA63 procurement remains conditional.</td></tr>'

def audit_summary(data):
    validate(data)
    return '<!-- selected-stacking-summary:start --><section id="selected-stacking-summary"><h3 id="selected-stacking-title">Hybrid transferred-model audit</h3>'+limits(data)+table('Reported hybrid gear contributions',['Affix','Reported value','Transferred contributors'],total_rows(data))+'<p><a href="endgame-stacking-audit.html">Components, source boundaries and unresolved checks</a>. Former Sinew–Rocard and Quickblade totals describe historical recipes only.</p></section><!-- selected-stacking-summary:end -->'

def audit_detail(data):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hybrid gear evidence audit</title><style>'+AUDIT_STYLE+'</style></head><body><nav>'+AUDIT_NAV+'</nav><h1>Hybrid gear evidence audit</h1>'+audit_summary(data)+'<h2 id="components">Selected components</h2>'+table('Transferred exact recipe',['Slot','Item','Base → finished ML','Crafts','Fills'],recipe_rows(data))+'<h3>Reported overlaps</h3>'+listing(data['reported_overlap_notes'])+'<h2 id="unverified">Unverified log</h2>'+listing(data['limitations'])+'<p id="gap-survival-whole-build">Whole-character survival and effective Dodge/mitigation caps remain unverified.</p><p id="gap-whole-build-doubleshot">Whole-character Doubleshot, weapon damage, imbue scaling and target DPS remain unverified. Gear totals exclude filigrees and do not establish combat performance.</p><h2 id="rules">Rules and evidence boundary</h2><p>Validation checks exact source transcription, 13 distinct equipment identities, slots, 34 fills, effective ML36, one artifact, and exclusion of quiver and augment sets. Displayed contributor sums and unique counted types are checked against the transferred totals. This arithmetic is not a new source-qualified mechanics or interaction proof. Historical positive stacking proofs remain preserved for their own selections.</p><h2 id="sources">Source receipts</h2><p><a href="'+SOURCE+'">Sanitized source transfer</a> contains the 83-row acquisition catalog, selected recipe and transferred totals; it is not the raw optimizer output. <a href="tools/fixtures/wisdom-loadout/selection.json">Current maintained manifest</a>. <a href="evidence/sinew-rocard-report-extract-2026-11-18.json">Historical Sinew–Rocard report</a> remains unchanged.</p></body></html>'

def build_audit(data):
    validate(data)
    (ROOT/'endgame-stacking-audit.html').write_text(audit_detail(data))
    path=ROOT/'index.html';text=path.read_text();start=text.index('<!-- selected-stacking-summary:start -->');end=text.index('<!-- selected-stacking-summary:end -->',start)+len('<!-- selected-stacking-summary:end -->')
    path.write_text(text[:start]+audit_summary(data)+text[end:])
