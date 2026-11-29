"""Exact .8 -> .7 restoration, solely for historical assertions."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def predecessor_html(text):
 from skill_integration import predecessor
 text=predecessor(text.encode(), target="skills").decode()
 data=json.loads((ROOT/'tools/fixtures/skill-sync/preservation.json').read_text())
 for h in reversed(data['hunks']):
  assert text.count(h['after'])==1,'Skill-sync reviewed context changed'
  text=text.replace(h['after'],h['before'],1)
 return text
