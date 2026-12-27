const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
// node film2.js stills "3,15,36" outprefix | node film2.js frames t0 t1 outdir
(async()=>{const a=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('reel/full.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const seek=async t=>p.evaluate(t=>{document.getAnimations().forEach(x=>{x.pause();x.currentTime=t*1000})},t);
if(a[0]==='stills'){for(const t of a[1].split(',')){await seek(+t);await p.screenshot({path:a[2]+t+'.jpg',type:'jpeg',quality:90});}}
else{const t0=+a[1],t1=+a[2],out=a[3];fs.mkdirSync(out,{recursive:true});const n0=Math.round(t0*30),n1=Math.round(t1*30);for(let i=n0;i<n1;i++){await seek(i/30);await p.screenshot({path:path.join(out,String(i-n0).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92});}}
await b.close()})()
