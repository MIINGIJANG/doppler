const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,tmp,before,after]=process.argv.slice(2);
const c=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(tmp,'p'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let buf='',id=0;const jobs=new Map();
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s);const f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t)),timer=setTimeout(()=>{console.error('visual integration timed out');c.kill();process.exitCode=1},180000);
function setup(){
 const $=q=>document.querySelector(q);
 globalThis.qaRenderer=[];
 const draw=globalThis.dopplerGL;
 globalThis.dopplerGL=(args)=>{const result=draw(args);if(args?.live)qaRenderer.push({t:args.t,mx:args.mx,tun:args.tun,carCount:args.list?.length,target:args.target,blockWalls:args.ws?.boxes?.filter(q=>q.kind==='wall').length||0});return result;};
 for(const s of ['#quietRun','[data-s="oncoming"]','[data-wall="R"]','[data-o="my:40"]','[data-o="ev:100"]','[data-env="tunnel"]'])$(s).click();
 $('#play').click();
 return true;
}
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 const evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,300)??'script');return r.result.value;};
 const until=async(test)=>{for(let q=0;q<150;q++){if(await evalJS(test))return;await sleep(120)}throw Error('timeout '+test+' '+await evalJS('JSON.stringify({clock:document.querySelector("#runClock")?.textContent,msg:document.querySelector("#msg")?.textContent,disabled:document.querySelector("#play")?.disabled,a:globalThis.qaAudio?.at(-1)})'));};
 for(const [name,input] of [['before',before],['after',after]]){
  const f=path.join(tmp,name+'.html');
  const cap="var lastShowR = null;globalThis.qaCaptureAt=t=>{const r=results.filter(q=>q.t<=t).at(-1);show(driveReading(r,simObj.geo),true,t);V3.draw(driveReading(r,simObj.geo),t);driveStatus('0:05',t/dur);};globalThis.qaAudio=[];globalThis.qaState=()=>({current:globalThis.qaAudio.at(-1),inDrive:!!liveRun,paused:!!livePaused,gs:lv.gS,window:lv.aL,kind:scenario,carX:simObj.driveScene.myX(5.25),tunnel:simObj.driveScene.tunnel})";
  const sym='    const upto = Math.min(mix.done, Math.max(0, Math.floor(tNow * sr)) + hop);';
  const html=fs.readFileSync(input,'utf8').replace(/<link rel="stylesheet" href="https:[^"]+">/,'').replace("var lastShowR = null;",cap).replace(sym,'    qaAudio.push({t:tNow,audio:useAudio,cstate:a.state,mixReady:mix.done/sr,scheduled:sched/sr,myX:L.driveScene.myX(Math.max(0,tNow))});\n'+sym);
  if(!html.includes('qaAudio.push'))throw Error('qa sync instrumentation not present');
  fs.writeFileSync(f,html);
  for(const width of [1366,390]){
   await call('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
   await call('Page.navigate',{url:pathToFileURL(f).href+'?viewport='+width});
   await until('!!document.querySelector("#view3d.road-ready") && typeof globalThis.dopplerGL==="function"');
   await evalJS('('+setup.toString()+')()');
   await until('qaAudio.at(-1)?.t>=5.65');
   await evalJS('document.querySelector("#stop").click()');
   const p=await evalJS('qaState()');
   await sleep(300);
   const halted=await evalJS('qaState()');
   if(!p.tunnel||!p.paused||halted.current.t!==p.current.t)throw Error('pause/route failed: '+JSON.stringify(p));
   await evalJS('qaCaptureAt(5.25);scrollTo(0,0)');
   const q=await evalJS('(()=>{const b=document.querySelector("#view3d").getBoundingClientRect();return {x:b.x,y:b.y,width:b.width,height:b.height,scene:qaRenderer.at(-1),status:document.querySelector("#runClock").textContent}})()');
   if(q.scene?.t!==5.25||!q.scene?.tun||q.scene?.carCount<1||q.scene?.blockWalls!==0||q.scene?.target?.[0]<0||q.scene?.target?.[0]>100||Math.abs(q.scene?.mx-p.carX)>1e-6)throw Error('actual tunnel render coordinates not in sync: '+JSON.stringify(q));
   const shot=await call('Page.captureScreenshot',{format:'png',clip:{x:q.x,y:q.y,width:q.width,height:q.height,scale:1}}); fs.writeFileSync(path.join(tmp,name+'-'+width+'.png'),Buffer.from(shot.data,'base64'));
   await evalJS('document.querySelector("[data-lv=aL]").click();document.querySelector("#play").click()');
   await until('qaState().inDrive && qaAudio.at(-1)?.t>'+String(p.current.t+.35));
   const s=await evalJS('({state:qaState(),samples:qaAudio.filter(x=>x.t>0).slice(0,-1),frames:qaRenderer.filter(x=>x.t>0).slice(0,-1)})');
   if(s.state.window!==1||s.state.current.cstate!=="running")throw Error('window input or audio clock failed');
   const time= new Map(s.samples.map(o=>[o.t,o]));
   const ordered=[...new Set(s.frames.map(f=>f.t).filter(t=>time.has(t)))].sort((a,b)=>a-b);
   const exact=s.frames.filter(f=>time.has(f.t)).every(f=>Math.abs(time.get(f.t).myX-f.mx)<1e-6);
   if(!exact||ordered.length<4)throw Error('scene position and audio clock have diverged');
   await evalJS('document.querySelector("#rewind").click()');
   const status=await evalJS('({clock:document.querySelector("#runClock").textContent,run:!!qaState().inDrive,paused:!!qaState().paused})');
   if(status.run||status.paused||status.clock!=='대기')throw Error('rewind did not reset');
   console.log(JSON.stringify({name,width,webgl:true,synchronizedFrames:ordered.length,sceneTime:q.scene.t,renderedVehicles:q.scene.carCount,pauseTime:p.current.t,resumeTime:s.state.current.t,audioRunning:true,status:status.clock}));
  }
 }
 }catch(e){console.error(String(e));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
