"""Exact .6-to-.5 editorial reversal, only for preserved historical contracts."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 from player_trim_preservation import predecessor_html as before_trim
 text=before_trim(text)
 d=json.loads((ROOT/'tools/fixtures/reader-followthrough/preservation.json').read_text())
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1, 'Reader follow-through context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
