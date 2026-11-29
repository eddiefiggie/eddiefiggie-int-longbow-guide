"""Bind advice to the selected plan, not to a universal unlock or game rule."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def validate(html):
    html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    rows = re.findall(r'<tr>.*?</tr>', html, re.S)
    purchases = [r for r in rows if 'Walker’s Guidance' in r and
                 ('Horizon:' in r or 'Horizon Walker:' in r)]
    assert len(purchases) == 3, 'roadmap, ordinary and Scourge purchase rows'
    assert all(r.startswith('<tr><td>14</td>') for r in purchases), 'selected character level 14'
    tier = next(r for r in rows if 'Walker Training II' in r and '<td>4</td>' in r)
    assert '(purchased at character level 14 in this Guide’s plan)' in tier
    # The current situational guide replaces the old repeated instruction.
    # Keep timing, eligible effects and the actual-route warning explicit.
    explanations = [x for x in re.findall(r'<li>.*?</li>', html, re.S)
                    if x.startswith('<li><strong>When pressured:</strong>')]
    assert len(explanations) == 1, 'one selected pressure response'
    assert 'Walker’s Guidance for eligible Reflex hazards after 14' in explanations[0]
    assert 'Follow the actual route before using any of these benefits.' in html
    assert 'Use only what your <a href="#levelling-roadmap">current level has unlocked</a>.' in html
    assert 'Walker’s Guidance at 14' in html
    for obsolete in ['covers lives before Ranger 9', 'it is your Evasion outright',
                     'Use Walker’s Guidance as your Evasion']:
        assert obsolete not in html, 'obsolete early-use instruction'


class WalkersGuidanceTimingTests(unittest.TestCase):
    def test_selected_plan_and_repeated_advice(self):
        validate((ROOT / 'index.html').read_text())

    def test_each_purchase_row_rejects_early_guidance(self):
        html = (ROOT / 'index.html').read_text()
        rows = [r for r in re.findall(r'<tr>.*?</tr>', html, re.S)
                if 'Walker’s Guidance' in r and ('Horizon:' in r or 'Horizon Walker:' in r)]
        self.assertEqual(len(rows), 3)
        for row in rows:
            with self.subTest(row=row):
                with self.assertRaises(AssertionError):
                    validate(html.replace(row, row.replace('<td>14</td>', '<td>9</td>', 1), 1))

    def test_negative_controls(self):
        html = (ROOT / 'index.html').read_text()
        for old, new in [
            ('<tr><td>14</td><td></td><td>Horizon:', '<tr><td>9</td><td></td><td>Horizon:'),
            ('<tr><td>14</td><td>56</td>', '<tr><td>10</td><td>56</td>'),
            ('(purchased at character level 14 in this Guide’s plan)', '(covers lives before Ranger 9)'),
            ('Walker’s Guidance for eligible Reflex hazards after 14', 'Walker’s Guidance for eligible Reflex hazards after 9'),
            ('Follow the actual route before using any of these benefits.', 'Use Walker’s Guidance as your Evasion'),
            ('current level has unlocked', 'use it before Ranger 9.'),
            ('Walker’s Guidance at 14', 'Walker’s Guidance at 9'),
        ]:
            with self.subTest(old=old):
                self.assertIn(old, html)
                with self.assertRaises(AssertionError):
                    validate(html.replace(old,new))


if __name__ == '__main__':
    unittest.main()
