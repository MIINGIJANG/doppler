globalThis.matchMedia=()=>({matches:true})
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
const shim="{isWebGLRenderer:true,domElement:{height:620},getPixelRatio:()=>1,setViewport(){},shadowMap:{},capabilities:{getMaxAnisotropy:()=>4},getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){globalThis.frames.push([false,scene.background,amb.visible,ego.visible]);scene.updateMatrixWorld(true);globalThis.cars=[ego,amb,fire,police,truck,...fleet];c.updateMatrixWorld(true);globalThis.cam=c;globalThis.V=T.Vector3;globalThis.sky=scene.background;globalThis.EX={T,city,junction,blocks,streetTiles,ribbon,wedges};globalThis.clip=scene.fog}}";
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
{

const views=[.52,.91,1.43,2.1],variants=['amb','fire','police'],road=['straight','wallL','wallR','wallBoth','tunnel','crossL','crossR','over','horn','noise'];
const lookup={wallL:'L',wallR:'R',wallBoth:'both'};
let checked=0;
for(const view of ["drive","clay","wide"])for(const kind of road)for(const VT of variants)for(const truck of [false,true])for(const a of views)for(const stage of [0,1,2,3,4]){
 button.dataset.camera=view; const over=kind==='over', cr=kind==='crossL'||kind==='crossR', tun=kind==='tunnel', noEV=['horn','noise'].includes(kind);
 const rx=cr||over?[190,35,16,3,-16][stage]:null, center=260,mx=rx==null?22+stage*40:center-rx;
 const G=buildScene({cross:cr||over,XI:center,z:over?7:0,wall:lookup[kind]||false,tunnel:tun});
 const X=rx==null?[165,90,38,7,-8][stage]:(rx+(kind==='crossL'?-1.75:1.5));
 const Y=rx==null?3.5:(kind==='crossR'?-1:1)*[61,23,4,-4,-25][stage];
 const t=stage*3.5+.1, target=noEV?null:[X,Y,over?7:0], h=cr||over?[0,kind==='crossR'?1:-1]:[1,0];
 const list=[{x:mx+30,y:10.5,s:-1,h:[-1,0]},{x:mx+42,y:-3.5,s:1,h:[1,0]}];
 frames.length=0;
 draw(t,a,{mx,rx,over,tun,ws:G,target,h,VT,list,truck:truck?{rel:()=>-4,y:-3.5}:null,result:{detected:!noEV,limited:cr||over,dir:[.8,.2,0,0,0,0,0,0],displayDir:cr||over?null:0}});
 assert.equal(frames.length,1);assert.ok(cam.position.toArray().every(Number.isFinite));
 assert.ok(cars[0].visible);assert.ok(cars[5].visible&&cars[6].visible);
 assert.equal(cars[4].visible,truck);
 const veh=cars[variants.indexOf(VT)+1];
 assert.equal(veh.visible,!!target&&(over||X>-7)&&X<230&&Math.abs(Y)<100);
 if(over&&veh.visible){
  veh.traverse(o=>{
   if(o.isMesh)assert.equal(o.castShadow,false);
   if(o.userData.contactPatch)assert.ok(Math.abs(o.getWorldPosition(new V()).y-7)<.08);
  })
 }
 assert.equal(EX.junction.visible,cr);
 assert.equal(EX.city.visible,!tun);
 assert.ok(EX.ribbon.visible);
 const glass=EX.blocks.children.filter(o=>['para','wallAcrylic'].includes(o.userData.kind));
 assert.ok(glass.every(o=>o.material.transparent&&!o.material.depthWrite&&o.material.depthTest));
 for(const item of [cars[0],cars[4],veh])assert.ok(item.position.toArray().every(Number.isFinite));
 checked++;
}
assert.equal(checked,3600);console.log('3600 Three.js render-graph checks; 10 environment families × 3 models × 2 truck states × 4 aspect ratios × 5 geometry phases.');


}
for(const mode of ['drive','clay','wide']){
 button.dataset.camera=mode
 draw(1,1.5,{target:[13,3.5,0],h:[1,0]})
 for(const car of cars.slice(0,2)){
  const rect=new EX.T.Box3()
  car.traverse(o=>{if(o.isMesh&&!o.userData.contactPatch&&!o.material.transparent)rect.expandByObject(o,true)})
  const size=rect.getSize(new V())
  console.log(mode,size.toArray().map(x=>x.toFixed(2)))
  assert.ok(size.x<3.5)
  for(const w of wheels(car))assert(Math.abs(w.position.y-w.userData.radius)<.01)
 }
}
