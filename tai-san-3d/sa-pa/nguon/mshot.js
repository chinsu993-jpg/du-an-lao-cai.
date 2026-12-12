const {chromium}=require('playwright');const fs=require('fs');(async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1100,height:1100}});p.on('pageerror',e=>console.log('E:',e.message));p.on('console',m=>{if(m.type()=='error')console.log('CE:',m.text())});
await p.goto('http://127.0.0.1:8765/d3/models.html'+(process.argv[2]?'?m='+process.argv[2]:''));await p.waitForFunction('window.DONE',{timeout:500000});
const names=await p.evaluate(()=>Object.keys(window.OUT));fs.mkdirSync('d3/mo/png',{recursive:true});fs.mkdirSync('d3/mo/glb',{recursive:true});
for(const n of names){const o=await p.evaluate(n=>window.OUT[n],n);fs.writeFileSync('d3/mo/png/'+n+'.png',Buffer.from(o.png.split(',')[1],'base64'));fs.writeFileSync('d3/mo/glb/'+n+'.glb',Buffer.from(o.glb,'base64'))}
console.log(names.join(' '));await b.close()})()
