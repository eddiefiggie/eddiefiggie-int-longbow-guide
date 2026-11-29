"""Strict review-only views of the pre-DPS Guide; current plan tests use real inputs."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
    from sonata_preservation import predecessor_html as before_sonata
    text=before_sonata(text)
    d=json.loads((ROOT/'tools/fixtures/dps-enhancements/preservation.json').read_text())
    r=d['files']['index.html']
    # Context reversals are exact, preserving mutations elsewhere for old guards.
    for c in reversed(r['hunks']):
        assert text.count(c['after'])==1,'DPS reviewed context changed'
        text=text.replace(c['after'],c['before'],1)
    return text
