const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-v20':'chrome-keyboard-visible-'+process.pid)];
if(process.env.QA_TEST_AUDIO==='1'){opts.splice(opts.indexOf('--mute-audio'),1);opts.push('--disable-background-timer-throttling','--disable-renderer-backgrounding');}
if(process.env.QA_FALLBACK==='1')opts.push('--disable-webgl','--disable-webgl2');
if(process.env.QA_ANGLE==='metal')opts.push('--use-gl=angle','--use-angle=metal');
if(process.env.QA_ANGLE==='software')opts.push('--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader');
const c=spawn(chrome,opts.concat('about:blank'),{stdio:['ignore','ignore','pipe','pipe','pipe']});
let err='';c.stderr.on('data',x=>{err=(err+x).slice(-5000)});
let buf='',id=0;const jobs=new Map(),exceptions=[];
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s),f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}else if(r.method==='Runtime.exceptionThrown')exceptions.push(r.params?.exceptionDetails?.exception?.description||r.params?.exceptionDetails?.text);}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));const timer=setTimeout(()=>{console.error('Chrome QA timed out',err.slice(-2000));c.kill();process.exit(1)},95000);
(async()=>{
 try{
 const hostGPU=await send('SystemInfo.getInfo',{});console.log('Chrome GPU',JSON.stringify({g:hostGPU.gpu.devices,webgl:hostGPU.gpu.featureStatus?.webgl,renderer:hostGPU.gpu.auxAttributes?.glRenderer}));
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 await call('Runtime.enable',{});
 const js=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,420)??'script');return r.result.value;};
 const go=async f=>{await call('Page.navigate',{url:pathToFileURL(path.join(dir,f)).href});};
 const wait=async(s,n=80)=>{for(let k=0;k<n;k++){if(await js(s))return; await sleep(80)}throw Error("wait: "+s+" console:"+exceptions.slice(-3).join('; '));};


 const files={base:'tunnel-lined.html',candidate:'keyboard-visible-candidate.html'};
 const expected={base:'38017910fafb39ad266193018f32928d96cb15665a14e9e173fe2409fa813e8e',candidate:'42b575746c383d70744b9853302ca8c27e24412d75d8cb1edeff30660695f869'};
 for(const [tag,name] of Object.entries(files))assert.equal(digest(path.join(dir,name)),expected[tag]);
 const browser=await send('Browser.getVersion',{});
 const results=[],select='[data-lv=gS]';
 const key=async (k,code,v,t)=>{await call('Input.dispatchKeyEvent',{type:'keyDown',key:k,code,windowsVirtualKeyCode:v,text:t});await call('Input.dispatchKeyEvent',{type:'keyUp',key:k,code,windowsVirtualKeyCode:v});}
 const tab=()=>key('Tab','Tab',9),enter=()=>key('Enter','Enter',13,'\r');
 const focus=async s=>await js('document.querySelector('+JSON.stringify(s)+').focus();true');
 const pt=async s=>await js('(()=>{const x=document.querySelector('+JSON.stringify(s)+');x.scrollIntoView({block:"center",behavior:"instant"});const r=x.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2}})()');
 const pointer=async(s,touch=false)=>{
  const p=await pt(s);
  if(touch){await call('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[p]});await call('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});}
  else {await call('Input.dispatchMouseEvent',{type:'mousePressed',...p,button:'left',clickCount:1});await call('Input.dispatchMouseEvent',{type:'mouseReleased',...p,button:'left',clickCount:1});}
 };
 const read=async()=>await js(`(()=>{const e=document.activeElement,p=document.querySelector('#play');return {active:e.id||e.getAttribute('data-lv')||e.getAttribute('data-s')||e.tagName,disabled:p.disabled,press:p.getAttribute('aria-pressed'),button:p.textContent,panel:document.querySelector('#runClock').textContent,focusVisible:p.matches(':focus-visible'),sy:scrollY,controlVisible:p.getBoundingClientRect().top>=0&&p.getBoundingClientRect().bottom<=innerHeight,focusOrigins:globalThis.qaSeen,restores:globalThis.qaRestores};})()`);
 const quiet="for(const s of ['#quietRun','[data-s=oncoming]','[data-o=\"my:40\"]','[data-o=\"ev:100\"]'])document.querySelector(s).click();true";
 const instrument="globalThis.qaSeen=[];globalThis.qaRestores=0;document.querySelector('#play').addEventListener('click',e=>qaSeen.push([e.isTrusted,e.detail,document.activeElement?.id]),true);document.querySelector('#play').addEventListener('focus',()=>qaRestores++);true";
 const cases=[['base',1440,'keyboard'],['candidate',1440,'keyboard'],['base',390,'keyboard'],['candidate',390,'keyboard'],['candidate',1440,'mouse'],['candidate',390,'mouse'],['candidate',390,'touch'],['candidate',390,'tab'],['candidate',1440,'other-focus'],['candidate',390,'reset']];
 for(const [tag,width,mode] of cases){
  await call('Emulation.setDeviceMetricsOverride',{width,height:width===1440?900:844,deviceScaleFactor:1,mobile:false});
  await call('Emulation.setCPUThrottlingRate',{rate:mode==='keyboard'||mode==='mouse'||mode==='touch'?1:4});
  await call('Emulation.setTouchEmulationEnabled',{enabled:mode==='touch',maxTouchPoints:1});
  await go(files[tag]);
  await wait('document.querySelector("#view3d")?.classList.contains("road-ready")');
  await js(quiet);await js(instrument);
  if(mode==='mouse'||mode==='touch')await pointer('#play',mode==='touch');
  else {
   if(width===390){await focus('.jumpDrive');await enter();await wait('document.activeElement.id==="play"');}
   else {await focus(select);await tab();await wait('document.activeElement.id==="play"');}
   await wait('(()=>{const r=document.querySelector("#play").getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight;})()');
   const bef=await read();assert(bef.button==='시작'&&bef.active==='play'&&bef.focusVisible);
   await enter();
  }
  if(['tab','other-focus','reset'].includes(mode)){
   for(let i=0;i<140;i++){if(await js('document.querySelector("#play").disabled'))break;await sleep(5);}
   assert(await js('document.querySelector("#play").disabled'),mode+' did not catch preparation');
   if(mode==='tab')await tab();
   else if(mode==='other-focus')await focus('#rewind');
   else await pointer('#rewind');
  }
  if(mode!=='reset')await wait('!document.querySelector("#play").disabled && document.querySelector("#play").textContent==="일시정지"',150);
  else {await wait('!document.querySelector("#play").disabled && document.querySelector("#runClock").textContent==="대기"');await sleep(320);}
  const x=await read();
  assert(x.focusOrigins?.[0]?.[0]===true,JSON.stringify(x));
  if(mode==='keyboard'&&tag==='candidate'){
   assert.equal(x.active,'play');assert(x.focusVisible&&x.controlVisible);assert.equal(x.restores,2);
   const pic=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(dir,'focus-visible-held-'+width+'.png'),Buffer.from(pic.data,'base64'));
   await enter();await wait('document.querySelector("#play").textContent==="이어서"');const paused=await read();assert(paused.controlVisible&&paused.active==='play');
  } else {
   assert.notEqual(x.active,'play',mode+' unexpectedly restored focus');
   if(width===390&&(mode==='mouse'||mode==='touch')) {await wait('window.scrollY<=5');assert.equal((await read()).controlVisible,false,'pointer road autoscroll must be preserved');}
   if(mode==='other-focus'||mode==='reset')assert.equal(x.active,'rewind');
   if(mode==='reset')assert.equal(x.panel,'대기');
   if(mode==='keyboard'){const pic=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(dir,'focus-visible-base-'+width+'.png'),Buffer.from(pic.data,'base64'));}
  }
  results.push({tag,width,mode,...x});
  console.log(JSON.stringify({tag,width,mode,active:x.active,focusVisible:x.focusVisible,restores:x.restores,focusOrigins:x.focusOrigins,button:x.button}));
 }
 assert.equal(exceptions.length,0,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,'keyboard-visible-proof.json'),JSON.stringify({browser:browser.product,results,exceptions,exact:expected},null,2));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
