"""Reverse only reviewed Quarry damage explanation for historical guards."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 d=json.loads((ROOT/'tools/fixtures/quarry-note/preservation.json').read_text())
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1,'Quarry reviewed context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
