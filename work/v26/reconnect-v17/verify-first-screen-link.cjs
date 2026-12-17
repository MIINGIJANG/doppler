const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const versions={before:['site-v17.html','97fa7192937a6826981d79b0d0961deb5766ee38f85616818f9111849962c9c5'],after:['city-candidate.html','7836ce3f1ade27e98228517cb83cff8bdc81ae243b60f81f29b865c993879f8f']};
const fixture=String.raw`
;globalThis.cityFrame=(kind,t=5.25)=>{
  const over=kind==='overpass', cross=over||kind==='intersection', tunnel=kind==='tunnel', wall=kind==='wall'?'both':false;
  const XI=100, myX=u=>84+(u-5.25)*11;
  const pos=cross?(u=>[101.5,6-(u-5.25)*16,over?8:1]):(u=>[107+(u-5.25)*(tunnel?-11:15),3.5,1]);
  const cars=[[20,-3.5,1],[46,3.5,1],[33,7,-1],[63,10.5,-1]].map(([d,y,sign])=>({sign,pos:u=>[84+d+(u-5.25)*(sign===1?12:-13),y,1]}));
  const geo={cross,over,from:1,z0:1,XI,wall,tunnel,xr:u=>pos(u)[0]-myX(u),y:3.5,dir:tunnel?-1:1,myX,yMe:()=>0,psi:()=>0,pos,cars,sharedTracks:true,scene:buildScene({cross,XI,z:over?7:0,wall,tunnel})};
  simObj={geo,driveScene:geo,live:true,mySpd:()=>11,meta:{}};mode='sim';scenario=kind==='wall'?'oncoming':kind;livePaused={};
  const signal=driveReading({detected:true,score:.8,slope:null,motion:'unknown',t,dir:[.8,.2,0,0,0,0,0,0],displayDir:0},geo);
  V3.draw(signal,t);return cityGpu();
};
;globalThis.cityFacts=()=>{
  const bounds=q=>{const x=document.querySelector(q).getBoundingClientRect();return {x:x.x,y:x.y,w:x.width,h:x.height,right:x.right,bottom:x.bottom};};
  return {road:bounds('#view3d'),phone:bounds('.phone'),judge:bounds('.card.live'),controls:bounds('.phone #play'),env:bounds('section[aria-labelledby=setH]'),audio:bounds('section[aria-labelledby=anaH]'),overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,overlay:[...document.querySelectorAll('.scene button')].some(e=>e.offsetWidth>0),gpu:cityGpu(),dir:document.querySelector('#phB2').textContent};
};
`;
const gpu=";globalThis.cityGpu=()=>{const gl=r.getContext(),ext=gl.getExtension('WEBGL_debug_renderer_info');return {context:!gl.isContextLost()&&globalThis.useGL!==false,renderer:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER),tri:r.info.render.triangles,calls:r.info.render.calls,texture:r.info.memory.textures,timer:!!gl.getExtension('EXT_disjoint_timer_query_webgl2')};};";
const inject=(html,anchor,value)=>{assert.equal(html.match(new RegExp(anchor.replace(/[.*+?^$\{\}()|[\]\\]/g,'\\$&'),'g'))?.length,1);return html.replace(anchor,anchor+'\n'+value)};
for(const [tag,[f,sha]] of Object.entries(versions)){
 const h=path.join(dir,f);assert.equal(digest(h),sha);
 const out=inject(inject(fs.readFileSync(h,'utf8'),'var lastShowR = null;',fixture),'new T.WebGLRenderer({antialias:true})',gpu);
 fs.writeFileSync(path.join(dir,'qa-'+tag+'.html'),out);
}
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,'chrome-first-screen-link')];
if(process.env.QA_ANGLE==='metal')opts.push('--use-gl=angle','--use-angle=metal');
if(process.env.QA_ANGLE==='software')opts.push('--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader');
const c=spawn(chrome,opts.concat('about:blank'),{stdio:['ignore','ignore','pipe','pipe','pipe']});
let err='';c.stderr.on('data',x=>{err=(err+x).slice(-5000)});
let buf='',id=0;const jobs=new Map(),exceptions=[];
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s),f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}else if(r.method==='Runtime.exceptionThrown')exceptions.push(r.params?.exceptionDetails?.exception?.description||r.params?.exceptionDetails?.text);}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));const timer=setTimeout(()=>{console.error('Chrome QA timed out',err.slice(-2000));c.kill();process.exit(1)},210000);
(async()=>{
 try{
 const hostGPU=await send('SystemInfo.getInfo',{});console.log('Chrome GPU',JSON.stringify({g:hostGPU.gpu.devices,webgl:hostGPU.gpu.featureStatus?.webgl,renderer:hostGPU.gpu.auxAttributes?.glRenderer}));
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 await call('Runtime.enable',{});
 const js=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,420)??'script');return r.result.value;};
 const go=async f=>{await call('Page.navigate',{url:pathToFileURL(path.join(dir,f)).href});};
 const wait=async(s,n=80)=>{for(let k=0;k<n;k++){if(await js(s))return; await sleep(80)}throw Error("wait: "+s+" console:"+exceptions.slice(-3).join('; '));};

 const found=[];
 const click=async(x,y)=>{await call('Input.dispatchMouseEvent',{type:'mousePressed',x,y,button:'left',clickCount:1});await call('Input.dispatchMouseEvent',{type:'mouseReleased',x,y,button:'left',clickCount:1});};
 const facts=async()=>await js('(()=>{const R=q=>{const e=document.querySelector(q);if(!e)return null;const b=e.getBoundingClientRect(),c=getComputedStyle(e);return {x:b.x,y:b.y,w:b.width,h:b.height,end:b.bottom,color:c.color,bg:c.backgroundColor,display:c.display,visible:b.width>1&&b.y>=0&&b.bottom<=innerHeight}};return {viewport:[innerWidth,innerHeight],scroll:document.documentElement.scrollWidth,road:R("#view3d"),phone:R(".phone .ph-frame"),play:R("#play"),jump:R("#demo .jumpDrive"),rows:document.querySelectorAll("#play").length,focus:document.activeElement.id,state:document.querySelector("#runClock").textContent,hash:location.hash,gl:!!globalThis.dopplerGL&&globalThis.useGL!==false}})()');
 const viewports=[[1366,900],[768,900],[390,844],[375,812],[390,700]];
 for(const [width,height] of viewports){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  const modes={};
  for(const [tag,file] of [['before','city-candidate.html'],['after','first-screen-candidate.html']]){
   await go(file);await wait('document.querySelector("#view3d")?.classList.contains("road-ready")');
   const f=await facts(); assert(f.rows===1&&f.scroll<=width&&f.gl,JSON.stringify(f));
   if((width===1366&&height===900)||(width===390&&(height===844||height===700))){
    const shot=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(dir,'access-'+tag+'-'+width+'x'+height+'.png'),Buffer.from(shot.data,'base64'));
   }
   if(tag==='after'&&width<1024){
    assert(f.jump?.visible&&f.jump.h>=44&&f.jump.w>=44,JSON.stringify(f));
    const x=f.jump.x+f.jump.w/2,y=f.jump.y+f.jump.h/2;
    assert(await js('document.elementFromPoint('+x+','+y+')?.classList.contains("jumpDrive")'));
    await click(x,y);await wait('location.hash==="#play" && document.activeElement.id==="play"');
    await wait('(()=>{const b=document.querySelector("#play").getBoundingClientRect(); return b.top>=0&&b.bottom<=innerHeight;})()');
    const state=await facts();assert(state.play.visible&&state.play.h>=44&&state.state==='대기'&&state.rows===1&&state.focus==='play',JSON.stringify(state));
    if(width===390&&height===844){const shot=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(dir,'access-after-jump-390x844.png'),Buffer.from(shot.data,'base64'));}
    f.jumped={playY:state.play.y,state:state.state,focus:state.focus,height:state.play.h};
   }else if(tag==='after')assert(!f.jump.visible);
   modes[tag]=f;
  }
  assert(Math.abs(modes.before.road.h-modes.after.road.h)<1&&Math.abs(modes.before.phone.h-modes.after.phone.h)<1,'visual footprint changed at '+width+'x'+height);
  if(width===1366)assert(Math.abs(modes.before.play.y-modes.after.play.y)<1);
  found.push({width,height,...modes});
  console.log(JSON.stringify({width,height,roadHeight:[modes.before.road.h,modes.after.road.h],phoneHeight:[modes.before.phone.h,modes.after.phone.h],link:modes.after.jump,play:modes.after.play,jumped:modes.after.jumped}));
 }
 // Keyboard navigation with the same real anchor; then use the only existing start/stop action.
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:false});await go('first-screen-candidate.html');await wait('document.querySelector("#view3d")?.classList.contains("road-ready")');
 await js('document.querySelector(".jumpDrive").focus();true');
 await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r'});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
 await wait('document.activeElement.id==="play" && location.hash==="#play"');
 const focus=await facts();assert(focus.play.visible&&focus.state==='대기');
 await js("for(const s of ['#quietRun','[data-s=oncoming]','[data-o=\"my:0\"]','[data-o=\"ev:100\"]','#play']) document.querySelector(s).click();true");
 await wait('document.querySelector("#play").getAttribute("aria-pressed")==="true" || document.querySelector("#play").textContent==="일시정지"',180);
 const active=await js('document.querySelector("#runClock").textContent');await js('document.querySelector("#play").click();true');assert.equal(await js('document.querySelector("#play").textContent'),'이어서');
 await js('document.querySelector("#rewind").click();true');assert.equal(await js('document.querySelector("#runClock").textContent'),'대기');
 assert(!exceptions.length,exceptions.join('; '));
 fs.writeFileSync(path.join(dir,'first-screen-link-proof.json'),JSON.stringify({actualWebGL:true,viewports:found,keyboardFocus:focus.focus,drive:active,paused:'이어서',reset:'대기'},null,2));
 console.log(JSON.stringify({keyboardFocus:focus.focus,drive:active,paused:'이어서',reset:'대기',exceptions}));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
