const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-v20':'chrome-ui-sweep-v20-'+process.pid)];
if(process.env.QA_TEST_AUDIO==='1'){opts.splice(opts.indexOf('--mute-audio'),1);opts.push('--disable-background-timer-throttling','--disable-renderer-backgrounding');}
if(process.env.QA_FALLBACK==='1')opts.push('--disable-webgl','--disable-webgl2');
if(process.env.QA_ANGLE==='metal')opts.push('--use-gl=angle','--use-angle=metal');
if(process.env.QA_ANGLE==='software')opts.push('--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader');
const c=spawn(chrome,opts.concat('about:blank'),{stdio:['ignore','ignore','pipe','pipe','pipe']});
let err='';c.stderr.on('data',x=>{err=(err+x).slice(-5000)});
let buf='',id=0;const jobs=new Map(),exceptions=[];
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s),f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}else if(r.method==='Runtime.exceptionThrown')exceptions.push(r.params?.exceptionDetails?.exception?.description||r.params?.exceptionDetails?.text);}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));const timer=setTimeout(()=>{console.error('Chrome QA timed out',err.slice(-2000));c.kill();process.exit(1)},58000);
(async()=>{
 try{
 const hostGPU=await send('SystemInfo.getInfo',{});console.log('Chrome GPU',JSON.stringify({g:hostGPU.gpu.devices,webgl:hostGPU.gpu.featureStatus?.webgl,renderer:hostGPU.gpu.auxAttributes?.glRenderer}));
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 await call('Runtime.enable',{});
 const js=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,420)??'script');return r.result.value;};
 const go=async f=>{await call('Page.navigate',{url:pathToFileURL(path.join(dir,f)).href});};
 const wait=async(s,n=80)=>{for(let k=0;k<n;k++){if(await js(s))return; await sleep(80)}throw Error("wait: "+s+" console:"+exceptions.slice(-3).join('; '));};

 const chromeVersion=await send('Browser.getVersion',{});
 assert.match(hostGPU.gpu.auxAttributes?.glRenderer??'',/Metal Renderer.*Apple/i);
 await call('Accessibility.enable',{});
 const demo=process.env.QA_BASE==='1'?'../first-screen-candidate.html':'tunnel-lined.html', rows=[];
 const k=async (key,code,n,text)=>{await call('Input.dispatchKeyEvent',{type:'keyDown',key,code,windowsVirtualKeyCode:n,text});await call('Input.dispatchKeyEvent',{type:'keyUp',key,code,windowsVirtualKeyCode:n});};
 const enter=()=>k('Enter','Enter',13,'\r');
 const focus=async sel=>{await js("document.querySelector("+JSON.stringify(sel)+").focus();true");};
 const state=async()=>await js(`(()=>{
 const q=s=>document.querySelector(s),b=s=>{const e=q(s),r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,b:r.bottom,r:r.right}};
 const road=b('#view3d'),phone=b('.phone'),judge=b('.card.live'),control=b('#play'),options=b('section[aria-labelledby=setH]'),sound=b('section[aria-labelledby=anaH]');
 return {road,phone,judge,control,options,sound,overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,panelWarnings:q('.panelCaution').textContent,counts:['#play','#rewind','.lvbar'].map(s=>document.querySelectorAll(s).length),
  stop:getComputedStyle(q('#stop')).display,jump:b('.jumpDrive'),focus:document.activeElement.id,liveRole:q('.card.live').getAttribute('role'),liveState:q('#state').getAttribute('aria-live'),
  status:q('#runClock').textContent,play:q('#play').textContent,mode:q('#play').getAttribute('aria-pressed'),progress:q('#routeProgress').value,
  phoneSpeed:+q('#phSpd').textContent,driveSpeed:q('#driveSpeed').textContent,score:q('#liveScore').textContent,range:q('#driveRange').textContent,state:q('#state').textContent,
  phoneTurn:q('#phT1').textContent,phoneWarning:q('#phBan').classList.contains('on'),phoneLabel:q('#phB2').textContent,
  bodyValid:Array.from(document.querySelectorAll('.lvbar button, .cols button, .soundHead #quietRun')).filter(e=>e.offsetWidth>0&&e.offsetHeight>0).every(e=>{const r=e.getBoundingClientRect();return r.width>=22&&r.height>=22&&r.left>=-0.5&&r.right<=innerWidth+.5;}),
  gl:typeof globalThis.dopplerGL==='function'&&globalThis.useGL!==false};
 })()`);
 const pic=async(name,clip)=>{const v=await call('Page.captureScreenshot',{format:'png',...(clip?{clip}:{})});fs.writeFileSync(path.join(dir,name),Buffer.from(v.data,'base64'));};
 const frameHashes=async()=>await js(`(()=>{
   const hash=c=>{const e=document.querySelector(c),a=e.getContext('2d').getImageData(0,0,e.width,e.height).data;let h=2166136261;for(let i=0;i<a.length;i+=92)h=Math.imul(h^a[i],16777619); return h>>>0;};return [hash('#view3d'),hash('#phMap')];
 })()`);
 for(const [width,height] of (process.env.QA_SHORT?[[1440,900]]:[[1440,900],[768,900],[547,844],[390,844],[320,700]])){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  await go(demo);await wait('document.querySelector("#view3d")?.classList.contains("road-ready") && !!document.querySelector("#phMap")');
  const idle=await state();
  assert(idle.gl&&idle.overflow===0&&idle.bodyValid&&idle.stop==='none'&&idle.counts.every(x=>x===1)&&idle.liveRole==='region'&&idle.liveState==='polite'&&idle.panelWarnings.includes('실차 미검증'),JSON.stringify(idle));
  const ax=(await call('Accessibility.getFullAXTree',{})).nodes;
  assert.equal(ax.filter(x=>!x.ignored&&x.role?.value==='button'&&x.name?.value==='시작').length,1);
  assert.equal(ax.filter(x=>!x.ignored&&x.role?.value==='button'&&x.name?.value==='일시정지').length,0);
  if(width>=1024)assert(idle.road.x<idle.phone.x&&idle.phone.x<idle.judge.x&&Math.abs(idle.road.y-idle.judge.y)<2&&Math.abs(idle.road.y-idle.phone.y)<2&&idle.jump.h===0);
  else if(width>=390)assert(idle.road.b<idle.phone.y&&idle.phone.x<idle.judge.x&&Math.abs(idle.phone.y-idle.judge.y)<2&&idle.jump.h>=44);
  else assert(idle.road.b<idle.phone.y&&idle.phone.b<idle.judge.y&&idle.jump.h>=44);
  assert(idle.options.y>=Math.max(idle.road.b,idle.phone.b,idle.judge.b)&&idle.sound.y>=idle.options.b,'section order');
  await pic('sweep-idle-'+width+'.png');
  await js("for(const s of ['#quietRun','[data-s=oncoming]','[data-o=\"my:40\"]','[data-o=\"ev:100\"]'])document.querySelector(s).click();true");
  const selectors=['#quietRun','[data-s=oncoming]','[data-o="my:40"]','[data-o="ev:100"]'];
  const selected=await js("("+ JSON.stringify(selectors) +").map(s=>document.querySelector(s).getAttribute('aria-pressed'))");
  assert.deepEqual(selected,['true','true','true','true']);
  const cab='[data-lv=aL]';await focus(cab);await k(' ','Space',32,' ');
  assert.equal(await js("document.querySelector('[data-lv=aL]').getAttribute('aria-pressed')"),'true');
  if(width<1024){
   await focus('.jumpDrive');await enter();
   await wait('location.hash==="#play"&&document.activeElement.id==="play"');
  }else await focus('#play');
  await wait('(()=>{const r=document.querySelector("#play").getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.width>=41&&r.height>=38;})()');
  const focused=await state();
  assert.equal(focused.status,'대기');assert.equal(focused.focus,'play');assert.equal(focused.play,'시작');
  if([768,390,320].includes(width))await pic('sweep-controls-'+width+'.png');
  if(!process.env.QA_LAYOUT_ONLY&&[1440,768,390].includes(width)){
   await js("globalThis.QAEvents=[];document.querySelector('#play').addEventListener('click',e=>globalThis.QAEvents.push([e.isTrusted,e.detail]));true");
   await enter();
   await wait('document.querySelector("#play").textContent==="일시정지" && !!globalThis.driveOutput?.context');
   console.log("audio start",JSON.stringify(await js('(()=>{const a=globalThis.driveOutput.context;return {state:a.state,t:a.currentTime,ts:a.getOutputTimestamp(),now:performance.now(),sink:a.sinkId}})()')));
   if(process.env.QA_SILENT_SINK==='1'){
    const sink=await js('Promise.race([globalThis.driveOutput.context.setSinkId({type:"none"}).then(()=>true,e=>String(e)),new Promise(r=>setTimeout(()=>r("timeout"),2000))])');
    console.log("silent sink",sink);assert.equal(sink,true);
   }
   await wait('document.querySelector("#play").textContent==="일시정지" && document.querySelector("#routeProgress").value>=0.06',130).catch(async e=>{console.log(JSON.stringify({state:await state(),why:await js('document.querySelector("#msgPanel").textContent'),events:await js('globalThis.QAEvents'),audio:await js('({state:globalThis.driveOutput?.context?.state,t:globalThis.driveOutput?.context?.currentTime,rate:globalThis.driveOutput?.context?.sampleRate,ts:globalThis.driveOutput?.context?.getOutputTimestamp?.(),now:performance.now(),volume:globalThis.driveOutput?.gain.value,sink:globalThis.driveOutput?.context?.sinkId})')}));throw e});

   const running=await state(), frames=await frameHashes();
   assert.equal(running.phoneSpeed,40);assert.equal(running.driveSpeed,'40 km/h');assert.match(running.range,/^\d+ m$/);
   assert.equal(running.mode,'true');assert.notEqual(running.status,'대기');
   await wait('document.querySelector("#routeProgress").value>=0.10',100);
   const advanced=await state(), later=await frameHashes();
   assert(advanced.progress>running.progress&&Number.parseInt(advanced.range)<Number.parseInt(running.range),'drive clock/distance frozen');
   assert(advanced.phoneSpeed===running.phoneSpeed&&advanced.driveSpeed===running.driveSpeed);
   assert(frames[0]!==later[0]&&frames[1]!==later[1],'road or phone view failed to update');
   await js("window.scrollTo({top:0,behavior:'instant'});true");await sleep(120);await pic('sweep-running-'+width+'.png');
   await focus('#play');await enter();
   await wait('document.querySelector("#play").textContent==="이어서"');
   const p1=await state(), frozen1=await frameHashes();await sleep(520);
   const p2=await state(),frozen2=await frameHashes();
   assert.equal(p1.progress,p2.progress);assert.equal(p1.status,p2.status);assert.deepEqual(frozen1,frozen2,'road/phone changed while paused');
   await enter();await wait('document.querySelector("#play").textContent==="일시정지"&&document.querySelector("#routeProgress").value>'+p2.progress);
   await focus('#rewind');await enter();await wait('document.querySelector("#runClock").textContent==="대기"');
   const reset=await state();
   assert(reset.progress===0&&reset.play==='시작');
   rows.push({width,height,idle,focused,running,advanced,pause:p2,reset});
  }else rows.push({width,height,idle,focused});
 }
 assert(!exceptions.length,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,process.env.QA_LAYOUT_ONLY?'ui-layout-proof.json':'ui-sweep-proof.json'),JSON.stringify({actualWebGL:true,chromeVersion,rows,exceptions},null,2));
 console.log(JSON.stringify({chrome:chromeVersion.product,tested:rows.map(({width,height,focused,running,advanced,pause,reset})=>({width,height,focus:focused.focus,moving:running?[running.driveSpeed,running.phoneSpeed,running.range,advanced.range,running.score,advanced.score]:undefined,pause:pause?.status,reset:reset?.status})),exceptions}));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
