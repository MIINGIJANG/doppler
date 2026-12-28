#!/usr/bin/env node
// 그래픽 단계 사진 도구: 창을 띄우지 않는 크롬으로 게임을 열고, 정해진 순간까지 달린 뒤 멈춰 한 장을 저장한다.
//   node screenshot.mjs 0            → level-0.png
//   node screenshot.mjs 3 --light night --weather rain --scene crossL --at 8.5 --size 1280x720 --out night.png
// 따로 설치할 것은 없다. Node.js 22 이상과 크롬(또는 크로미움)만 있으면 된다. 크롬 위치를 못 찾으면 CHROME=경로 로 알려 준다.
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import {spawn} from 'node:child_process';import {fileURLToPath,pathToFileURL} from 'node:url'
const here=path.dirname(fileURLToPath(import.meta.url))
export const GAME=path.join(here,'Doppler-v24-3D.html')
const say=(...a)=>console.log(...a)

function findChrome(){
 const home=os.homedir(),pf=[process.env.PROGRAMFILES,process.env['PROGRAMFILES(X86)'],process.env.LOCALAPPDATA].filter(Boolean)
 const list=[process.env.CHROME,'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',home+'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Chromium.app/Contents/MacOS/Chromium','/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
  ...pf.flatMap(p=>[p+'\\Google\\Chrome\\Application\\chrome.exe',p+'\\Microsoft\\Edge\\Application\\msedge.exe']),
  '/usr/bin/google-chrome','/usr/bin/google-chrome-stable','/usr/bin/chromium','/usr/bin/chromium-browser','/snap/bin/chromium','/tmp/chromium']
 const found=list.find(p=>p&&fs.existsSync(p)&&fs.statSync(p).isFile())
 if(!found)throw Error('크롬을 찾지 못했어요. 구글 크롬을 설치하거나 CHROME=크롬위치 node screenshot.mjs 0 처럼 알려 주세요.')
 return found
}

// 빈 크롬을 하나 띄우고 게임 페이지를 연다. 인터넷은 막아서 접속 상태가 그림에 영향을 주지 않게 한다
export async function openPage({file=GAME,width=390,height=844,scale=2,init=''}={}){
 if(typeof WebSocket==='undefined')throw Error('Node.js 22 이상이 필요해요. 지금 버전: '+process.version)
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'doppler-shot-'))
 const root=process.getuid?.()===0
 const child=spawn(findChrome(),['--headless=new','--remote-debugging-port=0','--user-data-dir='+dir,'--no-first-run','--no-default-browser-check','--disable-extensions','--hide-scrollbars','--mute-audio','--force-color-profile=srgb','--autoplay-policy=no-user-gesture-required',
  // 그래픽카드마다 그림이 조금씩 달라지지 않게, 어느 컴퓨터에서나 같은 소프트웨어 그리기를 쓴다
  '--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling',
  // 화면을 조각조각 고쳐 그리면 글자와 둥근 모서리의 가장자리가 고친 순서에 따라 달라진다. 늘 통째로 다시 그리게 한다
  // 글자, 아이콘, 2D 화면은 그래픽 장치가 아니라 프로세서로 그린다. 그래픽 장치로 그리면 열 번에 한 번꼴로 가장자리가 달라졌다
  '--disable-gpu-rasterization','--disable-accelerated-2d-canvas','--disable-partial-raster','--disable-checker-imaging','--disable-threaded-animation','--disable-threaded-scrolling','--run-all-compositor-stages-before-draw','--disable-new-content-rendering-timeout','--disable-lcd-text','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows',...(root?['--no-sandbox']:[]),'about:blank'],{stdio:['ignore','ignore','pipe']})
 const gone=new Promise(ok=>child.once('exit',ok))
 const close=async()=>{child.kill();await Promise.race([gone,new Promise(z=>setTimeout(z,4000))]);if(child.exitCode===null&&child.signalCode===null)child.kill('SIGKILL');try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:5,retryDelay:200})}catch{}}
 try{
  const url=await new Promise((ok,no)=>{let t='';const late=setTimeout(()=>no(Error('크롬이 30초 안에 열리지 않았어요.')),30000);child.once('error',no);gone.then(()=>no(Error('크롬이 열리다 닫혔어요.\n'+t.slice(-600))));child.stderr.on('data',d=>{t+=d;const m=/ws:\/\/\S+/.exec(t);if(m){clearTimeout(late);ok(m[0])}})})
  const ws=new WebSocket(url);await new Promise((ok,no)=>{ws.onopen=ok;ws.onerror=()=>no(Error('크롬과 연결하지 못했어요.'))})
  let id=0,session;const waits=new Map(),errors=[]
  ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){const w=waits.get(m.id);waits.delete(m.id);m.error?w.no(Error(m.error.message)):w.ok(m.result)}
   else if(m.method==='Runtime.exceptionThrown')errors.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)
   else if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error')errors.push(m.params.args.map(a=>a.value??a.description??'').join(' '))}
  ws.onclose=()=>{for(const w of waits.values())w.no(Error('크롬이 도중에 닫혔어요.'));waits.clear()}
  const send=(method,params={})=>new Promise((ok,no)=>{waits.set(++id,{ok,no});ws.send(JSON.stringify({id,method,params,...(session?{sessionId:session}:{})}))})
  const {targetId}=await send('Target.createTarget',{url:'about:blank'});session=(await send('Target.attachToTarget',{targetId,flatten:true})).sessionId
  await send('Page.enable');await send('Runtime.enable');await send('Network.enable');await send('Network.setBlockedURLs',{urls:['http://*','https://*']})
  const phone=width<700||height<500
  await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:scale,mobile:phone,screenWidth:width,screenHeight:height})
  if(phone)await send('Emulation.setTouchEmulationEnabled',{enabled:true})
  await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:'light'},{name:'prefers-reduced-motion',value:'no-preference'}]})
  // 버튼과 창의 움직임은 시작하자마자 끝난 모습이 되게 한다. 움직이다 멈춘 층은 가장자리가 찍을 때마다 조금씩 달라진다
  await send('Page.addScriptToEvaluateOnNewDocument',{source:`{const f=Element.prototype.animate;Element.prototype.animate=function(...a){const m=f.apply(this,a);try{m.finish()}catch{}return m}
   addEventListener('DOMContentLoaded',()=>{const c=document.createElement('style');c.textContent='*,*::before,*::after{transition:none!important;animation-duration:.001s!important;animation-delay:0s!important;animation-iteration-count:1!important;caret-color:transparent!important}';document.head.append(c)})}`})
  if(init)await send('Page.addScriptToEvaluateOnNewDocument',{source:init})
  await send('Page.navigate',{url:pathToFileURL(path.resolve(file)).href})
  const run=async(f,...args)=>{const r=await send('Runtime.evaluate',{expression:`(${f})(...${JSON.stringify(args)})`,awaitPromise:true,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value}
  const until=async(f,ms,what)=>{const end=Date.now()+ms;for(;;){let ok=false;try{ok=await run(f)}catch{}if(ok)return;if(Date.now()>end)throw Error(what+' (기다린 시간 '+ms/1000+'초)'+(errors.length?'\n'+errors.slice(0,3).join('\n'):''));await new Promise(z=>setTimeout(z,80))}}
  // 같은 그림이 두 번 이어 나올 때까지 찍는다. 알림처럼 잠깐 떠 있던 것이 사라지는 도중의 화면은 저장하지 않는다
  const picture=async()=>{let last='';for(let i=0;i<12;i++){
   await run(()=>{for(const a of document.getAnimations()){try{a.effect?.getComputedTiming().endTime===Infinity?a.cancel():a.finish()}catch{}}})
   const {data}=await send('Page.captureScreenshot',{format:'png'});if(data===last)return Buffer.from(data,'base64');last=data;await new Promise(z=>setTimeout(z,450))}
   throw Error('화면이 멈추지 않아 사진을 찍지 못했어요.')}
  return {run,until,picture,errors,close}
 }catch(e){await close();throw e}
}

// 그린 장이 화면에 나갈 때까지 기다린다. 게임의 시계를 붙잡아 두었어도 이것은 브라우저의 진짜 화면 주기를 쓴다
export const shown=()=>new Promise(ok=>{const f=globalThis.__frame||requestAnimationFrame.bind(globalThis);f(()=>f(()=>ok()))})

// 상황을 고르고 달려서 at초에 멈춘 그림을 돌려준다
export async function shoot(page,{level=0,scene='oncoming',at=6,light,weather,cam,env,dark,loud=2}={}){
 const {run,until}=page
 await until(()=>!!globalThis.level102&&!document.getElementById('load96'),180000,'도로 그림을 준비하지 못했어요')
 await run((n,o)=>document.fonts.ready.then(()=>{
  LEVEL=n;clock102.step()
  const press=q=>{const b=document.querySelector(q);if(!b)throw Error('이런 조건이 없어요: '+q);b.click()}
  if(o.dark)press('#themeSwitch');press(`[data-s=${o.scene}]`);if(o.env)press(`[data-env=${o.env}]`)
  if(o.weather)press(`[data-weather=${o.weather}]`);if(o.light)press(`[data-light=${o.light}]`);if(o.cam)press(`[data-cam=${o.cam}]`)
  if(o.at>0)document.querySelector('#play').click()}),level,{scene,at,light,weather,cam,env,dark})
 // at이 0이면 출발 전 첫 화면을 찍는다
 if(!(at>0)){await new Promise(z=>setTimeout(z,300));await run(()=>clock102.step(30));return {png:await page.picture(),state:await run(()=>({level:LEVEL,filled:level102.filled(LEVEL),tick:clock102.tick,clock:'출발 전'}))}}
 await until(()=>!document.querySelector('#play').disabled&&document.querySelector('.lvbar.running'),120000,'주행 소리를 준비하지 못했어요')
 // 시간은 1/60초씩만 흐른다. 가운데는 계산만 하고 처음과 끝만 그린다
 const total=Math.round(at*60)
 // 그리는 장은 한 장씩 화면에 내보낸 뒤 다음으로 간다. 여러 장을 한꺼번에 그리면 겹친 순서가 달라 밝기가 1단계씩 어긋나는 점이 생긴다
 for(let i=0;i<total;){
  const draw=i===0||i>=total-loud,n=draw?1:Math.min(60,total-loud-i)
  await run((n,draw)=>{clock102.quiet=!draw;clock102.step(n);clock102.quiet=false},n,draw);i+=n
  if(draw)await run(shown)
 }
 const state=await run(()=>({level:LEVEL,filled:level102.filled(LEVEL),tick:clock102.tick,clock:document.querySelector('#runClock').textContent}))
 await run(()=>{document.activeElement?.blur();scrollTo(0,0)})
 return {png:await page.picture(),state}
}

async function main(){
 const a=process.argv.slice(2),o={};let level=0
 for(let i=0;i<a.length;i++){if(a[i].startsWith('--')){const k=a[i].slice(2);o[k]=k==='dark'?true:a[++i]}else level=Number(a[i])}
 if(!Number.isInteger(level)||level<0||level>9)throw Error('LEVEL은 0부터 9까지예요. 예: node screenshot.mjs 3')
 const [width,height]=(o.size||'390x844').split('x').map(Number),out=o.out||`level-${level}.png`,began=Date.now()
 const page=await openPage({file:o.file||GAME,width,height,scale:Number(o.scale||2),init:'globalThis.HOLD102=true'})
 try{
  const {png,state}=await shoot(page,{level,...o,at:Number(o.at??6)})
  if(page.errors.filter(e=>!/ERR_|Failed to load resource/.test(e)).length)throw Error('게임에서 오류가 났어요:\n'+page.errors.slice(0,3).join('\n'))
  fs.writeFileSync(out,png)
  say(`${out} 저장 · LEVEL ${state.level}${level&&!state.filled?' (아직 비어 있는 단계라 LEVEL 0과 같아요)':''} · 주행 ${state.clock} · ${width*Number(o.scale||2)}×${height*Number(o.scale||2)} · ${((Date.now()-began)/1000).toFixed(0)}초 걸림`)
 }finally{await page.close()}
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))main().catch(e=>{console.error('실패: '+e.message);process.exitCode=1})
