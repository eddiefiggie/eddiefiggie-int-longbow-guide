"""Reverse only reviewed Harper label clarifications for historical guards."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 from quarry_preservation import predecessor_html as before_quarry
 text=before_quarry(text)
 d=json.loads((ROOT/'tools/fixtures/harper-tier-labels/preservation.json').read_text())
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1,'Harper reviewed context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
