const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const n of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1240,height:1800},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const h=await p.evaluate(()=>document.getElementById('p').offsetHeight);
await p.locator('#p').screenshot({path:n+'.png'});
await p.pdf({path:n+'.pdf',width:'1240px',height:h+'px',printBackground:true});console.log(n,h);await p.close()}
await b.close()})()
