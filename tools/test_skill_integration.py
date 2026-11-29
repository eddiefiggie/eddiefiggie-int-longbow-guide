"""Current .9 behavior and immutable published .8 conflict resolution."""
import hashlib
import json
from pathlib import Path
import re
import unittest
from skill_integration import predecessor
ROOT = Path(__file__).resolve().parents[1]

def check_current(text):
    note = re.search(r'<p id="bow-ruby-mechanics">(.*?)</p>', text)[1]
    for phrase in ('10d6 Acid and 10d6 Electric damage on hit',
                   'neither Spell Power nor bonus imbue dice',
                   '+166 Equipment Spell Power', '+169 Equipment Cold and Electric',
                   'lower matching bonuses would add nothing', 'unscored variant',
                   'not a change to the selected 34 fills', 'one active element',
                   'Elemental Inferno follows its element',
                   'oldid=737802', 'oldid=737947', 'oldid=737860'):
        assert phrase in note, phrase
    assert 'Current Wiki access was blocked' not in note
    assert '45 lives played, 90 past-life rewards' in text
    assert 'Completionist at 25' not in text
    assert '45 trips, 89' not in text

class SkillIntegration(unittest.TestCase):
    def test_current_claims_and_mutations(self):
        text = (ROOT/'index.html').read_text()
        check_current(text)
        for phrase in ('neither Spell Power nor bonus imbue dice',
                       'lower matching bonuses would add nothing',
                       'Elemental Inferno follows its element', 'oldid=737802'):
            with self.subTest(phrase=phrase), self.assertRaises(AssertionError):
                check_current(text.replace(phrase, '[removed]'))

    def test_exact_both_parent_views_and_tamper_rejection(self):
        data = json.loads((ROOT/'tools/fixtures/skill-sync/integration.json').read_text())
        for target, paths in data['targets'].items():
            for path, d in paths.items():
                raw = (ROOT/path).read_bytes()
                self.assertEqual(hashlib.sha256(predecessor(raw, target, path)).hexdigest(), d['before_sha256'])
                with self.assertRaises(AssertionError):
                    predecessor(raw+b'\n', target, path)

    def test_published_snapshot_is_unchanged(self):
        raw = (ROOT/'versions/11-29-26.8.html').read_bytes()
        self.assertEqual(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),
                         'c88d7974d3951d5b7b76a8a68b17f3b2eff70d81')
