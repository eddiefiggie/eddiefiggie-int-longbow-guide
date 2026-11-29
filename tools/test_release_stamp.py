import unittest
from datetime import datetime,timezone
from check_release_stamp import validate
class ReleaseStamp(unittest.TestCase):
 def test_pacific_not_utc_and_rollover(self):
  h=lambda b:'<span class="build-date">build '+b+'</span>'
  now=datetime(2026,11,30,1,tzinfo=timezone.utc)
  self.assertTrue(validate(h('11-29-26.9'),h('11-29-26.10'),now))
  self.assertTrue(validate(h('11-28-26.12'),h('11-29-26.1'),now))
  for bad in ['11-30-26.1','11-29-26.1','11-29-26.9','11-29-26.11']:
   with self.subTest(bad=bad),self.assertRaises(AssertionError):validate(h('11-29-26.9'),h(bad)+' changed',now)
 def test_dst_and_unchanged_archival_reruns(self):
  h=lambda b:'<span class="build-date">build '+b+'</span>'
  now=datetime(2026,7,2,6,59,tzinfo=timezone.utc)
  self.assertTrue(validate(h('07-01-26.1'),h('07-01-26.2'),now))
  self.assertTrue(validate(h('11-29-26.9'),h('11-29-26.9'),now))
