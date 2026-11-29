// Capture our own rendered planners; never a third-party or in-game screenshot.
// Run a local HTTP server at the repo root, then: node tools/capture_tree_maps.cjs URL
const {chromium}=require('playwright');
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.resolve(__dirname,'..'),base=process.argv[2]||'http://127.0.0.1:8767';
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(path.join(root,p))).digest('hex');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:1100,height:1100},deviceScaleFactor:1});const receipt={};
 const maps=[['enhancement-planner.html','hw','hw-rank-clarification'],['enhancement-planner.html','dws','dws-rank-clarification'],['enhancement-planner.html','harper','harper-tier-clarification'],['enhancement-planner.html','aa','aa-current-tree'],...['shiradi','shadowdancer','fatesinger'].map(x=>['destiny-planner.html',x,'11-29-26.4-'+x+'-tree'])];
 for(const [source,slug,file] of maps){
  await page.goto(base+'/'+source);const element=page.locator('#tree-'+slug);await element.screenshot({path:path.join(root,'img',file+'.png')});
  const image='img/'+file+'.png';receipt[image]={kind:'rendered Guide planner capture; not in-game',source,selector:'#tree-'+slug,source_sha256:hash(source),image_sha256:hash(image),visible_text:await element.innerText(),reference_sha256:hash('tools/fixtures/tree-source-review/reference.json')};
 }
 fs.writeFileSync(path.join(root,'evidence/tree-image-sources.json'),JSON.stringify(receipt,null,2)+'\n');await browser.close();
})();
