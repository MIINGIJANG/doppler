const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-v20':'chrome-source-credits-'+process.pid)];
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


 assert.match(hostGPU.gpu.auxAttributes?.glRenderer??'',/Metal Renderer.*Apple/i);
 await call('Accessibility.enable',{});
 const versions={before:['v28-baseline.html','ed541398655ea7eac08a09b79560ba195d38ed2585115d89b8b87f3fee8c31d7'],after:['credits-candidate.html','33d8909367ecdded1b07f5d02e1d5102b8d12756a1f2954f7800480bb2a3dfdc']};
 for(const [tag,[f,h]] of Object.entries(versions))assert.equal(digest(path.join(dir,f)),h);
 const proof={chrome:(await send('Browser.getVersion',{})).product,visits:[]};
 const read=async()=>await js(`(()=>{
 const q=s=>document.querySelector(s),b=s=>{const e=q(s),r=e?.getBoundingClientRect();return r?{x:r.x,y:r.y,w:r.width,h:r.height,b:r.bottom}:null};
 const text=s=>q(s)?.textContent.trim();
 const s=q('#sourceCredits');return {footer:!!q('.dashboardWrap footer'),oldNote:document.body.innerText.includes('창문과 음악은 휴대폰 아래에서 주행 중에도 바꿀 수 있어요.'),
  total:document.documentElement.scrollHeight,over:document.documentElement.scrollWidth-document.documentElement.clientWidth,
  visibleWarning:text('#demo .panelCaution'),warnRect:b('#demo .panelCaution'),title:text('section[aria-labelledby=setH] .sech h2'),
  source:!!s,open:s?.open,sourceHeight:b('#sourceCredits summary')?.h,sourceText:s?.innerText,allContent:s?.textContent,
  focus:document.activeElement?.tagName,url:document.activeElement?.getAttribute('href'),speed:text('#phSpd'),
  controls:['#quietRun','#mic','#simSave','#file'].map(x=>document.querySelectorAll(x).length),
  anchored:s?.closest('section')?.getAttribute('aria-labelledby'), audio:b('section[aria-labelledby=anaH]').b};
 })()`);
 const keyboard=async (key,code,num,txt)=>{await call('Input.dispatchKeyEvent',{type:'keyDown',key,code,windowsVirtualKeyCode:num,text:txt});await call('Input.dispatchKeyEvent',{type:'keyUp',key,code,windowsVirtualKeyCode:num});};
 const open=()=>keyboard('Enter','Enter',13,'\r'),tab=()=>keyboard('Tab','Tab',9);
 const cap=async(n)=>{const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(dir,n+'.png'),Buffer.from(r.data,'base64'));};
 for(const [width,height] of [[1366,900],[390,844],[320,700]]){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  const row={width,height};
  for(const [v,[f]] of Object.entries(versions)){
   await go(f);
   await wait('document.querySelector("#view3d")?.classList.contains("road-ready") && !!document.querySelector("#phSpd")');
   const a=await read();
   assert(a.warnRect?.h>0&&a.visibleWarning==='실차 미검증 · 주행 판단에 사용하지 마세요.'&&a.over===0);
   assert.deepEqual(a.controls,[1,1,1,1]);assert.equal(a.speed,'60');
   row[v]=a;
   if(v==='before'){assert(a.footer&&a.oldNote&&!a.source);continue;}
   assert(!a.footer&&!a.oldNote&&a.source&&!a.open&&a.anchored==='anaH'&&a.sourceHeight>=44&&a.total<=row.before.total-20,JSON.stringify({a,before:row.before}));
   assert(!a.sourceText.includes('CAVEMOVE')&&a.allContent.includes('CAVEMOVE (Nikolaos Stefanakis 외)')&&a.allContent.includes('Tripo H2.5')&&a.allContent.includes('Blender')&&a.allContent.includes('평균값을 합성 설정에 반영'));
   await js('document.querySelector("#simSave").focus();true');
   await tab();
   const focus=await read();assert.equal(focus.focus,'SUMMARY');
   if(width===390)await cap('credits-closed-390');
   await open();
   const expanded=await read();
   assert(expanded.open&&expanded.sourceText.includes('CAVEMOVE')&&expanded.sourceText.includes('CC BY 4.0'));
   if(width===390)await cap('credits-open-390');
   await tab();assert.equal((await read()).url,'https://doi.org/10.5281/zenodo.13594242');
   await tab();assert.equal((await read()).url,'https://creativecommons.org/licenses/by/4.0/');
   await js('document.querySelector("#sourceCredits summary").focus();true');await open();
   assert(!(await read()).open);
   const mute=await js('document.querySelector("#quietRun").click();document.querySelector("#quietRun").getAttribute("aria-pressed")');
   assert.equal(mute,'true');
   if(width===390||width===1366){await js('document.querySelector("#setH").scrollIntoView({block:"start",behavior:"instant"});true');await sleep(100);await cap('short-heading-'+width);}
  }
  proof.visits.push(row);
  console.log(JSON.stringify({width,height,footerGone:!row.after.footer,helperGone:!row.after.oldNote,safety:row.after.visibleWarning,shrink:row.before.total-row.after.total,sourceControlH:row.after.sourceHeight,overflow:row.after.over}));
 }
 assert.equal(exceptions.length,0,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,'credits-proof.json'),JSON.stringify({...proof,exceptions},null,2));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
