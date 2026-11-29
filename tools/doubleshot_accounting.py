"""Current source-backed Doubleshot projection; shared guide/audit explanation."""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
SOURCE='evidence/doubleshot-accounting-2026-11-29.json'
def projections():
 d=json.loads((ROOT/SOURCE).read_text())
 base=sum(d['gear'])+d['bab_cap']*d['manyshot_factor']+sum(d['fixed_feat_and_tree'])
 fil=base+sum(d['filigree_sets']); past=fil+d['past_life_max'];guild=past+d['optional_guild']
 return [base,fil,past,guild,guild+d['random_tea']+d['reaper_memento']['bonus']]
def link(page,rev,label):
 return f'<a href="https://ddowiki.com/index.php?title={page}&amp;oldid={rev}">{label}</a>'
def render():
 rows=[('Selected gear','35','9 Enhancement + 5 Insight + 3 Quality + 15 Artifact + 3 Profane; distinct types.'),('Manyshot with a bow','37.5',link('Manyshot',721096,'1.5 × BAB')+' at the documented BAB 25 cap.'),('Doubleshot feat; Harbinger of Chaos','10 + 2','Passive. Harbinger’s Doubleshot is not restricted to Chaotic alignment.'),('HW Improved Archer’s Focus','10','Passive; does not require stationary Focus stacks.'),('Shiradi Phase Double 3; Pierce Deception','6 + 5','The latter requires Watchful Eye; the selected feat and enhancement count once.'),('Shadowdancer Shadowstriker','5','Selected passive bonus.'),('Crackshot 4; Wildhunter 4','5 + 5','Untyped filigree set bonuses; requires the equipped sets across bow and artifact.'),('Primal Doubleshot past lives','0–9','Active stance, +3 per earned stack, maximum three.')]
 table='<div class="tw" tabindex="0" role="region" aria-label="Doubleshot sources"><table><thead><tr><th>Source</th><th>Points</th><th>Condition</th></tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+c+'</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
 p=projections()
 return '<h3 id="doubleshot-at-cap">Doubleshot at cap</h3><p><strong>Projected Doubleshot, not DPS:</strong> '+f'{p[0]:g} from the selected level-36 gear, feats and trees; {p[1]:g} with both filigree sets; {p[2]:g} with three active Doubleshot past lives. Ordinary and Scourge routes use the same breakdown. No racial Doubleshot purchase is assumed.</p>'+table+'<p><strong>BAB is capped at25.</strong> '+link('Base_attack_bonus',728076,'The documented cap')+' applies to this projection even though both selected Feywild Attunement abilities say BAB equals character level. Neither states an exception. We therefore use 37.5 from Manyshot, not 54. Fractional rounding/display is not established; recalculate if your actual effective BAB exceeds 25.</p><p><strong>Temporary and optional additions:</strong> Seasoned Archer’s +2 Guild bonus brings the full past-life/filigree projection to 131.5. Shiradi’s random Double tea adds 5 for 10 minutes. '+link('Reaper_enhancements',719523,'Memento: Reaper’s Strike')+' adds 30 for 30 seconds, with a 40-second cooldown and one charge, in Reaper only. With all three, the projection is 166.5. '+link('Shadowdancer',720964,'Dark Imbuement')+' reports a hidden +2 Doubleshot, but whether it is passive or lasts only during the 10-second effect is unclear; it is excluded here.</p><p>The '+link('Sentient_Weapon/Filigrees',719306,'filigree set rules')+' allow unique bonuses across weapon and artifact to stack. Spines 4 adds Ranged Power and Long Shadow 3 adds imbue dice, not more Doubleshot. The '+link('Doubleshot',719351,'Doubleshot rule')+' halves contributions above 200%; these listed projections remain below that threshold. It multiplies eligible damage rather than creating independent proc rolls. The remaining checks are effective BAB/rounding and Dark Imbuement’s hidden bonus—not a blanket uncertainty about every source. <a href="'+SOURCE+'">Source receipt and exact revisions</a>.</p>'
def update_guide():
 p=ROOT/'index.html';s=p.read_text();s,n=re.subn(r'(?<=<!-- DOUBLESHOT_ACCOUNTING_START -->).*?(?=<!-- DOUBLESHOT_ACCOUNTING_END -->)','\n'+render()+'\n',s,flags=re.S);assert n==1;p.write_text(s)
if __name__=='__main__':update_guide()
