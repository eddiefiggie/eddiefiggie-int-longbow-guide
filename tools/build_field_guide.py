import json, os, re, tempfile
from pathlib import Path
from datetime import datetime
from hashlib import sha256
from field_guide_data import collect
ROOT=Path(__file__).resolve().parents[1]
FACTS=collect(ROOT)
BUILD=FACTS["build"]
BUILD_DATE=datetime.strptime(BUILD.split(".")[0], "%m-%d-%y")
GUIDE_URL="https://eddiefiggie.github.io/eddiefiggie-int-longbow-guide/"
# The approved craft/filigree shorthand below is bound to this exact selection.
APPROVED_GEAR_SHA="1b4635bf70117fc9aad4790bdeae772f03cac75ae9c66351e7a8f81781026413"
assert FACTS["sources"]["tools/fixtures/wisdom-loadout/selection.json"]==APPROVED_GEAR_SHA, "Update and review PDF craft/filigree shorthand for changed gear"
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape
from pypdf import PdfReader, PdfWriter
_TEMP=tempfile.TemporaryDirectory(prefix='intiana-field-guide-')
BASE=_TEMP.name
W,H=720,1080
navy=HexColor('#203D4A'); ink=HexColor('#172F3A'); terr=HexColor('#9D441A'); gold=HexColor('#F6DCA6'); cream=HexColor('#FCFAF4'); line=HexColor('#D6D0C3'); soft=HexColor('#F1EEE6')
for n,f in [('Sans','DejaVuSans.ttf'),('SansBold','DejaVuSans-Bold.ttf'),('Serif','DejaVuSerif-Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f))
pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='SansBold')
c=canvas.Canvas(BASE+'/pages.pdf',pagesize=(W,H))
def par(s,x,y,w,fs=10.1,leading=None,bold=False,col=ink):
 style=ParagraphStyle('x',fontName='SansBold' if bold else 'Sans',fontSize=fs,leading=leading or fs*1.22,textColor=col,spaceAfter=0)
 p=Paragraph(s,style); _,h=p.wrap(w,1000);p.drawOn(c,x,y-h);return y-h
def rect(x,y,w,h,col):c.setFillColor(col);c.rect(x,y,w,h,stroke=0,fill=1)
def head(title,subtitle,page):
 rect(0,0,W,H,cream);rect(0,H-108,W,108,navy);rect(0,H-111,W,3,terr)
 c.setFillColor(gold);c.setFont('SansBold',11);c.drawString(28,H-24,'INTIANA  /  FIELD REFERENCE');c.drawRightString(W-28,H-24,BUILD_DATE.strftime('%d %b %Y').upper())
 c.setFillColor(white);c.setFont('Serif',30);c.drawString(28,H-62,title);c.setFont('Sans',11);c.drawString(29,H-84,subtitle)
 rect(28,28,W-56,0.7,line);c.setFillColor(ink);c.setFont('Sans',8);c.drawString(28,14,f'Guide {BUILD}  •  Endgame reference')
 c.setFont('SansBold',8);c.drawRightString(390,14,f'{page}/3')
 rect(410,7,W-438,18,navy);c.setFillColor(white);c.setFont('SansBold',10)
 c.drawCentredString((410+W-28)/2,12,'View the full online guide ↗')
 c.linkURL(GUIDE_URL,(410,7,W-28,25),relative=0)
def band(label,x,y,w):
 rect(x,y-23,w,23,navy);return par(label,x+8,y-5,w-16,10.4,12.5,True,white)-8
def section(title,rows,x,y,w,fs=10.2):
 y=par(title,x,y,w,11.5,13.4,True,terr)-3
 for r in rows:y=par(r,x,y,w,fs,fs*1.24)-3
 return y-5
def tier(title,items,x,y,w):
 return section(title,[f'<b>{label}</b> {value}' for label,value in items],x,y,w,10.0)

def feat_lines(rows):
 picks=['<b>'+escape(row[0])+'</b> '+escape(row[1]) for row in rows]
 return '<br/>'.join('  '.join(picks[i:i+2]) for i in range(0,len(picks),2))

def filigree_rows(host):
 groups={}
 for p in FACTS['filigrees']:
  if p['host']!=host:continue
  name,value=p['name'].split(': ',1)
  groups.setdefault(name,[]).append(value)
 return ['<b>'+escape(name)+':</b> '+escape('; '.join(values))+'.' for name,values in groups.items()]

def tree_rows(tree):
 rows=[]
 for tier in ['Core',0,1,2,3,4,5]:
  picks=[p for p in FACTS['trees'][tree] if p['tier']==tier]
  if not picks:continue
  label=('Core' if tier in ('Core',0) else 'T'+str(tier))+' · '+str(sum(p['cost'] for p in picks))
  names=', '.join(p['name']+(' '+str(p['selected'])+'/'+str(p['max_ranks']) if p['max_ranks']>1 else '') for p in picks)
  rows.append((label,names))
 return rows

head('Character build','Longbow trapper  •  R10 field experience  •  Repeat first-time Reaper XP',2)
# Top quick facts, visually prominent and readable.
rect(28,907,W-56,49,soft)
for x,title,detail in [(38,'BASE ABILITIES','INT 18 / DEX 14 / CON 16*'),(266,'MAIN CAP BUILD','Rogue 11  /  Ranger 9'),(491,'CORE ALLOCATION','80 AP  /  76 DP')]:
 par(title,x,948,205,9,11,True,terr);par(detail,x,933,205,11,13,True)
cols=[28,253,478];cw=214; top=894
for x in [247,472]:rect(x,42,0.75,852,line)
x=cols[0];y=band('01  LEVELING & FEATS',x,top,cw)
y=section('Class progression (character levels)',[
 '<b>Racial / main:</b> L1–2 Rogue; L3–11 Ranger; L12–20 Rogue.',
 '<b>Scourge:</b> L1 Ranger; L2 Rogue; L3–20 Ranger (<b>Ranger 19 / Rogue 1</b>).',
 '<b>*36-point neutral example:</b> 32 points spent, 4 flexible. Adjust for race. +8 tomes. <b>All level-ups:</b> INT. Harper: INT to hit/damage; Insightful Reflexes: INT to Reflex.',
],x,y,cw)
y=section('Heroic feats &amp; class grant',[
 feat_lines(FACTS['heroic_feats']),
 '<b>FE:</b> Ordinary Elf / Undead; Scourge Elf / Lawful Outsider / Construct / Chaotic Outsider (Ranger 1/5/10/15). Avoid free HW Evil Outsider, Shiradi Fey and Scourge Undead.',
 '<b>Shadar-kai:</b> normal order. <b>¾/½ BAB class life:</b> swap L12/15. <b>Other non-full-BAB iconic:</b> L9 Finesse, L12 Improved Critical, L15 IPS, L18 Weapon Focus. <b>Scourge:</b> L12 Finesse, L15 Weapon Focus, L18 Power Critical; IPS granted L12.'
],x,y,cw)
y=section('Epic / legendary picks',[
 feat_lines(FACTS['epic_feats'])+'<br/>L36 Legendary Trick Shot retained: Wiki slot conflict unresolved; confirm actual training.'
],x,y,cw)
y=section('Skill targets at heroic cap',[
 '<b>23:</b> Spot, Disable Device, Search, UMD, Tumble, Open Lock. <b>Spellcraft:</b> 11 effective trained; optional 11.5 purchased gives the same bonus. <b>Leftover:</b> Heal / Balance. Scourge OL/Tumble catch up by L11. Fighter past-life exception: fewer points.',
 '<b>UMD:</b> Raise Dead 35 / Heal 39. <b>Tumble:</b> 10/20 ranks: extra charges in light/no armor. Jump 10 and Listen 13 after main skills.',
 '<b>Feats:</b> Precision +5% hit / 25% fort bypass; Patience +1 crit multiplier / −10% attack speed; Combat Archery +1[W], +1 range/multiplier, +2% Dodge. Check bypass before Pierce feats.'
],x,y,cw,9.8)
assert y>36, ('Page 2 column 1 overflow', y)
print('p2 first bottom',y)
x=cols[1];y=band('02  ENHANCEMENTS  /  80 AP',x,top,cw)
y=tier('Horizon Walker  •  41 AP',tree_rows('HW'),x,y,cw)
y=tier('Deepwood Stalker  •  12 AP',tree_rows('DWS'),x,y,cw)
y=tier('Harper Agent  •  15 AP',tree_rows('Harper'),x,y,cw)
y=tier('Arcane Archer  •  12 AP',tree_rows('AA'),x,y,cw)
y=section('Purchase checkpoints',[
 '<b>L3</b> Harper 12; <b>L7</b> DWS 12 (Sniper Shot Ranger 6; racial/iconic L8); <b>L15</b> HW 33; <b>L18</b> Harper 15; <b>L19</b> AA T2; <b>L20</b> HW capstone, AA T3.',
 '<b>Scourge INT breakpoint:</b> Harper Training I (2 AP) instead of AA T3 if +1 INT changes modifier/trance: HW41 / DWS12 / Harper17 / AA10.',
 '<b>Keep in mind:</b> Know the Angles is the sole trance; Insightful Deadly overlaps. Skilled Navigator 2 gives +4 trap saves; Stealthy 3 gives +1 SA die. Quarry damage does not require Listen; control DC does.'
],x,y,cw,9.9)
assert y>36, ('Page 2 column 2 overflow', y)
print('p2 second bottom',y)
x=cols[2];y=band('03  EPIC DESTINIES  /  76 DP',x,top,cw)
y=tier('Shiradi Champion  •  35 DP',tree_rows('Shiradi'),x,y,cw)
y=tier('Shadowdancer  •  27 DP',tree_rows('Shadowdancer'),x,y,cw)
y=tier('Fatesinger  •  14 DP',tree_rows('Fatesinger'),x,y,cw)
y=section('Extra DP: 77–91',[
 '<b>77–79</b> Sonata 1–3; <b>80</b> Pianissimo 3; <b>81</b> Jack 3; <b>82–83</b> Music of the Spider Queen 1–2; <b>84</b> Hear My Voice Friend; <b>85–87</b> Great Ballads of War 3; <b>88</b> bank; <b>89</b> Resonance of Fate: Arcane; <b>90</b> Rhythm to Reign; <b>91</b> Lithe 3. Final 35/28/28.',
 '<b>Prism</b> only mantle; strikes share cooldown. Pierce Deception grants Watchful Eye; selected feat plus enhancement contributes +5% Doubleshot once. Vision grants Ghost Touch; Fey Sight blindness immunity: Wiki bug. Darkest Luck upgrades Evasion.',
 '<b>AA dice:</b> Bonus/active: Neutral 12/13, Chaotic 14/15 → finished 14/15, 16/17 with selected Long Shadow. Keep-INT Scourge −2. Dark Imbuement: RP/MP, not SP.',
 '<b>Conditional effects:</b> Stay Loud +1d77 per 7 bonus dice (separate RP-scaled Sonic proc). Shadow Loss requires failed Fortitude save; Pluck’s crit stun requires a stunnable target. Doubleshot above 200% scales at half.'
],x,y,cw,9.75)
print('p2 third bottom',y)
assert y>36, ("Page 2 column 3 overflow", y)
c.showPage()
head('Endgame equipment','Hybrid Monolith / Sinew–Rocard  •  13 items  •  34 selected fills',3)
rect(28,934,664,22,gold);par('SOLE MINOR ARTIFACT: ROCARD, CHAMPION’S CUFFS  •  FINISHED KIT ML 36',36,950,650,10.2,12.2,True)
data={'items':FACTS['items']}
order=['Main Hand','Armor','Helmet','Goggles','Necklace','Trinket','Cloak','Belt','Bracers','Gloves','Boots','Ring']
items=sorted(data['items'],key=lambda i:order.index(i['slot']))
sty=ParagraphStyle('cell',fontName='Sans',fontSize=9.2,leading=10.8,textColor=ink)
def P(t,b=False):return Paragraph(('<b>'+escape(t)+'</b>') if b else t,sty)
crafts={
 'Legendary Abyssal Compass':'Construct: Planar Compass + catalyst + 5 Legendary Abyssal Gems',
 'Legendary Coldlight Runners':'Dolorous Quality Accuracy +5<br/>Melancholic Doubleshot +9 Enhancement',
 'Legendary Downcast Vest':'Dolorous Silencer +2 Profane sneak dice<br/>Melancholic Plating +160 Enhancement Fortification<br/>Miserable Legendary Armor-Piercing +5<br/>Woeful Quality Seeker +3',
 "Ophael's Cincture":'Sealed in Undeath: Quality CON +3<br/>20 Barrier Fragments',
 "Rocard, Champion's Cuffs":'Sealed in Gloom: Quality INT +3<br/>20 Hydra Scales',
 'The Queen of Rot':'Nearly Complete: Insight CON +7<br/>25 Legendary Abyssal Gems',
 'The Unbreakable Divinity':'Nearly Complete: Insight INT +7<br/>25 Legendary Abyssal Gems',
 "The Volley's Aria":'Nearly Complete: Enhancement INT +16<br/>25 Legendary Abyssal Gems'}
headersty=ParagraphStyle('th',fontName='SansBold',fontSize=9.4,leading=11,textColor=white)
rows=[[Paragraph(t,headersty) for t in ('ITEM / SLOT','ML','SOCKET FILLS','CRAFT / CONSTRUCTION')]]
for i in items:
 name=i['id'];sl='Bow' if i['slot']=='Main Hand' else i['slot']
 if i['minor_artifact']:sl+=' · ARTIFACT'
 ml=str(i['filled_ml'])+('*' if i['filled_ml']>i['base_ml'] else '')
 sockets='<br/>'.join('<b>'+escape(s['color'])+':</b> '+escape(s['fill'].replace('(Legendary)','(Leg.)'))+' ['+str(s['ml'])+']' for s in i['sockets'])
 rows.append([P('<b>'+escape(name)+'</b><br/>'+escape(sl)),P(ml,True),P(sockets),P('<b>'+crafts[name]+'</b>' if name in crafts else '—')])
t=Table(rows,colWidths=[158,34,274,198],hAlign='LEFT')
styles=[('BACKGROUND',(0,0),(-1,0),navy),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('LINEBELOW',(0,1),(-1,-1),0.45,line)]
for n,i in enumerate(items,1):
 if n%2:styles.append(('BACKGROUND',(0,n),(-1,n),soft))
 if i['id'] in crafts:styles.append(('BACKGROUND',(3,n),(3,n),gold))
 if i['minor_artifact']:styles.append(('LINEBEFORE',(0,n),(0,n),2,terr))
t.setStyle(TableStyle(styles));tw,th=t.wrap(664,1000);t.drawOn(c,28,924-th);y=924-th-7
print('p3 table bottom',y)
y=par('* Higher-level augment raises the item’s base ML. [ ] = augment ML. Legendary Solar/Lunar gems selected.',28,y,664,9.1,11)-8
y=band('SENTIENCE  /  10 BOW + 5 ARTIFACT FILIGREES',28,y,664)
start=y
a=section('Sinew  •  10',filigree_rows('Bow'),28,start,326,9.6)
b=section('Rocard  •  5',filigree_rows('Artifact'),366,start,326,9.6)
y=min(a,b)
y=band('GEAR-ONLY TOTALS  /  ESTIMATED',28,y,664)
y=par('<b>RP 44  •  DS 35%  •  INT +33/32*  •  CON +32  •  WIS +20  •  Deadly 27  •  Seeker 25*  •  Armor-Piercing 38  •  Accuracy 33</b><br/>Sneak dice +5  |  Imbue dice +4  |  Spot +29  |  Spellcraft +39  |  PRR 133  |  MRR 73  |  Fortification 244%  |  Dodge 16%  |  HA 78†',28,y,664,10.0,12.6)-5
y=par('<b>Ruby rule:</b> Acid and Shock 10d6 deal separate on-hit damage; they do not add Spell Power. Frost may replace Acid for Cold. AA imbue scales with its active element’s SP; Volley supplies +169 Equipment Cold/Electric SP, so a lower same-type ruby is redundant.',28,y,664,9.6,12)-5
y=par('<b>*Source conflicts:</b> INT33 uses Volley16; generic craft15 gives32. Seeker25; 30 only if helm’s +5 is Exceptional (tooltip says Insight). Nearly Complete is irreversible; †HA +63 source conditional. Festive-only event exception. No quiver/augment-set credit. Lawful Sinew: one negative level; Paralyzing needs suitable targets/saves. Haste overlaps Volley. Vest base MDB20; final Dodge cap varies. Ophael: +18 qualifying hit / +27 damage. Totals omit character, trance and filigrees.',28,y,664,9.4,11.7)
print('p3 final bottom',y)
assert y>36
c.showPage();c.save()
writer=PdfWriter();old=PdfReader(ROOT/'tools/fixtures/field-guide/cover.pdf')
writer.add_page(old.pages[0])
for p in PdfReader(BASE+'/pages.pdf').pages:writer.add_page(p)
writer.add_metadata({'/Title':'INTiana Field Reference','/Subject':f'Guide {BUILD} — endgame reference; R10 viability from player experience'})
out=ROOT/'field-guide.pdf'
with open(out,'wb') as f:writer.write(f)
print(out)
manifest={**FACTS,'generator_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'pdf_sha256':sha256(out.read_bytes()).hexdigest(),'pages':3,'return_url':GUIDE_URL}
(ROOT/'field-guide-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
_TEMP.cleanup()
