#!/usr/bin/env node
// Dựng MP4 từ slide HTML "bấm từng ý" (khung ENGINE: phím →, ô #pos ghi "bước k/n").
//   node render.js --html bai.html --kich-ban           -> xuất kich-ban.json (chữ mới hiện ở từng ý)
//   node render.js --html bai.html --out video.mp4 [--audio thu_muc] [--work thu_muc] [--khong-tieng-dong] [--trang 1,4]
// Giọng đọc: thu_muc/SS_YY.(mp3|wav|m4a)  (SS = trang, YY = ý, 00 = lúc mở trang)
const {chromium}=require('playwright');const {spawn,execFileSync}=require('child_process');
const fs=require('fs'),path=require('path');
const A=process.argv.slice(2),opt=(k,d)=>{const i=A.indexOf('--'+k);return i<0?d:A[i+1]},has=k=>A.includes('--'+k);
const FPS=30,DT=1000/FPS,pad=n=>String(n).padStart(2,'0');
const HTML=path.resolve(opt('html')),OUT=path.resolve(opt('out','video.mp4')),AUDIO=opt('audio'),WORK=path.resolve(opt('work','_lam-viec'));
const SFX=!has('khong-tieng-dong');
fs.mkdirSync(WORK,{recursive:true});
const ff=a=>execFileSync('ffmpeg',['-loglevel','error','-y',...a]);

// Tiếng động tự tổng hợp bằng FFmpeg (không dính bản quyền)
const tone=(f,st,d,v)=>`${v}*sin(2*PI*${f}*(t-${st}))*exp(-(t-${st})*${d})*gte(t,${st})`;
const SOUNDS={
 trang:{d:.5,src:'anoisesrc=color=pink:amplitude=0.6:d=0.5:seed=7',af:'highpass=f=500,lowpass=f=3500,afade=t=in:d=0.22,afade=t=out:st=0.22:d=0.28,volume=2.0'},
 y:{d:.18,e:"0.35*sin(2*PI*(500*t+1600*t*t))*exp(-t*22)"},
 dung:{d:.45,e:tone(880,0,9,.25)+'+'+tone(1318.5,.09,9,.25)},
 sai:{d:.4,e:tone(311,0,9,.3)+'+'+tone(233,.13,9,.3)},
 khong:{d:.2,e:tone(620,0,35,.35)+'+'+tone(930,0,45,.15)},
 dapso:{d:.75,e:[523.25,659.25,783.99,1046.5].map((f,i)=>tone(f,(i*.08).toFixed(2),6,.18)).join('+')}};
function makeSounds(){for(const [n,s] of Object.entries(SOUNDS)){const o=path.join(WORK,`sfx_${n}.wav`);
  const src=s.src||`aevalsrc='${s.e}':d=${s.d}`;ff(['-f','lavfi','-i',src,...(s.af?['-af',s.af]:[]),'-ar','48000','-ac','2',o])}}
const kind=t=>/Đáp số/i.test(t)?'dapso':/KHÔNG PHẢI/.test(t)?'khong':/(^|[^\p{L}])SAI|^SAI/u.test(t)?'sai':/ĐÚNG/.test(t)?'dung':'y';
const clipOf=(n,k)=>AUDIO&&['mp3','wav','m4a'].map(e=>path.join(AUDIO,`${pad(n)}_${pad(k)}.${e}`)).find(fs.existsSync);
const durOf=f=>+execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',f]);

async function open(b,n){
 const ctx=await b.newContext({viewport:{width:1600,height:900},deviceScaleFactor:1.2});const p=await ctx.newPage();
 await p.route(/^https?:/,r=>r.abort());
 await p.clock.install({time:0});await p.clock.pauseAt(1000);
 await p.goto(require('url').pathToFileURL(HTML).href+'#'+n);
 await p.addStyleTag({content:'#bar,#hud,#toast,#notes{display:none!important}*{cursor:none!important}'});
 await p.evaluate(()=>document.fonts.ready);await p.clock.runFor(100);
 const m=(await p.evaluate(()=>document.querySelector('#pos').textContent)).match(/bước (\d+)\/(\d+)/);
 return {ctx,p,steps:m?+m[2]:0};
}
const textOf=(p,k)=>p.evaluate(k=>{const q=k?`.frame.cur [data-s="${k}"]`:'.frame.cur section';
  return [...document.querySelectorAll(q)].filter(e=>!k||!e.parentElement.closest(`[data-s="${k}"]`)).map(e=>{
   if(k)return e.textContent; const c=e.cloneNode(true);c.querySelectorAll('[data-s]:not([data-s="0"]),.foot,.sig,.logo').forEach(x=>x.remove());return c.textContent}).join(' ').replace(/\s+/g,' ').trim()},k);

async function slide(b,n){
 const {ctx,p,steps}=await open(b,n);
 await p.evaluate(()=>{const T=new WeakMap();let vt=0;window.__tick=dt=>{vt+=dt;for(const a of document.getAnimations()){if(!T.has(a)){a.pause();T.set(a,vt-dt)}try{a.currentTime=vt-T.get(a)}catch(e){}}}});
 const enc=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',String(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',path.join(WORK,`seg${pad(n)}.mp4`)],{stdio:['pipe','inherit','inherit']});
 let frames=0;const wavs=[];
 const hold=async sec=>{for(let i=0;i<Math.round(sec*FPS);i++){await p.clock.runFor(Math.round((frames+1)*DT)-Math.round(frames*DT));await p.evaluate(dt=>__tick(dt),DT);
   const img=await p.screenshot({type:'jpeg',quality:92});if(!enc.stdin.write(img))await new Promise(r=>enc.stdin.once('drain',r));frames++}};
 for(let k=0;k<=steps;k++){
  if(k)await p.keyboard.press('ArrowRight');
  const text=await textOf(p,k),clip=clipOf(n,k),last=k===steps;
  if(AUDIO&&!clip)throw new Error(`Thiếu giọng đọc ${pad(n)}_${pad(k)}`);
  const lead=SFX?.55:.4;
  const want=clip?lead+durOf(clip)+(last?1.1:.5):Math.min(7,Math.max(2,1.2+text.length/18))+(last?2:0);
  const sec=Math.round(Math.max(2.5,want)*FPS)/FPS;await hold(sec);
  const wav=path.join(WORK,`a${pad(n)}_${pad(k)}.wav`),inp=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo'],f=[],mix=['[0:a]'];
  let i=1;
  if(SFX){inp.push('-i',path.join(WORK,`sfx_${k?kind(text):'trang'}.wav`));f.push(`[${i}:a]volume=0.55[s]`);mix.push('[s]');i++}
  if(clip){inp.push('-i',clip);f.push(`[${i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${lead*1000}:all=1[v]`);mix.push('[v]')}
  f.push(`${mix.join('')}amix=inputs=${mix.length}:duration=longest:normalize=0[o]`);
  ff([...inp,'-filter_complex',f.join(';'),'-map','[o]','-t',String(sec),wav]);wavs.push(wav);
 }
 enc.stdin.end();await new Promise((res,rej)=>enc.on('close',c=>c?rej(new Error('ffmpeg lỗi '+c)):res()));await ctx.close();
 console.log('trang',n,'ý',steps,'giây',(frames/FPS).toFixed(1));return wavs;
}

(async()=>{const b=await chromium.launch();
 const first=await open(b,1);const total=await first.p.evaluate(()=>document.querySelectorAll('section.sl').length);await first.ctx.close();
 if(!total)throw new Error('File này không dùng khung slide ENGINE (không thấy section.sl)');
 const pages=opt('trang')?opt('trang').split(',').map(Number):Array.from({length:total},(_,i)=>i+1);
 if(has('kich-ban')){const res=[];for(const n of pages){const {ctx,p,steps}=await open(b,n);
    for(let k=0;k<=steps;k++){if(k){await p.keyboard.press('ArrowRight');await p.clock.runFor(50)}res.push({id:`${pad(n)}_${pad(k)}`,text:await textOf(p,k)})}await ctx.close()}
   fs.writeFileSync('kich-ban.json',JSON.stringify(res,null,1));console.log(total,'trang,',res.length,'đoạn -> kich-ban.json');await b.close();return}
 if(SFX)makeSounds();
 const q=[...pages],wavs={};
 await Promise.all(Array.from({length:4},async()=>{while(q.length){const n=q.shift();wavs[n]=await slide(b,n)}}));await b.close();
 const list=(name,files)=>{const f=path.join(WORK,name);fs.writeFileSync(f,files.map(x=>`file '${x.replace(/'/g,"'\\''")}'`).join('\n'));return f};
 const v=list('video.txt',pages.map(n=>path.join(WORK,`seg${pad(n)}.mp4`))),a=list('audio.txt',pages.flatMap(n=>wavs[n]));
 const snd=SFX||AUDIO;
 ff(['-f','concat','-safe','0','-i',v,...(snd?['-f','concat','-safe','0','-i',a,'-map','0:v','-map','1:a','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-b:a','160k']:[]),'-c:v','copy','-movflags','+faststart',OUT]);
 console.log('Xong:',OUT);
})().catch(e=>{console.error(e.message);process.exit(1)});
