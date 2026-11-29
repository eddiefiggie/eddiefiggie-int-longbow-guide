"""Internal Guide consistency only; no independent item or starter-kit certification."""
import hashlib
from pathlib import Path
import re
import unittest
from test_editorial_consistency import GuideText
from test_lamordia_handling import Document, guide_content, guide_text

ROOT = Path(__file__).resolve().parents[1]
NOTE = 'The ten armor and accessory pieces below list ML 3, including the Saltmarsh Explorer pieces. You cannot wear them at levels 1–2. No complete level 1–2 kit is recommended here; check the separate weapon and quiver levels.'
SUMMARY = ('Selected Saltmarsh pieces from 3, according to the ML 3 labels below; '
           'a complete level 1–2 kit is not established here.')
INTRO = 'Use each item’s listed minimum level, not the start of its gear band.'


def validate(html):
    nodes = list(guide_content(Document(html).root))
    notes = [n for n in nodes if n.attrs.get('id') == 'early-gear-coverage']
    assert len(notes) == 1 and notes[0].tag == 'p', 'one actual coverage paragraph'
    assert guide_text(notes[0]) == NOTE, 'scoped unresolved-kit explanation'
    parsed = GuideText(html)
    rows = [r for t in parsed.tables['gear-milestones'] for r in t if r and r[0] == '1-7']
    assert len(rows) == 1 and rows[0][2] == SUMMARY, 'milestone timing matches printed ML labels'
    assert any(INTRO in p for p in parsed.blocks['levelling-gear']), 'band introduction'
    sets = [p for p in parsed.blocks['levelling-gear'] if p.startswith('Sets inside the levelling set.')]
    assert len(sets) == 1, 'one set summary'
    assert 'Saltmarsh Explorer from 3 through 4, according to the selected pieces’ ML 3 labels above' in sets[0], 'set timing follows existing item labels'
    assert 'Saltmarsh Explorer at 1-4' not in sets[0], 'no repeated level-1 set implication'
    skills = ' '.join(parsed.blocks['skills'])
    assert 'the Loupe’s +6 from its listed ML 3 through level 9' in skills, 'Loupe timing matches own row'
    assert 'the Loupe’s +6 at 1-9' not in skills, 'no contradictory repeated timing'
    band = html[html.index('<h4 id="gear-band-1-4">Levels 1-4</h4>'):html.index('<h4 id="gear-band-5-9">Levels 5-9</h4>')]
    assert 'id="early-gear-coverage"' in band and band.index('id="early-gear-coverage"') < band.index('<table>'), 'note beside early kit'
    table = re.search(r'<table>.*?</table>', band, re.S)[0]
    # Restore only the explicitly editorial cell text before checking all item bytes.
    table=table.replace('No specific recommendation','none in the dataset').replace('<a href="#bow-ladder-levels-1-36">Bow details and where to find them</a>','Bow ladder (build decision): the dataset’s weapon rows are repeating crossbows and are not used')
    # Check the source-backed correction before reconstructing the historical table.
    corrected='ML3: Deception +2, Seeker +3; no listed augment slot. Green first appears at ML7 tier 3 (<a href="https://ddowiki.com/index.php?title=Item:Ring_of_the_Stalker&amp;oldid=482560">item tiers</a>)'
    assert corrected in table, 'ML3 Stalker must not claim the later Green socket'
    previous=(ROOT/'versions/11-29-26.11.html').read_text()
    oldrow=next(r for r in re.findall(r'<tr>.*?</tr>',previous) if 'Ring_of_the_Stalker' in r and '(ML 3)' in r)
    oldcell=re.findall(r'<td>(.*?)</td>',oldrow)[2]
    table=table.replace(corrected,oldcell)
    assert hashlib.sha256(table.encode()).hexdigest() == '82849b89490dc243c05eb239a9841586e3c7215b0598ca6316aad3ba6e7870e7', 'all original early item rows preserved'
    assert table.count('(ML 3)') == 10, 'ten printed ML3 labels, not external certification'


class EarlyGearCoverageTests(unittest.TestCase):
    def test_repeated_instructions_and_preserved_rows(self):
        validate((ROOT / 'index.html').read_text())

    def test_contradictions_and_overclaim_are_rejected(self):
        html = (ROOT / 'index.html').read_text()
        changes = [('no listed augment slot', 'Green socket'), ('Saltmarsh Explorer from 3 through 4, according to the selected pieces’ ML 3 labels above', 'Saltmarsh Explorer at 1-4'),
                   (SUMMARY, 'The levelling set, levels 1-4 (Saltmarsh Explorer pieces)'),
                   (INTRO, 'The bands are the levels at which the loadout changes.'),
                   ('the Loupe’s +6 from its listed ML 3 through level 9', 'the Loupe’s +6 at 1-9'),
                   ('No complete level 1–2 kit is recommended here','This is a complete level 1–2 kit'),
                   ('You cannot wear them at levels 1–2','Wear them at level 1'),
                   ('pieces below list ML 3','pieces below list ML 1'),
                   ('Smuggler\'s Gear</a> (ML 3)', 'Smuggler\'s Gear</a> (ML 1)')]
        for old, new in changes:
            with self.subTest(old=old):
                self.assertIn(old, html)
                with self.assertRaises(AssertionError):
                    validate(html.replace(old, new))
        note = re.search(r'<p id="early-gear-coverage">.*?</p>', html)[0]
        for mutated in (html.replace(note, ''), html.replace(note, '<!--' + note + '-->'),
                        html.replace(note, '') + note):
            with self.assertRaises(AssertionError):
                validate(mutated)


if __name__ == '__main__':
    unittest.main()
