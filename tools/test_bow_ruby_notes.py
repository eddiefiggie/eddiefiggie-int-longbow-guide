"""Preserve the selected recipe and explicit ruby mechanics caveats."""
import hashlib
import json
import re
import unittest
from pathlib import Path
from bow_ruby_preservation import FILES, predecessor_file_bytes, predecessor_html

ROOT = Path(__file__).resolve().parents[1]

def validate_note(source):
    match = re.search(r'<p id="bow-ruby-mechanics">(.+?)</p>', source)
    assert match, 'Missing ruby note'
    for phrase in ('Ruby of Frost (10d6)', 'Ruby of Shock (10d6)',
                   'Ruby of Glaciation 166', 'Ruby of Magnetism 166',
                   '+166 Equipment Spell Power', '+169 Equipment Cold and Electric',
                   'lower matching bonuses would add nothing', 'unscored variant',
                   'not a change to the selected 34 fills', 'one active element',
                   'Current Wiki access was blocked'):
        assert phrase in match[1], phrase

class BowRubyNotes(unittest.TestCase):
    def test_note_and_exact_predecessor(self):
        from skill_integration import predecessor
        source = predecessor((ROOT / 'index.html').read_bytes()).decode()
        validate_note(source)
        prior = json.loads((ROOT / 'tools/fixtures/player-trim/preservation.json').read_text())
        self.assertEqual(hashlib.sha256(predecessor_html(source).encode()).hexdigest(), prior['after_sha256'])
        for phrase in ('+166 Equipment Spell Power', '+169 Equipment Cold and Electric', 'unscored variant'):
            with self.subTest(phrase=phrase), self.assertRaises(AssertionError):
                validate_note(source.replace(phrase, '[removed]'))
        for path, (_, prior_sha) in FILES.items():
            raw = (ROOT / path).read_bytes()
            self.assertEqual(hashlib.sha256(predecessor_file_bytes(path, raw)).hexdigest(), prior_sha)
            with self.assertRaises(AssertionError):
                predecessor_file_bytes(path, raw + b"\n")
        selection = json.loads((ROOT / 'tools/fixtures/wisdom-loadout/selection.json').read_text())
        bow = next(item for item in selection['items'] if item['slot'] == 'Main Hand')
        self.assertEqual([(s['color'], s['fill'], s['ml']) for s in bow['sockets']],
                         [('Orange', 'Ruby of Acid (10d6)', 36), ('Purple', 'Ruby of Shock (10d6)', 36)])
