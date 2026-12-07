"""Exact approved online-guide UX restoration for PDF navigation release."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[1]
def predecessor(raw,path):
    from metalline_preservation import predecessor as before_metalline
    raw=before_metalline(raw,path)
    if path not in ('index.html','heroic-crafting-print.html') or b'build 11-30-26.1' not in raw:return raw
    d=json.loads((ROOT/'tools/fixtures/pdf-navigation/preservation.json').read_text())['files'][path]
    assert sha256(raw).hexdigest()==d['after_sha256'],('PDF navigation current bytes',path)
    text=raw.decode()
    for h in reversed(d['hunks']):
        assert text.count(h['after'])==1, ('PDF navigation context',path)
        text=text.replace(h['after'],h['before'],1)
    old=text.encode()
    assert sha256(old).hexdigest()==d['before_sha256'],('PDF navigation predecessor',path)
    return old
