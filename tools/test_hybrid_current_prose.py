"""Current hybrid prose consistency; no mechanics certification."""
from pathlib import Path
import unittest
from test_lamordia_handling import Document, Node, norm

ROOT = Path(__file__).resolve().parents[1]
HISTORICAL = {'endgame-historical-notes','optimizer-historical-notes','historical-calamitous-crafting'}

def current_nodes(node):
    if node.attrs.get('id') in HISTORICAL:
        return
    yield node
    for child in node.children:
        if isinstance(child, Node):
            yield from current_nodes(child)

def validate(html):
    nodes = list(current_nodes(Document(html).root))
    byid = {n.attrs['id']: n for n in nodes if 'id' in n.attrs}
    for anchor in ('survivability-gear','doubleshot-at-cap','synergy-audit','current-gear-reconciliation'):
        assert anchor in byid, anchor
    text = norm(byid['current-gear-reconciliation'].text())
    for phrase in ('Fortification 244%', 'Selected gear35Coldlight:', 'Armor-Piercing 38',
                   'Unbreakable Divinity’s Green socket', 'Orange Acid 10d6 and Purple Shock 10d6',
                   'INT33', 'Gear dice:', 'Deception18', 'Monolith 15 Artifact',
                   'does not establish proc uptime', 'Nearly Complete choices are permanent'):
        assert phrase in text, phrase
    forts = [norm(n.text()) for n in nodes if n.attrs.get('data-selected-stat') == 'Fortification']
    assert len(forts) == 3 and all('244%' in t and 'estimate' in t.lower() for t in forts)
    armor = next(n for n in nodes if n.tag == 'td' and 'The selected endgame kit uses one armor:' in n.text())
    assert 'Legendary Downcast Vest' in armor.text()
    for n in nodes:
        if n.tag in {'p','td','li'} and not n.nodes('details') and not n.nodes('section'):
            t = norm(n.text())
            for stale in ('Both kit armors','no trap item after level 9','selected Combustion fill',
                          'Orange Treatise and Purple Combustion', 'Cranium Sphere’s 156',
                          'The report’s gear Sneak Attack Dice field is 0'):
                assert stale not in t, stale
    return True

class HybridCurrentProseTests(unittest.TestCase):
    def test_actual_current_content(self):
        self.assertTrue(validate((ROOT/'index.html').read_text()))

    def test_stale_values_hosts_and_hidden_current_section_are_rejected(self):
        html = (ROOT/'index.html').read_text()
        for before, after in (
            ('Fortification 244%', 'Fortification 240%'),
            ('<td>Selected gear</td><td>35</td>', '<td>Selected gear</td><td>36</td>'),
            ('Armor-Piercing 38', 'Armor-Piercing 46'),
            ('Unbreakable Divinity’s Green socket', 'Reflection armor’s Green socket'),
            ('Orange Acid 10d6 and Purple Shock 10d6', 'Orange Treatise and Purple Combustion'),
            ('The selected endgame kit uses one armor:', 'Both kit armors:'),
            ('id="current-gear-reconciliation"', 'id="endgame-historical-notes"'),
        ):
            self.assertIn(before, html)
            with self.subTest(before=before), self.assertRaises((AssertionError, StopIteration)):
                validate(html.replace(before, after, 1))
