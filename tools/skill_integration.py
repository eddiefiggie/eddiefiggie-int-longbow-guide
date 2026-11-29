"""Exact .9 integration views of published .8 and the reviewed skill candidate.

Only historical checks use these views. Current skill and ruby tests read .9.
"""
from pathlib import Path
from hashlib import sha256
import json
ROOT = Path(__file__).resolve().parents[1]

def predecessor(raw, target='published', path='index.html'):
    from reader_preservation import predecessor as before_reader
    raw = before_reader(raw, path)
    if b'class="build-date">build 11-29-26.9<' not in raw and not (path == 'heroic-crafting-print.html' and b'build 11-29-26.9' in raw):
        return raw
    d = json.loads((ROOT/'tools/fixtures/skill-sync/integration.json').read_text())['targets'][target][path]
    assert sha256(raw).hexdigest() == d['after_sha256'], 'Exact integrated candidate bytes: ' + path
    text = raw.decode()
    for h in reversed(d['hunks']):
        assert text.count(h['after']) == 1, 'Unique integration context'
        text = text.replace(h['after'], h['before'], 1)
    assert sha256(text.encode()).hexdigest() == d['before_sha256'], 'Exact predecessor: ' + target
    return text.encode()
