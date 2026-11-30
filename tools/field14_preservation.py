"""Exact .14→.13 restoration for historical tests; never reader rendering."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json
ROOT=Path(__file__).resolve().parents[1]
@lru_cache(maxsize=2)
def _decode(raw):return json.loads(raw)
def predecessor(raw,path):
    from pdf_navigation_preservation import predecessor as before_navigation
    raw=before_navigation(raw,path)
    if path not in ('index.html','heroic-crafting-print.html') or b'build 11-29-26.14' not in raw:return raw
    d=_decode((ROOT/'tools/fixtures/field14/preservation.json').read_bytes())['files'][path]
    assert sha256(raw).hexdigest()==d['after_sha256'],('Field14 current bytes',path)
    s=raw.decode()
    for h in reversed(d['hunks']):
        assert s.count(h['after'])==1,('Field14 context',path)
        s=s.replace(h['after'],h['before'],1)
    assert sha256(s.encode()).hexdigest()==d['before_sha256'],('Field14 predecessor',path)
    return s.encode()
