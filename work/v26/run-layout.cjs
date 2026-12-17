// Headless regression runner. It accepts one generated local test page only.
const {pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,profile,page]=process.argv.slice(2);
const chrome=spawn(exe,['--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--disable-sync','--mute-audio','--remote-debugging-pipe','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let id=0,buf='';const jobs=new Map();
chrome.stdio[4].on('data',chunk=>{buf+=chunk;let end;while((end=buf.indexOf('\0'))>=0){const s=buf.slice(0,end);buf=buf.slice(end+1);const r=JSON.parse(s);const job=jobs.get(r.id);if(job){jobs.delete(r.id);r.error?job.reject(Error(r.error.message)):job.resolve(r.result)}}});
function send(method,params,sessionId){return new Promise((resolve,reject)=>{const q=++id;jobs.set(q,{resolve,reject});chrome.stdio[3].write(JSON.stringify({id:q,method,params,sessionId})+'\0')});}
const stop=setTimeout(()=>{console.error('Headless layout test timed out');chrome.kill();process.exitCode=1},20000);
(async()=>{
 try{
   const {targetId}=await send('Target.createTarget',{url:'about:blank'});
   const {sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});
   await send('Page.navigate',{url:pathToFileURL(page).href},sessionId);
   for(let i=0;i<38;i++){
    await new Promise(r=>setTimeout(r,400));
    const q=await send('Runtime.evaluate',{expression:"document.querySelector('#result')?.textContent",returnByValue:true},sessionId);
    const label=q.result.value;
    if(!label||label==='Pending')continue;
    console.log(label);
    if(!label.startsWith('PASS'))process.exitCode=1;
    return;
   }
   throw Error('Test finished without reporting');
 }catch(e){console.error(e);process.exitCode=1}
 finally{clearTimeout(stop);chrome.kill()}
})();

