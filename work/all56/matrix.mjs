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
const shim="{isWebGLRenderer:true,domElement:{height:620},getPixelRatio:()=>1,setViewport(){},shadowMap:{},capabilities:{getMaxAnisotropy:()=>4},getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){globalThis.frames.push([false,scene.background,amb.visible,ego.visible]);scene.updateMatrixWorld(true);globalThis.cars=[ego,amb,fire,police,truck,...fleet];c.updateMatrixWorld(true);globalThis.cam=c;globalThis.V=T.Vector3;globalThis.sky=scene.background;globalThis.EX={city,junction,blocks,streetTiles,ribbon,wedges};globalThis.clip=scene.fog}}";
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
const near=(a,b,eps=1e-4)=>assert.ok(Math.abs(a-b)<eps,a+' != '+b);
draw(0);
const wheel=wheels(cars[0])[0];
const start=new V(0,-wheel.userData.radius,0).applyMatrix4(wheel.userData.spin.matrixWorld);
draw(.005);
const end=new V(0,-wheel.userData.radius,0).applyMatrix4(wheel.userData.spin.matrixWorld);
assert.ok(end.z>start.z,'contact tread must move back from nose as vehicle goes forward');
assert.equal(wheel.rotation.x,0,'mount axle must not rotate');
 assert.ok(sky.isTexture,'sunset texture active on first draw');
draw(.12); const prior=spin(cars[1]);
near(prior[0],-(1.2/.43),.002);
assert.ok(spin(cars[5])[0]<0,'oncoming spins forward in local space');
assert.equal(Math.abs(spin(cars[6])[0]),0,'stationary traffic does not rotate');
draw(.95); draw(.12); near(spin(cars[1])[0],prior[0]);
draw(.12);near(spin(cars[1])[0],prior[0]);
for(const aspect of [.43,.56,.8,1,1.6,2.15]){
 for(const over of [false,true]){
  draw(0,aspect,{over,my:1.25});
  assert.equal(cam.position.x,cars[0].position.x,'camera follows rear centerline');
  const ndc=new V(cars[0].position.x,.68,0).project(cam);
  assert.ok(Math.abs(ndc.x)<.005&&ndc.y<-.10&&ndc.y>-.93,'car centered and below center '+aspect+' '+over+' '+ndc.y);
  let max=0;
  cars[0].traverse(o=>{if(o.isMesh&&!o.material.map){
    const verts=o.geometry.attributes.position,v=new V();
    for(let j=0;j<verts.count;j++){v.fromBufferAttribute(verts,j).applyMatrix4(o.matrixWorld).project(cam);max=Math.max(max,Math.abs(v.x),Math.abs(v.y));}
  }});
  assert.ok(max<1,'ego clipped '+aspect+' '+over+' '+max);
 }
}
draw(0,1,{tun:true});assert.ok(sky.isTexture);

const {buildScene}=new Function(src.slice(0,src.indexOf("const $ = (id)"))+";return {buildScene}")();
const crossing=buildScene({cross:true,XI:100,z:0,wall:false,tunnel:false});
const bridge=buildScene({cross:true,XI:100,z:7,wall:false,tunnel:false});
const common=more=>draw(0,1.2,{mx:84,behind:true,...more});
common({rx:null});
const tiles=EX.streetTiles.map(q=>q.batch.id);assert.ok(tiles.length>0&&EX.city.visible&&sky.isTexture);
assert.ok(!EX.junction.visible);
common({rx:16,ws:crossing,target:[17.5,5,0],h:[0,-1],result:{detected:true,displayDir:2,dir:[.05,.05,.8,.05,.05,0,0,0]}});
assert.equal(EX.city.visible,true);
assert.deepEqual(EX.streetTiles.map(q=>q.batch.id),tiles);
assert.ok(EX.junction.visible&&EX.wedges.every(o=>!o.visible)&&!EX.ribbon.visible);
let omitted=0,total=0;
for(const {batch,records} of EX.streetTiles)for(let i=0;i<records.length;i++){
 const {z,half}=records[i], actual=batch.userData.hidden[i], expected=+(Math.abs(z+batch.position.z+100)<8.35+half);
 assert.equal(actual,expected);omitted+=actual;total++;
}
assert.ok(omitted>0&&omitted/total<.24,'only local crossing strip hidden');
const shifted=EX.streetTiles.map(q=>q.batch.instanceMatrix.version);
draw(0,1.2,{mx:85,rx:15,ws:crossing});
assert.deepEqual(EX.streetTiles.map(q=>q.batch.instanceMatrix.version),shifted,'no buffer churn during crossing');
common({rx:null});
assert.ok(EX.streetTiles.every(q=>q.batch.userData.hidden.every(x=>!x)),'original city fully restored');
common({over:true,rx:16,ws:bridge,target:[17.5,4,7],h:[0,-1]});
assert.equal(EX.junction.visible,false);assert.equal(EX.city.visible,true);
const walls=EX.blocks.children.filter(q=>q.userData.kind==='para');
assert.equal(walls.length,2);
assert.ok(walls.every(q=>q.material.transparent&&q.material.opacity<.30&&!q.material.depthWrite&&q.material.depthTest&&q.renderOrder===6));
assert.ok(EX.blocks.children.filter(q=>['deck','pier'].includes(q.userData.kind)).every(q=>!q.material.transparent&&q.material.depthWrite));
assert.equal(cars[1].position.y,7);
assert.ok(sky.isTexture);
assert.equal(stamps.length,0,'no text or text boxes on the road canvas');
console.log('Passed: stable city, only the cross-road strip clears, opaque deck/piers with non-depth-writing glass barriers, fixed sunset and clean pavement-only canvas.');

for(const rx of [22,5,-3,-12]){
 const G=buildScene({cross:true,XI:100,z:7,wall:false,tunnel:false});
 draw(0,1.25,{over:true,rx,mx:100-rx,ws:G,target:[rx+1.5,4,7],h:[0,-1]});
 const car=cars[1];let patch=0,shadowCasters=0;
 car.traverse(q=>{
  if(q.userData.contactPatch){patch++;const z=q.getWorldPosition(new V()).y;assert.ok(z>7&&z<7.12,'contact patch on actual deck');}
  if(q.isMesh&&q.castShadow)shadowCasters++;
 })
 assert.ok(patch>0);
 assert.equal(shadowCasters,0,'no lower-road projection from bridge car');
}
common({rx:null,target:[15,3.5,0],h:[1,0]});
let restored=0;
cars[1].traverse(q=>{if(q.isMesh&&q.castShadow)restored++;});
assert.ok(restored>0,'normal ground-level shadows restored');
console.log('Passed: contacts stay on the upper deck on approach/cross/exit; normal cast shadows restored.');


{

const views=[.52,.91,1.43,2.1],variants=['amb','fire','police'],road=['straight','wallL','wallR','wallBoth','tunnel','crossL','crossR','over','horn','noise'];
const lookup={wallL:'L',wallR:'R',wallBoth:'both'};
let checked=0;
for(const kind of road)for(const VT of variants)for(const truck of [false,true])for(const a of views)for(const stage of [0,1,2,3,4]){
 const over=kind==='over', cr=kind==='crossL'||kind==='crossR', tun=kind==='tunnel', noEV=['horn','noise'].includes(kind);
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
 assert.equal(veh.visible,!!target&&X>-7&&X<230&&Math.abs(Y)<100);
 if(over&&veh.visible){
  veh.traverse(o=>{
   if(o.isMesh)assert.equal(o.castShadow,false);
   if(o.userData.contactPatch)assert.ok(Math.abs(o.getWorldPosition(new V()).y-7)<.08);
  })
 }
 assert.equal(EX.junction.visible,cr);
 assert.equal(EX.city.visible,!tun);
 assert.ok(EX.wedges.every(o=>!o.visible)&&!EX.ribbon.visible);
 const glass=EX.blocks.children.filter(o=>['para','wallAcrylic'].includes(o.userData.kind));
 assert.ok(glass.every(o=>o.material.transparent&&!o.material.depthWrite&&o.material.depthTest));
 for(const item of [cars[0],cars[4],veh])assert.ok(item.position.toArray().every(Number.isFinite));
 checked++;
}
assert.equal(checked,1200);console.log('1200 Three.js render-graph checks; 10 environment families × 3 models × 2 truck states × 4 aspect ratios × 5 geometry phases.');


}
