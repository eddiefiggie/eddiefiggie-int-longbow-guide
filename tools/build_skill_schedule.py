"""Regenerate the two selected heroic skill schedules."""
from pathlib import Path
import re
from skill_sync import render
ROOT=Path(__file__).resolve().parents[1]
def build(text):
 pattern=r'<!-- skill-schedule:start -->.*?<!-- skill-schedule:end -->'
 assert len(re.findall(pattern,text,re.S))==1,'unique skill schedule markers'
 return re.sub(pattern,'<!-- skill-schedule:start -->\n'+render()+'\n<!-- skill-schedule:end -->',text,flags=re.S)
if __name__=='__main__':
 p=ROOT/'index.html';p.write_text(build(p.read_text()))
