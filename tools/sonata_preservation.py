"""Exact reverse edits for historical tests; current Sonata tests use production."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 from harper_preservation import predecessor_html as before_harper
 text=before_harper(text)
 d=json.loads((ROOT/'tools/fixtures/fatesinger-sonata/preservation.json').read_text())
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1,'Sonata reviewed context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
