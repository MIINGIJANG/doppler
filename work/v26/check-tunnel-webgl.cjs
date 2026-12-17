const fs=require('node:fs'), path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,dir,before,after]=process.argv.slice(2);
const qa=String.raw`
;globalThis.showStreetShot=(kind)=>{
 const over=kind.startsWith('over'),cross=kind==='cross',XI=100,t=kind==='overMid'?22:21;
 const geo={cross:cross||over,over,from:1,z0:1,tunnel:true,XI,xr:()=>17.5,y:3.5,dir:1,myX:()=>kind==='overMid'?97:84,yMe:()=>0,psi:()=>0,pos:u=>[101.5,over?(kind==='overMid'?-4:4)+(u-t)*14:6+(u-t)*14,over?8:1],cars:[],sharedTracks:true,scene:buildScene({cross:cross||over,XI,z:over?7:0,wall:false,tunnel:true})};
 simObj={geo,driveScene:geo,live:true,mySpd:()=>0};mode='sim';livePaused={};
 const d=driveReading({detected:true,score:.8,slope:null,motion:'unknown',dir:[.8,.2,0,0,0,0,0,0],displayDir:0},geo);
 show(d,true,t);V3.draw(d,t);
 const c=$('view3d'), b=c.getBoundingClientRect();
 return {kind,x:b.x,y:b.y,width:b.width,height:b.height,gl:!!globalThis.dopplerGL&&globalThis.useGL!==false,banner:$('phB2').textContent,overlay:[...document.querySelectorAll('.scene button')].some(e=>e.offsetWidth>0)};
};
`;
const source=(input)=>fs.readFileSync(input,'utf8').replace(/<link rel="stylesheet" href="https:[^"]+">/,'').replace('var lastShowR = null;', 'var lastShowR = null;\n'+qa);
const page=name=>path.join(dir,name+'.html');fs.writeFileSync(page('before'),source(before));fs.writeFileSync(page('after'),source(after));
const chrome=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--remote-debugging-pipe','--user-data-dir='+path.join(dir,'profile'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let id=0,buf='';const jobs=new Map();
chrome.stdio[4].on('data',chunk=>{buf+=chunk;let end;while((end=buf.indexOf('\0'))>=0){const s=buf.slice(0,end);buf=buf.slice(end+1);const r=JSON.parse(s);const job=jobs.get(r.id);if(job){jobs.delete(r.id);r.error?job.reject(Error(r.error.message)):job.resolve(r.result)}}});
const send=(method,params,sessionId)=>new Promise((resolve,reject)=>{const q=++id;jobs.set(q,{resolve,reject});chrome.stdio[3].write(JSON.stringify({id:q,method,params,sessionId})+'\0')});
const timer=setTimeout(()=>{console.error('WebGL QA timed out');chrome.kill();process.exitCode=1},45000);
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});
 const call=(n,p)=>send(n,p,sessionId),evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,250)??'script error');return r.result.value};
 for(const k of ['before','after']) {
  await call('Page.navigate',{url:pathToFileURL(page(k)).href});
  for(let i=0;i<30&&!await evalJS('typeof showStreetShot==="function"&& (!!globalThis.dopplerGL||globalThis.useGL===false)');i++)await new Promise(r=>setTimeout(r,250));
  for(const width of [1366,390]){
  await call('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
  const q=await evalJS('showStreetShot("tunnel")');
  console.log(q);
  if(q.overlay)throw Error('Toolbar is visible inside the road view');
  const png=await call('Page.captureScreenshot',{format:'png',clip:{x:q.x,y:q.y,width:q.width,height:q.height,scale:1}});
  fs.writeFileSync(path.join(dir,k+'-'+width+'.png'),Buffer.from(png.data,'base64'));
  }
 }
 }catch(e){console.error(e);process.exitCode=1}
 finally{clearTimeout(timer);chrome.kill()}
})();

