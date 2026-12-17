const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-v20':'chrome-settings-v24-'+process.pid)];
if(process.env.QA_TEST_AUDIO==='1'){opts.splice(opts.indexOf('--mute-audio'),1);opts.push('--disable-background-timer-throttling','--disable-renderer-backgrounding');}
if(process.env.QA_FALLBACK==='1')opts.push('--disable-webgl','--disable-webgl2');
if(process.env.QA_ANGLE==='metal')opts.push('--use-gl=angle','--use-angle=metal');
if(process.env.QA_ANGLE==='software')opts.push('--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader');
const c=spawn(chrome,opts.concat('about:blank'),{stdio:['ignore','ignore','pipe','pipe','pipe']});
let err='';c.stderr.on('data',x=>{err=(err+x).slice(-5000)});
let buf='',id=0;const jobs=new Map(),exceptions=[];
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s),f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}else if(r.method==='Runtime.exceptionThrown')exceptions.push(r.params?.exceptionDetails?.exception?.description||r.params?.exceptionDetails?.text);}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));const timer=setTimeout(()=>{console.error('Chrome QA timed out',err.slice(-2000));c.kill();process.exit(1)},85000);
(async()=>{
 try{
 const hostGPU=await send('SystemInfo.getInfo',{});console.log('Chrome GPU',JSON.stringify({g:hostGPU.gpu.devices,webgl:hostGPU.gpu.featureStatus?.webgl,renderer:hostGPU.gpu.auxAttributes?.glRenderer}));
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 await call('Runtime.enable',{});
 const js=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,420)??'script');return r.result.value;};
 const go=async f=>{await call('Page.navigate',{url:pathToFileURL(path.join(dir,f)).href});};
 const wait=async(s,n=80)=>{for(let k=0;k<n;k++){if(await js(s))return; await sleep(80)}throw Error("wait: "+s+" console:"+exceptions.slice(-3).join('; '));};


 assert.match(hostGPU.gpu.auxAttributes?.glRenderer??'',/Metal Renderer.*Apple/i);
 await call('Accessibility.enable',{});
 const names={before:'v23-baseline.html',after:'settings-candidate.html'};
 const shas={before:'8eebd7b19aa7e1e4da6be143eb43906c18164352d255aac45a62e18d03debe8a',after:'76440121f9428ffb6a2267fedfffae5c12d5787d33ad699a13b72132bf77f0ff'};
 for(const [tag,name] of Object.entries(names))assert.equal(digest(path.join(dir,name)),shas[tag]);
 const result={};
 const goPick=async s=>await js('(()=>{const b=document.querySelector('+JSON.stringify(s)+'); if(!b)throw Error("missing "+'+JSON.stringify(s)+'); b.click();return true;})()');
 const facts=async()=>await js(`(()=>{
  const q=s=>document.querySelector(s),a=s=>[...document.querySelectorAll(s)],out=s=>q(s)?.textContent;
  const p=q('#play'),g=q('[data-lv=gS]'),road=q('#view3d'),groups=a('.field [role=group]').map(x=>x.getAttribute('aria-label'));
  return {w:innerWidth,overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,phone:+out('#phSpd'),judge:out('#driveSpeed'),
   groups,speedButtons:a('[data-o^="my:"]').length,offButtons:a('[data-s=horn],[data-s=noise]').length,emergency:a('[data-o^="ev:"]').map(x=>x.textContent.trim()),
   scenarios:a('[data-s]').filter(b=>b.dataset.s!=='horn'&&b.dataset.s!=='noise').map(b=>b.dataset.s),sirenCount:a('.phone [data-lv=gS]').length,sirenOn:g?.getAttribute('aria-pressed'),sirenEnabled:!g?.disabled,
   audio:q('section[aria-labelledby=anaH]')?.getBoundingClientRect().height,setup:q('section[aria-labelledby=setH]')?.getBoundingClientRect().height,
   gl:!!globalThis.dopplerGL&&globalThis.useGL!==false,paused:p.textContent,clock:out('#runClock'),fraction:q('#routeProgress').value,msg:out('#msgPanel')};
 })()`);
 const pic=async name=>{const x=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(dir,name+'.png'),Buffer.from(x.data,'base64'));};
 const sample=[],modes=[['oncoming','40'],['over','100']];
 for(const [width,height] of [[1366,900],[390,844]]){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  for(const [tag,name] of Object.entries(names)){
   await go(name);
   await wait('document.querySelector("#view3d")?.classList.contains("road-ready") && !!document.querySelector("#phMap")');
   const f=await facts();assert(f.gl&&f.overflow===0&&f.phone===60&&f.sirenCount===1&&f.sirenEnabled&&f.audio>0);
   assert.deepEqual(f.emergency,['40','60','80','100']);assert.equal(f.scenarios.length,9);
   const a=(await call('Accessibility.getFullAXTree',{})).nodes;
   if(tag==='before'){assert.equal(f.speedButtons,4);assert.equal(f.offButtons,2);}
   else {
    assert.equal(f.speedButtons,0);assert.equal(f.offButtons,0);
    assert(!a.some(o=>o.role?.value==='group'&&['내 차 속도','사이렌 없이 틀어 보기'].includes(o.name?.value)&&!o.ignored));
    assert(!a.some(o=>o.role?.value==='button'&&['정차','경적만','도로 소음만'].includes(o.name?.value)&&!o.ignored));
    assert.deepEqual(result[width+'-before'].scenarios,f.scenarios);
    assert(f.setup<result[width+'-before'].setup);
   }
   result[width+'-'+tag]=f;
   await js('document.querySelector("#setH").scrollIntoView({block:"start",behavior:"instant"});true');await sleep(100);await pic(tag+'-settings-'+width);
   await js('document.querySelector("[data-env=truck]").closest(".field").scrollIntoView({block:"start",behavior:"instant"});true');await sleep(80);await pic(tag+'-rows-'+width);
   if(tag==='before')continue;
   for(const [scenario,ev] of (width===1366?[modes[0]]:[modes[1]])){
    for(const s of ['#quietRun','[data-s='+scenario+']','[data-o="ev:'+ev+'"]','#play'])await goPick(s);
    await wait('document.querySelector("#play").textContent==="일시정지" && !!globalThis.driveOutput?.context',140);
    const sink=await js('Promise.race([globalThis.driveOutput.context.setSinkId({type:"none"}).then(()=>true,e=>String(e)),new Promise(r=>setTimeout(()=>r("timeout"),2500))])');assert.equal(sink,true);
    await wait('document.querySelector("#routeProgress").value>=0.045 && document.querySelector("#driveSpeed").textContent==="60 km/h"',140);
    const move=await facts();assert(move.phone===60&&move.judge==='60 km/h'&&move.sirenCount===1&&move.sirenOn==='true');
    await goPick('[data-lv=gS]');let off=await facts();assert.equal(off.sirenOn,'false');
    await goPick('[data-lv=gS]');assert.equal((await facts()).sirenOn,'true');
    await goPick('#play');await wait('document.querySelector("#play").textContent==="이어서"');
    await goPick('#rewind');await wait('document.querySelector("#runClock").textContent==="대기"');
    const reset=await facts();assert(reset.phone===60&&reset.judge==='–'&&reset.fraction===0);
    sample.push({width,scenario,ev,moving:[move.phone,move.judge],sirenOff:off.sirenOn,pauseAndReset:true,reset:[reset.phone,reset.judge,reset.fraction]});
   }
   if(width===1366){
    for(const s of ['[data-s=pass]','[data-o="ev:60"]','#play'])await goPick(s);
    await wait('document.querySelector("#msgPanel").textContent.includes("시속 10km") && document.querySelector("#runClock").textContent==="대기"',150);
    const allowed=await facts();sample.push({validationUnchanged:true,notice:allowed.msg});
   }
  }
 }
 assert.equal(exceptions.length,0,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,'settings-proof.json'),JSON.stringify({chrome:(await send('Browser.getVersion',{})).product,renderer:hostGPU.gpu.auxAttributes?.glRenderer,layout:result,sample,exceptions,exact:shas},null,2));
 console.log(JSON.stringify({layout:Object.entries(result).map(([k,f])=>({k,ego:f.speedButtons,hornNoise:f.offButtons,setup:f.setup,overflow:f.overflow})),sample,exceptions}));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
