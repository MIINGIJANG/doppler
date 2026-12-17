const fs=require('node:fs'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const h=fs.readFileSync(process.argv[2],'utf8'),v=h.split('<script>\n{')[1].split('const $ = (id)')[0];
const get=s=>new Function(s+';return {simulate,liveCtl,liveMix,analyzeBuffers}')();
const before=get(v),after=get(v.replace('if (o.tunnel && lane) for (const arr of PST','if (o.tunnel && !cross) for (const arr of PST'));
assert.notEqual(before.simulate.toString(),after.simulateSteps?.toString());
const sha=a=>{const h=createHash('sha256');for(const s of a)h.update(Buffer.from(s.buffer,s.byteOffset,s.byteLength));return h.digest('hex').slice(0,12);};
const ratios={};
for(const kind of ['horn','noise','oncoming','crossL']){
 for(const windows of ['closed','openL']){
 const opts={live:true,traffic:true,music:false,truck:true,yaw:'weave',my:40,ev:80,siren:'wail',mics:2,wall:'R',seed:31,win:windows},sr=22050;
 function run(M,tunnel){
  const L=M.simulate(kind,sr,'fb',{...opts,tunnel});
  const ctl=M.liveCtl({aL:+(windows==='openL'),aR:0,gS:1,gT:1,gM:0}),S=M.liveMix(L,ctl);S.render(L.n);
  const res=M.analyzeBuffers(S.CH,sr,L.geom,L.yawAt,L.spdAt);
  return {hash:sha(S.CH),traffic:L.driveScene.cars.length,alert:res.filter(r=>r.detected).length,tunnel:L.driveScene.tunnel};
 }
 const off=run(before,false),on=run(before,true),fix=run(after,true);
 if(kind==='horn'||kind==='noise'){
  assert.equal(off.hash,on.hash);assert.notEqual(on.hash,fix.hash);
  assert.equal(fix.alert,0);
 }else assert.deepEqual(on,fix);
 assert.equal(off.traffic,on.traffic);
 console.log(JSON.stringify({kind,windows,off,on,fix}));
 }
}
