import {createRequire} from 'module';const rq=createRequire('/opt/node22/lib/node_modules/');let pw;try{pw=rq('playwright')}catch{pw=rq('playwright-core')}
const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const h of 'abc'){await p.goto('file://'+process.cwd()+`/still_${h}.html`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`still_${h}.png`})}await b.close()
