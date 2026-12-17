// Tests the HTML entry point directly. Saved replays are synthesized stereo,
// not road recordings. No microphone or network needed.
const fs=require("node:fs"), assert=require("node:assert/strict"), dir=__dirname;
const html=fs.readFileSync(process.argv[2],"utf8");
const main=html.split("<script>\n{")[1].split("</script>")[0];
const loadUI=main.slice(0,main.indexOf("function draw(arr,"));
const mock=new Map(),getElementById=id=>{
 if(!mock.has(id))mock.set(id,{style:{},classList:{toggle(){},remove(){}},parentNode:{classList:{toggle(){}}},
     setAttribute(k,v){this[k]=v}});
 return mock.get(id);
};
const {simulate,liveCtl,liveMix,analyzeBuffers,driveReading,show,LMS}=new Function("document",loadUI+
"; const simObj=null; return {simulate,liveCtl,liveMix,analyzeBuffers,driveReading,show,LMS:nlmsLive}")({getElementById});
const sr=22050, $=getElementById;
const defaults={live:true,traffic:true,win:'closed',music:true,truck:true,yaw:'weave',my:60,ev:80,siren:'wail',mics:2};
const sec=Array.from({length:8},(_,i)=>i);
const forced={detected:true,score:.88,side:'ch1',dir:[.96,.01,.01,.01,.01,0,0,0],displayDir:0,slope:null,motion:'unknown'};
const noGeo=driveReading(forced,null);
assert.equal(noGeo,forced);
show(noGeo,true,0); assert.equal($("dcp0").textContent,'96%');
function assertHeld(reading,geo){
 const raw=reading.dir,shown=driveReading(reading,geo);
 assert.equal(reading.dir,raw);assert.equal(shown.limited,true);
 assert.equal(shown.dir,null);assert.equal(shown.displayDir,null);
 show(shown,true,0);
 for(const id of ['jLR','jFB','sSide'])assert.equal($(id).textContent,'판단 보류');
 for(const i of sec){assert.equal($('dcf'+i).style.opacity,'0');assert.equal($('dcp'+i).textContent,'–')}
 assert.equal($("estZone").opacity,'0');assert.equal($("estLab").opacity,'0');
}
for(const over of [false,true])assertHeld(forced,{cross:true,over});
assert.equal(forced.displayDir,0);assert.equal(forced.dir[0],.96);
function replay(i){
 const path=dir+'/data/'+i;
 const {geom,truth,kind}=JSON.parse(fs.readFileSync(path+'.json','utf8'));
 const buf=fs.readFileSync(path+'.bin'), a=new Float32Array(buf.buffer,buf.byteOffset,buf.byteLength/4);
 const get=(t,j)=>truth[Math.round(t*sr/256)-1][j];
 const res=analyzeBuffers([a.subarray(0,a.length/2),a.subarray(a.length/2)],sr,geom,t=>get(t,3),t=>get(t,4));
 assert.ok(res.length&&res.every(r=>Number.isFinite(r.score)));
 return [kind,res.some(r=>r.detected)];
}
if(process.argv[3]==='replay'){
 const metrics={},failed=[];
 for(let i=4896;i<5136;i++){
  const [kind,det]=replay(i),group=kind.startsWith('cross')?'cross':['horn','noise','over'].includes(kind)?kind:'straight';
  const m=metrics[group]??={detected:0,total:0};
  m.total++;m.detected+=+det;
  if(['horn','noise'].includes(group)&&det)failed.push(i);
  if(i===4946)console.log('4946 regression',kind,det);
  if((i-4895)%60===0)console.log(i-4895,metrics);
 }
 assert.deepEqual(failed,[]);
} else {
 const [kind,det]=replay(4946);assert.equal(kind,'horn');assert.equal(det,false);
 console.log('Replay: #4946 horn rejected');
 for(const [kind,opt] of [['crossL',{}],['crossR',{my:40}],['over',{}],['horn',{truck:false}],['noise',{}],['pass',{my:40,truck:false}],['crossR',{my:0}],['over',{my:80,truck:false}]]){
  const L=simulate(kind,sr,'fb',{...defaults,...opt}),G=L.geo;
  assert.ok(!L.err&&L.driveScene);
  if(G?.cross){
   if(!G.over){
    const t=L.dur-9,now=L.dur-2;
    assert.equal(L.mySpd(t),0);assert.equal(G.myX(t),G.myX(now));assert.equal(G.yMe(t),G.yMe(now));
    const gap=G.XI-G.myX(now);assert.ok(Math.abs(gap-14)<.001);
    assert.ok(gap-G.truck.rel(now)-G.truck.l/2>=10.76);
    assert.ok(G.cars.every(q=>Math.abs(q.pos(now)[0]-G.XI)>=10.76+2.4));
   }else{
    assert.ok(L.mySpd(L.dur-7)>0&&G.pos(L.dur-7)[2]>=7);
    assert.ok(Math.abs(G.XI-G.myX(L.dur-7))<.001);
   }
  }else if(['horn','noise'].includes(kind)){assert.equal(G,null);assert.ok(!L.driveScene.pos);}
  const c=liveCtl({aL:0,aR:0,gS:1,gT:1,gM:0}),m=liveMix(L,c);
  m.render(L.n);
  const output=m.MIC.map(channel=>{const dest=new Float32Array(L.n);LMS(256,.3,sr)(channel,m.RP,0,L.n,dest);return dest});
  const res=analyzeBuffers(output,sr,L.geom,L.yawAt,L.spdAt);
  assert.ok(res.length&&res.every(r=>Number.isFinite(r.score)));
  const heard=res.filter(r=>r.detected);
  if(['horn','noise'].includes(kind))assert.equal(heard.length,0);
  if(kind.startsWith('cross')||kind==='pass')assert.ok(heard.length>0);
  if(G?.cross&&heard.length)for(const r of heard)assertHeld(r,G);
  console.log(kind,opt.my??60,'km/h:',heard.length,'detected frames of',res.length);
 }
 console.log('Passed: synthesized routes, geometry, stop line, held radar, mono-side fallback and prior horn false alert.');
}

