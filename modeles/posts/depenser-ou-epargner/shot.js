const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const dir=process.argv[2];const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
for(const f of fs.readdirSync(dir).filter(x=>x.endsWith('.html'))){await p.goto('file://'+path.resolve(dir,f));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:path.resolve(dir,f.replace('.html','.png'))});}
await b.close()})()
