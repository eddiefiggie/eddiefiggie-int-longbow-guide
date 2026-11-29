"""Selected AP budget, changed gates and source-qualified imbue arithmetic.

These tests verify the maintained plan and its rendered milestones, not game mechanics.
"""
import html
import json
import re
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class HybridBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recipe = json.loads((ROOT/'tools/fixtures/hybrid-build/selection.json').read_text())
        from dps_enhancement_preservation import predecessor_html
        cls.guide = predecessor_html((ROOT/'index.html').read_text())

    def test_ap_budget_and_changed_purchase_gates(self):
        r = self.recipe
        self.assertEqual(sum(r['ap_final'].values()), 80)
        previous = dict.fromkeys(r['ap_final'], 0)
        for entry in r['ap_milestones']:
            self.assertGreaterEqual(entry['bank'], 0)
            self.assertEqual(sum(entry['trees'].values()) + entry['bank'], entry['level'] * 4)
            for tree, spent in entry['trees'].items():
                self.assertGreaterEqual(spent, previous[tree])
            previous = entry['trees']
        self.assertEqual(previous, r['ap_final'])
        for purchase in r['changed_purchases']:
            self.assertGreaterEqual(purchase['spent_before'], purchase['required_spend'])
        self.assertEqual(r['ap_milestones'][16]['trees']['AA'], 5)
        self.assertEqual(r['ap_milestones'][18]['trees']['AA'], 8)
        self.assertEqual(r['ap_milestones'][18]['bank'], 1)

    def test_rendered_changed_milestones_and_dp_budget(self):
        start = self.guide.index('id="action-points-by-level"')
        block = self.guide[start:self.guide.index('id="destiny-points-by-level"', start)]
        rows = re.findall(r'<tr><td>(17|18|19|20)</td>(.*?)</tr>', block, re.S)
        self.assertEqual([r[0] for r in rows], ['17','18','19','20'])
        self.assertIn('Awareness 2', rows[0][1])
        self.assertIn('DWS 15', rows[1][1])
        self.assertIn('Elemental Damage', rows[2][1])
        self.assertIn('Bank 1', rows[2][1])
        self.assertIn('HW 41, DWS 15, Harper 14, AA 10', rows[3][1])
        self.assertEqual(sum(self.recipe['dp_final'].values()),76)
        for entry in self.recipe['dp_milestones']:
            self.assertGreaterEqual(entry['bank'],0)
            self.assertEqual(sum(entry['trees'].values())+entry['bank'],12+4*(entry['level']-20))
        self.assertEqual(self.recipe['dp_milestones'][-1]['trees'],self.recipe['dp_final'])
        change = self.recipe['destiny_change']
        self.assertGreaterEqual(change['level'],change['required_level'])
        self.assertGreaterEqual(change['spent_before'], max(change['tier_gate'],change['listed_progression']))
        destiny = self.guide[self.guide.index('id="destiny-points-by-level"'):]
        row27 = re.search(r'<tr><td>27</td>.*?</tr>',destiny,re.S).group()
        self.assertIn('Flickering Fingers 3', row27)
        self.assertNotIn('Whirling Wrists',row27)

    def test_every_rendered_cumulative_milestone(self):
        for section, key, budget in (
            ('action-points-by-level','ap_milestones',lambda level:4*level),
            ('destiny-points-by-level','dp_milestones',lambda level:12+4*(level-20)),
        ):
            start = self.guide.index('id="'+section+'"')
            block = self.guide[start:self.guide.index('</table>',start)]
            rows = re.findall(r'<tr><td>(\d+)</td><td>(\d+)</td><td>(.*?)</td><td>(.*?)</td></tr>',block,re.S)
            milestones = self.recipe[key]
            self.assertEqual(len(rows),len(milestones))
            rendered = dict.fromkeys(milestones[-1]['trees'],0)
            for (level,total,purchases,totals), expected in zip(rows,milestones):
                self.assertEqual(int(level),expected['level'])
                self.assertEqual(int(total),budget(int(level)))
                for entry in html.unescape(re.sub('<[^>]+>','',totals)).split(','):
                    tree, points = entry.strip().rsplit(' ',1)
                    self.assertIn(tree,rendered)
                    rendered[tree] = int(points)
                self.assertEqual(rendered,expected['trees'],(section,level))
                self.assertEqual(int(total)-sum(rendered.values()),expected['bank'])

    def test_bonus_dice_exclude_base_and_optional_filigrees(self):
        i = self.recipe['imbue']
        self.assertEqual(sum(i[k] for k in ('gear_bonus','scion_bonus','aa_bonus','shiradi_bonus')), i['neutral_bonus'])
        self.assertEqual(i['neutral_bonus']+i['base'],i['neutral_active'])
        self.assertEqual(i['neutral_bonus']+i['chaotic_additional'],i['chaotic_bonus'])
        self.assertEqual(i['chaotic_bonus']+i['base'],i['chaotic_active'])
        for alignment in ('neutral','chaotic'):
            self.assertEqual(i[alignment+'_bonus']+i['optional_filigree_bonus'],i['optional_'+alignment+'_bonus'])
            self.assertEqual(i['optional_'+alignment+'_bonus']+i['base'],i['optional_'+alignment+'_active'])
        self.assertLess(i['neutral_bonus']+i['optional_filigree_bonus'],14)
        self.assertIn('10 bonus dice and 11 active d6 on Neutral',self.guide)
        self.assertIn('12 bonus dice and 13 active d6 while Chaotic',self.guide)
        self.assertTrue(all(s.get('retrieval') for s in self.recipe['sources']))

if __name__ == '__main__':
    unittest.main()
