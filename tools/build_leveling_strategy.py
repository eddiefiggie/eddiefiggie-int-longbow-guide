"""Render the scoped leveling strategy and its printable preparation sheet."""
import json
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
def render(source):
    sections=json.loads((ROOT/'tools/fixtures/leveling-strategy/sections.json').read_text())
    for name, body in sections.items():
        pattern=r'<!-- BEGIN '+name+r' -->.*?<!-- END '+name+r' -->'
        source,n=re.subn(pattern,'<!-- BEGIN '+name+' -->\n'+body+'\n<!-- END '+name+' -->',source,flags=re.S)
        assert n==1, name
    return source

def print_sheet(source):
    sections=json.loads((ROOT/'tools/fixtures/leveling-strategy/sections.json').read_text())
    return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Leveling gear preparation</title><style>body{font:16px/1.5 Georgia;max-width:54rem;margin:2rem auto;padding:1rem}a{overflow-wrap:anywhere}@media print{body{font-size:10pt;margin:0}section{break-inside:avoid}}</style><h1>Leveling gear preparation — 11-28-26.2</h1><p><a href="index.html#gear-band-15-19">Full selected recipes in the Guide</a>. Retain both 14-item kits and their existing crafts. Optional choices are not counted as selected benefits.</p>'+''.join(sections.values())+'</html>\n'
if __name__=='__main__':
    p=ROOT/'index.html';s=render(p.read_text());p.write_text(s)
    (ROOT/'leveling-gear-print.html').write_text(print_sheet(s))
