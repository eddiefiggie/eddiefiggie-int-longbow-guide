"""Canonical entry-point routing after consolidating the duplicate overview."""
from pathlib import Path
import re
import unittest
ROOT=Path(__file__).resolve().parents[1]
TARGETS=('class-split','dex-and-bab-check','heroic-feats','aasimar-scourge-feats','epic-and-legendary-feats','skills','enhancements-80-ap','epic-destinies-76-points','action-points-by-level','destiny-points-by-level','gear-milestones','bow-ladder-levels-1-36','playing-it')
def validate(html):
 html=re.sub(r'<!--.*?-->','',html,flags=re.S)
 assert html.count('id="the-build-in-one-page"')==1
 assert '<span id="find-your-place"></span>' in html,'compatibility anchor'
 block=html.split('<h2 id="the-build-in-one-page">',1)[1].split('<h3 id="favored-enemy-picks">',1)[0]
 for target in TARGETS:
  assert f'href="#{target}"' in block,('entry route',target)
  assert html.count(f'id="{target}"')==1,('unique destination',target)
 for band in ['1-4','5-9','10-14','15-19','20-29']:
  assert '<h4 id="gear-band-'+band+'">Levels '+band+'</h4>' in html
 for text in ('This table shows class lives.','On iconic and racial lives Ranger starts at 3','Use each item’s listed minimum level, not the start of its gear band.','No complete level 1–2 kit is recommended here'):
  assert text in html,text
class FindYourPlaceTests(unittest.TestCase):
 def test_routes_and_qualifiers(self):validate((ROOT/'index.html').read_text())
 def test_negative_controls(self):
  html=(ROOT/'index.html').read_text()
  mutations=[(f'href="#{t}"',f'href="#wrong-{t}"') for t in TARGETS]
  mutations += [('id="find-your-place"','id="missing-entry"'),('id="gear-band-10-14"','id="missing-band"'),('This table shows class lives.','This table applies unchanged to all lives.'),('Use each item’s listed minimum level, not the start of its gear band.','Equip at the band start.'),('No complete level 1–2 kit is recommended here','Complete starter kit')]
  for old,new in mutations:
   with self.subTest(old=old):
    self.assertIn(old,html)
    with self.assertRaises(AssertionError):validate(html.replace(old,new))
