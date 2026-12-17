const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url'),{spawn}=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const [chrome,dir]=process.argv.slice(2);
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const names={before:'v22-baseline.html',after:'terrain-candidate.html'};
const version={before:'aa9bfe94f7915449396948b80053c4e34dc42851c116c5c60fba0237fe6e2e1c',after:'8eebd7b19aa7e1e4da6be143eb43906c18164352d255aac45a62e18d03debe8a'};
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
for(const [tag,name] of Object.entries(names)){
 const h=path.join(dir,name);assert.equal(digest(h),version[tag]);
 const src=insert(insert(fs.readFileSync(h,'utf8'),'var lastShowR = null;',outerFixed),'new T.WebGLRenderer({antialias:true})',inner);
 fs.writeFileSync(path.join(dir,'bridge-qa-'+tag+'.html'),src);
}
const opts=['--headless','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--mute-audio','--autoplay-policy=no-user-gesture-required','--remote-debugging-pipe','--user-data-dir='+path.join(dir,process.env.QA_FALLBACK==='1'?'chrome-2d-overpass':'chrome-terrain-'+process.pid)];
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

 const data={},pix={};
 const cap=async(name,clip)=>{
  const b=Buffer.from((await call('Page.captureScreenshot',{format:'png',...(clip?{clip}:{})})).data,'base64');
  assert(b.length>45000,'blank '+name);
  fs.writeFileSync(path.join(dir,name+'.png'),b);
  return crypto.createHash('sha256').update(b).digest('hex');
 };
 const widths=[[1366,900],[390,844]],fixtures=[[0,60],[17,40],[53,80]];
 for(const [width,height] of widths)for(const tag of (width===1366?['before','after']:['after','before'])){
  await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  await go('bridge-qa-'+tag+'.html');
  await wait('document.querySelector("#view3d")?.classList.contains("road-ready") && typeof bridgeQAProof==="function"&&typeof bridgeQAInit==="function"');
  for(const mode of ['standard','intersection','wall','tunnel']){
   const clip=await js('bridgeQAFrame(5.25,'+JSON.stringify(mode)+')');
   pix[tag+'-'+width+'-'+mode]=await cap(tag+'-'+width+'-'+mode,clip);
  }
  for(const [seed,speed] of fixtures){
   const g=await js('bridgeQAInit('+seed+','+speed+')');
   assert(g.a===0&&g.b>g.XI&&g.cars>0);
   const dur=g.dur,point=g.XI/(speed/3.6);
   const ts=Array.from({length:15},(_,i)=>i*dur/14).concat([point-2.3,point-1.1,point-.15,point+.9,point+2.25]);
   if(speed===60)for(const mx of [255.999,256,256.001])ts.push(mx/(speed/3.6));
   const measures=await js('('+JSON.stringify(ts)+').map(t=>{const c=bridgeQAFrame(t);return bridgeQAProof()})');
   const closest=Math.min(...measures.map(x=>x.miss??1000));
   assert(measures.every(x=>x.ctx&&x.calls>0&&x.tri>1000&&x.bridge.length>9&&x.scanned>100&&/Metal Renderer.*Apple/.test(x.renderer)));
   assert(measures.every(x=>x.horizontal===0&&x.overlap===0&&x.miss>=.9),JSON.stringify({width,seed,closest}));
   assert(measures.every(x=>x.shadows===false),'bridge unexpectedly set to cast shadows');
   for(const m of measures)for(const row of m.terrain){
    assert.equal(row.length,11);
    for(let i=0;i<row.length;i++){
     const away=[0,1,2,8,9,10].includes(i);
     if(away&&tag==='before')assert.equal(row[i],null);
     else if(away)assert.ok(Math.abs(row[i]-(-.055))<.00001,'new supporting terrain height');
     else assert.ok(row[i]!==null&&row[i]>=-.025&&row[i]<=.001,'existing road/sidewalk height changed');
    }
   }
   if(seed===0){
    for(const [label,t] of [['early',point-2.3],['approach',point-1.1],['under',point-.15],['after',point+.9]]){
     const clip=await js('bridgeQAFrame('+t+')');
     pix[tag+'-'+width+'-'+label]=await cap(tag+'-'+width+'-'+label,clip);
    }
    const p=await js('(async()=>{const s=[];let last=null;for(let i=0;i<22;i++){const a=await new Promise(requestAnimationFrame),b=performance.now();bridgeQAFrame('+point+'-.8+i*.015);if(i>=4)s.push([performance.now()-b,a-last]);last=a}return s})()');
    const median=a=>a.sort((x,y)=>x-y)[Math.floor(a.length/2)];
    console.log('pacing',JSON.stringify({width,tag,CPU:median(p.map(x=>x[0])),raf:median(p.map(x=>x[1]))}));
    data[tag+'-'+width+'-pace']=p;
   }
   data[tag+'-'+width+'-'+seed]={g,ts,measures};
   console.log('geometry',JSON.stringify({tag,width,seed,route:[0,dur],closest,camFrames:ts.length,maxOverlaps:Math.max(...measures.map(x=>x.overlap)),drawCalls:measures[10].calls}));
  }
 }
 for(const [width] of widths){
  for(const mode of ['standard','intersection','wall','tunnel'])assert.equal(pix['before-'+width+'-'+mode],pix['after-'+width+'-'+mode],mode+' changed');
  for(const [seed] of fixtures){
   const a=data['before-'+width+'-'+seed],b=data['after-'+width+'-'+seed];
   assert.deepEqual(a.g,b.g);assert.deepEqual(a.ts,b.ts);
   for(let i=0;i<a.measures.length;i++){
    assert.deepEqual(a.measures[i].bridge,b.measures[i].bridge);
    assert.deepEqual(a.measures[i].cam,b.measures[i].cam);
   }
  }
 }
 assert.equal(exceptions.length,0,exceptions.join(';'));
 fs.writeFileSync(path.join(dir,'terrain-webgl-proof.json'),JSON.stringify({device:hostGPU.gpu.auxAttributes?.glRenderer,chrome:(await send('Browser.getVersion',{})).product,results:data,images:pix,exceptions},null,2));
 console.log('PASS: continuous tested ground, zero overpass overlap, identical other scenes and all preserved transforms');
 }catch(e){console.error(e,err.slice(-2000));process.exitCode=1}
 finally{clearTimeout(timer);c.kill()}
})();
