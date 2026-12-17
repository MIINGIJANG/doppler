const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const versions={before:['../site-stage/.sites-checkout/dist/index.html','4cafb50e560cb25e7c341d291627ed61928c7d5bcb9cd9b7c367957b2aa053fb'],after:['tunnel-lined.html','38017910fafb39ad266193018f32928d96cb15665a14e9e173fe2409fa813e8e']};
const fixture=String.raw`
;globalThis.cityFrame=(kind,t=5.25,mx0=84,portal=null)=>{
  const over=kind==='overpass', cross=over||kind==='intersection', tunnel=kind==='tunnel', wall=kind==='wall'?'both':false;
  const XI=100, myX=u=>mx0+(u-5.25)*11;
  const pos=cross?(u=>[101.5,6-(u-5.25)*16,over?8:1]):(u=>[mx0+23+(u-5.25)*(tunnel?-11:15),3.5,1]);
  const cars=[[20,-3.5,1],[46,3.5,1],[33,7,-1],[63,10.5,-1]].map(([d,y,sign])=>({sign,pos:u=>[mx0+d+(u-5.25)*(sign===1?12:-13),y,1]}));
  const geo={cross,over,from:1,z0:1,XI,wall,tunnel,xr:u=>pos(u)[0]-myX(u),y:3.5,dir:tunnel?-1:1,myX,yMe:()=>0,psi:()=>0,pos,cars,sharedTracks:true,scene:buildScene({cross,XI,z:over?7:0,wall,tunnel})};
  simObj={geo,driveScene:geo,live:true,mySpd:()=>11,meta:{}};mode='sim';scenario=kind==='wall'?'oncoming':kind;livePaused={};
  const signal=driveReading({detected:true,score:.8,slope:null,motion:'unknown',t,dir:[.8,.2,0,0,0,0,0,0],displayDir:0},geo);
  V3.draw(signal,t);if(portal)cityPortal(portal);return cityGpu();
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
 const input=fs.readFileSync(h,'utf8');
 const portal=";globalThis.cityPortal=(end)=>{const sw=cam.position.clone(),rot=cam.quaternion.clone(),z=(end==='far'?-255:235)+tunnel.position.z,sign=end==='far'?1:-1;cam.position.set(0,5.15,z+sign*34);cam.lookAt(-5.25,2.7,z-sign*4);r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H);cam.position.copy(sw);cam.quaternion.copy(rot)};";
 const out=inject(inject(inject(input,'var lastShowR = null;',fixture),'new T.WebGLRenderer({antialias:true})',gpu),'r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)',portal);
 fs.writeFileSync(path.join(dir,'qa-'+tag+'.html'),out);
}
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-v20':'chrome-tunnel-v20')];
if(process.env.QA_FALLBACK==='1')opts.push('--disable-webgl','--disable-webgl2');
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
 const metrics=[],saves={},smoke={};
 const shot=async(name,clip)=>{
  const obj=clip?{format:'png',clip}:{format:'png'};
  const val=await call('Page.captureScreenshot',obj);
  const bytes=Buffer.from(val.data,'base64');assert(bytes.length>26000,name);
  fs.writeFileSync(path.join(dir,name),bytes);
  saves[name]=crypto.createHash('sha256').update(bytes).digest('hex');
 };
 const lightSmoke=async(tag,file,width)=>{
  await go(file);
  await wait('document.querySelector("#view3d")?.classList.contains("road-ready")');
  await shot(tag+'-'+width+'-first.png');
  const info=await js('(()=>{const q=s=>document.querySelector(s),r=s=>q(s).getBoundingClientRect();return {vw:innerWidth,scroll:document.documentElement.scrollWidth,road:[r("#view3d").width,r("#view3d").height],phone:r(".phone").height,controls:document.querySelectorAll("#play").length,link:r(".jumpDrive").height,state:q("#runClock").textContent,gl:!!globalThis.dopplerGL&&globalThis.useGL!==false}})()');
  assert(info.scroll<=width&&info.controls===1&&info.state==='대기'&&(width===1366?info.link===0:info.link>=44),JSON.stringify(info));
  if(width===390){
   await js("document.querySelector('.jumpDrive').focus();true");
   await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\\r'});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13});
   await wait('document.activeElement.id==="play"&&location.hash==="#play"');
   assert.equal(await js('document.querySelector("#runClock").textContent'),'대기');
   await js("for(const s of ['#quietRun','[data-s=oncoming]','[data-o=\\\"my:0\\\"]','[data-o=\\\"ev:100\\\"]','[data-env=tunnel]','#play'])document.querySelector(s).click();true");
   await wait('document.querySelector("#play").textContent==="일시정지"',180);
   info.tunnel=await js('document.querySelector("[data-env=tunnel]").getAttribute("aria-pressed")');
   assert.equal(info.tunnel,'true');
   info.active=await js('document.querySelector("#runClock").textContent');
   await js('document.querySelector("#play").click();true');
   assert.equal(await js('document.querySelector("#play").textContent'),'이어서');
   await js('document.querySelector("#rewind").click();true');
   assert.equal(await js('document.querySelector("#runClock").textContent'),'대기');
   info.keyboardFocus='play';info.pauseAndReset=true;
  }
  return info;
 };
 if(process.env.QA_FALLBACK==='1'){
  await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:false});
  for(const [tag,[file]] of Object.entries(versions)){
   smoke[tag]=await lightSmoke('2d-'+tag,file,390);assert.equal(smoke[tag].gl,false);
  }
  for(const key of ['vw','scroll','road','phone','controls','link','state','tunnel','pauseAndReset','keyboardFocus'])assert.deepEqual(smoke.before[key],smoke.after[key]);
  // Chromium/WebGL probing may report the expected context creation error in forced fallback.
  const bad=exceptions.filter(x=>!(/context|WebGL/i.test(x)));assert.equal(bad.length,0,bad.join(';'));
  fs.writeFileSync(path.join(dir,'fallback-proof.json'),JSON.stringify({smoke,saves,exceptions},null,2));
  console.log('Actual fallback controls',JSON.stringify(smoke));return;
 }
 assert.match(hostGPU.gpu.auxAttributes?.glRenderer??'',/Metal Renderer.*Apple/i);
 
 const order=['standard','intersection','wall','overpass','tunnel'];
 for(const [width,height] of [[1366,900],[390,844]])for(const tag of (width===1366?['before','after']:['after','before'])){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  const inRaw=await lightSmoke(tag,versions[tag][0],width);assert(inRaw.gl);smoke[tag+'-'+width]=inRaw;
  await go('qa-'+tag+'.html');
  await wait('typeof cityFrame==="function" && document.querySelector("#view3d")?.classList.contains("road-ready") && typeof cityGpu==="function"');
  for(const kind of order){
    const seed=JSON.stringify(kind);
    await js('cityFrame('+seed+',5.25)');
    let a=await js('cityFacts()');
    assert(a.gpu.context&&a.gpu.calls>0&&a.gpu.tri>1000,tag+' actual WebGL did not draw');
    assert(a.overflow<=1&&!a.overlay&&a.controls.w>=40&&a.controls.h>=39,tag+' controls/overflow at '+width);
    assert(width>=1024?(Math.abs(a.road.h-a.phone.h)<2&&Math.abs(a.road.h-a.judge.h)<2):(a.road.bottom<=a.phone.y&&Math.abs(a.phone.y-a.judge.y)<2));
    assert(a.env.y>=Math.max(a.road.bottom,a.phone.bottom,a.judge.bottom)&&a.audio.y>=a.env.bottom);
    const sampled=await js('(async()=>{const out=[];let p=null;for(let i=0;i<16;i++){const ts=await new Promise(requestAnimationFrame);const t=performance.now();cityFrame('+seed+',5.25+i*.014);const dt=performance.now()-t;if(i>3)out.push([dt,ts-p]);p=ts}cityFrame('+seed+',5.25);return out;})()');
    a=await js('cityFacts()');
    const clip={x:Math.ceil(a.road.x),y:Math.ceil(a.road.y),width:Math.floor(a.road.w),height:Math.floor(a.road.h),scale:1};
    const pic=await call('Page.captureScreenshot',{format:'png',clip});
    const name=tag+'-'+width+'-'+kind+'.png';const q=Buffer.from(pic.data,'base64');assert(q.length>60000, 'unexpected small/blank frame '+name);
    fs.writeFileSync(path.join(dir,name),q);
    saves[name]=crypto.createHash('sha256').update(q).digest('hex');
    if(kind==='tunnel'){
     for(const [name,mx,end] of [['wrap-left',87.999,null],['wrap-right',88,null],['portal-far',84,'far'],['portal-near',84,'near']]){
      await js('cityFrame("tunnel",5.25,'+mx+','+JSON.stringify(end)+')');
      await shot(tag+'-'+width+'-'+name+'.png',clip);
     }
    }
    metrics.push({width,tag,kind,gpu:a.gpu,dir:a.dir,clip,sampled});
    console.log(JSON.stringify({tag,width,kind,renderer:a.gpu.renderer,tri:a.gpu.tri,calls:a.gpu.calls,hasGpuTimer:a.gpu.timer,dir:a.dir}));
  }
 }
 for(const width of [1366,390]){
  for(const scene of order.filter(x=>x!=='tunnel')){
   const pair=['before-'+width+'-'+scene+'.png','after-'+width+'-'+scene+'.png'];
   assert.equal(saves[pair[0]],saves[pair[1]],'scene changed '+pair.join(', '));
  }
  for(const key of ['vw','scroll','road','phone','controls','link','state'])assert.deepEqual(smoke['before-'+width][key],smoke['after-'+width][key]);
 }
 const med=a=>a.sort((x,y)=>x-y)[Math.floor(a.length/2)];
 const pace=metrics.map(m=>({width:m.width,tag:m.tag,kind:m.kind,ms:med(m.sampled.map(x=>x[0])),raf:med(m.sampled.map(x=>x[1]))}));
 fs.writeFileSync(path.join(dir,'webgl-proof.json'),JSON.stringify({renderer:hostGPU.gpu.auxAttributes?.glRenderer,metrics,saves,pace,smoke,exceptions},null,2));
 console.log(JSON.stringify({pace,exceptions}));assert.equal(exceptions.length,0);
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
