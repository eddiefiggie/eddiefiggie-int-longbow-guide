"""Exact .12→.11 reconstruction for historical assertions only."""
from pathlib import Path
from hashlib import sha256
import json
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
@lru_cache(maxsize=2)
def _decode(raw):
    # Byte-keyed cache: any changed fixture bytes get parsed again.
    return json.loads(raw)

def predecessor(raw,path):
    from play13_preservation import predecessor as before_play
    raw=before_play(raw,path)
    markers={'index.html':b'build 11-29-26.12','heroic-crafting-print.html':b'build 11-29-26.12','endgame-stacking-audit.html':b'Current corrections:','tools/hybrid_loadout.py':b'from audit12_accounting import'}
    # Older checkpoints need no .12 reconstruction or fixture parsing.
    if path not in markers or markers[path] not in raw:return raw
    d=_decode((ROOT/'tools/fixtures/wiki-audit12/preservation.json').read_bytes())['files'].get(path)
    if not d or sha256(raw).hexdigest()==d['before_sha256']:return raw
    assert sha256(raw).hexdigest()==d['after_sha256'],('Audit12 current bytes',path)
    s=raw.decode()
    for h in reversed(d['hunks']):
        assert s.count(h['after'])==1,('Audit12 context',path)
        s=s.replace(h['after'],h['before'],1)
    assert sha256(s.encode()).hexdigest()==d['before_sha256'],('Audit12 predecessor',path)
    return s.encode()
