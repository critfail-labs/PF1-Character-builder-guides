// Writes name, types and rules text of every feat of a page, for feat_kinds.py. Usage: node tools/feat_texts.js <page> <out.json>
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();await p.goto('file://'+require('path').resolve(process.argv[2]));await p.waitForFunction(()=>typeof C!=='undefined'&&C&&document.querySelector('#tabs button'));
const r=await p.evaluate(()=>{const P=featPool();return{pool:P.length,f:P.map(f=>({n:f.n,ft:f.ft||[],s:foText(f),t:String(ownFeatText(f)||''),tp:f.tp||0}))}});
require('fs').writeFileSync(process.argv[3],JSON.stringify(r.f));console.log(r.pool,r.f.filter(f=>f.t.length<40).length,JSON.stringify(r.f[500]).slice(0,900));await b.close()})()
