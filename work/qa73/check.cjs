const fs=require('node:fs'), path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,dir,input]=process.argv.slice(2);
const page=path.resolve(input)
const chrome=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--remote-debugging-pipe','--user-data-dir='+path.join(dir,'profile'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let id=0,buf='';const jobs=new Map();
chrome.stdio[4].on('data',chunk=>{buf+=chunk;let end;while((end=buf.indexOf('\0'))>=0){const s=buf.slice(0,end);buf=buf.slice(end+1);const r=JSON.parse(s);const job=jobs.get(r.id);if(job){jobs.delete(r.id);r.error?job.reject(Error(r.error.message)):job.resolve(r.result)}}});
const send=(method,params,sessionId)=>new Promise((resolve,reject)=>{const q=++id;jobs.set(q,{resolve,reject});chrome.stdio[3].write(JSON.stringify({id:q,method,params,sessionId})+'\0')});
const timer=setTimeout(()=>{console.error('WebGL QA timed out');chrome.kill();process.exitCode=1},90000);
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});
 const call=(n,p)=>send(n,p,sessionId),evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,userGesture:true,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,250)??'script error');return r.result.value};
 await call('Emulation.setDeviceMetricsOverride',{width:1536,height:904,deviceScaleFactor:1,mobile:false});
 await call('Page.navigate',{url:pathToFileURL(page).href});
const wait=ms=>new Promise(r=>setTimeout(r,ms))
const pic=async k=>fs.writeFileSync(dir+'/'+k+'.jpg',Buffer.from((await call('Page.captureScreenshot',{format:'jpeg',quality:85})).data,'base64'))
async function until(code,n=70){for(let i=0;i<n;i++){if(await evalJS(code))return;await wait(350)}throw Error(code)}
await until('!!globalThis.dopplerGL')
await wait(600);await pic('preview')
await evalJS('play.click()')
await until('runClock.textContent.includes("/")',110)
await wait(2300)
await evalJS('detailOpen.click()')
await until('!pause59.hidden')
await evalJS('pause59.click()')
await until('detailMode59.textContent.includes("일시정지")')
console.log(await evalJS('[detailTime72.textContent,runClock.textContent]'))
await evalJS('inspector.close()');await wait(450);await pic('drive')
await evalJS('play.click()');await wait(1100)
console.log(await evalJS('[runClock.textContent,play.textContent]'))
await evalJS('rewind.click()');await wait(500)
console.log(await evalJS('[runClock.textContent,play.textContent]'))
 }catch(e){console.error(e);process.exitCode=1}
 finally{clearTimeout(timer);chrome.kill()}
})();
