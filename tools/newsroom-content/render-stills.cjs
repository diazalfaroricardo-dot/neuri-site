const { chromium } = require(process.env.PW||'playwright');
(async()=>{
const fs=require('fs'),path=require('path');
const dir = path.resolve('html'); fs.mkdirSync('png',{recursive:true});
const b = await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{}); const p = await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for (const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html')&&f.startsWith(process.argv[2]||'')).sort()) {
  await p.goto('file://'+path.join(dir,f)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(150);
  await p.screenshot({path:'png/'+f.replace('.html','.png')});
}
await b.close(); console.log('ok');
})();
