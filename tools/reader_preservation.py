"""Restore the exact pre-reader-revision bytes only for historical checks."""
from pathlib import Path
from hashlib import sha256
import json
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
def predecessor(raw, path='index.html'):
    from doubleshot_preservation import predecessor as before_doubleshot
    raw = before_doubleshot(raw, path)
    return _restore(raw, path, (ROOT/'tools/fixtures/field-guide/preservation.json').read_bytes())

@lru_cache(maxsize=32)
def _restore(raw, path, ledger):
    # Cache only exact inputs. Every call rereads the ledger and current bytes.
    data=json.loads(ledger)['files']
    if path not in data:return raw
    if path in ("index.html", "heroic-crafting-print.html") and b"build 11-29-26.10" not in raw:return raw
    d=data[path]
    if sha256(raw).hexdigest()==d['before_sha256']:return raw
    assert sha256(raw).hexdigest()==d['after_sha256'], ('Reader revision bytes',path)
    text=raw.decode()
    for h in reversed(d['hunks']):
        assert text.count(h['after'])==1,('Reader context',path)
        text=text.replace(h['after'],h['before'],1)
    assert sha256(text.encode()).hexdigest()==d['before_sha256'],('Reader predecessor',path)
    return text.encode()
