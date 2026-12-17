const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir,name,expected,tag]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const insert=(h,a,b)=>{assert.equal(h.split(a).length,2,a);return h.replace(a,a+'\n'+b);};
const outer=String.raw`
;globalThis.bridgeQAInit=(seed,speed)=>{
 const gen=simulateSteps('over',22050,'fb',{...opt,my:speed,ev:80,seed,live:true,music:true,wall:false,tunnel:false});let step,epochs=0;
 do{step=gen.next();if(++epochs>15000)throw Error('fixture never resolves')}while(!step.done);
 const L=step.value;
 if(!L?.geo?.over)throw Error('Actual overpass geometry unavailable');
 globalThis.bridgeQAL=L;
 return {XI:L.geo.XI,dur:L.dur,a:L.geo.myX(0),b:L.geo.myX(L.dur),cars:L.geo.cars.length};
};
;globalThis.bridgeQAFrame=(t,mode='over')=>{
 let L=globalThis.bridgeQAL;
 if(mode!=='over'){
  const cross=mode==='intersection', tunnel=mode==='tunnel', wall=mode==='wall'?'both':false, XI=100, myX=u=>84+(u-5.25)*11;
  const pos=cross?(u=>[101.5,6-(u-5.25)*16,1]):(u=>[107+(u-5.25)*15,3.5,1]);
  const cars=[[20,-3.5,1],[46,3.5,1],[33,7,-1]].map(([d,y,sign])=>({sign,pos:u=>[84+d+(u-5.25)*(sign===1?12:-13),y,1]}));
  const geo={cross,over:false,from:1,z0:1,XI,wall,tunnel,xr:u=>pos(u)[0]-myX(u),y:3.5,dir:1,myX,yMe:()=>0,psi:()=>0,pos,cars,sharedTracks:true,scene:buildScene({cross,XI,z:0,wall,tunnel})};
  L={geo,driveScene:geo,live:true,mySpd:()=>11,meta:{}};
 }
 simObj=L;mode==='over'?scenario='over':scenario=mode==='wall'?'oncoming':mode; livePaused={};
 const cur=driveReading({detected:true,score:.8,slope:null,motion:'unknown',t,dir:[.8,.2,0,0,0,0,0,0],displayDir:0},L.geo);
 V3.draw(cur,t);
 const r=document.querySelector('#view3d').getBoundingClientRect();
 return {x:Math.ceil(r.x),y:Math.ceil(r.y),width:Math.floor(r.width),height:Math.floor(r.height),scale:1};
};
`.replace("mode==='over'?scenario='over':scenario=mode==='wall'?'oncoming':mode;","mode==='over'?scenario='over':scenario=mode==='wall'?'oncoming':mode; globalThis.bridgeQAKind=mode;");
const outerFixed=outer.replace("t,mode='over'","t,kind='over'").replaceAll("mode","kind").replace("simObj=L;","simObj=L;mode='sim';");
const inner=String.raw`
;globalThis.bridgeQAProof=()=>{
 const gl=r.getContext(), ext=gl.getExtension('WEBGL_debug_renderer_info');
 const actualRenderer=ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);
 const m=new T.Matrix4(),m2=new T.Matrix4(),bbox=new T.Box3(),bridge=new T.Box3();
 const spans=[];
 for(const x of blocks.children){
  bbox.setFromObject(x);
  if(bbox.isEmpty())continue;
  bridge.union(bbox);
  spans.push([...bbox.min.toArray(),...bbox.max.toArray()]);
 }
 let horizontal=0,miss=Infinity,scanned=0,active=0,overlap=0;
 const samples=[];
 if(!bridge.isEmpty())for(const {batch,records} of streetTiles){
  if(!batch.geometry.boundingBox)batch.geometry.computeBoundingBox();
  for(let i=0;i<records.length;i++){
   batch.getMatrixAt(i,m);
   if(Math.abs(m.determinant())<1e-10)continue;
   m2.multiplyMatrices(batch.matrixWorld,m);
   bbox.copy(batch.geometry.boundingBox).applyMatrix4(m2);
   if(bbox.max.y < -1)continue; // recycled-away instances are placed below ground
   ++active;
   if(bbox.max.x<=bridge.min.x||bbox.min.x>=bridge.max.x)continue;
   ++scanned;
   const clearance=Math.max(bridge.min.z-bbox.max.z,bbox.min.z-bridge.max.z);
   miss=Math.min(miss,clearance);
   if(clearance<-.0001){
    ++horizontal;
    const hasY=bbox.min.y<bridge.max.y && bbox.max.y>bridge.min.y;
    if(hasY)++overlap;
    if(samples.length<3)samples.push({lo:bbox.min.toArray(),hi:bbox.max.toArray()});
   }
  }
 }
 const groundMeshes=ground.children.filter(x=>x.isMesh&&x.visible);
 const down=new T.Vector3(0,-1,0), ray=new T.Raycaster();
 const yAt=(x,z)=>{ray.set(new T.Vector3(x,3,z),down);return ray.intersectObjects(groundMeshes,false)[0]?.point.y??null};
 const samplesX=[-100,-37,-28.6,-22,-5.25,0,8,17.5,18.1,32,90], samplesZ=[-170,-45,-8,15,65];
 const terrain= samplesZ.map(z=>samplesX.map(x=>yAt(x,z)));
 const reportedEdge=[[.88,.44],[.92,.40],[.96,.45]].map(([u,v])=>{
  ray.setFromCamera(new T.Vector2(2*u-1,1-2*v),cam);
  const a=ray.ray.intersectPlane(new T.Plane(new T.Vector3(0,1,0),.02),new T.Vector3());
  return a?{x:a.x,z:a.z,nearest:yAt(a.x,a.z)}:null;
 });
 const shadows=blocks.children.some(o=>o.userData.kind==='deck'&&o.castShadow);
 return {terrain,reportedEdge,shadows,top:bridge.max.y,lo:bridge.min.z,hi:bridge.max.z,horizontal,overlap,active,scanned,miss:Number.isFinite(miss)?miss:null,bridge:spans,cam:cam.matrixWorld.toArray(),tri:r.info.render.triangles,calls:r.info.render.calls,renderer:actualRenderer,ctx:!gl.isContextLost(),samples};
};
`;
const h=path.join(dir,name);
assert.equal(digest(h),expected);
const hero=';globalThis.realHeroAt=(t)=>{if(idleRaf)cancelAnimationFrame(idleRaf);idleRaf=0;idleT=null;idleS=t;idleX=t*(opt.my||0)/3.6;simObj=null;livePaused=null;mode="sim";scenario="pass";last={r:null,tv:null};render(null,null);const r=cv.getBoundingClientRect();return {x:Math.ceil(r.x),y:Math.ceil(r.y),width:Math.floor(r.width),height:Math.floor(r.height),scale:1};};';
const orig=fs.readFileSync(h,'utf8');
const withQA=insert(insert(insert(orig,'var lastShowR = null;',outerFixed),
 'new T.WebGLRenderer({antialias:true})',inner),'let idleX = 0, idleT = null, idleRaf = 0, idleS = 0;',hero);
fs.writeFileSync(path.join(dir,'qa-art-'+tag+'.html'),withQA);
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,'chrome-art-'+process.pid)];
if(process.env.QA_FALLBACK==='1')opts.push('--disable-webgl','--disable-webgl2');
if(process.env.QA_ANGLE==='metal')opts.push('--use-gl=angle','--use-angle=metal');
if(process.env.QA_ANGLE==='software')opts.push('--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader');
const c=spawn(chrome,opts.concat('about:blank'),{stdio:['ignore','ignore','pipe','pipe','pipe']});
let err='';c.stderr.on('data',x=>{err=(err+x).slice(-5000)});
let buf='',id=0;const jobs=new Map(),exceptions=[];
c.stdio[4].on('data',x=>{buf+=x;let i;while((i=buf.indexOf('\0'))>=0){const s=buf.slice(0,i);buf=buf.slice(i+1);const r=JSON.parse(s),f=jobs.get(r.id);if(f){jobs.delete(r.id);r.error?f[1](Error(r.error.message)):f[0](r.result)}else if(r.method==='Runtime.exceptionThrown')exceptions.push(r.params?.exceptionDetails?.exception?.description||r.params?.exceptionDetails?.text);}});
const send=(method,params,sessionId)=>new Promise((res,rej)=>{const i=++id;jobs.set(i,[res,rej]);c.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')});
const sleep=t=>new Promise(r=>setTimeout(r,t));const timer=setTimeout(()=>{console.error('Chrome QA timed out',err.slice(-2000));c.kill();process.exit(1)},150000);
(async()=>{
 try{
 const hostGPU=await send('SystemInfo.getInfo',{});console.log('Chrome GPU',JSON.stringify({g:hostGPU.gpu.devices,webgl:hostGPU.gpu.featureStatus?.webgl,renderer:hostGPU.gpu.auxAttributes?.glRenderer}));
 const {targetId}=await send('Target.createTarget',{url:'about:blank'}),{sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});const call=(n,p)=>send(n,p,sessionId);
 await call('Runtime.enable',{});
 const js=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description?.slice(0,420)??'script');return r.result.value;};
 const go=async f=>{await call('Page.navigate',{url:pathToFileURL(path.join(dir,f)).href});};
 const wait=async(s,n=80)=>{for(let k=0;k<n;k++){if(await js(s))return; await sleep(80)}throw Error("wait: "+s+" console:"+exceptions.slice(-3).join('; '));};


 await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]});
 const browser=(await send('Browser.getVersion',{})).product;
 const device=hostGPU.gpu.auxAttributes?.glRenderer;
 assert.match(device??'',/Metal Renderer.*Apple/i);
 const rows=[],imgs={};
 const shot=async(name,clip)=>{
  const d=await call('Page.captureScreenshot',{format:'png',...(clip?{clip}:{})});
  const png=Buffer.from(d.data,'base64');assert(png.length>30000,'blank '+name);
  fs.writeFileSync(path.join(dir,name+'.png'),png);
  imgs[name]={sha:crypto.createHash('sha256').update(png).digest('hex'),bytes:png.length};
 };
 const anchors=[['hero-initial','realHeroAt(0)'],['hero','realHeroAt(.75)'],['hero-moving','realHeroAt(2.15)'],
                ['overpass-approach','bridgeQAFrame(14.5)'],['overpass-center','bridgeQAFrame(15.45)'],['intersection','bridgeQAFrame(5.25,"intersection")'],
                ['wall','bridgeQAFrame(5.25,"wall")'],['tunnel','bridgeQAFrame(5.25,"tunnel")']];
 const ranked=(a,p)=>a.slice().sort((x,y)=>x-y)[Math.round((a.length-1)*p)];
 for(const [width,height] of [[1366,900],[390,844]]){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  if(tag==='baseline'){
   await go(name);
   await wait('document.querySelector("#view3d")?.classList.contains("road-ready") && !!globalThis.dopplerGL');
   await shot(tag+'-'+width+'-original-entry');
  }
  await go('qa-art-'+tag+'.html');
  await wait('document.querySelector("#view3d")?.classList.contains("road-ready")&&typeof realHeroAt==="function"&&typeof bridgeQAInit==="function"&&typeof bridgeQAProof==="function"');
  const init=await js('bridgeQAInit(0,60)');
  assert.equal(init.XI,260);
  const layout=await js(`(()=>{const rect=s=>{const b=document.querySelector(s).getBoundingClientRect();return [b.x,b.y,b.width,b.height]};return {canvas:rect('#view3d'),phone:rect('.phone'),judge:rect('.card.live'),start:document.querySelectorAll('#play').length,overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth};})()`);
  assert(layout.overflow===0&&layout.start===1);
  for(const [key,cmd] of anchors){
   const clip=await js(cmd);
   const a=await js('bridgeQAProof()');assert(a.ctx&&a.calls>50&&a.tri>5e4);
   if(key.startsWith('overpass'))assert(a.overlap===0&&a.miss>=.9);
   await shot(tag+'-'+width+'-'+key,clip);
   let pace;
   if(['hero','overpass-center','tunnel'].includes(key)){
    const render=key==='hero'?'realHeroAt(.65+i*.015)':key==='tunnel'?'bridgeQAFrame(5.25+i*.015,"tunnel")':'bridgeQAFrame(15.35+i*.015)';
    const xs=await js('(async()=>{const out=[];let last=null;for(let i=0;i<34;i++){const ts=await new Promise(requestAnimationFrame),t=performance.now();'+render+';if(i>=7)out.push([performance.now()-t,ts-last]);last=ts;}return out;})()');
    pace={cpu:ranked(xs.map(x=>x[0]),.5),cpu90:ranked(xs.map(x=>x[0]),.9),raf:ranked(xs.map(x=>x[1]),.5),raf90:ranked(xs.map(x=>x[1]),.9),samples:xs};
   }
   rows.push({width,height,key,init,clip,layout,camera:a.cam,bridge:a.bridge,terrain:a.terrain,clearance:a.miss,overlaps:a.overlap,drawCalls:a.calls,triangles:a.tri,pace});
   console.log(JSON.stringify({width,key,calls:a.calls,triangles:a.tri,clearance:a.miss,cpu:pace?.cpu,cpu90:pace?.cpu90,raf:pace?.raf,raf90:pace?.raf90}));
  }
 }
 assert.equal(exceptions.length,0,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,'art-proof-'+tag+'.json'),JSON.stringify({source:expected,tag,browser,device,rows,imgs,exceptions},null,2));
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
