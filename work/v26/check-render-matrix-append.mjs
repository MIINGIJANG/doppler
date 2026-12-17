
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

