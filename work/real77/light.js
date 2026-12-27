// 하늘 그림으로 만든 환경광. 아래쪽은 노면, 옆은 건물이 하늘을 가린 만큼 어둡게 둔다.
const envs77=new Map()
function env77(kind){
 if(envs77.has(kind))return envs77.get(kind)
 const w=256,h=128,a=new Uint16Array(w*h*4),half=T.DataUtils.toHalfFloat,lin=v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4;let px=null
 if(pics77[kind]){const c=document.createElement('canvas');c.width=w;c.height=52;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(pics77[kind],0,0,w,52);px=x.getImageData(0,0,w,52).data}
 const turn=.66,G={rain:[[.40,.45,.52],[.60,.65,.70]],night:[[.010,.018,.045],[.050,.055,.085]],day:[[.12,.26,.55],[.70,.76,.82]],dusk:[[.12,.16,.32],[.8,.45,.25]]}[kind],wall={day:[.30,.28,.26],dusk:[.22,.15,.13],rain:[.24,.25,.27],night:[.07,.055,.04]}[kind],road={day:[.17,.17,.175],dusk:[.13,.10,.10],rain:[.12,.125,.13],night:[.03,.028,.026]}[kind]
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){
  const e=((j+.5)/h-.5)*Math.PI,t=((i+.5)/w-.5)*2*Math.PI,X=Math.cos(t)*Math.cos(e),Z=Math.sin(t)*Math.cos(e);let c
  if(e<0)c=road
  else{const u=(((Math.atan2(X,-Z)/6.2831853+turn)%1)+1)%1,k=1-Math.exp(-Math.sin(e)*3.6)
   if(px){const y=Math.min(51,Math.max(0,Math.round((1-e*57.3/72)*51))),q=4*(y*w+Math.min(w-1,u*w|0));c=[0,1,2].map(n=>lin(px[q+n]/255)*(kind==='day'?1.25:1.1))}
   else c=G[1].map((v,n)=>v+(G[0][n]-v)*k)
   const cover=Math.min(1,Math.max(0,(.42*Math.abs(X)/Math.max(.25,Math.cos(e))-e+.10)*5));c=c.map((v,n)=>v+(wall[n]-v)*cover*.85)}
  a.set([half(c[0]),half(c[1]),half(c[2]),half(1)],(j*w+i)*4)}
 const t=new T.DataTexture(a,w,h,T.RGBAFormat,T.HalfFloatType);t.mapping=T.EquirectangularReflectionMapping;t.minFilter=t.magFilter=T.LinearFilter;t.wrapS=T.RepeatWrapping;t.needsUpdate=true;envs77.set(kind,t);return t
}
// 길 양옆을 한 번씩 찍어 차와 유리에 비춘다. 조명이 바뀔 때만 다시 찍는다.
const strips77=new Map(),blank77=new T.DataTexture(new Uint8Array(4),1,1);blank77.needsUpdate=true;u77.strip77.value=blank77
function strip77(kind){
 if(strips77.has(kind)){u77.strip77.value=strips77.get(kind).texture;return}
 if(typeof r.setRenderTarget!=='function')return
 const target=new T.WebGLRenderTarget(2048,384,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter,colorSpace:T.LinearSRGBColorSpace});target.texture.wrapS=T.RepeatWrapping
 const eye=new T.OrthographicCamera(-176,176,32,0,.1,27),seen=[],keep=new Set([ground,ambient,sun,sun.target]),z=city.position.z,on=city.visible,back=scene.background,near=scene.fog.near,far=scene.fog.far,bend=curve61.value.clone(),auto=r.shadowMap.autoUpdate
 for(const o of scene.children)if(!keep.has(o)){seen.push([o,o.visible]);o.visible=false}
 for(const o of ground.children)if(o!==city){seen.push([o,o.visible]);o.visible=false}
 u77.strip77.value=blank77;city.visible=true;city.position.z=0;scene.background=null;scene.fog.near=1e4;scene.fog.far=2e4;curve61.value.set(0,0,0,0);r.shadowMap.autoUpdate=false
 for(const {batch,records} of streetTiles){if(batch.userData.lite)batch.userData.lite.count=0;const n=records.length/4;for(let i=0;i<n;i++){const q=records[i];batch.setMatrixAt(i,q.lod==='far'?streetMatrix.makeScale(0,0,0):q.m);if(q.color)batch.setColorAt(i,q.color)}batch.count=n;batch.instanceMatrix.needsUpdate=true;if(batch.instanceColor)batch.instanceColor.needsUpdate=true}
 r.setRenderTarget(target);r.setClearColor(0,0);target.scissorTest=true
 for(const s of [-1,1]){const y=s>0?192:0;target.viewport.set(0,y,2048,192);target.scissor.set(0,y,2048,192);r.setRenderTarget(target);eye.position.set(-5.25+s*9,0,-176);eye.lookAt(-5.25+s*40,0,-176);eye.updateMatrixWorld();r.clear();r.render(scene,eye)}
 r.setRenderTarget(null);r.shadowMap.autoUpdate=auto;city.position.z=z;city.visible=on;scene.background=back;scene.fog.near=near;scene.fog.far=far;curve61.value.copy(bend);for(const [o,v] of seen)o.visible=v
 lastStreet75='';strips77.set(kind,target);u77.strip77.value=target.texture
}
let look77=''
function mood77(night,dusk,rain,tun,warmth){
 const kind=night?'night':rain?'rain':dusk?'dusk':'day';scene.environment=env77(kind)
 u77.photo77.value=kind==='day'||kind==='dusk'?1:0;u77.sky77.value=maps77[kind==='dusk'?'dusk':'day'];u77.turn77.value=.66
 u77.top77.value.setHex(night?0x050b1e:0x7f8d9b);u77.low77.value.setHex(night?0x2b3350:0xc3cbd1);u77.gain77.value=kind==='day'?1.06:1
 const q=sky62.material.uniforms.solar.value;u77.sun77.value.set(q.x,q.y,q.z,1)
 if(look77!==kind){look77=kind;u77.strip77.value=strips77.get(kind)?.texture||blank77}
}
// 기기가 버거워하면 해상도, 그림자, 번짐 순으로 스스로 낮춘다. 낮춰도 빨라지지 않으면 (절전으로 30번만 그리는 화면 등) 되돌리고 멈춘다
const pace77={level:0,mean:16,n:0,last:0,before:0,settled:false}
function shade77(){const w=pace77.level>=2?1024:2048;if(sun.shadow.mapSize.x===w)return;sun.shadow.mapSize.set(w,w/2);sun.shadow.map?.dispose?.();sun.shadow.map=null}
function pace77Tick(live){
 const now=performance.now(),d=now-pace77.last,p=pace77;p.last=now
 if(!live||d>1500||globalThis.fixedQuality77){p.n=0;return}
 p.mean+=(d-p.mean)*.06
 if(p.settled||++p.n<=75)return
 if(p.before&&p.mean>p.before*.9){p.level--;p.settled=true;sz='';shade77();return}
 p.before=0
 if(p.mean>29&&p.level<3){p.level++;p.before=p.mean;p.n=0;sz='';shade77()}
}
const cap77=()=>[2150000,1350000,850000,520000][pace77.level]
