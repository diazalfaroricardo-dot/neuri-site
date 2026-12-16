import {createRequire} from 'module';import fs from 'fs';import {spawn} from 'child_process';
const rq=createRequire('/opt/node22/lib/node_modules/');let pw;try{pw=rq('playwright')}catch{pw=rq('playwright-core')}
const [,,mode,h]=process.argv;const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/ad.html?h='+h);await p.waitForFunction('window.ok');
if(mode=='t'){for(const t of [0,1.7,3.2,5,8.3,12.6,13.9,16]){await p.evaluate(t=>seek(t),t);await p.screenshot({path:`t_${h}_${t}.jpg`,type:'jpeg',quality:85})}}
else{const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',`v_${h}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<510;i++){await p.evaluate(t=>seek(t),i/30);const j=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()
