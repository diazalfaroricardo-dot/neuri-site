import {createRequire} from 'module';import {spawn} from 'child_process';
const pw=createRequire('/opt/node22/lib/node_modules/')('playwright');const [,,mode,v]=process.argv;
const b=await pw.chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.cwd()+'/reg.html');await p.waitForFunction('window.ok');
if(mode=='t'){for(const t of [0,1.4,2.6,3.3,4.4,5.5,6.15,6.9,7.65,8.6,9.5,12])
 {await p.evaluate(t=>seek(t),t);await p.screenshot({path:`t_${v}_${String(t*10).padStart(3,'0')}.jpg`,type:'jpeg',quality:85})}}
else{const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`v_${v}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<405;i++){await p.evaluate(t=>seek(t),i/30);const j=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()
