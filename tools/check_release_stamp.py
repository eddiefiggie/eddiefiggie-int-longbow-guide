"""Pacific-date candidate gate; historical files and unchanged builds are exempt."""
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import argparse,subprocess
from build_snapshot import current_build
ROOT=Path(__file__).resolve().parents[1]
def validate(previous,current,now):
    old=current_build(previous);new=current_build(current)
    if previous==current:return True
    assert old!=new,'Changed guide requires a new build stamp'
    date=now.astimezone(ZoneInfo('America/Los_Angeles')).strftime('%m-%d-%y')
    expected=date+'.'+str(int(old.split('.')[1])+1 if old.split('.')[0]==date else 1)
    assert new==expected,('Pacific release stamp',new,expected)
    return True
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--base-ref',required=True);a=p.parse_args()
    old=subprocess.check_output(['git','show',a.base_ref+':index.html'],cwd=ROOT).decode()
    validate(old,(ROOT/'index.html').read_text(),datetime.now(ZoneInfo('America/Los_Angeles')))
    print('Pacific release date and sequential build gate passed.')
