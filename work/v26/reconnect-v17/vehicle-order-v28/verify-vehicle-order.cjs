const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-v20':'chrome-merged-vehicle-'+process.pid)];
if(process.env.QA_TEST_AUDIO==='1'){opts.splice(opts.indexOf('--mute-audio'),1);opts.push('--disable-background-timer-throttling','--disable-renderer-backgrounding');}
if(process.env.QA_FALLBACK==='1')opts.push('--disable-webgl','--disable-webgl2');
if(process.env.QA_ANGLE==='metal')opts.push('--use-gl=angle','--use-angle=metal');
if(process.env.QA_ANGLE==='software')opts.push('--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader');
const c=spawn(chrome,opts.concat('about:blank'),{stdio:['ignore','ignore','pipe','pipe','pipe']});
let err='';c.stderr.on('data',x=>{err=(err+x).slice(-5000)});
let buf='',id=0;const jobs=new Map(),exceptions=[];
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s),f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}else if(r.method==='Runtime.exceptionThrown')exceptions.push(r.params?.exceptionDetails?.exception?.description||r.params?.exceptionDetails?.text);}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));const timer=setTimeout(()=>{console.error('Chrome QA timed out',err.slice(-2000));c.kill();process.exit(1)},100000);
(async()=>{
 try{
 const hostGPU=await send('SystemInfo.getInfo',{});console.log('Chrome GPU',JSON.stringify({g:hostGPU.gpu.devices,webgl:hostGPU.gpu.featureStatus?.webgl,renderer:hostGPU.gpu.auxAttributes?.glRenderer}));
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 await call('Runtime.enable',{});
 const js=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,420)??'script');return r.result.value;};
 const go=async f=>{await call('Page.navigate',{url:pathToFileURL(path.join(dir,f)).href});};
 const wait=async(s,n=80)=>{for(let k=0;k<n;k++){if(await js(s))return; await sleep(80)}throw Error("wait: "+s+" console:"+exceptions.slice(-3).join('; '));};


 const number=process.env.QA_RELEASE;
 assert.equal(number,'28');
 const grouped=true;
 const name='order-candidate.html';
 const exp='ed541398655ea7eac08a09b79560ba195d38ed2585115d89b8b87f3fee8c31d7';
 assert.equal(digest(path.join(dir,name)),exp);
 assert.match(hostGPU.gpu.auxAttributes?.glRenderer??'',/Metal Renderer.*Apple/i);
 const labels=['반대 방향','교차로','고가도로','내 방향'];
 const routes=['opp3','opp2','oncoming','crossL','crossR','over','pass','approach','passR'];
 const summary={chrome:(await send('Browser.getVersion',{})).product,exp,detail:[],smoke:[]};
 const choose=async sel=>await js("document.querySelector("+JSON.stringify(sel)+").click();true");
 const toggle=async s=>await js('document.querySelector('+JSON.stringify(s)+').getAttribute("aria-pressed")');
 const cap=async named=>{
  await js('document.querySelector("#setH").scrollIntoView({block:"start",behavior:"instant"});true');
  await sleep(120);
  const pic=await call('Page.captureScreenshot',{format:'png'});
  fs.writeFileSync(path.join(dir,named+'.png'),Buffer.from(pic.data,'base64'));
 };
 const whole=async named=>{
  const clip=await js(`(()=>{const r=document.querySelector("section[aria-labelledby=setH] .cols>.card:first-child").getBoundingClientRect();return {x:Math.ceil(scrollX+r.x),y:Math.ceil(scrollY+r.y),width:Math.floor(r.width),height:Math.floor(r.height),scale:1}})()`);
  const pic=await call('Page.captureScreenshot',{format:'png',clip,captureBeyondViewport:true});
  fs.writeFileSync(path.join(dir,named+'.png'),Buffer.from(pic.data,'base64'));
 };
 for(const [width,height] of [[1366,900],[390,844],[320,700]]){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  await go(name);
  await wait('document.querySelector("#view3d")?.classList.contains("road-ready")&&typeof dopplerGL==="function"&& document.querySelectorAll("[data-vt]").length===3');
  const merge=await js(`(()=>{
   const q=s=>document.querySelector(s),r=s=>{const x=q(s).getBoundingClientRect();return {left:x.left,top:x.top,right:x.right,bottom:x.bottom,width:x.width,height:x.height}};
   return {cards:document.querySelectorAll('section[aria-labelledby=setH] .cols>.card').length,title:q('#vehicleSettingsTitle')?.textContent,inside:q('#vehicleInnerTitle')?.textContent,outside:q('#vehicleOuterTitle')?.textContent,
    outer:r('.vehicleOuter'),inner:r('.vehicleInner'),shared:r('.vehicleSetup'),targets:[...document.querySelectorAll('.vehicleInner button')].map(x=>[x.getBoundingClientRect().width,x.getBoundingClientRect().height]),
    scenarioBelongs:!!q('.vehicleOuter .routeBoard'),insideGroup:document.querySelectorAll('.vehicleInner [data-p]').length};
  })()`);
  assert(merge.cards===1&&merge.title==='차량 설정'&&merge.inside==='차량 내부'&&merge.outside==='차량 외부'&&merge.insideGroup===2&&merge.scenarioBelongs);
  assert(merge.shared.left<=merge.inner.left&&merge.shared.left<=merge.outer.left&&merge.shared.right>=merge.inner.right&&merge.shared.right>=merge.outer.right);
  assert(merge.targets.every(x=>x[0]>=44&&x[1]>=44),JSON.stringify(merge));
  assert(merge.inner.bottom<merge.outer.top,'interior must be physically above exterior at every width');
  assert(await js('document.querySelector(".vehicleBody").firstElementChild.classList.contains("vehicleInner")'),'DOM/tab order');
  await choose('.vehicleInner [data-p=lr]');assert.equal(await toggle('.vehicleInner [data-p=lr]'),'true');
  await choose('.routeBoard [data-s=over]');assert.equal(await toggle('.vehicleInner [data-p=lr]'),'true','outer setting disturbed interior choice');
  await choose('.vehicleInner [data-p=fb]');assert.equal(await toggle('.vehicleInner [data-p=fb]'),'true');
  await choose('.routeBoard [data-s=pass]');
  const f=await js(`(()=>{
   const a=s=>[...document.querySelectorAll(s)];
   return {labels:a(".routeBoard .rb-label strong").map(x=>x.textContent.trim()),g:a(".routeBoard .rb-label>svg path").map(x=>x.getAttribute("d")),
    buttons:a(".routeBoard [data-s]").map(x=>[x.dataset.s,x.getBoundingClientRect().width,x.getBoundingClientRect().height,x.getAttribute("aria-label")]),
    groups:a(".setupBoard").map(x=>[x.dataset.setupBoard,x.querySelector(".sb-title")?.textContent.trim()]),
    vc:a(".setupBoard[data-setup-board=emergency] [data-vt]").length,ec:a(".setupBoard[data-setup-board=emergency] [data-o]").length,
    wc:a(".setupBoard[data-setup-board=environment] [data-wall]").length,rc:a(".setupBoard[data-setup-board=environment] [data-env]").length,
    touch:a(".setupBoard button").map(x=>[x.getBoundingClientRect().width,x.getBoundingClientRect().height]),
    removed:a('[data-s=horn],[data-s=noise],[data-o^="my:"]').length, overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,
    siren:a(".phone [data-lv=gS]").length,selected:a(".routeBoard [aria-pressed=true]").map(x=>x.dataset.s),speed:+document.querySelector("#phSpd").textContent};
  })()`);
  assert.deepEqual(f.labels,labels);assert.deepEqual(f.selected,['pass']);assert.deepEqual(f.buttons.map(x=>x[0]),routes);
  assert(f.buttons.every(x=>x[1]>=44&&x[2]>=44&&x[3])&&f.overflow===0&&f.removed===0&&f.siren===1&&f.speed===60,JSON.stringify(f));
  assert(f.g[0]?.includes('12.9')&&f.g[3]?.includes('V3.1'));
  if(grouped){
   assert.deepEqual(f.groups,[['emergency','긴급차량 설정'],['environment','도로 환경 설정']]);assert.deepEqual([f.vc,f.ec,f.wc,f.rc],[3,7,2,2]);
   assert(f.touch.every(x=>x[0]>=44&&x[1]>=44));
  }else assert.equal(f.groups.length,0);
  const notes={};
  for(const k of routes){
   await choose('.routeBoard [data-s="'+k+'"]');
   const pair=await js(`[Array.from(document.querySelectorAll(".routeBoard [aria-pressed=true]")).map(x=>x.dataset.s),document.querySelector("#laneTxt").textContent.trim()]`);
   assert.deepEqual(pair[0],[k]);
   const expectations={crossL:/왼쪽 길/,crossR:/오른쪽 길/,opp3:/반대 방향 3차선/,opp2:/반대 방향 2차선/,oncoming:/반대 방향 1차선/,over:/머리 위/,pass:/내 방향 1차선/,approach:/내 차 바로 뒤/,passR:/내 방향 3차선/};
   assert.match(pair[1],expectations[k]);notes[k]=pair[1];
  }
  const tab=async(key,code,n,t)=>{await call('Input.dispatchKeyEvent',{type:'keyDown',key,code,windowsVirtualKeyCode:n,text:t});await call('Input.dispatchKeyEvent',{type:'keyUp',key,code,windowsVirtualKeyCode:n});};
  await js('document.querySelector(".vehicleInner [data-p=fb]").focus();true');
  await tab('Tab','Tab',9);
  assert(await js('document.activeElement.dataset.p==="lr"&&document.activeElement.matches(":focus-visible")'));
  await tab('Tab','Tab',9);
  assert(await js('document.activeElement.dataset.s==="opp3"&&document.activeElement.matches(":focus-visible")'));
  await js('document.querySelector(".routeBoard [data-s=crossL]").focus();true');
  await tab('Tab','Tab',9);
  assert(await js('document.activeElement.dataset.s==="crossR"&&document.activeElement.matches(":focus-visible")'));
  if(grouped){
   for(const [key,values] of [['ev',['40','60','80','100']],['siren',['wail','yelp','hilo']],['vt',['amb','fire','police']]]){
    for(const v of values){
     const stem=key==='vt'?'data-vt':'data-o',lookup=key==='vt'?v:key+':'+v;
     await choose('.setupBoard[data-setup-board="emergency"] ['+stem+'="'+lookup+'"]');
     const a=await js('Array.from(document.querySelectorAll('+JSON.stringify('.setupBoard[data-setup-board="emergency"] ['+stem+(key==='vt'?'': '^="'+key+':"')+'][aria-pressed=true]')+')).map(x=>x.getAttribute('+JSON.stringify(stem)+'))');
     assert.deepEqual(a,[lookup]);
    }
   }
   for(const s of ['[data-wall=L]','[data-wall=R]','[data-env=tunnel]','[data-env=truck]'])await choose(s);
   for(const s of ['[data-wall=L]','[data-wall=R]','[data-env=tunnel]','[data-env=truck]']){assert.equal(await toggle(s),'true');}
   for(const s of ['[data-wall=L]','[data-wall=R]','[data-env=tunnel]','[data-env=truck]','[data-vt=amb]','[data-o="siren:wail"]','[data-o="ev:80"]'])await choose(s);
  }
  await choose('.routeBoard [data-s=pass]');
  if(width!==320){await cap('board-'+number+'-screen-'+width);if(grouped)await whole('board-'+number+'-full-settings-'+width);}
  if(width===1366||width===390){
   const routeName=grouped?'over':'crossR';
   for(const s of ['#quietRun','.routeBoard [data-s='+routeName+']','#play'])await choose(s);
   await wait('document.querySelector("#play").textContent==="일시정지"&&!!globalThis.driveOutput?.context',140);
   const sink=await js('Promise.race([globalThis.driveOutput.context.setSinkId({type:"none"}).then(()=>true,e=>String(e)),new Promise(r=>setTimeout(()=>r("timeout"),2500))])');assert.equal(sink,true);
   await wait('document.querySelector("#routeProgress").value>=.027&&document.querySelector("#driveSpeed").textContent==="60 km/h"',140);
   const motion=await js(`({speed:+document.querySelector("#phSpd").textContent,judge:document.querySelector("#driveSpeed").textContent,
    turn:document.querySelector("#phT2").textContent,live:document.querySelector("#routeProgress").value})`);
   assert(motion.speed===60&&motion.judge==='60 km/h'&&motion.live>0);
   if(!grouped)assert.match(motion.turn,/교차로/);
   await choose('#play');await wait('document.querySelector("#play").textContent==="이어서"');
   await choose('#rewind');await wait('document.querySelector("#runClock").textContent==="대기"');
   summary.smoke.push({width,routeName,motion,pausedAndReset:true});
  }
  summary.detail.push({width,height,f,merge,notes});
  console.log(JSON.stringify({release:number,width,rows:f.labels,routeCount:f.buttons.length,group:f.groups,removedSettings:f.removed,overflow:f.overflow,minRoute:f.buttons.reduce((v,b)=>Math.min(v,b[1],b[2]),1e6),minSettings:f.touch.reduce((v,b)=>Math.min(v,b[0],b[1]),1e6),fixedEgo:f.speed}));
 }
 assert.equal(exceptions.length,0,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,'board-'+number+'-proof.json'),JSON.stringify({...summary,exceptions},null,2));
 console.log(JSON.stringify({release:number,smoke:summary.smoke,exceptions}));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
