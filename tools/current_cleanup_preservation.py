"""Exact reviewed .5 editorial reversal for historical contracts only."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 from reader_followthrough_preservation import predecessor_html as before_followthrough
 text=before_followthrough(text)
 d=json.loads((ROOT/'tools/fixtures/current-cleanup/preservation.json').read_text())
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1, 'Current cleanup reviewed context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
