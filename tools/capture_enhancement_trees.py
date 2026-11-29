"""Capture actual rendered Guide planner trees with system Chromium, no Wiki network reads."""
from pathlib import Path
import hashlib,json,os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def capture(url='http://127.0.0.1:3007'):
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('INTIANA_CHROMIUM','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-zygote','--single-process'])
  page=browser.new_page(viewport={'width':1100,'height':1000},device_scale_factor=1,reduced_motion='reduce')
  page.goto(url+'/enhancement-planner.html',wait_until='networkidle');images={}
  for slug in ('hw','dws','harper','aa'):
   item=page.locator('#tree-'+slug);assert item.is_visible();dest=ROOT/f'img/dps-{slug}.png';item.screenshot(path=str(dest));images[str(dest.relative_to(ROOT))]=hashlib.sha256(dest.read_bytes()).hexdigest()
  checks=[]
  for width in (1440,390):
   page.set_viewport_size({'width':width,'height':1000});page.goto(url+'/index.html',wait_until='networkidle')
   page.locator('nav.toc a[href="#enhancements-80-ap"]').click()
   for slug in ('hw','dws','harper','aa'):
    img=page.locator(f'img[src="img/dps-{slug}.png"]');img.scroll_into_view_if_needed();assert img.evaluate('(e)=>e.complete && e.naturalWidth>0')
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
   page.locator('a[href="enhancement-planner.html#tree-aa"]').click();assert page.locator('#tree-aa').is_visible();assert 'Elemental Damage III' in page.locator('#tree-aa').inner_text()
   page.goto(url+'/index.html#action-points-by-level');page.locator('#scourge-ap-path summary').click();assert page.locator('#scourge-ap-path table').is_visible()
   page.emulate_media(media='print');assert page.locator('#scourge-ap-path table').is_visible();page.emulate_media(media='screen')
   checks.append({'width':width,'contents_navigation':True,'all_images_loaded':True,'accessible_map_link':True,'scourge_disclosure':True,'page_overflow':False,'expanded_print_table_visible':True})
  browser.close()
 receipt={'method':'Actual browser element screenshots of generated enhancement-planner.html, headless Chromium (user-scoped @sparticuz/chromium); not in-game or third-party planner captures.','planner_sha256':hashlib.sha256((ROOT/'enhancement-planner.html').read_bytes()).hexdigest(),'images':images,'local_entry_checks':checks,'limits':'Not physical devices, live deployment or in-game training.'}
 (ROOT/'evidence/dps-tree-captures-2026-11-29.json').write_text(json.dumps(receipt,indent=2)+'\n')
if __name__=='__main__':
 from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
 from functools import partial
 from threading import Thread
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
 Thread(target=server.serve_forever,daemon=True).start()
 try:capture('http://127.0.0.1:'+str(server.server_port))
 finally:server.shutdown()

