"""Exact .8-to-.7 reversal for historical contracts only."""
from hashlib import sha256
import re

CURRENT_STAMP = 'class="build-date">build 11-29-26.8<'
PRIOR_STAMP = 'class="build-date">build 11-29-26.7<'
NOTE = re.compile(r'\n<p id="bow-ruby-mechanics">[^\n]+</p>')
# Both the new input and restored predecessor are fixed, independent of the
# older scope fixture; a rehashed caller-supplied scope cannot authorize edits.
FILES = {
    'index.html': (
        'b292ca42dc4cc3517dcbe657a07ab48d49cd511bceb1579a93355e6d7b487cfb',
        'f83477d60085ce9e8db9e1297daa4bbca0d01aedf05237f3a9891873190e8a05',
    ),
    'heroic-crafting-print.html': (
        'd72aeb42c79560a823bb6e59144d4c35d69ab0bcfb4974a46be3de08a9c36b17',
        'ecc0c716b215f0df4c2ca3b25d6df8c7210e4a9851dd26580d86162a722e2a0b',
    ),
}

def predecessor_file_bytes(path, raw):
    from skill_integration import predecessor
    raw = predecessor(raw, path=path)
    if path not in FILES or b'11-29-26.8' not in raw:
        return raw
    current_sha, prior_sha = FILES[path]
    assert sha256(raw).hexdigest() == current_sha, (path, 'exact ruby-note build bytes')
    text = raw.decode()
    if path == 'index.html':
        assert text.count(CURRENT_STAMP) == 1
        text, count = NOTE.subn('', text)
        assert count == 1, 'Expected exactly one ruby mechanics note'
        text = text.replace(CURRENT_STAMP, PRIOR_STAMP, 1)
    else:
        assert text.count('build 11-29-26.8') == 1
        text = text.replace('build 11-29-26.8', 'build 11-29-26.7', 1)
    restored = text.encode()
    assert sha256(restored).hexdigest() == prior_sha, (path, 'exact prior build bytes')
    return restored

def predecessor_html(text):
    return predecessor_file_bytes('index.html', text.encode()).decode()
