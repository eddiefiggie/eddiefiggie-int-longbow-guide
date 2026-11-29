"""Current presentation corrections; the original transferred model remains immutable."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
RECEIPT='evidence/wiki-audit-2026-11-29.json'
def current_totals(data):
    totals=dict(data['reported_totals'])
    # Conflicting Warblade type: omit its five rather than assume it stacks.
    totals['Seeker']=25
    # Ophael's two typed qualifying damage lines, separate from sneak dice.
    totals['Sneak Attack Damage']=27
    return totals

def qualification(stat):
    return {
      'Intelligence':('33 with Volley +16; 32 with generic +15 craft', 'Volley’s own item lists +16 Enhancement, while the generic Nearly Complete table lists +15. Keep both cases pending resolution: the rest contributes 17. <a href="https://ddowiki.com/index.php?oldid=715899">Volley</a> · <a href="https://ddowiki.com/index.php?oldid=705751">Generic crafting table</a>.'),
      'Seeker':('25; 30 only if helm’s +5 is distinct Exceptional', 'Ophael 15 Enhancement + Rocard 7 Insight + vest 3 Quality. Warblade title says Exceptional +5 but expanded text says Insight +5; omit the conflicting five from the conservative subtotal. <a href="https://ddowiki.com/index.php?title=Item:Legendary_Helm_of_the_Warblade&amp;oldid=685371">Conflicting item text</a>.'),
      'Sneak Attack Damage':('27 on qualifying sneak attacks', 'Ophael: +18 Enhancement and +9 Insight qualifying damage; its separate hit bonuses are +12 and +6 (18 total). This is not sneak dice and does not bypass immunity or fortification. <a href="https://ddowiki.com/index.php?title=Item:Ophael%27s_Cincture&amp;oldid=685480">Item tooltips</a>.'),
      'Max Dex Bonus':('20 base armor MDB; 0 additive gear modifier', 'The selected Downcast Vest lists base MDB20. The old model’s zero describes no additive modifier, not armor MDB0 or final usable Dodge. <a href="https://ddowiki.com/index.php?title=Item:Legendary_Downcast_Vest&amp;oldid=685325">Armor source</a>.')
    }.get('Max Dex Bonus' if stat == 'Maximum Dexterity Bonus' else stat)
