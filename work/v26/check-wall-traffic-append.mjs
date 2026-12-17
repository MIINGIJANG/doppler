
const simCore=src.slice(0,src.indexOf('const $ = (id)'));
const {simulate:simulateDrive}=new Function(simCore+';return {simulate}')();
const opts={live:true,my:60,ev:80,siren:'wail',win:'closed',mics:2,yaw:'weave',traffic:true,seed:1,music:false,truck:false};
const cases = [];
let baseline;
for(const wall of [false,'L','R','both']){
 const L=simulateDrive('pass',22050,'fb',{...opts,wall});
 assert.ok(!L.err);const G=L.geo;
 assert.equal(G.cars.length,4,'four ordinary traffic paths independent of visual wall');
 const trace=[];
 for(let t=0;t<=L.dur;t+=.25)trace.push(G.cars.map(q=>[q.sign,...q.pos(t)]));
 const times=[.1,L.dur*.24,L.dur*.5,L.dur*.75,L.dur-.1];
 const snapshots=[];
 for(const t of times){
  const mx=G.myX(t), my=G.yMe(t), p=G.pos(t), list=G.cars.map(q=>{
   const pos=q.pos(t);return {x:pos[0],y:pos[1],x0:q.pos(0)[0],c:q,s:q.sign,h:[q.sign,0]};
  });
  const dimension=[.952,1.55],frames=[];
  for(const aspect of dimension){
   const oldStyle=typeof dopplerGL==='function';
   assert.ok(oldStyle);
   draw(t,aspect,{mx,my,live:true,rx:null,over:false,tun:false,ws:G.scene,target:[p[0]-mx,p[1]-my,0],h:[G.dir,0],list,traffic:G.cars,paths:{key:G,ego:u=>[G.myX(u),G.yMe(u)],emergency:G.pos}});
   frames.push(cars.slice(5).map((o,i)=>{
    const mid=o.position.clone().add(new V(0,1,0)).project(cam);
    return [o.visible,Math.abs(mid.x)<1&&Math.abs(mid.y)<1&&mid.z<=1&&mid.z>=-1,list[i]?.s];
   }));
  }
  snapshots.push({t:+t.toFixed(1),instances:frames.map(f=>f.filter(a=>a[0]).length),inFrame:frames.map(f=>f.filter(a=>a[0]&&a[1]).map(a=>a[2]))});
 }
 if(!baseline)baseline={trace,snapshots};
 else {assert.deepEqual(trace,baseline.trace);assert.deepEqual(snapshots,baseline.snapshots)}
 cases.push({wall,pathCount:G.cars.length,laneSigns:G.cars.map(c=>c.sign),frames:snapshots});
}
console.log(JSON.stringify(cases,null,1));
