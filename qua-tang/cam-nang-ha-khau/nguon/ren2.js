// node ren2.js file.html outdir [pdfpath]
const {chromium}=require('playwright');(async()=>{const [,,html,od,pdf]=process.argv;const fs=require('fs');fs.mkdirSync(od,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/'+html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const bad=await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).map(i=>i.getAttribute('src')));console.log('ANH LOI',bad);
const s=await p.$$('.pg');for(let i=0;i<s.length;i++)await s[i].screenshot({path:od+'/p'+(i+1)+'.jpg',quality:80,type:'jpeg'});
if(pdf){await p.pdf({path:pdf,width:'1920px',height:'1080px',printBackground:true})}
await b.close()})()
