const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,tmp,before,after]=process.argv.slice(2);
const c=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(tmp,'p'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let buf='',id=0;const jobs=new Map();
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s);const f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t)),timer=setTimeout(()=>{console.error('offscreen interval timed out');c.kill();process.exitCode=1},85000);
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 const evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,280)??'script');return r.result.value;};
 const until=async(test)=>{for(let q=0;q<100;q++){if(await evalJS(test))return;await sleep(110)}throw Error('wait timeout: '+test);};
 for(const [name,input] of [['before',before],['after',after]]){
  const f=path.join(tmp,name+'.html');fs.writeFileSync(f,fs.readFileSync(input,'utf8').replace(/<link rel="stylesheet" href="https:[^"]+">/,''));
  for(const width of (process.argv[6]?[+process.argv[6]]:[1366,390])){
   await call('Emulation.setDeviceMetricsOverride',{width,height:800,deviceScaleFactor:1,mobile:false});
   await call('Page.navigate',{url:pathToFileURL(f).href+'?width='+width});
   await until('!!document.querySelector("#view3d.road-ready") && typeof globalThis.dopplerGL==="function"');
   await evalJS('(()=>{const d=globalThis.dopplerGL;globalThis.qaCounts=[0,0];globalThis.dopplerGL=o=>{qaCounts[+!!o.live]++;return d(o)}})()');
   const measure=async(i=0)=>{const start=await evalJS('qaCounts['+i+']');await sleep(2200);return (await evalJS('qaCounts['+i+']'))-start;};
   await sleep(2200); const top=await measure();
   await evalJS('scrollTo(0,document.documentElement.scrollHeight)');
   await until('[...document.querySelectorAll("#view3d,#phMap")].length===2&&[...document.querySelectorAll("#view3d,#phMap")].every(x=>x.getBoundingClientRect().bottom<=0)');
   await sleep(900); const bottom=await measure();
   await evalJS('scrollTo(0,0)');
   await until('document.querySelector("#view3d").getBoundingClientRect().top<innerHeight');
   await sleep(900); const returned=await measure();
   if(top<1||returned<1||((name==='before')?bottom<3:bottom!==0))throw Error('bad idle integrity '+JSON.stringify({name,width,top,bottom,returned}));
   // Drive while the panels are below the viewport, then verify it keeps ticking.
   await evalJS('for(const q of ["#quietRun","[data-o=\\"my:0\\"]","[data-o=\\"ev:80\\"]","#play"])document.querySelector(q).click();scrollTo(0,document.documentElement.scrollHeight)');
   await until('qaCounts[1]>2');
   const active=await measure(1);
   if(active<1)throw Error('drive stalled while viewing other controls');
   await evalJS('document.querySelector("#rewind").click();scrollTo(0,0)');
   await until('document.querySelector("#runClock").textContent==="대기"');
   await sleep(300);
   const reset=await measure();
   if(reset<1)throw Error('idle preview did not restart after actual reset');
   console.log(JSON.stringify({name,width,intervalMs:2200,top,bottom,returned,offscreenActive:active,reset}));
  }
 }
 }catch(e){console.error(String(e));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
