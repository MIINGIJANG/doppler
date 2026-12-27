// 주행 막바지, 고가 통과, 일반 주행 복귀가 끊기지 않는지 확인
globalThis.matchMedia=()=>({matches:false})
globalThis.frames=[]
import fs from 'node:fs';
import assert from 'node:assert/strict';
const html=fs.readFileSync(process.argv[2],'utf8'),src=html.split('<script>\n{')[1].split('</script>')[0];
new Function('{'+src);
const script=html.split('<script type=module>')[1].split('</script>')[0];
const gradient=()=>({addColorStop(){}});
const ctx={createRadialGradient:gradient,createLinearGradient:gradient,fillRect(){},save(){},restore(){},translate(){},scale(){},putImageData(){},fillText(){},createImageData(w,h){return {data:new Uint8Array(w*h*4)}}};
const button={dataset:{},textContent:'',setAttribute(){}};
Object.assign(globalThis,{pearlStatus:button,window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:id=>id==='driveLight'?(globalThis.lightBtn=Object.create(button)):button}});
const shim="{isWebGLRenderer:true,domElement:{height:620},getPixelRatio:()=>1,setViewport(){},shadowMap:{},capabilities:{getMaxAnisotropy:()=>4},getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){globalThis.frames.push([false,scene.background,amb.visible,ego.visible]);scene.updateMatrixWorld(true);globalThis.cars=[ego,amb,fire,police,truck,...fleet];c.updateMatrixWorld(true);globalThis.cam=c;globalThis.V=T.Vector3;globalThis.sky=scene.background;globalThis.EX={tunnel,wallPosts,T,city,junction,blocks,streetTiles,ribbon,wedges};globalThis.clip=scene.fog}}";
await new Function('return (async()=>{'+script.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})',shim)+'})()')();
const stamps=[];const g=new Proxy({createLinearGradient:gradient,fillText:(...a)=>stamps.push(a),roundRect:(...a)=>stamps.push(a),measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})});
const owner={myX:t=>15*t}, paths={key:owner,ego:t=>[15*t,0],emergency:t=>[101+10*Math.cos(t),202+10*Math.sin(t),7]};
function draw(t,aspect=1.55,more={}){
 const mx=t*15;
 dopplerGL({g,W:aspect*620,H:620,dpr:1,mx,my:0,t,live:true,rx:null,ws:null,target:[111-mx,3.5,0],h:[1,0],
    list:[{x:42-t*8,x0:42,y:7,s:-1,h:[-1,0]},{x:31,x0:31,y:-3.5,s:1,h:[1,0]}],truck:{rel:()=>4,y:-3.5},VT:'amb',psi:0,sir:true,paths,...more});
}
const wheels=o=>o.children.filter(w=>w.name==='wheel');
const spin=o=>wheels(o).map(w=>w.userData.spin.rotation.x);
const {buildScene}=new Function(src.slice(0,src.indexOf("const $ = (id)"))+";return {buildScene}")();

globalThis.requestAnimationFrame=()=>1
draw(1)
const {T}=EX
// 1. 터널 입구와 방음벽 끝은 주행 막바지부터 종료 연출까지 내 차 속도로만 다가온다.
const speed=60/3.6,step=speed/60
for(const kind of ['tunnel','wall']){
 const G=buildScene({wall:kind==='wall'&&'both',tunnel:kind==='tunnel'}),finish=563.7
 let last=null
 for(let k=-60*13;k<=60*5;k++){
  const d=k*step,mx=finish+d,more={tun:kind==='tunnel',ws:G,mx,target:null,list:[],truck:null}
  if(k<0)draw(1,.98,{...more,remaining:-d})
  else draw(1,.98,{...more,live:false,remaining:Infinity,exit:{start:finish,d}})
  const z=kind==='tunnel'?EX.tunnel.position.z:EX.blocks.position.z+EX.wallPosts[0].position.z,span=kind==='tunnel'?8:4
  if(last!=null){
   const move=((z-last)%span+span)%span
   assert(Math.abs(move-step)<1e-6,`${kind} ${k}: ${move}`)
   if(k>-60*9)assert(Math.abs(z-last-step)<1e-6,`${kind} ${k}: ${z-last}`)
  }
  last=z
  if(kind==='tunnel'&&k>-60*9)assert(EX.city.visible)
 }
}
// 2. 고가 상판과 난간은 내 차를 불투명하게 가리지 않는다.
let worst=0
{
 const G=buildScene({cross:true,XI:260,z:7}),ray=new T.Raycaster()
 for(const mode of ['drive','wide','clay'])for(const a of [.6,.98,1.6,2.6]){
  button.dataset.camera=mode
  for(let rx=30;rx>-40;rx-=.3){
   draw(1,a,{mx:260-rx,rx,over:true,ws:G,target:null,list:[],truck:null})
   for(const p of [[0,1.45,0],[0,.9,-2],[0,.9,2.2],[.8,.8,1.9],[-.8,.8,1.9]]){
    const v=new V(...p),d=v.clone().sub(cam.position),far=d.length()
    ray.set(cam.position,d.normalize());ray.near=.15;ray.far=far-.05
    let clear=1;const seen=new Set()
    for(const {object:o} of ray.intersectObject(EX.blocks,true))if(!seen.has(o)){seen.add(o);clear*=1-(o.material.transparent?o.material.opacity:1)}
    worst=Math.max(worst,1-clear)
   }
  }
 }
 assert(worst<.45,'가림 '+worst)
}
// 3. 종료 연출이 끝나도 보이던 차는 그대로 이어지고 새 차는 화면 밖에서만 들어온다.
const cut=(a,b)=>src.slice(src.indexOf(a),src.indexOf(b,src.indexOf(a)))
let shown=0,gap=Infinity
for(const [cross,start] of [[true,0],[false,60]])for(let seed=0;seed<12;seed++){
 const lanes=[3.5,-3.5,7,10.5,14]
 const list=lanes.flatMap((lane,i)=>[0,1].map(n=>{
  const s=lane<5?1:-1,cruise=(48+((seed*7+i*11+n*5)%31))/3.6
  return {c:{laneCenter:lane,cruise,bus:lane===10.5},x:s*(8+n*13+(seed*5)%40)+(s<0?90:0),y:lane,s,h:[s,0],x0:0}
 }))
 const frame={G:{cross,tunnel:!cross,cars:list.map(q=>q.c),pos:cross?null:t=>[40+t*80/3.6,3.5,0]},mx:0,t:20,speed:start,rx:cross?15:null,list}
 const api=new Function('frame',`let idleX,idleS,idleT,exit58,home58,after74,VM='drive',opt={my:60};const show=()=>{},resumeRoad=()=>{},$=()=>({}),head=()=>[1,0],mode='',simObj=null,dur=0,carsAt=()=>[],document={hidden:true}
 ${cut(' function settle74(',' function resumeRoad()')}
 ${cut(' function depart(){','  globalThis.refreshDrive=')}
 ${cut('  const IDLE_CARS =','  const still =')}
 function tick(dt){${cut('if(exit58){\n      const e=exit58;e.time+=dt','} idleT = ts;')}}
 depart();return {tick,view:()=>driveFrame(null),done:()=>!exit58}`)(frame)
 let old=null,dt=1/30
 for(let i=0;i<30*90;i++){
  api.tick(dt)
  const f=api.view(),now=new Map(f.list.map(q=>[q.previewKey,q]))
  if(f.emergency)now.set('ev',{x:f.emergency[0]-f.mx,y:f.emergency[1],s:1})
  if(old)for(const k of new Set([...old.keys(),...now.keys()])){
   const a=old.get(k),b=now.get(k),seen=q=>q&&q.x>-7&&q.x<195
   if(!seen(a)&&!seen(b))continue
   assert(a&&b,`${k} ${i} ${(a??b).x}`);shown++
   if(Math.abs(a.x-b.x)<200)assert(Math.abs(a.x-b.x)<=45*dt+.05,`${k} ${i} ${a.x} ${b.x}`)
  }
  const near=[...now.values()].filter(q=>q.x>-7&&q.x<195)
  for(const a of near)for(const b of near)if(a!==b&&Math.abs(a.y-b.y)<1)gap=Math.min(gap,Math.abs(a.x-b.x))
  old=now
 }
 assert(api.done())
}
assert(gap>7.29)
assert(html.includes("document.addEventListener('visibilitychange',wake74)"))
console.log('portal and wall continuous; overpass cover',worst.toFixed(2),'; traffic steps',shown,'min gap',gap.toFixed(2))
