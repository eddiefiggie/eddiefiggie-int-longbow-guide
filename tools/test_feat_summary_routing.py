"""Quick-reference routing and preservation, not feat legality certification."""
import hashlib
from pathlib import Path
import re
import unittest
import wisdom_corrections as corrections
import wisdom_crafting_integration as crafting
import wisdom_recipe_proof_preservation as recipe_proofs
import wisdom_int_evidence_preservation as int_evidence
import wisdom_int_stacking_preservation as int_stacking
import wisdom_offense_preservation as offense
import wisdom_fort_spot_preservation as fort_spot
import wisdom_chains_type_preservation as chains_type
import wisdom_ability_preservation as abilities
import wisdom_doubleshot_preservation as doubleshot

ROOT = Path(__file__).resolve().parents[1]
DETAIL_SHA = '47cccc7724c1ea271cf83f02a26d38822987a88d4159020b02afb51bb7b55321'


def validate(html):
    current_html = html
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    overview=html.split('<h2 id="the-build-in-one-page">',1)[1].split('<h3 id="favored-enemy-picks">',1)[0]
    for link in ('href="#heroic-feats"','href="#aasimar-scourge-feats"','href="#epic-and-legendary-feats"'):
        assert link in overview, ('canonical feat route',link)
    for choice in ('<td><strong>Improved Precise Shot</strong></td><td>Weapon Finesse</td>',
                   '<td><strong>Weapon Finesse</strong></td><td><strong>Improved Precise Shot</strong></td>',
                   '<td><strong>Power Critical</strong></td>',
                   'Improved Precise Shot is granted by Ranger 11 at this level;',
                   'Sneak of Shadows is the alternative at 18 if you hold a Rogue past life and want the skulk;'):
        assert choice in html,choice
    target = '<p id="aasimar-scourge-feats"><strong>Aasimar Scourge lives, feat by feat.</strong>'
    assert html.count('id="aasimar-scourge-feats"') == 1 and target in html
    # Routing above is checked on actual current content. Only the historical
    # detailed-section hash uses the exact outer-restored PR47 view; current
    # Quicken semantics are tested separately in test_wisdom_corrections.
    point_one = doubleshot.restore_file('index.html', current_html)
    point_nine = abilities.restore_file('index.html', point_one)
    point_eight = chains_type.restore_file('index.html', point_nine)
    point_seven = fort_spot.restore_file('index.html', point_eight)
    point_six = offense.restore_file('index.html', point_seven)
    point_five = int_stacking.restore_file('index.html', point_six)
    point_four = int_evidence.restore_file('index.html', point_five)
    predecessor = recipe_proofs.restore_file('index.html', point_four)
    checkpoint = crafting.restore_file('index.html', predecessor)
    original = corrections.restore_file('index.html', checkpoint)
    original = re.sub(r'<!--.*?-->', '', original, flags=re.S)
    detail = original.split('<h2 id="heroic-feats">',1)[1].split('<h2 ',1)[0]
    # Keep the old hash and its sole anchor normalization unchanged.
    detail = detail.replace(target, '<p><strong>Aasimar Scourge lives, feat by feat.</strong>')
    assert hashlib.sha256(detail.encode()).hexdigest() == DETAIL_SHA, 'all detailed schedules, grant and alternatives preserved'


class FeatSummaryRoutingTests(unittest.TestCase):
    def test_routing_and_exact_schedules(self):
        validate((ROOT/'index.html').read_text())

    def test_negative_controls(self):
        html = (ROOT/'index.html').read_text()
        mutations = [
            ('href="#heroic-feats"','href="#wrong-heroic"'),
            ('href="#aasimar-scourge-feats"','href="#wrong-scourge"'),
            ('href="#epic-and-legendary-feats"','href="#wrong-epic"'),
            ('id="aasimar-scourge-feats"','id="wrong-target"'),
            ('<td><strong>Improved Precise Shot</strong></td><td>Weapon Finesse</td>', '<td>Weapon Finesse</td><td>Weapon Finesse</td>'),
            ('<td><strong>Weapon Finesse</strong></td><td><strong>Improved Precise Shot</strong></td>', '<td><strong>Weapon Finesse</strong></td><td>Weapon Finesse</td>'),
            ('<td><strong>Power Critical</strong></td>', '<td>Weapon Focus: Ranged</td>'),
            ('Improved Precise Shot is granted by Ranger 11 at this level;', 'Improved Precise Shot is selected at this level;'),
            ('Sneak of Shadows is the alternative at 18 if you hold a Rogue past life and want the skulk;', 'There is no alternative at 18;'),
        ]
        for old,new in mutations:
            with self.subTest(old=old):
                self.assertIn(old,html)
                with self.assertRaises(AssertionError): validate(html.replace(old,new))


if __name__ == '__main__': unittest.main()
