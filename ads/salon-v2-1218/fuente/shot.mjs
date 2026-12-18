// node shot.mjs t 0 1.5 ...  |  node shot.mjs v inicio fin salida.mp4   (necesita: python3 -m http.server 8931 en esta carpeta)
import {createRequire} from 'module';import {spawn} from 'child_process';
const pw=createRequire('/opt/npm-tools/node_modules/')('playwright');const [,,mode,...A]=process.argv;
const b=await pw.chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8931/ad.html');await p.waitForFunction('window.ok',null,{timeout:90000});
if(mode=='t')for(const t of A){const s=Date.now();await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`t_${String(Math.round(t*100)).padStart(4,'0')}.jpg`,type:'jpeg',quality:88});console.log(t,Date.now()-s)}
else{const[i0,i1,out]=A,f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','tmp_'+out],{stdio:['pipe','inherit','inherit']});
for(let i=+i0;i<+i1;i++){await p.evaluate(t=>seek(t),i/30);const j=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(j))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();const c=await new Promise(r=>f.on('close',r));if(c)process.exit(1);(await import('fs')).renameSync('tmp_'+out,out)}
await b.close()
