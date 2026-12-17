const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process');
const [exe,tmp,input]=process.argv.slice(2);
const f=path.join(tmp,'polish.html');
fs.writeFileSync(f,fs.readFileSync(input,'utf8').replace(/<link rel="stylesheet" href="https:[^"]+">/,''));
const c=spawn(exe,['--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(tmp,'p'),'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let buf='',id=0;const jobs=new Map();
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s);const f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));
function check(w){
 const d=document, $=q=>d.querySelector(q), b=q=>$(q).getBoundingClientRect(), el=d.documentElement;
 const card=['section[aria-labelledby=setH] .lab','section[aria-labelledby=setH] h3','section[aria-labelledby=anaH] .lab','section[aria-labelledby=setH] button','section[aria-labelledby=anaH] button','section[aria-labelledby=anaH] .src label','.panelCaution'];
 const labels=[...d.querySelectorAll(card.join(','))].filter(x=>x.getClientRects().length);
 const errors=[];
 for(const item of labels){
  const rect=item.getBoundingClientRect(),r=d.createRange();r.selectNodeContents(item);
  for(const a of r.getClientRects()){
   if(a.width<2||a.height<2)continue;
   if(a.left<rect.left-2||a.right>rect.right+2||a.left<-1||a.right>el.clientWidth+1)errors.push([item.textContent.trim().slice(0,35),a.left,a.right,rect.left,rect.right,el.clientWidth]);
  }
 }
 const main=b('.scene'),p=b('.phone'),live=b('.card.live');
 if(w>=1024 && Math.max(main.bottom,p.bottom,live.bottom)-Math.min(main.bottom,p.bottom,live.bottom)>1)errors.push(['desktop bottoms']);
 if(w>=390&&w<1024&&Math.abs(p.top-live.top)>1)errors.push(['tablet alignment']);
 if(w<390&&p.bottom>live.top)errors.push(['small layout']);
 return {w,labels:labels.length,errors,overflow:el.scrollWidth>el.clientWidth+2,head:Math.round(main.top),height:Math.round(main.height),next:b('section[aria-labelledby=anaH]').top-b('section[aria-labelledby=setH]').bottom,
 canvasW:$('#view3d').clientWidth,phoneVisible:$('#phMap').clientWidth>0};
}
const timer=setTimeout(()=>{console.error('visual test timeout');c.kill();process.exitCode=1},35000);
(async()=>{
 try{
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 const evalJS=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,300)??'script');return r.result.value;};
 await call('Page.navigate',{url:pathToFileURL(f).href});
 for(let i=0;i<18&&!await evalJS('!!document.querySelector("#view3d.road-ready")');i++)await sleep(220);
 for(const w of [1440,1024,900,768,547,390,375,320,1440]){
  await call('Emulation.setDeviceMetricsOverride',{width:w,height:870,deviceScaleFactor:1,mobile:false});
  await evalJS('scrollTo(0,0)');await sleep(160);
  const q=await evalJS('('+check.toString()+')('+w+')');console.log(JSON.stringify(q));
  if(q.errors.length||q.overflow||!q.phoneVisible||q.next<15||q.next>17)throw Error('layout '+w);
  if([320,390,547,1440].includes(w)){
   await evalJS('document.querySelector("#setH").scrollIntoView({behavior:"instant",block:"start"})');await sleep(150);
   const p=await call('Page.captureScreenshot',{format:'png'});
   fs.writeFileSync(path.join(tmp,'settings-'+w+'.png'),Buffer.from(p.data,'base64'));
  }
 }
 await evalJS('(async()=>{document.querySelector("#quietRun").click();document.querySelector("[data-o=\\"my:40\\"]").click();document.querySelector("[data-wall=\\"L\\"]").click();document.querySelector("[data-lv=\\"aL\\"]").click();document.querySelector("#play").click();return true})()');
 let active=false;
 for(let i=0;i<28;i++){await sleep(230);active=await evalJS('document.querySelector("#play").textContent==="일시정지"');if(active)break}
 if(!active)throw Error('actual start did not reach running');
 await evalJS('document.querySelector("#play").click()');await sleep(250);
 if(!await evalJS('document.querySelector("#play").textContent==="이어서"&&document.querySelector("[data-lv=aL]").getAttribute("aria-pressed")==="true"&&document.querySelector("[data-wall=L]").getAttribute("aria-pressed")==="true"'))throw Error('pause/toggles failed');
 await evalJS('document.querySelector("#rewind").click()');await sleep(230);
 if(!await evalJS('document.querySelector("#runClock").textContent==="대기"'))throw Error('rewind');
 console.log('Actual muted start, pause, window/road toggles, and rewind passed. Screen snapshots in '+tmp);
 }catch(e){console.error(String(e));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();

