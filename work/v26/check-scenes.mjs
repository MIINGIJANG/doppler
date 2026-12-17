globalThis.frames=[]
import fs from 'node:fs';
import assert from 'node:assert/strict';
const html=fs.readFileSync(process.argv[2],'utf8'),src=html.split('<script>\n{')[1].split('</script>')[0];
new Function('{'+src);
const script=html.split('<script type=module>')[1].split('</script>')[0];
const gradient=()=>({addColorStop(){}});
const ctx={createRadialGradient:gradient,createLinearGradient:gradient,fillRect(){},save(){},restore(){},translate(){},scale(){},putImageData(){},fillText(){},createImageData(w,h){return {data:new Uint8Array(w*h*4)}}};
const button={textContent:'',setAttribute(){}};
Object.assign(globalThis,{pearlStatus:button,window:{dispatchEvent(){}},document:{createElement:()=>({style:{},getContext:()=>ctx}),getElementById:id=>id==='driveLight'?(globalThis.lightBtn=Object.create(button)):button}});
const shim="{isWebGLRenderer:true,domElement:{height:620},getPixelRatio:()=>1,setViewport(){},shadowMap:{},capabilities:{getMaxAnisotropy:()=>4},getContext:()=>({isContextLost:()=>false}),setSize(){},setPixelRatio(){},render(scene,c){globalThis.frames.push([c===rear,scene.background,amb.visible,ego.visible]);scene.updateMatrixWorld(true);globalThis.cars=[ego,amb,fire,police,truck,...fleet];c.updateMatrixWorld(true);globalThis.cam=c;globalThis.V=T.Vector3;globalThis.sky=scene.background;globalThis.EX={junction,wedges,blocks,route};globalThis.clip=scene.fog}}";
await new Function('return (async()=>{'+script.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})',shim)+'})()')();
const g=new Proxy({createLinearGradient:gradient,measureText:()=>({width:100})},{get:(o,k)=>o[k]||(()=>{})});
const owner={}, paths={key:owner,ego:t=>[15*t,0],emergency:t=>[101+10*Math.cos(t),202+10*Math.sin(t),7]};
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
 assert.ok(sky.isColor);lightBtn.onclick();draw(0);assert.ok(sky.isTexture,'sunset texture active');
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
draw(0,1,{tun:true});assert.ok(sky.isColor);
console.log('V24 script syntax, true contact direction, stable axle, stationary/oncoming, turning distance, pause/seek, centered rear framing across six aspect ratios and overpass, and dusk/tunnel scene state passed.');
for(let aspect of [.54,1,1.7]){
 frames.length=0
 draw(1,aspect,{behind:true,target:[-54,3.5,0],my:1,psi:.07})
 assert.equal(frames.length,2)
 assert.equal(frames[0][1],frames[1][1])
 assert.deepEqual(frames[1].slice(2),[true,false])
 assert.equal(cars[0].visible,true)
 assert.equal(cars[0].position.x,0)
 assert.equal(cars[0].rotation.y,0)
}
console.log('Rear and main scene checks passed')

// Check real in-page environment & projection code using a render shim (no GPU).
const {buildScene,driveReading}=new Function(src.slice(0,src.indexOf("const $ = (id)"))+";return {buildScene,driveReading}")();
const mocks={dir:[.8,.2,0,0,0,0,0,0],displayDir:0,detected:true};
let samples=0;
for(const over of [false,true]){
 const ws=buildScene({cross:true,XI:260,z:over?7:0,wall:false,tunnel:false});
 for(const [w,h0] of [[296,390],[351,410],[366,514],[406,610],[620,440],[720,590],[1130,640]]){
  const h=w<700?h0-56:h0;
  const gate=driveReading(mocks,{cross:true,over});
  const fixed={key:{},ego:t=>[246,0],emergency:t=>[261,(21-t)*20,over?8:1]};
  const drawHere=t=>draw(t,w/h,{W:w,H:h,mx:246,rx:14,over,ws,paths:fixed,t,truck:{rel:()=>-4,y:-3.5},target:[15,(21-t)*20,over?7:0],h:[0,-1],result:gate,speed:0});
  drawHere(20.6);const stopped=spin(cars[0]);drawHere(21.1);assert.deepEqual(spin(cars[0]),stopped);
  assert.equal(EX.junction.visible,!over);
  assert.equal(EX.wedges.some(o=>o.visible),false);
  assert.ok(EX.blocks.children.length>0);assert.equal(cars[4].position.z,4);
  if(!over){assert.ok(EX.route.scale.z<3);near(EX.junction.position.z,-14)}
  else assert.equal(EX.route.scale.z,68);
  for(const obj of [cars[0]])obj.traverse(o=>{if(o.isMesh&&!o.material.map){
   const a=o.geometry.attributes.position,v=new V();
   for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld).project(cam);assert.ok(Math.abs(v.x)<=1&&Math.abs(v.y)<=1);}
  }});
  samples++;
 }
}
draw(0,1.1,{result:mocks});assert.equal(EX.wedges[0].visible,true);
console.log('Checked junction/bridge structures, clipping and hold in '+samples+' layouts, stop, transition to regular road.');
