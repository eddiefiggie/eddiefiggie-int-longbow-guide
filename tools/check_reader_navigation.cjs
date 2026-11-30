const {chromium}=require('playwright');const fs=require('fs');const assert=require('node:assert/strict');
const base=process.argv[2]||'http://127.0.0.1:8898/';
(async()=>{const browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox']});let receipts=[];
for(const width of [1440,390]){const page=await browser.newPage({viewport:{width,height:900},reducedMotion:'reduce'});await page.goto(base);await page.screenshot({path:`/tmp/pdf-nav-front-${width}.png`});
let row={width,jumps:[],details:[],contrast:{}};
for(const label of ['Build','Leveling','Gear','How to Play']){await page.locator('.quick-jumps a',{hasText:new RegExp('^'+label+'$')}).click();await page.waitForTimeout(120);row.jumps.push({label,hash:new URL(page.url()).hash,top:await page.evaluate(()=>document.getElementById(location.hash.slice(1)).getBoundingClientRect().top)});}
for(const id of ['heroic-lives','third-tree-fatesinger-or-legendary-dreadnought-build-decision','rules-the-build-depends-on','critical-profile']){await page.goto(base+'#'+id);await page.waitForTimeout(120);row.details.push(await page.evaluate(id=>{let t=document.getElementById(id),p=t.parentElement,closed=[];for(;p;p=p.parentElement)if(p.tagName==='DETAILS'&&!p.open)closed.push(p.outerHTML.slice(0,100));return {id,closed,visible:t.getClientRects().length>0}},id));}
await page.goto(base+'#gear-band-20-29');await page.waitForTimeout(120);const table=page.locator('#gear-band-20-29').locator('xpath=following-sibling::div[contains(@class,"tw")][1]');await table.focus();await page.keyboard.press('ArrowRight');await page.waitForTimeout(100);row.gear=await table.evaluate(el=>({tabindex:el.tabIndex,role:el.getAttribute('role'),scrollLeft:el.scrollLeft,scrollWidth:el.scrollWidth,clientWidth:el.clientWidth,slotPosition:getComputedStyle(el.querySelector('td')).position}));await page.screenshot({path:`/tmp/pdf-nav-gear-${width}.png`});
for(const theme of ['light','dark']){await page.evaluate(t=>document.documentElement.dataset.theme=t,theme);row.contrast[theme]=await page.locator('.field-download a').evaluate(el=>{let s=getComputedStyle(el);function lum(c){let a=c.match(/[\d.]+/g).slice(0,3).map(Number).map(v=>{v/=255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)});return a[0]*.2126+a[1]*.7152+a[2]*.0722}let a=lum(s.color),b=lum(s.backgroundColor);return {fg:s.color,bg:s.backgroundColor,ratio:(Math.max(a,b)+.05)/(Math.min(a,b)+.05)}});}
await page.goto(base);// Download URL bytes are checked below.
await page.locator('.quick-jumps a').first().focus();await page.keyboard.press('Tab');row.keyboard=await page.evaluate(()=>document.activeElement.textContent);
const response=await page.request.get(base+'field-guide.pdf');row.pdf={status:response.status(),exact:(await response.body()).equals(fs.readFileSync('field-guide.pdf'))};row.overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
await page.evaluate(()=>{window.dispatchEvent(new Event('beforeprint'))});row.printOpen=await page.locator('details:not([open])').count();await page.evaluate(()=>window.dispatchEvent(new Event('afterprint')));
if(width===1440)await page.pdf({path:'/tmp/pdf-nav-online-print.pdf',printBackground:true});assert.equal(row.overflow,false);assert.equal(row.pdf.status,200);assert.equal(row.pdf.exact,true);assert.equal(row.printOpen,0);assert.equal(row.keyboard,'Leveling');
for(const j of row.jumps)assert.ok(Math.abs(j.top)<2,j.label);
for(const d of row.details){assert.equal(d.closed.length,0,d.id);assert.equal(d.visible,true,d.id);}
for(const theme of ['light','dark'])assert.ok(row.contrast[theme].ratio>=4.5);
assert.equal(row.gear.tabindex,0);assert.equal(row.gear.slotPosition,'sticky');if(width===390)assert.ok(row.gear.scrollLeft>0);
receipts.push(row);await page.close();}
fs.writeFileSync('/tmp/pdf-nav-browser-results.json',JSON.stringify(receipts,null,2));console.log(JSON.stringify(receipts,null,2));await browser.close()})();
