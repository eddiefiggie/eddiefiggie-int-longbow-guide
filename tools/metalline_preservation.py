"""Exact approved baseline delta, restored only for historical assertions."""
from pathlib import Path
from hashlib import sha256
import json
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
@lru_cache(maxsize=2)
def _decode(raw):return json.loads(raw)
def predecessor(raw,path):
 from holy_strike_preservation import predecessor as before_holy_strike
 raw=before_holy_strike(raw,path)
 files=_decode((ROOT/'tools/fixtures/metalline/preservation.json').read_bytes())['files']
 if path not in files:return raw
 d=files[path]
 if sha256(raw).hexdigest()==d['before_sha256']:return raw
 if path in ('index.html','heroic-crafting-print.html') and b'build 12-07-26.1' not in raw:return raw
 assert sha256(raw).hexdigest()==d['after_sha256'],('metalline current bytes',path)
 s=raw.decode()
 for h in reversed(d['hunks']):
  assert s.count(h['after'])==1,('metalline context',path)
  s=s.replace(h['after'],h['before'],1)
 assert sha256(s.encode()).hexdigest()==d['before_sha256']
 return s.encode()

def prior_bytes(path):return predecessor((ROOT/path).read_bytes(),path)
