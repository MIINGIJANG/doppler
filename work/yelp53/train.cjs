const fs=require('fs'),assert=require('assert/strict'),hash=x=>require('crypto').createHash('sha256').update(x).digest('hex')
const plan=require('../hold51/plan.json'),sr=22050
const engines=["work/yelp53/before.html","work/yelp53/ready.html"].map(file=>{
 const src=fs.readFileSync(file,'utf8').split('<script>\n{')[1].split('const $ = (id)')[0]
 return {...new Function(src+';makeMusic=n=>new Float32Array(n);return {simulate,liveCtl,liveMix,analyzeBuffers,nlmsLive}')(),sha:hash(src)}
})
const {simulate,liveCtl,liveMix,nlmsLive}=engines[0]
const out=__dirname+'/oldrows/'
for(const {id,kind,pos,...opt} of plan.rows){
 if(id<81||id>100||(id-1)%6!==+process.argv[2]||fs.existsSync(out+id+'.json'))continue
 let chs,L
 if(kind==='steady'||kind==='sweep'){
  let x=opt.seed
  function rand(){x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296-.5}
  const amp=Math.sqrt(6)*10**(-opt.snr/20)
  chs=[0,.00018].map(delay=>Float32Array.from({length:Math.floor(sr*opt.duration)},(_,i)=>{
   const t=i/sr-delay
   return .05*(Math.sin(opt.phase+2*Math.PI*(opt.start*t+.5*(opt.end-opt.start)/opt.duration*t*t))+amp*rand())
  }))
  L={geom:[[0,0,0],[.14,0,0]],yawAt:()=>0,spdAt:()=>14,dur:opt.duration}
 }else{
 L=simulate(kind,sr,'fb',{...opt,live:true,music:false,traffic:true,mics:2,win:'closed',wall:false})
 assert(!L.err&&L.n>0)
 const m=liveMix(L,liveCtl({aL:0,aR:0,gM:0,gT:1,gS:+(pos||kind==='horn')}))
 m.render(L.n>>1);m.render(L.n);assert(m.RP.every(x=>x===0))
 chs=m.MIC.map(x=>{let y=new Float32Array(L.n);nlmsLive(256,.3,sr)(x,m.RP,0,L.n,y);assert(y.every(Number.isFinite));return y})
 }
 const sig=chs.map(x=>hash(new Uint8Array(x.buffer))).join('')
 const times=engines.map(e=>{
 const res=e.analyzeBuffers(chs.map(x=>x.slice()),sr,L.geom.map(x=>x.slice()),L.yawAt,L.spdAt)
 assert(res.length>100&&res.every(r=>Number.isFinite(r.score)))
 return res.find(r=>r.detected)?.t??null})
 fs.writeFileSync(out+id+'.json',JSON.stringify({id,sig,times,dur:L.dur,hashes:engines.map(e=>e.sha)}))
}
