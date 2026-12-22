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
await evalJS('play.click()');await wait(130)
console.log(await evalJS('[prep59.hidden,prepPct59.textContent,play.disabled]'))
await evalJS('cancel59.click()');await wait(200)
console.log(await evalJS('[prep59.hidden,play.disabled]'));await evalJS('play.click()')
await until('!play.disabled&&runClock.textContent.includes("/")',90)
await wait(2500);await evalJS('document.querySelectorAll("[data-indicate]")[1].click()')
await pic('run');await evalJS('detailOpen.click()');await wait(500)
console.log(await evalJS('[detailMode59.textContent,win59.textContent,liveScore.textContent]'))
await evalJS('pause59.click()');await wait(500);await pic('detail');console.log(await evalJS('[detailMode59.textContent,runClock.textContent]'))
await evalJS('pause59.click();inspector.close();document.querySelector("[data-page=audio]").click()')
await wait(1800);await evalJS('tl.dispatchEvent(new PointerEvent("pointermove",{clientX:tl.getBoundingClientRect().left+100}))')
await pic('graph');console.log(await evalJS('[probe59.textContent,runClock.textContent]'))
await evalJS('document.querySelector("[data-page=drive]").click()')
await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true})
await wait(750);await pic('mobile')
console.log(await evalJS('[document.body.scrollWidth,innerWidth,liveScore.textContent,window.useGL]'))
await until('play.textContent.includes("시작")',135);await wait(500);await pic('end')
console.log(await evalJS('[runClock.textContent,phSpd.textContent,driveReport.open,openReport.hidden]'))
await evalJS('openReport.click()');await wait(350);console.log(await evalJS('[driveReport.open,firstAlert.textContent,hitRate.textContent]'))
 }catch(e){console.error(e);process.exitCode=1}
 finally{clearTimeout(timer);chrome.kill()}
})();

