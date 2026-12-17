const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,tmp,before,after]=process.argv.slice(2);
const c=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(tmp,'p'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let buf='',id=0;const jobs=new Map();
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s);const f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t)),timer=setTimeout(()=>{console.error('visual integration timed out');c.kill();process.exitCode=1},85000);
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 const evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,280)??'script');return r.result.value;};
 const until=async(test)=>{for(let q=0;q<100;q++){if(await evalJS(test))return;await sleep(110)}throw Error('wait timeout: '+test);};
 const sums={};
 await call('Emulation.setDeviceMetricsOverride',{width:768,height:840,deviceScaleFactor:1,mobile:false});
 for(const [name,input] of [['before',before],['after',after]]){
  const f=path.join(tmp,name+'.html');
  const cap="var lastShowR = null;globalThis.qaAudio=()=>{const n=Math.round((lastSim?.sr||0)*1.5),valid=n>0&&lastSim.len>=n;if(!valid)return null;const s=lastSim.sig,a=new Uint32Array(s[0].buffer),b=new Uint32Array(s[1].buffer);let h=2166136261;for(let i=0;i<n;i++){h=Math.imul(h^a[i],16777619);h=Math.imul(h^b[i],16777619);}return {h,alerts:(lastSim.res||[]).filter(x=>x.t<=1.5&&x.detected).length,n,sr:lastSim.sr,tunnel:simObj.driveScene.tunnel,kind:scenario,st:document.querySelector('#state').textContent};}";
  fs.writeFileSync(f,fs.readFileSync(input,'utf8').replace(/<link rel="stylesheet" href="https:[^"]+">/,'').replace("var lastShowR = null;",cap));
  for(const tun of [0,1]){
   await call('Page.navigate',{url:pathToFileURL(f).href+'?tunnel='+tun});
   await until('!!document.querySelector("#view3d.road-ready") && typeof globalThis.dopplerGL==="function"');
   await evalJS('(()=>{for(const q of ["#quietRun","[data-s=noise]","[data-o=\\"my:40\\"]","[data-lv=aL]","[data-chk=\\"optCancel:0\\"]"])document.querySelector(q).click();if('+tun+')document.querySelector("[data-env=tunnel]").click();document.querySelector("#play").click()})()');
   await until('qaAudio()!==null');
   const q=await evalJS('qaAudio()');
   if(q.alerts||q.tunnel!==!!tun||q.kind!=='noise')throw Error('unexpected real UI scenario or false alert: '+JSON.stringify(q));
   sums[name+tun]=q.h;
   console.log(JSON.stringify({name,...q}));
  }
 }
 if(sums.before0!==sums.before1||sums.before0!==sums.after0||sums.after0===sums.after1)throw Error('comparison not isolated '+JSON.stringify(sums));
 }catch(e){console.error(String(e));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
