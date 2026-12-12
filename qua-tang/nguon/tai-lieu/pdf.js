const { chromium } = require('playwright'); const path=require('path');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:794,height:1123}});
 for(const n of process.argv.slice(2)){
  await p.goto('file://'+path.resolve(n+'.html'),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  const bad=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((s,i)=>{const r=s.getBoundingClientRect();let m=0;s.querySelectorAll('p,h2,h3,ul,table,div.luu,div.luoi,img.anh').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom-r.top)});return [i+1,Math.round(m)]}).filter(x=>x[1]>1050));
  console.log(n,'TRAN',JSON.stringify(bad));
  await p.pdf({path:n+'.pdf',width:'794px',height:'1123px',printBackground:true});
 }
 await b.close();})();
