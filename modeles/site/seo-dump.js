const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage();
await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());await p.goto('file://'+process.argv[2]);await p.waitForTimeout(300);
const d=await p.evaluate(()=>({SERIES,LEXIQUE,LEXTHEME,SCOL,SLUG,Q:QUIZZES.map(q=>({id:q.id,title:q.title,questions:q.questions}))}));fs.writeFileSync('/home/claude/seo-data.json',JSON.stringify(d,null,1));await b.close()})()
