// LEVEL 0이 원본(개발판 101)의 노을 장면과 똑같은지 화소 하나하나 비교한다. 103부터는 언제나 노을이라, 원본에서만 노을을 골라 준다.
//   node work/level102/compare.mjs <원본 html> [장면 이름…]
// 원본에는 그림 시계가 없으므로, 이 도구가 브라우저의 시계와 소리 장치의 시각을 밖에서 붙잡아 같은 순간까지 달리게 한다.
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import zlib from 'node:zlib';import {openPage,shoot,shown,GAME} from '../../screenshot.mjs'
const [,,old,...names]=process.argv,scale=Number(process.env.SCALE||1),out=process.env.OUT
// 105부터는 감지 판단과 환경음이 달라 결과 카드의 글과 경고 빛이 원본과 다르다. 거리 그림만 견주려고, 임시 사본에서 감지를 104의 것으로 되돌리고 환경음을 끈다
let made;const now=()=>made??=(()=>{let s=fs.readFileSync(GAME,'utf8');const i=s.indexOf('    if (this.ridges) { if (confirm105(this, t,'),k='    else if (!this.detected && this.onT >= 1) this.detected = true;',j=s.indexOf(k,i),q='S={auto:1,alert:1,ear:1';if(i<0||j<0||s.split(q).length!==2)throw Error('105의 감지 자리를 찾지 못했어요')
 s=s.slice(0,i)+'    if (!this.detected && (this.onT >= 1 || this.ridgeT>=.29)) this.detected = true;'+s.slice(j+k.length);const f=path.join(os.tmpdir(),`doppler-ear104-${process.pid}.html`);fs.writeFileSync(f,s.replace(q,'S={auto:0,alert:0,ear:0'));process.on('exit',()=>fs.rmSync(f,{force:true}));return f})()
const all={
 첫화면:{at:0},기본:{},뒤에서:{scene:'pass',at:28.5},교차로:{scene:'crossL',at:8.5},고가도로:{scene:'over',at:9.5},터널:{scene:'pass',at:10.5,env:'tunnel'},
 비:{scene:'oncoming',at:5.5,weather:'rain'},PC:{at:6.5,size:[1280,720]},가로:{at:4.5,size:[844,390]},차량시점:{at:5.5,cam:'clay'},광역:{at:5.5,cam:'wide'},주소창:{at:7.5,size:[390,664],dark:true}}
// png를 풀어 화소로 바꾼다(8비트 RGB, RGBA)
export function pixels(b){
 let w=0,h=0,k=0;const parts=[];for(let i=8;i<b.length;){const n=b.readUInt32BE(i),t=b.toString('latin1',i+4,i+8),d=b.subarray(i+8,i+8+n);if(t==='IHDR'){w=d.readUInt32BE(0);h=d.readUInt32BE(4);k={2:3,6:4}[d[9]];if(d[8]!==8||!k)throw Error('png 형식')}if(t==='IDAT')parts.push(d);i+=n+12}
 const raw=zlib.inflateSync(Buffer.concat(parts)),row=w*k,p=Buffer.alloc(row*h)
 for(let y=0;y<h;y++){const f=raw[y*(row+1)];for(let x=0;x<row;x++){const v=raw[y*(row+1)+1+x],a=x<k?0:p[y*row+x-k],u=y?p[(y-1)*row+x]:0,c=y&&x>=k?p[(y-1)*row+x-k]:0;let g=0;if(f===1)g=a;else if(f===2)g=u;else if(f===3)g=(a+u)>>1;else if(f===4){const q=a+u-c,A=Math.abs(q-a),U=Math.abs(q-u),C=Math.abs(q-c);g=A<=U&&A<=C?a:U<=C?u:c}p[y*row+x]=v+g}}
 return {w,h,k,p}}
export function differ(x,y){const a=pixels(x),b=pixels(y);if(a.w!==b.w||a.h!==b.h)throw Error('크기가 달라요');let n=0,most=0,box=[1e9,1e9,-1,-1];for(let i=0;i<a.w*a.h;i++){let d=0;for(let c=0;c<3;c++)d=Math.max(d,Math.abs(a.p[i*a.k+c]-b.p[i*b.k+c]));if(d){n++;most=Math.max(most,d);const X=i%a.w,Y=i/a.w|0;box=[Math.min(box[0],X),Math.min(box[1],Y),Math.max(box[2],X),Math.max(box[3],Y)]}}return {n,total:a.w*a.h,most,box:n?box:null}}
export const held=()=>{
 // 103처럼 첫 장부터 노을이 되게 한다. 낮으로 한 번 그린 뒤 바꾸면 거리 반사 띠가 낮의 그림자를 물고 찍힌다
 document.addEventListener('readystatechange',()=>{const v=document.getElementById('driveView');if(document.readyState==='interactive'&&v)v.dataset.light='dusk'})
 const V=globalThis.V={now:1000,sound:-.15,q:new Map(),id:1,quiet:false};globalThis.fixedQuality77=true
 globalThis.__frame=globalThis.requestAnimationFrame.bind(globalThis);performance.now=()=>V.now;globalThis.requestAnimationFrame=f=>{V.q.set(V.id,f);return V.id++};globalThis.cancelAnimationFrame=i=>{V.q.delete(i)}
 const D=Date;globalThis.Date=class extends D{constructor(...a){if(a.length)super(...a);else super(2026,0,1,9,41,0)}}
 const A=globalThis.AudioContext;globalThis.AudioContext=class extends A{get currentTime(){return V.sound}get outputLatency(){return 0}get baseLatency(){return 0}getOutputTimestamp(){return null}}
 const g=CanvasRenderingContext2D.prototype,di=g.drawImage;g.drawImage=function(...a){if(!V.quiet)return di.apply(this,a)}
 V.at=(t,sound)=>{V.now=t;if(sound!=null)V.sound=sound;const q=[...V.q.values()];V.q.clear();for(const f of q)f(V.now)}}
async function original(page,{scene='oncoming',at=6,weather,cam,env,dark}){
 const light='dusk'
 const {run,until}=page
 await until(()=>!!globalThis.HOOK&&!document.getElementById('load96'),180000,'원본 준비')
 await run(o=>document.fonts.ready.then(()=>{V.at(V.now+1000/60);const press=q=>document.querySelector(q).click()
  if(o.dark)press('#themeSwitch')}),{dark})
 // 어두운 화면을 켜면 원본은 잠시 뒤 스스로 밤을 고른다. 그 다음에 노을을 고른다
 await run(shown)
 await run(o=>Promise.resolve().then(()=>{const press=q=>document.querySelector(q).click();press(`[data-s=${o.scene}]`);if(o.env)press(`[data-env=${o.env}]`);if(o.weather)press(`[data-weather=${o.weather}]`);if(o.light)press(`[data-light=${o.light}]`);if(o.cam)press(`[data-cam=${o.cam}]`);if(o.at>0)press('#play')}),{scene,at,light,weather,cam,env,dark})
 if(!(at>0)){await new Promise(z=>setTimeout(z,300));await run(()=>{const s=V.now;for(let i=1;i<=30;i++)V.at(s+i*1000/60)});return page.picture()}
 await until(()=>!document.querySelector('#play').disabled&&V.q.size&&document.querySelector('.lvbar.running'),120000,'원본 소리 준비')
 // 원본은 소리 장치의 시각을 따라 달리므로 그 시각을 k/60초로 정확히 맞춘다. 원본의 뒤쪽 거울은 두 장에 한 번만 새로 그리므로, 마지막 장이 새로 그리는 차례가 되게 맞춘다
 const total=Math.round(at*60);await run(()=>{globalThis.S=V.now+150})
 // 사진 도구와 똑같이 첫 칸(k=1)부터 그린다. 비칠 거리를 찍어 두는 일이 첫 장에 일어나기 때문이다
 for(let i=0;i<total;){
  const draw=i===0||i>=total-2,n=draw?1:Math.min(60,total-2-i)
  await run((i,n,draw,last)=>{V.quiet=!draw;if(last)HOOK.turn=0;for(let k=i+1;k<=i+n;k++)V.at(S+k*1000/60,k/60);V.quiet=false},i,n,draw,i===total-1);i+=n
  if(draw)await run(shown)
 }
 await run(()=>{document.activeElement?.blur();scrollTo(0,0)});return page.picture()}
async function one(name){
 const {size=[390,844],...o}=all[name],box={width:size[0],height:size[1],scale}
 const f=path.join(fs.mkdtempSync(path.join(os.tmpdir(),'doppler-old-')),'old.html'),mark='globalThis.refreshDrive?.()\n}catch(e)',src=fs.readFileSync(old,'utf8');if(src.split(mark).length!==2)throw Error('원본에서 끼울 자리를 찾지 못했어요')
 fs.writeFileSync(f,src.replace(mark,()=>'globalThis.HOOK=mirror80;{const f=r.render;r.render=(...a)=>{if(!V.quiet)return f.apply(r,a)}}\n'+mark))
 const job=async(opt,go)=>{const page=await openPage({...box,...opt});try{return await go(page)}finally{await page.close()}}
 const [a,b]=await Promise.all([job({file:f,init:`(${held})()`},p=>original(p,o)),job({file:now(),init:'globalThis.HOLD102=true'},p=>shoot(p,o).then(r=>r.png))])
 fs.rmSync(path.dirname(f),{recursive:true});if(out){fs.writeFileSync(path.join(out,name+'-원본.png'),a);fs.writeFileSync(path.join(out,name+'-LEVEL0.png'),b)}
 const d=differ(a,b);console.log(name,'다른 화소',d.n,'/',d.total,d.n?'가장 큰 차이 '+d.most+' 자리 '+d.box:'');return d.n}
if(process.argv[1]?.endsWith('compare.mjs')){let bad=0;for(const n of names.length?names:Object.keys(all))bad+=await one(n)>0;process.exitCode=bad?1:0}
