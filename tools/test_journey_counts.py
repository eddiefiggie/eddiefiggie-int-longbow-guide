"""Count the displayed route; do not infer a new Completionist unlock."""
from pathlib import Path
import re,unittest
from html import unescape
from player_trim_preservation import predecessor_html
ROOT=Path(__file__).resolve().parents[1]
def plain(s):return unescape(re.sub('<[^>]+>','',s))
def rows(s):
 section=s[s.index('id="the-sequence"'):]
 table=next(t for t in re.findall(r'<table\b.*?</table>',section,re.S) if ('<th>Lives</th>' in t or '<th>Trips</th>' in t))
 return [re.findall(r'<td>(.*?)</td>',r,re.S) for r in re.findall(r'<tr>.*?</tr>',table,re.S)[1:]]
def count_route(s):
 total=dict(trips=0,iconic=0,heroic=0,classes=0,racial=0,epic=0)
 for cells in rows(s):
  first,last=map(int,plain(cells[0]).split('-'));n=last-first+1
  assert first==total['trips']+1,'trip gaps or reordering'
  kind=plain(cells[2]);run=plain(cells[3])
  count=lambda label:sum(map(int,re.findall(re.escape(label)+r' x(\d+)',kind)))
  iconic,heroic=count('Iconic'),count('Heroic race')
  assert iconic+heroic==n,'trip type counts'
  if heroic:assert 'Epic Heart' in run,'epic route prerequisite'
  racial=heroic if 'Racial Heart' in run else 0
  total['trips']+=n;total['iconic']+=iconic;total['heroic']+=heroic
  total['classes']+=n-racial;total['racial']+=racial;total['epic']+=heroic
 total['rewards']=total['classes']+total['iconic']+total['racial']+total['epic']
 return total
def validate(s):
 assert count_route(s)==dict(trips=45,iconic=27,heroic=18,classes=37,racial=8,epic=18,rewards=90)
 assert '45 lives played / 90 past-life rewards plan' in s
 assert 'The journey: 45 lives played, 90 past-life rewards' in s
 assert '37 class, 27 iconic, 8 racial and 18 epic past-life rewards (90 total)' in s
 assert 'life 25 (the seven one-off class lives complete)' in s
 assert 'lives 19–25 alone do not establish it' in s
 assert 'the seven one-off class lives sit between Tier A and Tier B' in s
 assert 'Completionist' not in plain(rows(s)[6][5]),'unsupported block-7 reward'
 for stale in ('89 past lives','89 lives','36 class lives','Completionist at 25','Completionist at trip 25','trip 25 (Completionist)','one-off Completionist lives'):
  assert stale not in s,stale
 return True
class JourneyCounts(unittest.TestCase):
 def test_counts_from_displayed_rows_and_unchanged_choices(self):
  s=(ROOT/'index.html').read_text();self.assertTrue(validate(s))
  current,prior=rows(s),rows(predecessor_html(s));self.assertEqual(len(current),14)
  for a,b in zip(current,prior):self.assertEqual(a[:5],b[:5])
 def test_wrong_counts_and_milestone_fail(self):
  s=(ROOT/'index.html').read_text()
  for old,new in [('90 past-life rewards','89 past-life rewards'),('45 lives played / 90 past-life rewards plan','45 lives played / 89 past-life rewards plan'),('45 lives played','44 lives played'),('37 class,','36 class,'),('life 25 (the seven one-off class lives complete)','trip 25 (Completionist)'),('lives 19–25 alone do not establish it','unlocked at trip 25'),('the seven one-off class lives sit','the seven one-off Completionist lives sit'),('Heroic race x4, Iconic x3','Heroic race x3, Iconic x4')]:
   with self.subTest(old=old),self.assertRaises(AssertionError):validate(s.replace(old,new))
