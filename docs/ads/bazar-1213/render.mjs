// neuri.bazar (13-dic): imágenes fijas (4:5 y 9:16) y videos 9:16 de 12 s con música propia.
// Uso: CHROME=ruta node docs/ads/bazar-1213/render.mjs  → ads/bazar-1213/
import {chromium} from 'playwright-core';
import {execFileSync} from 'node:child_process';
import {mkdirSync,rmSync} from 'node:fs';
import path from 'node:path';
const here=path.dirname(new URL(import.meta.url).pathname);
const out=path.resolve(here,'../../../ads/bazar-1213');mkdirSync(out,{recursive:true});
const C={monday:[2.0,2.6,3.2,4.4,5.6,7.0,9.0],sold:[2.4,3.6,4.8,6.2,7.0,9.0],register:[2.0,3.0,4.0,5.0,5.8,7.0,9.0],all:[1.6,2.2,2.8,3.4,4.0,4.6,5.2,5.8,8.2],online:[1.8,2.3,2.8,3.3,4.6,6.0,8.4],booth:[3.0,3.6,4.0,4.4,5.6,6.6,8.4],hookA:[2.0,2.6,3.2,4.4,5.6,7.0,9.0],hookB:[1.8,2.8,3.8,5.6,8.6],hookC:[1.8,3.0,4.2,8.4]};
const ONLY=process.env.ONLY?process.env.ONLY.split(','):null;
const FPS=30,DUR=12;
const b=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{});
const url=(d,r,still)=>'file://'+here+`/ads.html?d=${d}&r=${r}`+(still?'&still=1':'');
for(const d of Object.keys(C).filter(k=>!ONLY||ONLY.includes(k))){
  for(const r of ['45','916']){
    const p=await b.newPage({viewport:{width:1080,height:r==='916'?1920:1350}});
    await p.goto(url(d,r,true));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
    await p.locator('.ad').screenshot({path:`${out}/neuri-bazar-${d}-${r==='916'?'9x16':'4x5'}.png`});await p.close();
  }
  const tmp=path.join(out,'_f_'+d);rmSync(tmp,{recursive:true,force:true});mkdirSync(tmp);
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto(url(d,'916'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
  for(let i=0;i<FPS*DUR;i++){
    await p.evaluate(s=>window.SEEK(s),i/FPS);
    await p.screenshot({path:`${tmp}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94});
  }
  await p.close();
  // música propia: acorde suave (La menor 9) con entrada y salida, más un «pop» por cada mensaje
  const pops=C[d];
  const inputs=['-f','lavfi','-i',`aevalsrc=0.05*sin(2*PI*220*t)+0.04*sin(2*PI*261.63*t)+0.035*sin(2*PI*329.63*t)+0.03*sin(2*PI*493.88*t)+0.02*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.25*t)):s=48000:d=${DUR}`];
  pops.forEach(()=>inputs.push('-f','lavfi','-i','aevalsrc=0.35*sin(2*PI*1320*t)*exp(-38*t)+0.2*sin(2*PI*880*t)*exp(-30*t):s=48000:d=0.25'));
  let fc=`[0:a]lowpass=f=1800,afade=t=in:st=0:d=1.5,afade=t=out:st=${DUR-1.5}:d=1.5[pad];`;
  pops.forEach((s,i)=>{fc+=`[${i+1}:a]adelay=${Math.round(s*1000)}|${Math.round(s*1000)}[p${i}];`});
  fc+=`[pad]${pops.map((_,i)=>`[p${i}]`).join('')}amix=inputs=${pops.length+1}:normalize=0,volume=1.4[a]`;
  const wav=path.join(tmp,'a.wav');
  execFileSync('ffmpeg',['-y',...inputs,'-filter_complex',fc,'-map','[a]','-t',String(DUR),'-ac','2',wav],{stdio:'inherit'});
  execFileSync('ffmpeg',['-y','-framerate',String(FPS),'-i',`${tmp}/f%04d.jpg`,'-i',wav,'-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',`${out}/neuri-bazar-${d}-9x16.mp4`],{stdio:'inherit'});
  rmSync(tmp,{recursive:true,force:true});
}
await b.close();
console.log('listo',out);
