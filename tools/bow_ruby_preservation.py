"""Exact .8-to-.7 reversal for historical editorial contracts only."""
import re

CURRENT_STAMP = 'class="build-date">build 11-29-26.8<'
PRIOR_STAMP = 'class="build-date">build 11-29-26.7<'
NOTE = re.compile(r'\n<p id="bow-ruby-mechanics">[^\n]+</p>')

def predecessor_html(text):
    if PRIOR_STAMP in text and CURRENT_STAMP not in text:
        assert not NOTE.search(text), 'Unexpected note in prior build'
        return text
    assert text.count(CURRENT_STAMP) == 1, 'Ruby note build marker changed'
    text, count = NOTE.subn('', text)
    assert count == 1, 'Expected exactly one ruby mechanics note'
    return text.replace(CURRENT_STAMP, PRIOR_STAMP, 1)
