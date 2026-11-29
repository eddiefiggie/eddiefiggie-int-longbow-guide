"""Exact .11-to-.10 view for historical tests; never production rendering."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[1]
def predecessor(raw,path):
 from audit12_preservation import predecessor as before_audit
 raw=before_audit(raw,path)
 d=json.loads((ROOT/'tools/fixtures/doubleshot-accounting/preservation.json').read_text())['files'].get(path)
 if not d or sha256(raw).hexdigest()==d['before_sha256']:return raw
 marker = {'index.html': b'build 11-29-26.11', 'heroic-crafting-print.html': b'build 11-29-26.11', 'endgame-stacking-audit.html': b'Projected Doubleshot, not DPS:', 'tools/hybrid_loadout.py': b'from doubleshot_accounting import'}[path]
 if marker not in raw:return raw
 assert sha256(raw).hexdigest()==d['after_sha256'],('Doubleshot candidate bytes',path)
 text=raw.decode()
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1,('Doubleshot reversal context',path)
  text=text.replace(h['after'],h['before'],1)
 assert sha256(text.encode()).hexdigest()==d['before_sha256'],('Exact .10 predecessor',path)
 return text.encode()
