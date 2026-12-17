// Verify the exact local Doppler engine, without browser/audio devices.
// node work/v27-tests/regression.cjs outputs/Doppler-v24-3D.html crossL crossR
const fs=require('node:fs'), assert=require('node:assert/strict'), crypto=require('node:crypto');
const [file,...tests]=process.argv.slice(2);
const html=fs.readFileSync(file,'utf8');
const src=html.split('<script>\n{')[1].split('const $ = (id)')[0];
const coreSha=crypto.createHash('sha256').update(src).digest('hex');
// Music is disabled. Stub precomputation for the inactive reference track.
const {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive,driveReading}=new Function(src+';makeMusic=n=>new Float32Array(n);return {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive,driveReading}')();
// Live presentation only. No scenario position participates in direction selection.
function presentDrive(reading,geo){
  const out=driveReading(reading,geo)
  if(!out?.detected||out.limited)return out
  const index=out.displayDir
  if(index==null || !out.dir || !(out.dir[index]>=.60))
    return {...out,displayDir:null,unresolved:true}
  return out
}

const sr=22050,round=n=>+n.toFixed(3)
console.log(JSON.stringify({file,coreSha,sr}))
for(const name of tests){
 const isOldHorn=name==='horn4946';
 const kind=isOldHorn?'horn':name.split('-')[0], place=isOldHorn?'lr':'fb';
 const opts={live:true,music:false,traffic:true,mics:2,win:name.endsWith('-open')?'openL':'closed',my:60,ev:80,siren:'wail',yaw:'weave',wall:false,seed:1}
 if(isOldHorn)Object.assign(opts,JSON.parse(fs.readFileSync('work/v26/data/4946.json')).opts)
 const L=simulate(kind,sr,place,opts),G=L.driveScene
 assert(!L.err && G && L.n>0)
 let min=Infinity,max=-Infinity,minStopX=Infinity,maxStopX=-Infinity,stop=null
 let last=G.myX(0)
 for(let t=0;t<L.dur;t+=.025){
  const p=G.myX(t),v=L.mySpd(t)
  assert(Number.isFinite(p)&&Number.isFinite(v)&&v>=0&&p>=last-1e-5)
  last=p;min=Math.min(min,v);max=Math.max(max,v)
  if(v<1e-7){stop??=t;minStopX=Math.min(minStopX,p);maxStopX=Math.max(maxStopX,p)}
  if(G.pos)assert(G.pos(t).every(Number.isFinite))
  for(const vehicle of G.cars)assert(vehicle.pos(t).every(Number.isFinite))
 }
 if(kind.startsWith('cross')){
   assert(stop>0&&L.dur-stop>10)
   assert(Math.abs(G.XI-minStopX-14)<1e-5)
   assert(maxStopX-minStopX<1e-5)
   assert(Math.sign(G.pos(0)[1])===-Math.sign(G.pos(L.dur)[1]))
 }else assert(Math.abs(min-max)<1e-5)
 if(kind==='over')assert(G.over&&Math.abs(G.pos(0)[2]-8)<1e-5)
 const ctrl=liveCtl({aL:+(opts.win==='openL'),aR:0,gM:0,gT:1,gS:1}),mix=liveMix(L,ctrl)
 mix.render(L.n>>1);mix.render(L.n)
 assert(mix.RP.every(x=>x===0))
 const channels=isOldHorn?mix.CH:mix.MIC.map(x=>{let y=new Float32Array(L.n);nlmsLive(256,.3,sr)(x,mix.RP,0,L.n,y);return y})
 assert(channels.every(ch=>ch.every(Number.isFinite)))
 const results=analyzeBuffers(channels,sr,L.geom,L.yawAt,L.spdAt)
 let seq=[],off=0;let detected=0,held=0,shown=0,first=null,bad=0,reportedSpeed=0
 for(const r of results){
  assert(Number.isFinite(r.score)&&Number.isFinite(r.t))
  if(!r.detected)continue
  first??=r.t;detected++
  const out=presentDrive(r,L.geo)
  if(out.displayDir!=null){
  shown++
  const [x,y]=G.pos(r.t), dx=x-G.myX(r.t),dy=y-G.yMe(r.t)
  const real=(Math.round(Math.atan2(dy,dx)*4/Math.PI)+8)%8
  const gap=Math.min(Math.abs(out.displayDir-real),8-Math.abs(out.displayDir-real))
  if(gap>=2)off++
  const k=out.displayDir+'/'+real
  if(seq.at(-1)?.k!==k)seq.push({t:round(r.t),k})
 }
  if(out.limited)held++
  if(G.cross&&(!out.limited||out.dir!=null||out.displayDir!=null))bad++
  if(out.motion==='pass'&&out.speed>0)reportedSpeed=Math.max(reportedSpeed,out.speed)
 }
 assert.equal(bad,0)
 const metrics={name,off,seq,frames:results.length,first:first==null?null:round(first),detected,held,shown,bad,reportedSpeed:round(reportedSpeed),minKmh:round(min*3.6),maxKmh:round(max*3.6),stop:stop==null?null:round(stop),stoppedFor:stop==null?null:round(L.dur-stop),gap:stop==null?null:round(G.XI-minStopX),falseAlarm:!G.pos&&detected>0}
 console.log(JSON.stringify(metrics))
}
