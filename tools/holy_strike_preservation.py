"""Exact approved baseline delta, restored only for historical assertions."""
from pathlib import Path
from hashlib import sha256
import json
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
@lru_cache(maxsize=2)
def _decode(raw):return json.loads(raw)
def predecessor(raw,path):
 # Restore the exact approved armor-note delta only in predecessor views.
 armor=_decode((ROOT/'tools/fixtures/armor-alternative-01-01-27.1/preservation.json').read_bytes())['files']
 if path in armor and b'build 01-01-27.1' in raw:
  checked=armor[path]
  assert sha256(raw).hexdigest()==checked['after_sha256'], ('armor note current bytes',path)
  text=raw.decode()
  for h in reversed(checked['hunks']):
   assert text.count(h['after'])==1, ('armor note context',path)
   text=text.replace(h['after'],h['before'],1)
  raw=text.encode()
  assert sha256(raw).hexdigest()==checked['before_sha256'], ('armor note predecessor bytes',path)
 # Peel off this exact later maintenance delta before older snapshots.
 maintenance=_decode((ROOT/'tools/fixtures/guide-maintenance-12-21-26.1/preservation.json').read_bytes())['files']
 if path in maintenance and b'build 12-21-26.1' in raw:
  checked=maintenance[path]
  assert sha256(raw).hexdigest()==checked['after_sha256'], ('maintenance current bytes',path)
  text=raw.decode()
  for h in reversed(checked['hunks']):
   assert text.count(h['after'])==1, ('maintenance context',path)
   text=text.replace(h['after'],h['before'],1)
  raw=text.encode()
  assert sha256(raw).hexdigest()==checked['before_sha256'], ('maintenance predecessor bytes',path)
 files=_decode((ROOT/'tools/fixtures/holy-strike/preservation.json').read_bytes())['files']
 if path not in files:return raw
 d=files[path]
 if sha256(raw).hexdigest()==d['before_sha256']:return raw
 if path in ('index.html','heroic-crafting-print.html') and b'build 12-07-26.2' not in raw:return raw
 assert sha256(raw).hexdigest()==d['after_sha256'],('holy-strike current bytes',path)
 s=raw.decode()
 for h in reversed(d['hunks']):
  assert s.count(h['after'])==1,('holy-strike context',path)
  s=s.replace(h['after'],h['before'],1)
 assert sha256(s.encode()).hexdigest()==d['before_sha256']
 return s.encode()

def prior_bytes(path):return predecessor((ROOT/path).read_bytes(),path)
