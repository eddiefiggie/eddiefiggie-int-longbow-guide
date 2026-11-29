"""Exact .7-to-.6 reversal for historical assertions, never current validation."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 from skill_sync_preservation import predecessor_html as before_skills
 text=before_skills(text)
 d=json.loads((ROOT/'tools/fixtures/player-trim/preservation.json').read_text())
 for h in reversed(d['hunks']):
  assert text.count(h['after'])==1, 'Player-trim context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
