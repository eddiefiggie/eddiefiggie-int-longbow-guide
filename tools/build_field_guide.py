import json, os, re, tempfile
from pathlib import Path
from datetime import datetime
from hashlib import sha256
from field_guide_data import collect, skill_timing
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
from pypdf.annotations import Link
from pypdf.generic import NameObject, TextStringObject
NAVIGATION=[("Cover", "Cover", 0), ("Start / feats", "Start, feats and skills", 1), ("Trees", "Enhancements and destinies", 2), ("Gear", "Endgame equipment", 3)]
NAV_RECTS=[(28+i*169, 966, 185+i*169, 990) for i in range(4)]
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
 rect(0,0,W,H,cream);rect(0,H-116,W,116,navy);rect(0,H-119,W,3,terr)
 c.setFillColor(gold);c.setFont('SansBold',11);c.drawString(28,H-24,'INTIANA  /  FIELD REFERENCE');c.drawRightString(W-28,H-24,BUILD_DATE.strftime('%d %b %Y').upper())
 c.setFillColor(white);c.setFont('Serif',30);c.drawString(28,H-62,title);c.setFont('Sans',11);c.drawString(29,H-84,subtitle)
 for (label,_,target),(left,bottom,right,top) in zip(NAVIGATION,NAV_RECTS):
  active=target==page-1
  rect(left,bottom,right-left,top-bottom,gold if active else white)
  c.setFillColor(ink);c.setFont('SansBold',10.5)
  c.drawCentredString((left+right)/2,bottom+8,label+(' •' if active else ''))
 rect(28,28,W-56,0.7,line);c.setFillColor(ink);c.setFont('Sans',8);c.drawString(28,14,f'Guide {BUILD}  •  Aasimar Scourge')
 c.setFont('SansBold',8);c.drawRightString(390,14,f'{page}/4')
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

def grid(headers, rows, x, y, widths, fs=10.2, automatic=False):
 styles=ParagraphStyle('grid',fontName='Sans',fontSize=fs,leading=fs*1.22,textColor=ink)
 hdr=ParagraphStyle('gridhead',fontName='SansBold',fontSize=fs,leading=fs*1.2,textColor=ink if automatic else white)
 cells=[[Paragraph(escape(v),hdr) for v in headers]]
 cells += [[Paragraph(str(v),styles) for v in row] for row in rows]
 t=Table(cells,colWidths=widths)
 ts=[('BACKGROUND',(0,0),(-1,0),gold if automatic else navy),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),2 if fs<10 else 4),('RIGHTPADDING',(0,0),(-1,-1),2 if fs<10 else 4),('TOPPADDING',(0,0),(-1,-1),2 if fs<10 else 4),('BOTTOMPADDING',(0,0),(-1,-1),2 if fs<10 else 4),('LINEBELOW',(0,1),(-1,-1),.4,line)]
 for row in range(2,len(cells),2):ts.append(('BACKGROUND',(0,row),(-1,row),soft))
 t.setStyle(TableStyle(ts));_,h=t.wrap(sum(widths),2000);t.drawOn(c,x,y-h)
 return y-h-10

head('Aasimar Scourge','Ranger 19 / Rogue 1  •  Longbow and traps  •  80 AP / 76 DP',2)
y=section('Start here',[
 '<b>Class levels:</b> 1 Ranger; 2 Rogue; 3–20 Ranger. An iconic starts at 15: train these levels in order during creation.',
 '<b>36-point buy:</b> INT 18, DEX 14, CON 16. These cost 32 points; leave the other four flexible. Scourge adds +2 WIS after point buy (8 → 10 before any flexible points). No fixed STR/WIS/CHA allocation is selected.',
 '<b>Tomes:</b> +8 assumed, applied in level-gated stages. Put every ability increase into INT. Use the online training schedule; gear and enhancement INT do not buy skill points.',
],28,956,664,11)
top=y;cw=323;x=28
y=grid(['Level','TRAIN — heroic feat'],[[escape(v[0]),escape(v[1])] for v in FACTS['heroic_feats']],x,top,[40,283],10.7)
y=section('Recommended Favored Enemies',[
 '<b>Character 1:</b> Elf · <b>6:</b> Lawful Outsider · <b>11:</b> Construct · <b>16:</b> Chaotic Outsider.',
 'These are Ranger 1/5/10/15 selections. Do not spend one on racial Undead. HW grants Evil Outsider at 11; Shiradi grants Fey at 20. Avoid repeating a type already granted.'
],x,y,cw,10.5)
y=grid(['Level','AUTO — granted, no feat slot spent'],[
 ['1','Favored Enemy: Undead (Scourge)'],['2','Trapfinding (Rogue 1)'],['3','Rapid Shot (Ranger 2)'],['5','Precise Shot (Ranger 4)'],['7','Manyshot (Ranger 6)'],['10','Evasion (Ranger 9)'],['12','Improved Precise Shot (Ranger 11)']
],x,y,[40,283],10.2,automatic=True)
y=par('Listed grants are the ranged/trapping milestones, not every class feature. Ranger grants do not consume the selected feat slots above.',x,y,cw,10.2)-12
assert y>36,('p2 left',y);print('p2 left',y)
x=369;y=grid(['Level','TRAIN — epic / destiny / legendary'],[[escape(v[0]),escape(v[1])] for v in FACTS['epic_feats']],x,top,[40,283],10.4)
y=par('<b>Level 22:</b> Holy Strike; use Pierce Adamantine instead without active Metalline or explicit bow bypass. Vision at 23 doubles to 10% dodge and fortification bypass each.',x,y,cw,10.2)-10
y=par('<b>Level 36:</b> Legendary Trick Shot is retained with Scion of Arborea at 30; Wiki slot conflict unresolved. Confirm the training slot accepts it. No substitute is selected.',x,y,cw,10.2)-12
y=section('Skills: trained ranks at level 20',[
 '<b>23:</b> Search, Spot, Disable Device, Use Magic Device (UMD), Open Lock and Tumble.',
 '<b>Spellcraft:</b> 11 effective trained ranks; optional 11.5 purchased gives the same +11 bonus. Use the saved point for Heal or Balance if stopping at 11.',
 'Keep Search, Spot, Disable Device and UMD current. '+skill_timing(FACTS)+' Then keep the main skills at their legal caps.',
 '<b>Secondary:</b> Jump 10, Listen 13. <b>Leftover:</b> Heal / Balance; no fixed split.',
 'Cross-class purchases cost two points per rank. Follow the linked per-level schedule rather than guessing from the final totals.'
],x,y,cw,10.6)
y=par('<link href="'+GUIDE_URL+'#skills" color="#9D441A"><b>Open the exact skill schedule ↗</b></link>',x,y,cw,11)-12
y=par('R10 field experience informs this build. Repeat first-time Reaper XP each life; the online guide covers progression and play.',x,y,cw,10.2)
y=section('Source qualifications',[
 'Fey Sight’s blindness immunity has a documented bug; do not rely on it. Pierce the Gloom 3 is the separate selected immunity source.',
 'Master the Acoustics uses the stricter 10-point tier gate because the Wiki row conflicts with its tier heading. Use the purchase-order links on the next page.',
 'The gear page retains both conflicting INT and Seeker cases and the unresolved Healing Amplification augment source.'
],x,y-12,cw,10.2)
assert y>36,('p2 right',y);print('p2 right',y)
c.showPage()

head('Enhancements & destinies','Exact selected ranks  •  AP = action points  •  DP = destiny points',3)
y=par('<b>Default Scourge DPS path:</b> HW 41 / DWS 12 / Harper 14 / AA 13. If keeping Harper’s +1 INT changes a modifier or trance breakpoint, use the conditional 41 / 12 / 16 / 11 path below. No fixed breakpoint is assumed. Metalline is bought last at 20; use it or Morphic, never both.',28,956,664,10.6)-12
def literal_tree(tree,title,x,y,w,kind):
 y=par(title,x,y,w,11.2,13.3,True,terr)-5
 nodes=FACTS['trees'][tree]
 rows=[]
 for n in sorted(nodes,key=lambda n:0 if n['tier'] in ('Core',0) else n['tier']):
  tier='C' if n['tier'] in ('Core',0) else str(n['tier'])
  rows.append([tier,escape(n['name']),str(n['selected'])+'/'+str(n['max_ranks']),str(n['cost'])])
 return grid(['T','Pick','Rank',kind],rows,x,y,[18,w-72,30,24],9.1)
cols=[28,197,366,535];cw=157;top=y
bottoms=[]
for x,group in zip(cols,[[('HW','Horizon Walker · 41 AP')],[('DWS','Deepwood Stalker · 12 AP'),('Harper','Harper Agent · 14 AP'),('AA','Arcane Archer · 13 AP')],[('Shiradi','Shiradi · 35 DP')],[('Shadowdancer','Shadowdancer · 27 DP'),('Fatesinger','Fatesinger · 14 DP')]]):
 y=top
 for tree,title in group:y=literal_tree(tree,title,x,y,cw,'DP' if tree in ('Shiradi','Shadowdancer','Fatesinger') else 'AP')
 bottoms.append(y)
y=min(bottoms)
print('p3 tree bottoms',bottoms)
y=section('Read the table',[
 'T = tier; C = core. Rank is selected / maximum. AP/DP is the total spent on that pick, not its per-rank price. These are finished ranks: follow the online purchase order for prerequisites.',
 '<b>Conditional keep-INT path:</b> add Harper Training I / Ability Score: Intelligence (Core, 1/1, 2 AP); omit AA tier-3 Elemental Damage (1/1, 2 AP). Keep every other row, including Metalline. This removes two bonus imbue dice; no blanket INT advantage is assumed.',
 '<b>Extra DP:</b> 77–79 Sonata to Serve 1–3; 80 Pianissimo 3; 81 Jack of All Trades 3; 82–83 Music of the Spider Queen 1–2; 84 Hear My Voice Friend; 85–87 The Great Ballads of War 1–3; 88 bank; 89 Resonance of Fate: Arcane Resonance; 90 Rhythm to Reign 1; 91 Lithe 3. Final 35 / 28 / 28.',
 '<b>Finished imbue dice (bonus / active):</b> Neutral 14/15; Chaotic 16/17, including selected Long Shadow. Keep-INT path: subtract two. Before filigrees: Neutral 12/13; Chaotic 14/15.',
 '<link href="'+GUIDE_URL+'#action-points-by-level" color="#9D441A">Enhancement purchase order ↗</link> · <link href="'+GUIDE_URL+'#destiny-points-by-level" color="#9D441A">Destiny purchase order ↗</link>'
],28,y,664,10)
assert y>36,('p3 bottom',y);print('p3 bottom',y)
c.showPage()
head('Endgame equipment','Hybrid Monolith / Sinew–Rocard  •  13 items  •  34 selected fills',4)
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
rows=[[Paragraph(t,headersty) for t in ('ITEM / SLOT','ML','AUGMENT SLOTS / FILLS','CRAFTED CHOICES')]]
for i in items:
 name=i['id'];sl='Bow' if i['slot']=='Main Hand' else i['slot']
 if i['minor_artifact']:sl+=' · ARTIFACT'
 ml=str(i['filled_ml'])+('*' if i['filled_ml']>i['base_ml'] else '')
 sockets='<br/>'.join('<b>'+escape(s['color'])+':</b> '+escape(s['fill'].replace('(Legendary)','(Leg.)'))+' ['+str(s['ml'])+']' for s in i['sockets'])
 rows.append([P('<b>'+escape(name)+'</b><br/>'+escape(sl)),P(ml,True),P(sockets),P('<b>CRAFT:</b><br/>'+crafts[name] if name in crafts else 'No craft selected')])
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
for label,title,target in NAVIGATION:
 writer.add_outline_item(title,target)
for page_index in range(1,4):
 for (label,title,target),area in zip(NAVIGATION,NAV_RECTS):
  annotation=Link(rect=area,target_page_index=target)
  annotation[NameObject('/Contents')]=TextStringObject('Go to '+title+' (page '+str(target+1)+')')
  writer.add_annotation(page_number=page_index,annotation=annotation)
writer.page_mode='/UseOutlines'
writer.add_metadata({'/Title':'INTiana Field Reference','/Subject':f'Guide {BUILD} — endgame reference; R10 viability from player experience'})
out=ROOT/'field-guide.pdf'
with open(out,'wb') as f:writer.write(f)
print(out)
manifest={**FACTS,'generator_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'pdf_sha256':sha256(out.read_bytes()).hexdigest(),'pages':4,'return_url':GUIDE_URL,'navigation':[{'label':label,'title':title,'page':target+1} for label,title,target in NAVIGATION]}
(ROOT/'field-guide-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
_TEMP.cleanup()
