const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,tmp,before,after]=process.argv.slice(2);
const c=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(tmp,'p'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let buf='',id=0;const jobs=new Map();
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s);const f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));

const timer=setTimeout(()=>{console.error('live visual A/B timeout');c.kill();process.exitCode=1},55000);
function setup(){
 const $=q=>document.querySelector(q);
 for(const s of ['#quietRun','[data-s="noise"]','[data-o="my:0"]','[data-o="ev:40"]','[data-o="siren:yelp"]','[data-wall="R"]','[data-lv="aL"]','[data-chk="optCancel:0"]','[data-chk="optDuck:0"]','[data-lv="gM"]'])$(s).click();
 $('#play').click();
 return true;
}
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 const evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,300)??'script');return r.result.value;};
 await call('Emulation.setDeviceMetricsOverride',{width:1366,height:900,deviceScaleFactor:1,mobile:false});
 for(const [name,input] of [['before',before],['after',after]]){
  const f=path.join(tmp,name+'.html');
  const probe="var lastShowR = null;globalThis.showCapturedAt=t=>{const r=results.filter(q=>q.t<=t).at(-1);show(driveReading(r,simObj.geo),true,t);V3.draw(driveReading(r,simObj.geo),t);driveStatus('0:05',t/dur);};";
  fs.writeFileSync(f,fs.readFileSync(input,'utf8').replace(/<link rel="stylesheet" href="https:[^"]+">/,'').replace("var lastShowR = null;",probe));
  await call('Page.navigate',{url:pathToFileURL(f).href});
  for(let i=0;i<45&&!await evalJS('!!document.querySelector("#view3d.road-ready")');i++)await sleep(160);
  await evalJS('('+setup.toString()+')()');
  let seen=null;
  for(let i=0;i<80;i++){
   await sleep(180);
   const v=await evalJS('document.querySelector("#runClock").textContent');
   if(v.startsWith("0:06")||v.startsWith("0:07")){seen=v;break;}
  }
  if(!seen)throw Error('clock did not reach ~5 seconds in '+name);
  await evalJS('document.querySelector("#play").click();showCapturedAt(5.2);scrollTo(0,0)');
  const q=await evalJS('({state:document.querySelector("#state").textContent,score:document.querySelector("#liveScore").textContent,clock:document.querySelector("#runClock").textContent,phone:document.querySelector("#phT1").textContent,webgl:!!globalThis.dopplerGL&&globalThis.useGL!==false})');
  if((name==='before'&&q.state.includes("미감지"))||(name==='after'&&!q.state.includes("미감지")&&q.state!=="확인 중…"))throw Error('unexpected state '+JSON.stringify(q));
  console.log(JSON.stringify({name,...q}));
  const png=await call('Page.captureScreenshot',{format:'png'});
  fs.writeFileSync(path.join(tmp,'Doppler-'+name+'.png'),Buffer.from(png.data,'base64'));
 }
 }catch(e){console.error(String(e));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();

